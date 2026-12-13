#!/usr/bin/env python3
"""Validate real PDF geometry against KDP print-safe margins."""

from __future__ import annotations

import argparse
import hashlib
import json
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

import pdfplumber
from pypdf import PdfReader


POINTS_PER_INCH = 72.0
BLEED_EXTENSION = 0.125 * POINTS_PER_INCH


@dataclass(frozen=True)
class Bounds:
    left: float
    right: float
    top: float
    bottom: float


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def gutter_for_pages(page_count: int) -> float:
    if page_count <= 150:
        return 0.375 * POINTS_PER_INCH
    if page_count <= 300:
        return 0.5 * POINTS_PER_INCH
    if page_count <= 500:
        return 0.625 * POINTS_PER_INCH
    if page_count <= 700:
        return 0.75 * POINTS_PER_INCH
    return 0.875 * POINTS_PER_INCH


def safe_bounds(page_number: int, width: float, height: float, page_count: int, bleed: bool) -> Bounds:
    outer = (0.375 if bleed else 0.25) * POINTS_PER_INCH
    gutter = gutter_for_pages(page_count)
    bleed_offset = BLEED_EXTENSION if bleed else 0.0
    top = outer + bleed_offset
    bottom = height - outer - bleed_offset
    if page_number % 2:
        left = gutter
        right = width - outer - bleed_offset
    else:
        left = outer + bleed_offset
        right = width - gutter
    return Bounds(left=left, right=right, top=top, bottom=bottom)


def _box_values(box: Any) -> list[float]:
    return [float(value) for value in box]


def _page_boxes(page: Any) -> dict[str, list[float] | None]:
    result: dict[str, list[float] | None] = {}
    for name in ("mediabox", "cropbox", "trimbox", "bleedbox", "artbox"):
        box = getattr(page, name, None)
        result[name] = _box_values(box) if box is not None else None
    result["rotation"] = int(page.get("/Rotate", 0) or 0) % 360
    return result


def _annotation_bbox(rect: Any, media: list[float], rotation: int) -> tuple[float, float, float, float]:
    x_min, y_min, x_max, y_max = [float(value) for value in rect]
    media_x0, media_y0, media_x1, media_y1 = media
    width, height = media_x1 - media_x0, media_y1 - media_y0
    points = [(x_min - media_x0, y_min - media_y0), (x_min - media_x0, y_max - media_y0),
              (x_max - media_x0, y_min - media_y0), (x_max - media_x0, y_max - media_y0)]
    transformed = []
    for x, y in points:
        if rotation == 90:
            display_x, display_y = y, width - x
            display_height = width
        elif rotation == 180:
            display_x, display_y = width - x, height - y
            display_height = height
        elif rotation == 270:
            display_x, display_y = height - y, x
            display_height = width
        else:
            display_x, display_y = x, y
            display_height = height
        transformed.append((display_x, display_height - display_y))
    xs = [point[0] for point in transformed]
    tops = [point[1] for point in transformed]
    return min(xs), max(xs), min(tops), max(tops)


def _visible_graphic(kind: str, obj: dict[str, Any]) -> bool:
    if kind in {"char", "image"}:
        return True
    if kind == "line":
        return True
    if kind in {"rect", "curve"}:
        return bool(obj.get("fill")) or bool(obj.get("stroke"))
    return True


def _expanded_bbox(kind: str, obj: dict[str, Any]) -> tuple[float, float, float, float]:
    x0, x1 = float(obj["x0"]), float(obj["x1"])
    top, bottom = float(obj["top"]), float(obj["bottom"])
    stroke = 0.0 if kind in {"char", "image"} else float(obj.get("linewidth", 0) or 0) / 2
    return x0 - stroke, x1 + stroke, top - stroke, bottom + stroke


def _outside(bbox: tuple[float, float, float, float], bounds: Bounds) -> list[dict[str, float]]:
    x0, x1, top, bottom = bbox
    violations = []
    if x0 < bounds.left - 0.01:
        violations.append({"side": "left", "distance_points": bounds.left - x0})
    if x1 > bounds.right + 0.01:
        violations.append({"side": "right", "distance_points": x1 - bounds.right})
    if top < bounds.top - 0.01:
        violations.append({"side": "top", "distance_points": bounds.top - top})
    if bottom > bounds.bottom + 0.01:
        violations.append({"side": "bottom", "distance_points": bottom - bounds.bottom})
    return violations


def _round_bbox(bbox: tuple[float, float, float, float]) -> dict[str, float]:
    return dict(zip(("x0", "x1", "top", "bottom"), (round(value, 4) for value in bbox)))


def _page_number_words(page: Any, page_number: int) -> list[dict[str, Any]]:
    return [
        word for word in page.extract_words(x_tolerance=1, y_tolerance=1, keep_blank_chars=False)
        if word["text"] == str(page_number) and float(word["top"]) > page.height - 0.5 * POINTS_PER_INCH
    ]


def _inside_word(obj: dict[str, Any], word: dict[str, Any]) -> bool:
    return (
        float(obj["x0"]) >= float(word["x0"]) - 0.02
        and float(obj["x1"]) <= float(word["x1"]) + 0.02
        and float(obj["top"]) >= float(word["top"]) - 0.02
        and float(obj["bottom"]) <= float(word["bottom"]) + 0.02
    )


def validate_pdf_geometry(
    path: Path,
    *,
    bleed: bool = False,
    page_numbering: str = "sequence",
    first_visible_page: int = 2,
    number_safety_points: float = 0.125 * POINTS_PER_INCH,
) -> dict[str, Any]:
    """Inspect every page and return a serializable, exact-file report."""
    path = path.resolve()
    reader = PdfReader(str(path))
    page_count = len(reader.pages)
    report: dict[str, Any] = {
        "file": str(path),
        "sha256": sha256(path),
        "page_count": page_count,
        "bleed": bleed,
        "page_numbering": page_numbering,
        "first_visible_page": first_visible_page,
        "official_margins_inches": {
            "outer_top_bottom": 0.375 if bleed else 0.25,
            "inner": gutter_for_pages(page_count) / POINTS_PER_INCH,
        },
        "page_number_additional_safety_inches": (
            number_safety_points / POINTS_PER_INCH if page_numbering == "mirrored-outside" else 0.0
        ),
        "configured_page_number_additional_safety_inches": number_safety_points / POINTS_PER_INCH,
        "pages_scanned": 0,
        "objects_scanned": {},
        "page_boxes": [],
        "page_numbers": [],
        "violations": [],
        "numbering_issues": [],
        "status": "pass",
    }
    object_counts: dict[str, int] = {}
    with pdfplumber.open(path) as pdf:
        for page_number, page in enumerate(pdf.pages, 1):
            report["pages_scanned"] += 1
            pypdf_page = reader.pages[page_number - 1]
            boxes = _page_boxes(pypdf_page)
            boxes["page"] = page_number
            report["page_boxes"].append(boxes)
            bounds = safe_bounds(page_number, float(page.width), float(page.height), page_count, bleed)
            number_words = _page_number_words(page, page_number)

            if page_number < first_visible_page:
                if number_words:
                    report["numbering_issues"].append({"page": page_number, "issue": "number_visible_before_start"})
            elif page_numbering != "none":
                if len(number_words) != 1:
                    report["numbering_issues"].append({
                        "page": page_number,
                        "issue": "missing_or_duplicate_page_number",
                        "matches": len(number_words),
                    })

            for word in number_words:
                bbox = (float(word["x0"]), float(word["x1"]), float(word["top"]), float(word["bottom"]))
                effective_number_safety = number_safety_points if page_numbering == "mirrored-outside" else 0.0
                number_bounds = Bounds(
                    left=bounds.left if page_number % 2 else bounds.left + effective_number_safety,
                    right=bounds.right - effective_number_safety if page_number % 2 else bounds.right,
                    top=bounds.top,
                    bottom=bounds.bottom - effective_number_safety,
                )
                if page_number % 2:
                    number_bounds = Bounds(bounds.left, bounds.right - effective_number_safety, bounds.top,
                                           bounds.bottom - effective_number_safety)
                issues = _outside(bbox, number_bounds)
                expected_side = "left" if page_number % 2 == 0 else "right"
                outside_anchor = bbox[0] if expected_side == "left" else bbox[1]
                official_outer_boundary = bounds.left if expected_side == "left" else bounds.right
                outer_clearance = (
                    outside_anchor - official_outer_boundary
                    if expected_side == "left"
                    else official_outer_boundary - outside_anchor
                )
                report["page_numbers"].append({
                    "page": page_number,
                    "text": word["text"],
                    "expected_outside_side": expected_side,
                    "coordinates_points": _round_bbox(bbox),
                    "allowed_bounds_points": asdict(number_bounds),
                    "outside_anchor_points": round(outside_anchor, 4),
                    "outer_clearance_points": round(outer_clearance, 4),
                    "bottom_clearance_points": round(bounds.bottom - bbox[3], 4),
                    "safe": not issues,
                })
                if issues:
                    report["violations"].append({
                        "page": page_number,
                        "object_type": "page_number",
                        "text": word["text"],
                        "coordinates_points": _round_bbox(bbox),
                        "allowed_bounds_points": asdict(number_bounds),
                        "infringements": issues,
                    })
                if page_numbering == "mirrored-outside":
                    center = (bbox[0] + bbox[1]) / 2
                    correct_side = center < page.width / 2 if expected_side == "left" else center > page.width / 2
                    if not correct_side:
                        report["numbering_issues"].append({
                            "page": page_number,
                            "issue": "wrong_outside_side",
                            "expected": expected_side,
                            "coordinates_points": _round_bbox(bbox),
                        })

            for kind, objects in page.objects.items():
                for obj in objects:
                    object_counts[kind] = object_counts.get(kind, 0) + 1
                    if not all(key in obj for key in ("x0", "x1", "top", "bottom")):
                        continue
                    if not _visible_graphic(kind, obj):
                        continue
                    if kind == "char" and any(_inside_word(obj, word) for word in number_words):
                        continue
                    bbox = _expanded_bbox(kind, obj)
                    # In bleed documents, non-text artwork may extend to the PDF edge.
                    object_bounds = bounds if not bleed or kind == "char" else Bounds(0, page.width, 0, page.height)
                    issues = _outside(bbox, object_bounds)
                    if issues:
                        report["violations"].append({
                            "page": page_number,
                            "object_type": kind,
                            "text": obj.get("text") if kind == "char" else None,
                            "coordinates_points": _round_bbox(bbox),
                            "allowed_bounds_points": asdict(object_bounds),
                            "infringements": issues,
                        })

            annotations = pypdf_page.get("/Annots") or []
            media = boxes["mediabox"]
            rotation = int(boxes["rotation"])
            for annotation_ref in annotations:
                annotation = annotation_ref.get_object()
                flags = int(annotation.get("/F", 0) or 0)
                if flags & 0b100011 or not flags & 0b100:
                    continue
                rect = annotation.get("/Rect")
                if rect is None or media is None:
                    continue
                object_counts["annotation"] = object_counts.get("annotation", 0) + 1
                bbox = _annotation_bbox(rect, media, rotation)
                issues = _outside(bbox, bounds)
                if issues:
                    report["violations"].append({
                        "page": page_number,
                        "object_type": f"annotation:{annotation.get('/Subtype', '/Unknown')}",
                        "text": None,
                        "coordinates_points": _round_bbox(bbox),
                        "allowed_bounds_points": asdict(bounds),
                        "infringements": issues,
                    })

    if page_numbering == "mirrored-outside":
        for side in ("left", "right"):
            side_numbers = [
                item for item in report["page_numbers"]
                if item["expected_outside_side"] == side
            ]
            if len(side_numbers) < 2:
                continue
            anchors = [float(item["outside_anchor_points"]) for item in side_numbers]
            spread = max(anchors) - min(anchors)
            if spread > 0.25:
                report["numbering_issues"].append({
                    "issue": "outside_anchor_drift",
                    "side": side,
                    "minimum_anchor_points": round(min(anchors), 4),
                    "maximum_anchor_points": round(max(anchors), 4),
                    "spread_points": round(spread, 4),
                    "pages": [item["page"] for item in side_numbers],
                })

    report["objects_scanned"] = object_counts
    report["violation_count"] = len(report["violations"])
    report["numbering_issue_count"] = len(report["numbering_issues"])
    if report["violations"] or report["numbering_issues"]:
        report["status"] = "fail"
    return report


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("pdf", type=Path)
    parser.add_argument("--report", type=Path)
    parser.add_argument("--bleed", action="store_true")
    parser.add_argument("--page-numbering", choices=("none", "sequence", "mirrored-outside"), default="sequence")
    parser.add_argument("--first-visible-page", type=int, default=2)
    parser.add_argument("--number-safety-inches", type=float, default=0.125)
    args = parser.parse_args()
    report = validate_pdf_geometry(
        args.pdf,
        bleed=args.bleed,
        page_numbering=args.page_numbering,
        first_visible_page=args.first_visible_page,
        number_safety_points=args.number_safety_inches * POINTS_PER_INCH,
    )
    payload = json.dumps(report, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(payload, encoding="utf-8")
    print(json.dumps({
        "status": report["status"],
        "file": report["file"],
        "sha256": report["sha256"],
        "pages_scanned": report["pages_scanned"],
        "violations": report["violation_count"],
        "numbering_issues": report["numbering_issue_count"],
        "report": str(args.report.resolve()) if args.report else None,
    }, ensure_ascii=False))
    raise SystemExit(0 if report["status"] == "pass" else 1)


if __name__ == "__main__":
    main()
