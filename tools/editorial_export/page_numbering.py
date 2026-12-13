#!/usr/bin/env python3
"""Shared mirrored page-number geometry for print interiors."""

from __future__ import annotations

from dataclasses import dataclass

from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics


DEFAULT_OUTER_INSET = 0.375 * inch
DEFAULT_BASELINE = 0.40 * inch


@dataclass(frozen=True)
class PageNumberGeometry:
    page_number: int
    text: str
    x0: float
    x1: float
    y0: float
    y1: float
    alignment: str


def page_number_geometry(
    page_number: int,
    page_width: float,
    font_name: str,
    font_size: float,
    *,
    outer_inset: float = DEFAULT_OUTER_INSET,
    baseline: float = DEFAULT_BASELINE,
    first_visible_page: int = 2,
) -> PageNumberGeometry | None:
    """Return the glyph box using the same metrics and anchors used to draw it."""
    if page_number < first_visible_page:
        return None
    text = str(page_number)
    width = pdfmetrics.stringWidth(text, font_name, font_size)
    ascent, descent = pdfmetrics.getAscentDescent(font_name, font_size)
    if page_number % 2 == 0:
        x0 = outer_inset
        x1 = x0 + width
        alignment = "left"
    else:
        x1 = page_width - outer_inset
        x0 = x1 - width
        alignment = "right"
    return PageNumberGeometry(
        page_number=page_number,
        text=text,
        x0=x0,
        x1=x1,
        y0=baseline + descent,
        y1=baseline + ascent,
        alignment=alignment,
    )


def draw_mirrored_page_number(
    canvas,
    page_number: int,
    page_width: float,
    font_name: str,
    font_size: float,
    *,
    outer_inset: float = DEFAULT_OUTER_INSET,
    baseline: float = DEFAULT_BASELINE,
    first_visible_page: int = 2,
) -> PageNumberGeometry | None:
    """Draw an outside-aligned number whose added digits always grow inward."""
    geometry = page_number_geometry(
        page_number,
        page_width,
        font_name,
        font_size,
        outer_inset=outer_inset,
        baseline=baseline,
        first_visible_page=first_visible_page,
    )
    if geometry is None:
        return None
    if geometry.alignment == "left":
        canvas.drawString(geometry.x0, baseline, geometry.text)
    else:
        canvas.drawRightString(geometry.x1, baseline, geometry.text)
    return geometry
