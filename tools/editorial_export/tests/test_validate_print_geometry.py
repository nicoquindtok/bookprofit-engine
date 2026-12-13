from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

from reportlab.pdfgen.canvas import Canvas


TOOLS = Path(__file__).resolve().parents[1]
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

from validate_print_geometry import validate_pdf_geometry


class PrintGeometryValidatorRegressionTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="geometry-test-", dir=Path(__file__).parent)
        self.root = Path(self.temp.name)

    def tearDown(self):
        self.temp.cleanup()

    def _pdf(self, name: str, draw) -> Path:
        path = self.root / name
        canvas = Canvas(str(path), pagesize=(6 * 72, 9 * 72))
        draw(canvas)
        canvas.save()
        return path

    def test_detects_page_number_outside_margin(self):
        def draw(canvas):
            canvas.showPage()
            canvas.setFont("Helvetica", 9)
            canvas.drawCentredString(10, 0.40 * 72, "2")

        report = validate_pdf_geometry(
            self._pdf("number-outside.pdf", draw),
            page_numbering="mirrored-outside",
        )
        self.assertEqual(report["status"], "fail")
        self.assertTrue(any(item["object_type"] == "page_number" for item in report["violations"]))

    def test_detects_text_outside_margin(self):
        def draw(canvas):
            canvas.setFont("Helvetica", 10)
            canvas.drawString(5, 300, "OUTSIDE")

        report = validate_pdf_geometry(self._pdf("text-outside.pdf", draw), page_numbering="none")
        self.assertEqual(report["status"], "fail")
        self.assertTrue(any(item["object_type"] == "char" for item in report["violations"]))

    def test_detects_graphic_outside_margin(self):
        def draw(canvas):
            canvas.setLineWidth(2)
            canvas.line(5, 300, 60, 300)

        report = validate_pdf_geometry(self._pdf("graphic-outside.pdf", draw), page_numbering="none")
        self.assertEqual(report["status"], "fail")
        self.assertTrue(any(item["object_type"] == "line" for item in report["violations"]))

    def test_records_coordinates_and_detects_outside_anchor_drift(self):
        def draw(canvas):
            canvas.showPage()
            canvas.setFont("Helvetica", 9)
            canvas.drawString(27, 0.40 * 72, "2")
            canvas.showPage()
            canvas.setFont("Helvetica", 9)
            canvas.drawRightString(405, 0.40 * 72, "3")
            canvas.showPage()
            canvas.setFont("Helvetica", 9)
            canvas.drawString(30, 0.40 * 72, "4")

        report = validate_pdf_geometry(
            self._pdf("anchor-drift.pdf", draw),
            page_numbering="mirrored-outside",
        )
        self.assertEqual(len(report["page_numbers"]), 3)
        self.assertTrue(all("coordinates_points" in item for item in report["page_numbers"]))
        self.assertTrue(any(item["issue"] == "outside_anchor_drift" for item in report["numbering_issues"]))
        self.assertEqual(report["status"], "fail")


if __name__ == "__main__":
    unittest.main()
