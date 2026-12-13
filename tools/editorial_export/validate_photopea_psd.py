#!/usr/bin/env python3
"""Minimal PSD structure checks for files created and round-tripped in Photopea."""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def inspect(path: Path, expected_width: int, expected_height: int, required: list[str]) -> dict:
    data = path.read_bytes()
    signature = data[:4]
    version = int.from_bytes(data[4:6], "big")
    height = int.from_bytes(data[14:18], "big")
    width = int.from_bytes(data[18:22], "big")
    missing = [value for value in required if value.encode("utf-16-be") not in data and value.encode() not in data]
    return {
        "path": str(path),
        "sha256": sha256(path),
        "bytes": len(data),
        "signature": signature.decode("ascii", errors="replace"),
        "version": version,
        "width": width,
        "height": height,
        "native_text_layer_records_TySh": data.count(b"TySh"),
        "missing_required_layer_or_text_markers": missing,
        "pass": signature == b"8BPS" and version in (1, 2) and width == expected_width and height == expected_height and data.count(b"TySh") >= 1 and not missing,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--roundtrip", type=Path, required=True)
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--height", type=int, required=True)
    parser.add_argument("--required", action="append", default=[])
    parser.add_argument("--report", type=Path, required=True)
    args = parser.parse_args()

    source_required = list(args.required) + ["QA_EDIT_MARKER", "EDITABLE"]
    roundtrip_required = list(args.required) + ["QA_EDIT_MARKER", "EDITED_OK"]
    result = {
        "test": "Photopea exact-file open, native text edit, and PSD re-export",
        "source": inspect(args.source, args.width, args.height, source_required),
        "roundtrip": inspect(args.roundtrip, args.width, args.height, roundtrip_required),
        "method": "Photopea official Live API; QA_EDIT_MARKER text changed from EDITABLE to EDITED_OK before re-export.",
    }
    result["status"] = "pass" if result["source"]["pass"] and result["roundtrip"]["pass"] else "fail"
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(result, indent=2, ensure_ascii=False), encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))
    if result["status"] != "pass":
        raise SystemExit(1)


if __name__ == "__main__":
    main()
