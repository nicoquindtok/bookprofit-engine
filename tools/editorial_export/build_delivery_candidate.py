#!/usr/bin/env python3
"""Assemble only the commercial files required by FINAL_DELIVERY_STANDARD.md."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from datetime import date
from pathlib import Path

KINDLE = {"epub": "KINDLE/LIBRO.epub", "front_jpg": "KINDLE/PORTADA.jpg"}
PRINT = {"interior": "PRINT_ON_DEMAND/INTERIOR.pdf", "wrap_pdf": "PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf"}
A_PLUS = "MARKETING/A_PLUS/A_PLUS_PACKAGE.md"

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def source(book: Path, value: str) -> Path:
    path = Path(value)
    return (path if path.is_absolute() else book / path).resolve()

def formats(data: dict) -> set[str]:
    result = set(data.get("formats", ["kindle", "print"]))
    if not result or result - {"kindle", "print"}:
        raise ValueError("formats must contain kindle and/or print")
    return result

def commercial_required(book: Path, data: dict, kind: str) -> bool:
    try:
        number = int(book.name[:3])
    except ValueError:
        number = 999
    default = number >= (3 if kind == "a_plus" else 4)
    return bool(data.get(kind + "_required", default))

def load_config(path: Path, book: Path, languages: set[str] | None) -> dict:
    config = json.loads(path.read_text(encoding="utf-8"))
    editions = config.get("editions")
    if not isinstance(editions, dict) or not editions:
        raise ValueError("Configuration requires editions")
    if languages:
        missing = languages - editions.keys()
        if missing:
            raise ValueError(f"Unknown editions: {sorted(missing)}")
        config["editions"] = {key: val for key, val in editions.items() if key in languages}
    if not config.get("author") or not config.get("guide"):
        raise ValueError("Author and bilingual DOCX guide required")
    guide = source(book, config["guide"])
    if guide.suffix.lower() != ".docx" or not guide.is_file():
        raise FileNotFoundError(f"Contractual guide missing: {guide}")
    for language, data in config["editions"].items():
        if not all(data.get(key) for key in ("title", "subtitle", "market")):
            raise ValueError(f"{language}: title, subtitle and market required")
        declared = formats(data)
        files = data.get("files", {})
        required = {}
        if "kindle" in declared:
            required.update(KINDLE)
        if "print" in declared:
            required.update(PRINT)
            settings = data.get("print", {})
            if not settings.get("pages") or len(settings.get("wrap_inches", [])) != 2:
                raise ValueError(f"{language}: real pages and KDP cover dimensions required")
            required["geometry_report"] = None
        if commercial_required(book, data, "ads"):
            required["amazon_ads"] = "AMAZON_ADS.md"
        if commercial_required(book, data, "a_plus"):
            required["a_plus_package"] = A_PLUS
        for key in required:
            if key not in files or not source(book, files[key]).is_file():
                raise FileNotFoundError(f"{language}: missing source for {key}")
        if "a_plus_package" in required:
            image_dir = source(book, files["a_plus_package"]).parent / "IMAGES"
            if not image_dir.is_dir() or not any(image_dir.glob("*.*")):
                raise FileNotFoundError(f"{language}: A+ final images missing")
        if "geometry_report" in required:
            report = json.loads(source(book, files["geometry_report"]).read_text(encoding="utf-8"))
            if (report.get("status") != "pass" or report.get("violation_count") != 0
                    or report.get("sha256") != sha256(source(book, files["interior"]))):
                raise ValueError(f"{language}: exact interior geometry has not passed")
    return config

def assemble(config: dict, book: Path, stage: Path) -> list[dict]:
    stage.mkdir(parents=True, exist_ok=True)
    mapping = {source(book, config["guide"]): stage / "GUIA_DE_PUBLICACION.docx"}
    metadata = {}
    for language, data in config["editions"].items():
        declared = formats(data)
        files = data["files"]
        names = {}
        if "kindle" in declared:
            names.update(KINDLE)
        if "print" in declared:
            names.update(PRINT)
        if commercial_required(book, data, "ads"):
            names["amazon_ads"] = "AMAZON_ADS.md"
        if commercial_required(book, data, "a_plus"):
            names["a_plus_package"] = A_PLUS
        for key, rel in names.items():
            mapping[source(book, files[key])] = stage / language / rel
        if "a_plus_package" in names:
            image_dir = source(book, files["a_plus_package"]).parent / "IMAGES"
            for image in sorted(image_dir.iterdir()):
                if image.is_file() and image.suffix.lower() in {".jpg", ".jpeg", ".png"}:
                    mapping[image] = stage / language / "MARKETING/A_PLUS/IMAGES" / image.name
        metadata[language] = {
            "title": data["title"], "subtitle": data["subtitle"],
            "formats": sorted(declared),
            "ads_required": commercial_required(book, data, "ads"),
            "a_plus_required": commercial_required(book, data, "a_plus"),
            "print": data.get("print", {}) if "print" in declared else {},
        }
    manifest = []
    for original, target in mapping.items():
        target.parent.mkdir(parents=True, exist_ok=True)
        if original != target:
            shutil.copy2(original, target)
        manifest.append({"path": target.relative_to(stage).as_posix(),
                         "bytes": target.stat().st_size, "sha256": sha256(target),
                         "source": str(original)})
    manifest.sort(key=lambda item: item["path"])
    (stage / "MANIFEST.json").write_text(json.dumps({
        "status": "candidate; exact-file validation and approval required",
        "created": date.today().isoformat(), "author": config["author"], "editions": metadata,
        "files": manifest, "pending": config.get("pending", []),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book-root", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--stage", type=Path)
    parser.add_argument("--languages")
    parser.add_argument("--check-config", action="store_true")
    args = parser.parse_args()
    book = args.book_root.resolve()
    stage = (args.stage or book / "delivery-candidate").resolve()
    languages = set(args.languages.split(",")) if args.languages else None
    config = load_config(args.config.resolve(), book, languages)
    if args.check_config:
        print(json.dumps({"book": str(book), "languages": sorted(config["editions"])}, ensure_ascii=False))
        return
    manifest = assemble(config, book, stage)
    print(json.dumps({"stage": str(stage), "commercial_files": len(manifest)}, ensure_ascii=False))

if __name__ == "__main__":
    main()
