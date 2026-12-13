#!/usr/bin/env python3
"""Validate the deterministic contract of one AMAZON_ADS.md deliverable."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


EXPECTED_HEADINGS = (
    "## 1. PALABRAS CLAVE",
    "## 2. PALABRAS CLAVE NEGATIVAS",
    "## 3. ASIN DE COMPETIDORES",
    "## 4. FUENTES CONSULTADAS",
)
ASIN_LINE = re.compile(r"^(Amazon\.[A-Za-z.]+) — ([A-Z0-9]{10}) — \S.+$")
LIST_PREFIX = re.compile(r"^(?:[-*+]\s+|\d+[.)]\s+)")


def _normalize(value: str) -> str:
    without_list_prefix = LIST_PREFIX.sub("", value)
    return " ".join(without_list_prefix.casefold().split()).rstrip(".,;:")


def validate_text(text: str, filename: str = "AMAZON_ADS.md") -> list[str]:
    errors: list[str] = []
    if filename != "AMAZON_ADS.md":
        errors.append("filename_must_be_AMAZON_ADS.md")

    lines = text.removeprefix("\ufeff").splitlines()
    headings = [(index, line.strip()) for index, line in enumerate(lines) if line.lstrip().startswith("#")]
    actual_headings = tuple(heading for _, heading in headings)
    if actual_headings != EXPECTED_HEADINGS:
        errors.append("headings_must_match_exact_four_sections_in_order")
        return errors

    if any(line.strip() for line in lines[: headings[0][0]]):
        errors.append("content_before_first_section_is_not_allowed")

    sections: list[list[str]] = []
    for position, (start, _) in enumerate(headings):
        end = headings[position + 1][0] if position + 1 < len(headings) else len(lines)
        sections.append([line.strip() for line in lines[start + 1 : end] if line.strip()])

    positives, negatives, asin_rows, sources = sections
    for section_name, entries in (("keywords", positives), ("negative_keywords", negatives)):
        for entry in entries:
            if LIST_PREFIX.match(entry):
                errors.append(f"{section_name}_must_use_plain_lines:{entry}")
            if "\t" in entry or "|" in entry or entry.startswith("```"):
                errors.append(f"{section_name}_contains_non_plain_entry:{entry}")

    for section_name, entries in (
        ("keywords", positives),
        ("negative_keywords", negatives),
        ("competitor_asins", asin_rows),
        ("sources", sources),
    ):
        normalized = [_normalize(entry) for entry in entries]
        if len(normalized) != len(set(normalized)):
            errors.append(f"duplicate_entries:{section_name}")

    positive_set = {_normalize(entry) for entry in positives}
    negative_set = {_normalize(entry) for entry in negatives}
    if positive_set & negative_set:
        errors.append("same_entry_cannot_be_positive_and_negative")

    for entry in asin_rows:
        if not ASIN_LINE.fullmatch(entry):
            errors.append(f"invalid_asin_line:{entry}")

    asin_targets = [
        (match.group(1).casefold(), match.group(2))
        for entry in asin_rows
        if (match := ASIN_LINE.fullmatch(entry))
    ]
    if len(asin_targets) != len(set(asin_targets)):
        errors.append("duplicate_asin_targets")

    if not sources:
        errors.append("sources_section_must_not_be_empty")
    for entry in sources:
        if entry.startswith("```") or entry.startswith("|"):
            errors.append(f"sources_must_be_brief_lines:{entry}")

    return errors


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("file", type=Path)
    args = parser.parse_args()
    path = args.file.resolve()
    errors = validate_text(path.read_text(encoding="utf-8"), path.name)
    result = {"file": str(path), "status": "pass" if not errors else "fail", "errors": errors}
    print(json.dumps(result, ensure_ascii=False))
    raise SystemExit(0 if not errors else 1)


if __name__ == "__main__":
    main()

