from __future__ import annotations

import sys
import unittest
from pathlib import Path


TOOLS = Path(__file__).resolve().parents[1]
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from validate_amazon_ads import validate_text


VALID = """## 1. PALABRAS CLAVE

screen free logic puzzles for adults
paper escape room book

## 2. PALABRAS CLAVE NEGATIVAS

video game
children ages 4 8

## 3. ASIN DE COMPETIDORES

Amazon.com — B012345678 — A Verified Comparable Book

## 4. FUENTES CONSULTADAS

Amazon.com — búsqueda y ficha verificadas — 2026-11-30
books/004/research/KEYWORD_RESEARCH.md — investigación interna — en-US
"""


class AmazonAdsValidatorTests(unittest.TestCase):
    def test_accepts_exact_contract(self):
        self.assertEqual(validate_text(VALID), [])

    def test_rejects_extra_section_or_preamble(self):
        changed = "# Amazon Ads\n\n" + VALID + "\n## 5. NOTAS\nNada\n"
        self.assertIn("headings_must_match_exact_four_sections_in_order", validate_text(changed))

    def test_rejects_duplicates_and_match_type_lists(self):
        changed = VALID.replace(
            "screen free logic puzzles for adults\npaper escape room book",
            "- screen free logic puzzles for adults\nScreen Free Logic Puzzles for Adults",
        )
        errors = validate_text(changed)
        self.assertTrue(any(error.startswith("keywords_must_use_plain_lines") for error in errors))
        self.assertIn("duplicate_entries:keywords", errors)

    def test_rejects_invalid_or_duplicate_asin(self):
        changed = VALID.replace(
            "Amazon.com — B012345678 — A Verified Comparable Book",
            "Amazon.com - NOT-AN-ASIN - Book\nAmazon.com — B012345678 — Libro\nAmazon.com — B012345678 — Book",
        )
        errors = validate_text(changed)
        self.assertTrue(any(error.startswith("invalid_asin_line") for error in errors))
        self.assertIn("duplicate_asin_targets", errors)

    def test_allows_same_asin_in_distinct_marketplaces(self):
        changed = VALID.replace(
            "Amazon.com — B012345678 — A Verified Comparable Book",
            "Amazon.com — B012345678 — A Verified Comparable Book\nAmazon.es — B012345678 — El mismo comparable verificado",
        )
        self.assertEqual(validate_text(changed), [])

    def test_requires_exact_filename_and_at_least_one_source(self):
        changed = VALID.replace(
            "Amazon.com — búsqueda y ficha verificadas — 2026-11-30\nbooks/004/research/KEYWORD_RESEARCH.md — investigación interna — en-US",
            "",
        )
        errors = validate_text(changed, "ADS.md")
        self.assertIn("filename_must_be_AMAZON_ADS.md", errors)
        self.assertIn("sources_section_must_not_be_empty", errors)


if __name__ == "__main__":
    unittest.main()

