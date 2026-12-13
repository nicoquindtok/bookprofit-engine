#!/usr/bin/env python3
"""Validate a book delivery candidate, including exact print geometry."""
from __future__ import annotations

import argparse
import hashlib
import json
import struct
import subprocess
import zipfile
from pathlib import Path
from validate_print_geometry import validate_pdf_geometry

CORE = {
    "KINDLE/LIBRO.epub", "KINDLE/PORTADA.jpg", "KINDLE/PORTADA_EDITABLE.psd",
    "PRINT_ON_DEMAND/INTERIOR.pdf", "PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf",
    "PRINT_ON_DEMAND/CUBIERTA_EDITABLE.psd", "PRINT_ON_DEMAND/PLANTILLA_KDP.png",
    "PRINT_ON_DEMAND/CONFIGURACION_IMPRESION.docx",
}

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def pdfinfo(path: Path) -> dict[str, str]:
    result = subprocess.run(["pdfinfo", str(path)], check=True, capture_output=True,
                            text=True, encoding="utf-8", errors="replace")
    return dict(line.split(":", 1) for line in result.stdout.splitlines() if ":" in line)

def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        if handle.read(8) != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"Not PNG: {path}")
        length = struct.unpack(">I", handle.read(4))[0]
        if handle.read(4) != b"IHDR" or length < 8:
            raise ValueError(f"Missing PNG IHDR: {path}")
        return struct.unpack(">II", handle.read(8))

def jpeg_size(path: Path) -> tuple[int, int, int]:
    sof = {0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF}
    with path.open("rb") as handle:
        if handle.read(2) != b"\xff\xd8":
            raise ValueError(f"Not JPEG: {path}")
        while marker_start := handle.read(1):
            if marker_start != b"\xff": continue
            marker = handle.read(1)
            while marker == b"\xff": marker = handle.read(1)
            if not marker: break
            if marker[0] in (0xD8, 0xD9): continue
            length = struct.unpack(">H", handle.read(2))[0]
            if marker[0] in sof:
                data = handle.read(length - 2)
                height, width, components = struct.unpack(">xHHB", data[:6])
                return width, height, components
            handle.seek(length - 2, 1)
    raise ValueError(f"JPEG SOF not found: {path}")

def psd_size(path: Path) -> tuple[int, int, int, int]:
    with path.open("rb") as handle:
        header = handle.read(26)
    signature, version, _reserved, channels, height, width, depth, _mode = struct.unpack(">4sH6sHIIHH", header)
    if signature != b"8BPS" or version not in (1, 2):
        raise ValueError(f"Not PSD/PSB: {path}")
    return width, height, channels, depth

def check_zip(path: Path, expected_first: str | None = None) -> dict:
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        return {"entries": len(names), "bad_entry": archive.testzip(),
                "first_entry_ok": expected_first is None or bool(names and names[0] == expected_first)}

def parse_page_size(value: str) -> tuple[float, float]:
    parts = value.replace("pts", "").split("x")
    return float(parts[0].strip()) / 72, float(parts[1].strip()) / 72

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book-root", type=Path, help="Book location; stage defaults to its delivery-candidate")
    parser.add_argument("--stage", type=Path, help="Candidate or final package location")
    parser.add_argument("--languages", help="Comma-separated edition keys; default editions in manifest")
    parser.add_argument("--expectations", type=Path, help="Optional existing JSON: editions with pages and dimensions")
    parser.add_argument("--report", type=Path, help="Optional existing report destination; stdout otherwise")
    args = parser.parse_args()
    if not args.stage and not args.book_root:
        parser.error("--stage or --book-root is required")
    stage = (args.stage or args.book_root / "delivery-candidate").resolve()
    manifest = json.loads((stage / "MANIFEST.json").read_text(encoding="utf-8"))
    files = {item["path"]: item for item in manifest["files"]}
    languages = args.languages.split(",") if args.languages else sorted({
        item["path"].split("/")[0] for item in manifest["files"]
        if item["path"].split("/")[0] in {"en-US", "es"}
    })
    if not languages:
        raise ValueError("No edition directories declared in manifest; supply --languages")
    expectations = json.loads(args.expectations.read_text(encoding="utf-8")).get("editions", {}) if args.expectations else {}
    results: dict = {"status": "pass", "manifest_status": manifest.get("status"),
                     "languages": {}, "errors": []}
    for language in languages:
        base = stage / language
        actual = {path.relative_to(base).as_posix() for path in base.rglob("*") if path.is_file()}
        missing = CORE - actual
        lang: dict = {"required_names_present": not missing}
        if missing: results["errors"].append({"language": language, "missing": sorted(missing)})
        for rel in sorted(CORE & actual):
            key = f"{language}/{rel}"
            path, item = stage / key, files.get(key)
            if item is None or item["bytes"] != path.stat().st_size or item["sha256"] != sha256(path):
                results["errors"].append({"path": key, "error": "manifest mismatch"})
        if missing:
            lang["pass"] = False
            results["languages"][language] = lang
            continue
        epub = check_zip(base / "KINDLE/LIBRO.epub", "mimetype")
        config_docx = check_zip(base / "PRINT_ON_DEMAND/CONFIGURACION_IMPRESION.docx")
        front_jpg = jpeg_size(base / "KINDLE/PORTADA.jpg")
        front_psd = psd_size(base / "KINDLE/PORTADA_EDITABLE.psd")
        wrap_psd = psd_size(base / "PRINT_ON_DEMAND/CUBIERTA_EDITABLE.psd")
        template = png_size(base / "PRINT_ON_DEMAND/PLANTILLA_KDP.png")
        interior = pdfinfo(base / "PRINT_ON_DEMAND/INTERIOR.pdf")
        cover = pdfinfo(base / "PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf")
        geometry = validate_pdf_geometry(base / "PRINT_ON_DEMAND/INTERIOR.pdf",
                                         bleed=False, page_numbering="mirrored-outside",
                                         first_visible_page=2)
        expected = expectations.get(language, {})
        print_config = expected.get("print", expected)
        expected_pages = print_config.get("pages")
        expected_cover = print_config.get("wrap_inches")
        lang.update({
            "epub_zip": epub, "config_docx_zip": config_docx,
            "front_jpg": front_jpg, "front_psd": front_psd,
            "wrap_psd": wrap_psd, "template_png": template,
            "interior_pdf": {"pages": int(interior["Pages"].strip()),
                             "inches": parse_page_size(interior["Page size"].strip())},
            "cover_pdf": {"pages": int(cover["Pages"].strip()),
                          "inches": parse_page_size(cover["Page size"].strip())},
            "print_geometry": {key: geometry.get(key) for key in
                               ("status", "sha256", "pages_scanned", "violation_count", "numbering_issue_count")},
        })
        checks = [
            epub["bad_entry"] is None and epub["first_entry_ok"],
            config_docx["bad_entry"] is None,
            front_jpg[:2] == front_psd[:2] and front_jpg[2] == 3,
            all(abs(template[i] - wrap_psd[i] * round(template[i] / wrap_psd[i])) <= 2 for i in (0, 1)) and abs(template[0] / wrap_psd[0] - template[1] / wrap_psd[1]) < .002,
            int(cover["Pages"].strip()) == 1,
            geometry["status"] == "pass",
            geometry["sha256"] == sha256(base / "PRINT_ON_DEMAND/INTERIOR.pdf"),
            expected_pages is None or int(interior["Pages"].strip()) == int(expected_pages),
            expected_cover is None or all(abs(a - b) < .001 for a, b in zip(lang["cover_pdf"]["inches"], expected_cover)),
        ]
        lang["pass"] = all(checks)
        if not lang["pass"]: results["errors"].append({"language": language, "error": "artifact validation"})
        results["languages"][language] = lang
    guide = stage / "GUIA_DE_PUBLICACION.docx"
    results["guide"] = guide.is_file() and check_zip(guide)["bad_entry"] is None
    guide_item = files.get("GUIA_DE_PUBLICACION.docx")
    if guide_item and results["guide"]:
        results["guide"] = guide_item["bytes"] == guide.stat().st_size and guide_item["sha256"] == sha256(guide)
    if not results["guide"]: results["errors"].append({"error": "contractual guide missing or invalid"})
    if manifest.get("pending"): results["errors"].append({"error": "local checks pending", "items": manifest["pending"]})
    if results["errors"]: results["status"] = "fail"
    output = json.dumps(results, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    print(output)
    raise SystemExit(0 if results["status"] == "pass" else 1)

if __name__ == "__main__":
    main()

