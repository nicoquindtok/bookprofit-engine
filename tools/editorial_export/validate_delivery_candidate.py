#!/usr/bin/env python3
"""Validate the commercial package defined by FINAL_DELIVERY_STANDARD.md."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image
from pypdf import PdfReader
from validate_print_geometry import validate_pdf_geometry

KINDLE = {"KINDLE/LIBRO.epub", "KINDLE/PORTADA.jpg"}
PRINT = {"PRINT_ON_DEMAND/INTERIOR.pdf", "PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf"}
ADS_HEADINGS = [
    "## 1. PALABRAS CLAVE", "## 2. PALABRAS CLAVE NEGATIVAS",
    "## 3. ASIN DE COMPETIDORES", "## 4. FUENTES CONSULTADAS",
]

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def zip_check(path: Path, first: str | None = None) -> bool:
    with zipfile.ZipFile(path) as archive:
        names = archive.namelist()
        return archive.testzip() is None and (first is None or bool(names and names[0] == first))

def guide_check(path: Path, manifest: dict, languages: list[str]) -> dict:
    required = {"[Content_Types].xml", "_rels/.rels", "word/document.xml"}
    with zipfile.ZipFile(path) as archive:
        names = set(archive.namelist())
        if archive.testzip() is not None or not required <= names:
            return {"structure": False, "content": False}
        root = ET.fromstring(archive.read("word/document.xml"))
    ns = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}
    text = " ".join(node.text or "" for node in root.findall(".//w:t", ns))
    expected = [manifest.get("author", "")]
    for language in languages:
        data = manifest.get("editions", {}).get(language, {})
        expected += [data.get("title", ""), data.get("subtitle", "")]
        for name in ("LIBRO.epub", "PORTADA.jpg") if "kindle" in data.get("formats", []) else ():
            expected.append(name)
        for name in ("INTERIOR.pdf", "CUBIERTA_COMPLETA.pdf") if "print" in data.get("formats", []) else ():
            expected.append(name)
    return {"structure": True, "content": bool(text.strip()) and all(value and value in text for value in expected)}

def pdf_geometry(path: Path) -> tuple[int, tuple[float, float]]:
    reader = PdfReader(str(path))
    if reader.is_encrypted:
        raise ValueError(f"Encrypted PDF: {path}")
    page = reader.pages[0]
    return len(reader.pages), (float(page.mediabox.width) / 72, float(page.mediabox.height) / 72)

def validate(stage: Path, manifest: dict, languages: list[str]) -> dict:
    entries = {item["path"]: item for item in manifest.get("files", [])}
    actual_files = {path.relative_to(stage).as_posix() for path in stage.rglob("*") if path.is_file()} - {"MANIFEST.json"}
    editions = manifest.get("editions", {})
    result = {"status": "pass", "scope": "structural and geometric checks only; Kindle Previewer conversion and visual inspection require separate exact-file evidence", "languages": {}, "errors": []}
    unexpected = sorted(actual_files - entries.keys())
    if unexpected:
        result["errors"].append({"error": "uncontracted files in package", "paths": unexpected})
    for rel, item in entries.items():
        path = stage / rel
        if not path.is_file() or path.stat().st_size != item["bytes"] or sha256(path) != item["sha256"]:
            result["errors"].append({"path": rel, "error": "manifest mismatch"})
    guide = stage / "GUIA_DE_PUBLICACION.docx"
    try:
        result["guide"] = guide_check(guide, manifest, languages) if guide.is_file() else {"structure": False, "content": False}
    except (zipfile.BadZipFile, ET.ParseError):
        result["guide"] = {"structure": False, "content": False}
    if not all(result["guide"].values()):
        result["errors"].append({"error": "bilingual publication guide structure or required identifiers invalid"})
    for language in languages:
        data = editions.get(language)
        if data is None:
            result["errors"].append({"language": language, "error": "edition absent from manifest"})
            continue
        base = stage / language
        formats = set(data.get("formats", []))
        required = set()
        if "kindle" in formats:
            required |= KINDLE
        if "print" in formats:
            required |= PRINT
        if data.get("ads_required"):
            required.add("AMAZON_ADS.md")
        if data.get("a_plus_required"):
            required.add("MARKETING/A_PLUS/A_PLUS_PACKAGE.md")
        missing = sorted(rel for rel in required if not (base / rel).is_file()
                         or f"{language}/{rel}" not in entries)
        edition = {"required_names_present": not missing}
        if missing:
            result["errors"].append({"language": language, "missing": missing})
            result["languages"][language] = edition
            continue
        checks = []
        if "kindle" in formats:
            epub = zip_check(base / "KINDLE/LIBRO.epub", "mimetype")
            with Image.open(base / "KINDLE/PORTADA.jpg") as image:
                cover_ok = image.format == "JPEG" and image.mode == "RGB" and min(image.size) >= 625
                edition["front_jpg"] = {"size": image.size, "mode": image.mode}
            edition["epub_zip"] = epub
            edition["kindle_previewer"] = "not_checked_by_this_validator"
            checks += [epub, cover_ok]
        if "print" in formats:
            interior = base / "PRINT_ON_DEMAND/INTERIOR.pdf"
            cover = base / "PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf"
            pages, trim = pdf_geometry(interior)
            cover_pages, dimensions = pdf_geometry(cover)
            print_data = data.get("print", {})
            expected = print_data.get("wrap_inches", [])
            geometry = validate_pdf_geometry(interior, bleed=False,
                                             page_numbering="mirrored-outside",
                                             first_visible_page=2)
            edition["print"] = {
                "pages": pages, "trim_inches": trim,
                "cover_pages": cover_pages, "cover_inches": dimensions,
                "geometry_status": geometry.get("status"),
                "geometry_sha256": geometry.get("sha256"),
            }
            checks += [
                pages == int(print_data.get("pages", -1)),
                cover_pages == 1,
                len(expected) == 2 and all(abs(a - float(b)) < .001 for a, b in zip(dimensions, expected)),
                geometry.get("status") == "pass" and geometry.get("sha256") == sha256(interior),
            ]
        if data.get("ads_required"):
            headings = re.findall(r"^## [^\r\n]+", (base / "AMAZON_ADS.md").read_text(encoding="utf-8"), re.M)
            checks.append(headings == ADS_HEADINGS)
        if data.get("a_plus_required"):
            package = base / "MARKETING/A_PLUS/A_PLUS_PACKAGE.md"
            image_dir = package.parent / "IMAGES"
            images = list(image_dir.glob("*.*")) if image_dir.is_dir() else []
            checks.append(bool(images) and all(path.suffix.lower() in {".jpg", ".jpeg", ".png"} for path in images))
        edition["pass"] = all(checks)
        if not edition["pass"]:
            result["errors"].append({"language": language, "error": "artifact validation"})
        result["languages"][language] = edition
    if manifest.get("pending"):
        result["errors"].append({"error": "local checks pending", "items": manifest["pending"]})
    if result["errors"]:
        result["status"] = "fail"
    return result

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book-root", type=Path)
    parser.add_argument("--stage", type=Path)
    parser.add_argument("--languages")
    parser.add_argument("--report", type=Path)
    args = parser.parse_args()
    if not args.stage and not args.book_root:
        parser.error("--stage or --book-root required")
    stage = (args.stage or args.book_root / "delivery-candidate").resolve()
    manifest = json.loads((stage / "MANIFEST.json").read_text(encoding="utf-8"))
    languages = args.languages.split(",") if args.languages else sorted(manifest.get("editions", {}))
    if not languages:
        raise ValueError("No editions declared in manifest")
    result = validate(stage, manifest, languages)
    output = json.dumps(result, ensure_ascii=False, indent=2) + "\n"
    if args.report:
        args.report.parent.mkdir(parents=True, exist_ok=True)
        args.report.write_text(output, encoding="utf-8")
    print(output)
    raise SystemExit(0 if result["status"] == "pass" else 1)

if __name__ == "__main__":
    main()
