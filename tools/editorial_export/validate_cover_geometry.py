#!/usr/bin/env python3
"""Validate Book 001 cover geometry against an exact KDP calculator template."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from PIL import Image
from pypdf import PdfReader


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--cover", type=Path, required=True)
    parser.add_argument("--pdf", type=Path, required=True)
    parser.add_argument("--template", type=Path, required=True)
    parser.add_argument("--template-pdf", type=Path, required=True)
    parser.add_argument("--pages", type=int, required=True)
    parser.add_argument("--outdir", type=Path, required=True)
    args = parser.parse_args()

    args.outdir.mkdir(parents=True, exist_ok=True)
    cover = Image.open(args.cover).convert("RGB")
    template = Image.open(args.template).convert("RGBA")
    formula_width_in = 12.25 + args.pages * 0.0025
    formula_height_in = 9.25
    template_page = PdfReader(str(args.template_pdf)).pages[0]
    expected_width_in = float(template_page.mediabox.width) / 72
    expected_height_in = float(template_page.mediabox.height) / 72
    expected_px = template.size

    page = PdfReader(str(args.pdf)).pages[0]
    pdf_in = (float(page.mediabox.width) / 72, float(page.mediabox.height) / 72)

    template_dpi = template.info.get("dpi", (0, 0))
    template_match = abs(template.size[1] / template_dpi[1] - expected_height_in) < 0.001
    cover_match = cover.size == expected_px
    pdf_match = all(abs(a - b) < 0.001 for a, b in zip(pdf_in, (expected_width_in, expected_height_in)))

    # The official PNG is used only as a translucent proof layer; it is never
    # baked into the production cover.
    proof = cover.convert("RGBA")
    overlay = template.copy()
    overlay.putalpha(92)
    proof.alpha_composite(overlay)
    proof_path = args.outdir / "kdp-template-overlay.png"
    proof.convert("RGB").save(proof_path, "PNG", dpi=(300, 300))

    result = {
        "status": "pass" if template_match and cover_match and pdf_match else "fail",
        "page_count": args.pages,
        "spine_width_in": round(args.pages * 0.0025, 4),
        "calculator_formula_full_cover_in": [round(formula_width_in, 4), formula_height_in],
        "expected_full_cover_in": [round(expected_width_in, 4), expected_height_in],
        "official_template_pixels": list(expected_px),
        "official_template_dpi": [round(template_dpi[0], 4), round(template_dpi[1], 4)],
        "cover_pixels": list(cover.size),
        "template_pixels": list(template.size),
        "pdf_media_box_in": [round(pdf_in[0], 4), round(pdf_in[1], 4)],
        "hashes": {
            "cover_jpg_sha256": sha256(args.cover),
            "cover_pdf_sha256": sha256(args.pdf),
            "kdp_template_png_sha256": sha256(args.template),
            "overlay_png_sha256": sha256(proof_path),
        },
        "checks": {
            "cover_matches_exact_template_dimensions": cover_match,
            "official_template_height_matches_pdf_media_box": template_match,
            "pdf_media_box_matches_calculator_dimensions": pdf_match,
        },
        "note": "Official KDP template downloaded from the Print Cover Calculator; overlay is QA evidence only.",
    }
    report_path = args.outdir / "cover-geometry.json"
    report_path.write_text(json.dumps(result, indent=2), encoding="utf-8")
    print(json.dumps(result, indent=2))
    if result["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
