from __future__ import annotations

import io
import sys
import unittest
from pathlib import Path

import pdfplumber
from reportlab.pdfgen.canvas import Canvas


TOOLS = Path(__file__).resolve().parents[1]
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from page_numbering import draw_mirrored_page_number, page_number_geometry


PAGE_WIDTH = 6 * 72
PAGE_HEIGHT = 9 * 72
OFFICIAL_OUTER = 0.25 * 72
ADDITIONAL_SAFETY = 0.125 * 72
SAFE_LEFT = OFFICIAL_OUTER + ADDITIONAL_SAFETY
SAFE_RIGHT = PAGE_WIDTH - SAFE_LEFT


class PageNumberingRegressionTests(unittest.TestCase):
    transitions = (9, 10, 99, 100, 109, 110, 199, 200, 999, 1000)

    def test_first_page_has_no_visible_number(self):
        self.assertIsNone(page_number_geometry(1, PAGE_WIDTH, "Helvetica", 9))

    def test_digit_transitions_stay_inside_safe_area(self):
        for page_number in self.transitions:
            with self.subTest(page_number=page_number):
                geometry = page_number_geometry(page_number, PAGE_WIDTH, "Helvetica", 9)
                self.assertIsNotNone(geometry)
                self.assertGreaterEqual(geometry.x0, SAFE_LEFT)
                self.assertLessEqual(geometry.x1, SAFE_RIGHT)

    def test_more_digits_grow_toward_the_page_interior(self):
        for smaller, larger in ((9, 99), (99, 999), (10, 100), (100, 1000)):
            with self.subTest(smaller=smaller, larger=larger):
                first = page_number_geometry(smaller, PAGE_WIDTH, "Helvetica", 9)
                second = page_number_geometry(larger, PAGE_WIDTH, "Helvetica", 9)
                if smaller % 2:
                    self.assertAlmostEqual(first.x1, second.x1)
                    self.assertLess(second.x0, first.x0)
                else:
                    self.assertAlmostEqual(first.x0, second.x0)
                    self.assertGreater(second.x1, first.x1)

    def test_rendered_glyphs_match_the_safe_geometry(self):
        for page_number in self.transitions:
            with self.subTest(page_number=page_number):
                stream = io.BytesIO()
                canvas = Canvas(stream, pagesize=(PAGE_WIDTH, PAGE_HEIGHT))
                canvas.setFont("Helvetica", 9)
                draw_mirrored_page_number(canvas, page_number, PAGE_WIDTH, "Helvetica", 9)
                canvas.save()
                stream.seek(0)
                with pdfplumber.open(stream) as pdf:
                    words = pdf.pages[0].extract_words()
                match = [word for word in words if word["text"] == str(page_number)]
                self.assertEqual(len(match), 1)
                self.assertGreaterEqual(match[0]["x0"], SAFE_LEFT - 0.01)
                self.assertLessEqual(match[0]["x1"], SAFE_RIGHT + 0.01)


if __name__ == "__main__":
    unittest.main()
