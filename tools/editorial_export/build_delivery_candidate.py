#!/usr/bin/env python3
"""Build a book's delivery candidate and print configuration from explicit data."""
from __future__ import annotations

import argparse
import hashlib
import json
import shutil
from datetime import date
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt

ROOT = Path(__file__).resolve().parents[2]
ASSET_NAMES = {
    "epub": "KINDLE/LIBRO.epub",
    "front_jpg": "KINDLE/PORTADA.jpg",
    "front_psd": "KINDLE/PORTADA_EDITABLE.psd",
    "interior": "PRINT_ON_DEMAND/INTERIOR.pdf",
    "wrap_pdf": "PRINT_ON_DEMAND/CUBIERTA_COMPLETA.pdf",
    "wrap_psd": "PRINT_ON_DEMAND/CUBIERTA_EDITABLE.psd",
    "template_file": "PRINT_ON_DEMAND/PLANTILLA_KDP.png",
}

def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def resolve_book_file(book: Path, value: str) -> Path:
    path = Path(value)
    return (path if path.is_absolute() else book / path).resolve()

def load_config(path: Path, book: Path, languages: set[str] | None) -> dict:
    config = json.loads(path.read_text(encoding="utf-8"))
    editions = config.get("editions")
    if not isinstance(editions, dict) or not editions:
        raise ValueError("Configuration requires a nonempty editions map")
    if languages:
        missing = languages - editions.keys()
        if missing:
            raise ValueError(f"Unknown editions: {sorted(missing)}")
        config["editions"] = {key: value for key, value in editions.items() if key in languages}
    if not config.get("author") or not config.get("guide"):
        raise ValueError("Configuration requires author and guide")
    guide = resolve_book_file(book, config["guide"])
    if not guide.is_file() or guide.suffix.lower() != ".docx":
        raise FileNotFoundError(f"Contractual DOCX guide missing: {guide}")
    for language, data in config["editions"].items():
        if not data.get("title") or not data.get("subtitle") or not data.get("market"):
            raise ValueError(f"{language}: title, subtitle and market required")
        if not isinstance(data.get("print"), dict) or not data["print"].get("pages"):
            raise ValueError(f"{language}: print settings including pages required")
        files = data.get("files", {})
        for key in (*ASSET_NAMES, "docx", "photopea_front", "photopea_wrap",
                    "epub_report", "a11y_report", "geometry_report"):
            if key not in files:
                raise ValueError(f"{language}: missing file mapping {key}")
            if not resolve_book_file(book, files[key]).is_file():
                raise FileNotFoundError(resolve_book_file(book, files[key]))
    return config

def add_table(document: Document, rows: list[tuple[str, str]]) -> None:
    table = document.add_table(rows=0, cols=2)
    table.style = "Table Grid"
    for name, value in rows:
        cells = table.add_row().cells
        cells[0].text, cells[1].text = str(name), str(value)
    document.add_paragraph()

def add_bullets(document: Document, items: list[str]) -> None:
    for item in items:
        document.add_paragraph(str(item), style="List Bullet")

def build_config(language: str, data: dict, book: Path, author: str, stage: Path) -> Path:
    files = {key: resolve_book_file(book, value) for key, value in data["files"].items()}
    geometry = json.loads(files["geometry_report"].read_text(encoding="utf-8"))
    if geometry.get("status") != "pass" or geometry.get("violation_count") != 0:
        raise ValueError(f"{language}: print geometry has not passed")
    if geometry.get("sha256") != sha256(files["interior"]):
        raise ValueError(f"{language}: geometry report does not match exact interior")
    document = Document()
    section = document.sections[0]
    section.top_margin = section.bottom_margin = Inches(.7)
    section.left_margin = section.right_margin = Inches(.75)
    document.styles["Normal"].font.name = "Arial"
    document.styles["Normal"].font.size = Pt(10)
    document.add_heading("Configuración de impresión", 0)
    add_table(document, [
        ("Libro", data["title"]), ("Subtítulo", data["subtitle"]),
        ("Autoría", author), ("Idioma", language), ("Mercado", data["market"]),
        ("Versión", data.get("version", "")), ("Fecha", date.today().isoformat()),
        ("Interior PDF", files["interior"].name),
        ("SHA-256 interior", sha256(files["interior"])),
        ("Páginas reales", data["print"]["pages"]),
    ])
    document.add_heading("Parámetros de impresión y cubierta", level=1)
    add_table(document, [(key.replace("_", " ").capitalize(), value)
                         for key, value in data["print"].items()])
    document.add_heading("Archivos y trazabilidad", level=1)
    add_table(document, [(key, f"{path.name} — SHA-256 {sha256(path)}")
                         for key, path in files.items() if key in ASSET_NAMES or key == "docx"])
    document.add_heading("Validación", level=1)
    add_bullets(document, [
        f"Geometría del PDF exacto: {geometry.get('pages_scanned')}/{geometry.get('page_count')} páginas; cero infracciones.",
        f"Informe de geometría SHA-256: {sha256(files['geometry_report'])}.",
        *data.get("validation_notes", []),
    ])
    out = stage / language / "PRINT_ON_DEMAND" / "CONFIGURACION_IMPRESION.docx"
    out.parent.mkdir(parents=True, exist_ok=True)
    document.save(out)
    return out

def copy_file(source: Path, destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, destination)

def assemble(configs: dict[str, Path], config: dict, book: Path, stage: Path) -> list[dict]:
    stage.mkdir(parents=True, exist_ok=True)
    manifest: list[dict] = []
    guide = resolve_book_file(book, config["guide"])
    mapping: dict[Path, Path] = {guide: stage / "GUIA_DE_PUBLICACION.docx"}
    for language, data in config["editions"].items():
        for key, rel in ASSET_NAMES.items():
            mapping[resolve_book_file(book, data["files"][key])] = stage / language / rel
        manuscript = resolve_book_file(book, data["files"]["docx"])
        mapping[manuscript] = stage / language / "PRINT_ON_DEMAND" / manuscript.name
        mapping[configs[language]] = stage / language / "PRINT_ON_DEMAND/CONFIGURACION_IMPRESION.docx"
    for source, destination in mapping.items():
        if source != destination:
            copy_file(source, destination)
        manifest.append({
            "path": destination.relative_to(stage).as_posix(),
            "bytes": destination.stat().st_size,
            "sha256": sha256(destination),
            "source": str(source),
        })
    manifest.sort(key=lambda item: item["path"])
    (stage / "MANIFEST.json").write_text(json.dumps({
        "status": "candidate; requires exact-file validation and applicable approval",
        "created": date.today().isoformat(), "files": manifest,
        "pending": config.get("pending", []),
        "publication_stage_owner_actions": config.get("publication_stage_owner_actions", []),
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return manifest

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book-root", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True, help="Existing JSON with author, guide and editions")
    parser.add_argument("--stage", type=Path, help="Candidate location; default BOOK/delivery-candidate")
    parser.add_argument("--languages", help="Comma-separated edition keys; default all configured editions")
    parser.add_argument("--check-config", action="store_true", help="Validate inputs without writing files")
    args = parser.parse_args()
    book = args.book_root.resolve()
    stage = (args.stage or book / "delivery-candidate").resolve()
    languages = set(args.languages.split(",")) if args.languages else None
    config = load_config(args.config.resolve(), book, languages)
    if args.check_config:
        print(json.dumps({"book": str(book), "stage": str(stage),
                          "languages": sorted(config["editions"])}, ensure_ascii=False))
        return
    configs = {language: build_config(language, data, book, config["author"], stage)
               for language, data in config["editions"].items()}
    manifest = assemble(configs, config, book, stage)
    print(json.dumps({"stage": str(stage), "files": len(manifest) + 1,
                      "configs": {key: str(value) for key, value in configs.items()}}, ensure_ascii=False))

if __name__ == "__main__":
    main()
