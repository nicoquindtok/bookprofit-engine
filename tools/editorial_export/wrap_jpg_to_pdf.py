#!/usr/bin/env python3
"""Place an exact KDP wrap JPG on the exact media box of an official template."""

from __future__ import annotations

import argparse
from pathlib import Path

from PIL import Image
from pypdf import PdfReader
from reportlab.pdfgen.canvas import Canvas


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--jpg", type=Path, required=True)
    parser.add_argument("--template-pdf", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    image = Image.open(args.jpg)
    image.load()
    if image.mode != "RGB":
        raise SystemExit(f"Expected RGB source, found {image.mode}")

    page = PdfReader(str(args.template_pdf)).pages[0]
    width_pt = float(page.mediabox.width)
    height_pt = float(page.mediabox.height)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    canvas = Canvas(str(args.output), pagesize=(width_pt, height_pt), pageCompression=1)
    canvas.drawImage(str(args.jpg), 0, 0, width=width_pt, height=height_pt)
    canvas.showPage()
    canvas.save()

    print(
        f"Saved {args.output} from {image.width}x{image.height} RGB JPG "
        f"on {width_pt / 72:.8f}x{height_pt / 72:.8f} inch media box"
    )


if __name__ == "__main__":
    main()
