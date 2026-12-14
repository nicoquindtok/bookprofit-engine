#!/usr/bin/env python3
"""Validate the final EPUB package, navigation, references, cover, and image alts."""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import posixpath
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image


NS = {
    "container": "urn:oasis:names:tc:opendocument:xmlns:container",
    "opf": "http://www.idpf.org/2007/opf",
    "dc": "http://purl.org/dc/elements/1.1/",
    "xhtml": "http://www.w3.org/1999/xhtml",
}


def expected_author(source: Path, explicit: str | None = None) -> str:
    if explicit and explicit.strip():
        return explicit.strip()
    for parent in (source.parent, *source.parents):
        brief = parent / "BOOK_BRIEF.md"
        if brief.is_file():
            match = re.search(r"(?m)^- Author:\s*(.+)$", brief.read_text(encoding="utf-8"))
            if match and not match.group(1).strip().startswith("["):
                return match.group(1).strip()
    local = Path(__file__).resolve().parents[2] / "EDITORIAL.local.md"
    if local.is_file():
        match = re.search(r"(?m)^- Author:\s*(.+)$", local.read_text(encoding="utf-8"))
        if match and match.group(1).strip():
            return match.group(1).strip()
    raise ValueError("Author missing: provide --author or record Author in BOOK_BRIEF.md or EDITORIAL.local.md")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--epub", type=Path, required=True)
    parser.add_argument("--lang", required=True)
    parser.add_argument("--author", help="Expected author; defaults to book brief, then private editorial configuration")
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()
    author = expected_author(args.epub, args.author)

    checks: dict[str, bool] = {}
    details: dict[str, object] = {}
    errors: list[str] = []

    with zipfile.ZipFile(args.epub) as archive:
        names = archive.namelist()
        checks["mimetype_first"] = bool(names and names[0] == "mimetype")
        checks["mimetype_exact"] = archive.read("mimetype") == b"application/epub+zip"
        checks["mimetype_uncompressed"] = archive.getinfo("mimetype").compress_type == zipfile.ZIP_STORED

        xml_names = [name for name in names if name.endswith((".xml", ".xhtml", ".opf"))]
        parsed: dict[str, ET.Element] = {}
        for name in xml_names:
            try:
                parsed[name] = ET.fromstring(archive.read(name))
            except ET.ParseError as exc:
                errors.append(f"XML parse error in {name}: {exc}")
        checks["all_xml_well_formed"] = len(parsed) == len(xml_names)

        container = parsed.get("META-INF/container.xml")
        rootfile = None if container is None else container.find(".//container:rootfile", NS)
        opf_name = None if rootfile is None else rootfile.attrib.get("full-path")
        checks["container_points_to_package"] = bool(opf_name and opf_name in names)
        package = parsed.get(opf_name or "")

        manifest: dict[str, ET.Element] = {}
        if package is not None:
            manifest = {
                item.attrib.get("id", ""): item
                for item in package.findall(".//opf:manifest/opf:item", NS)
            }
        manifest_hrefs = {
            ident: posixpath.normpath(posixpath.join(posixpath.dirname(opf_name or ""), item.attrib.get("href", "")))
            for ident, item in manifest.items()
        }
        missing_manifest_files = sorted(path for path in manifest_hrefs.values() if path not in names)
        checks["all_manifest_files_exist"] = not missing_manifest_files
        details["missing_manifest_files"] = missing_manifest_files

        spine_ids = [] if package is None else [
            item.attrib.get("idref", "") for item in package.findall(".//opf:spine/opf:itemref", NS)
        ]
        missing_spine_ids = sorted(ident for ident in spine_ids if ident not in manifest)
        checks["all_spine_items_manifested"] = not missing_spine_ids
        details["spine_items"] = len(spine_ids)

        nav_items = [item for item in manifest.values() if "nav" in item.attrib.get("properties", "").split()]
        checks["single_navigation_document"] = len(nav_items) == 1

        cover_items = [item for item in manifest.values() if "cover-image" in item.attrib.get("properties", "").split()]
        checks["single_cover_image"] = len(cover_items) == 1
        if cover_items:
            cover_id = cover_items[0].attrib.get("id", "")
            cover_path = manifest_hrefs.get(cover_id, "")
            if cover_path in names:
                with Image.open(io.BytesIO(archive.read(cover_path))) as cover:
                    details["cover_dimensions"] = list(cover.size)
                    details["cover_mode"] = cover.mode
                    checks["cover_1600x2560_rgb"] = cover.size == (1600, 2560) and cover.mode == "RGB"
            else:
                checks["cover_1600x2560_rgb"] = False

        image_references = 0
        missing_image_references: list[str] = []
        empty_alt_images: list[str] = []
        for name, root in parsed.items():
            if not name.endswith(".xhtml"):
                continue
            for image in root.findall(".//xhtml:img", NS):
                image_references += 1
                source = image.attrib.get("src", "")
                resolved = posixpath.normpath(posixpath.join(posixpath.dirname(name), source))
                if resolved not in names:
                    missing_image_references.append(f"{name}: {source}")
                if not image.attrib.get("alt", "").strip():
                    empty_alt_images.append(f"{name}: {source}")
        checks["all_xhtml_images_exist"] = not missing_image_references
        checks["all_xhtml_images_have_alt"] = not empty_alt_images
        details["image_references"] = image_references
        details["missing_image_references"] = missing_image_references
        details["empty_alt_images"] = empty_alt_images

        package_lang = None if package is None else package.attrib.get("{http://www.w3.org/XML/1998/namespace}lang")
        dc_lang = None if package is None else package.findtext(".//dc:language", default="", namespaces=NS)
        creator = None if package is None else package.findtext(".//dc:creator", default="", namespaces=NS)
        checks["language_matches"] = package_lang == args.lang and dc_lang == args.lang
        checks["creator_matches"] = creator == author
        details["package_language"] = package_lang
        details["dc_language"] = dc_lang
        details["creator"] = creator

    status = "pass" if all(checks.values()) and not errors else "fail"
    report = {
        "test": "EPUB 3 package, navigation, cover, image references, and accessibility preflight",
        "epub": str(args.epub),
        "sha256": hashlib.sha256(args.epub.read_bytes()).hexdigest(),
        "bytes": args.epub.stat().st_size,
        "checks": checks,
        "details": details,
        "errors": errors,
        "status": status,
        "limitation": "Structural and asset-level preflight only. This script does not open or convert the EPUB in Kindle Previewer or perform visual inspection; record that functional validation separately for each exact final EPUB.",
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if status == "pass" else 1)


if __name__ == "__main__":
    main()
