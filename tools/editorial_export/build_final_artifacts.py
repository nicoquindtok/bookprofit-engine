#!/usr/bin/env python3
"""Build production candidates for Book 001 from the approved Markdown masters.

The script is deterministic and uses only bundled libraries.  It creates local
high-resolution equivalents of the approved Canva visual system, a styled DOCX,
a reflowable EPUB 3 and a mirrored-margin 6 x 9 inch print PDF.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import re
import zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.enum.section import WD_SECTION_START
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, NameObject
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
from reportlab.lib.pagesizes import inch
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import (
    BaseDocTemplate,
    Flowable,
    Frame,
    Image as RLImage,
    KeepTogether,
    LongTable,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    TableStyle,
)

from build_artifacts import inline, parse, resolve_author
from page_numbering import draw_mirrored_page_number


CANVAS = (1800, 2700)
INK = "#203238"
MID = "#52666D"
PALE = "#EEF2F1"
RULE = "#9CADAE"
ACCENT = "#315E63"


VISUALS = {
    "en-US": [
        ("VIS-01", "Navigation by Situation", [
            "Need one next step? — Start with Chapter 1.",
            "Low capacity today? — Use the capacity card.",
            "A room is blocked? — Choose one function.",
            "Safety concern? — Contain and get help.",
            "Returning after a pause? — Use the return protocol.",
            "Want a practice path? — Choose one of 30 sessions.",
        ], ["Orient", "Protect", "Restore", "Return"], "How to move through this book",
         "A six-choice map that directs the reader to a useful next section based on the situation."),
        ("VIS-04", "Capacity Card", [
            "Attention — What can you track?", "Physical effort — What can your body support?",
            "Time with a closing edge — When must this end?", "Support — Who or what can help?",
            "Closed unit — What can fully finish?", "Reserve — What must remain for later?",
        ], ["Notice", "Limit", "Support", "Close"], "Exercise: make a capacity card",
         "A capacity card for attention, physical effort, time, support, closure, and reserve."),
        ("VIS-05", "Four Functional Home Modes", [
            "Reduce to Essentials — Protect what cannot wait.", "Restore — Return one blocked use.",
            "Sustain — Keep one function open.", "Improve — Reduce future friction.",
            "Choose by capacity — The mode can change.", "Define enough — Stop at the agreed condition.",
        ], ["Essentials", "Restore", "Sustain", "Improve"], "Choose a mode, not a verdict",
         "Comparison of the four modes: Essentials, Restore, Sustain, and Improve."),
        ("VIS-06", "The Functional Home Loop", [
            "Check the function.", "Check your capacity.", "Choose a mode.",
            "Define one closed unit.", "Decide what is enough.", "Leave a return point.",
        ], ["Essentials", "Restore", "Sustain", "Improve"], "Exercise: run the loop once",
         "The six-step Functional Home Loop from checking the function to leaving a return point."),
        ("VIS-07", "Closed Unit Planner", [
            "Function — What use are you protecting?", "Mode — Essentials, Restore, Sustain, or Improve?",
            "Boundary — What belongs in this unit?", "Enough line — What result counts?",
            "Stop line — When will you stop?", "Return point — What is the next visible cue?",
        ], ["Function", "Boundary", "Enough", "Return"], "Build one closed unit",
         "Six fields for defining and closing one bounded household task."),
        ("VIS-08", "Priority Ladder", [
            "1 — Immediate safety — Contain risk or get help.", "2 — Access — Open a necessary route.",
            "3 — Basic use — Restore hygiene, food, rest, or clothing.",
            "4 — Next blockage — Prevent the next failed use.",
            "5 — Recurrence — Reduce one repeated friction.", "6 — Appearance — Only after function is protected.",
        ], ["Safety", "Access", "Function", "Appearance"], "Use a priority ladder without surveying the whole home",
         "Priority ladder from immediate safety and access through function, recurrence, and appearance."),
        ("VIS-09", "Resolve, Contain, or Get Help", [
            "Can ordinary cleaning solve it safely? — Define one unit.",
            "Could the work increase the risk? — Contain the area.",
            "Chemicals, mold, waste, damage, or exposure? — Check official guidance.",
            "Beyond home cleaning? — Get appropriate help.",
            "Do not improvise a hazardous fix — Keep people and pets away.",
            "After the risk is handled — Return to the next functional step.",
        ], ["Resolve", "Contain", "Verify", "Help"], "When the correct task is getting help",
         "Safety decision aid for resolving ordinary cleaning, containing risk, verifying guidance, or getting help."),
        ("VIS-12", "The Laundry Cycle", [
            "Dirty — Give worn clothes one landing place.", "In process — Start only a load you can move forward.",
            "Clean — Create a safe clean landing.", "Available — Make the next-needed items usable.",
            "Close the cycle — Move wet items promptly and safely.",
            "Reduce friction — Improve one repeated transition.",
        ], ["Dirty", "Processing", "Clean", "Available"], "One load is a complete cycle",
         "Laundry states from dirty to processing, clean, and available, with safe closure."),
        ("VIS-18", "Minimum Menu and Return Card", [
            "Minimum menu — Choose a few protected functions.", "Early signal — Notice what usually blocks next.",
            "Pause on purpose — Leave a safe closing condition.", "Return cue — Make the next action visible.",
            "First return step — Recheck capacity and choose a mode.",
            "Close without catching up — One functional unit is enough.",
        ], ["Maintain", "Pause", "Return", "Close"], "Exercise: build a minimum menu and return card",
         "A minimum maintenance menu and a five-step return protocol without catch-up pressure."),
        ("VIS-20", "One-Line Functional Record", [
            "Mode — Which mode matched today?", "Function — What use did you protect?",
            "Closed unit — What did you finish?", "Stop condition — Why was this enough?",
            "Return point — What remains visible?", "No score or streak — The record serves the next return.",
        ], ["Mode", "Function", "Stop", "Return"], "Review without scoring",
         "A one-line record of mode, function, closed unit, stop condition, and return point."),
    ],
    "es": [
        ("VIS-01", "Navegación por situación", [
            "¿Necesitas un solo paso? — Empieza por el capítulo 1.",
            "¿Tienes poca capacidad? — Usa la tarjeta de capacidad.",
            "¿Un espacio está bloqueado? — Elige una función.", "¿Existe un riesgo? — Contén y pide ayuda.",
            "¿Regresas tras una pausa? — Usa el protocolo de retorno.",
            "¿Quieres una práctica? — Elige una de las 30 jornadas.",
        ], ["Orientar", "Proteger", "Restaurar", "Regresar"], "Cómo recorrer este libro",
         "Mapa de seis opciones que dirige al lector a una sección útil según su situación."),
        ("VIS-04", "Tarjeta de capacidad", [
            "Atención — ¿Qué puedes seguir?", "Esfuerzo físico — ¿Qué puede sostener tu cuerpo?",
            "Tiempo con cierre — ¿Cuándo debe terminar?", "Apoyo — ¿Quién o qué puede ayudar?",
            "Unidad cerrada — ¿Qué puedes terminar?", "Reserva — ¿Qué debe quedar para después?",
        ], ["Observar", "Limitar", "Apoyar", "Cerrar"], "Ejercicio: crea una tarjeta de capacidad",
         "Tarjeta de capacidad para atención, esfuerzo físico, tiempo, apoyo, cierre y reserva."),
        ("VIS-05", "Cuatro modos del hogar funcional", [
            "Reducir a lo esencial — Protege lo que no puede esperar.", "Restaurar — Recupera un uso bloqueado.",
            "Mantener — Conserva abierta una función.", "Mejorar — Reduce la fricción futura.",
            "Elige según tu capacidad — Puedes cambiar de modo.",
            "Define suficiente — Detente en la condición acordada.",
        ], ["Esencial", "Restaurar", "Mantener", "Mejorar"], "Elige un modo, no un veredicto",
         "Comparación de los cuatro modos: Esencial, Restaurar, Mantener y Mejorar."),
        ("VIS-06", "El ciclo del hogar funcional", [
            "Comprueba la función.", "Comprueba tu capacidad.", "Elige un modo.",
            "Define una unidad cerrada.", "Decide qué es suficiente.", "Deja un punto de retorno.",
        ], ["Esencial", "Restaurar", "Mantener", "Mejorar"], "Ejercicio: recorre el ciclo una vez",
         "Los seis pasos del ciclo del hogar funcional hasta dejar un punto de retorno."),
        ("VIS-07", "Plan de unidad cerrada", [
            "Función — ¿Qué uso proteges?", "Modo — ¿Esencial, Restaurar, Mantener o Mejorar?",
            "Límite — ¿Qué pertenece a esta unidad?", "Línea de suficiente — ¿Qué resultado cuenta?",
            "Línea de parada — ¿Cuándo te detendrás?",
            "Punto de retorno — ¿Cuál es la próxima señal visible?",
        ], ["Función", "Límite", "Suficiente", "Retorno"], "Construye una unidad cerrada",
         "Seis campos para definir y cerrar una tarea doméstica con límites."),
        ("VIS-08", "Escalera de prioridades", [
            "1 — Seguridad inmediata — Contén el riesgo o pide ayuda.", "2 — Acceso — Abre una ruta necesaria.",
            "3 — Uso básico — Recupera higiene, comida, descanso o ropa.",
            "4 — Próximo bloqueo — Evita el siguiente uso fallido.",
            "5 — Recurrencia — Reduce una fricción repetida.",
            "6 — Apariencia — Solo después de proteger la función.",
        ], ["Seguridad", "Acceso", "Función", "Apariencia"], "Usa una escalera de prioridades sin inspeccionar toda la casa",
         "Escalera desde seguridad y acceso hasta función, recurrencia y apariencia."),
        ("VIS-09", "Resolver, contener o pedir ayuda", [
            "¿La limpieza común puede resolverlo? — Define una unidad.",
            "¿Podría aumentar el riesgo? — Contén la zona.",
            "¿Químicos, moho o exposición? — Consulta una guía oficial.",
            "¿Supera la limpieza doméstica? — Pide ayuda adecuada.",
            "No improvises riesgos — Aleja a personas y animales.",
            "Con el riesgo resuelto — Vuelve al siguiente paso funcional.",
        ], ["Resolver", "Contener", "Verificar", "Ayuda"], "Cuando la tarea correcta es pedir ayuda",
         "Ayuda para decidir entre resolver una limpieza común, contener, verificar o pedir ayuda."),
        ("VIS-12", "Ciclo de la ropa", [
            "Sucia — Dale un único lugar de llegada.", "En proceso — Empieza solo una carga que puedas avanzar.",
            "Limpia — Crea un lugar seguro para la ropa limpia.",
            "Disponible — Haz utilizables las prendas necesarias.",
            "Cierra el ciclo — Mueve pronto y con seguridad lo mojado.",
            "Reduce fricción — Mejora una transición repetida.",
        ], ["Sucia", "En proceso", "Limpia", "Disponible"], "Una carga es un ciclo completo",
         "Estados de la ropa: sucia, en proceso, limpia y disponible, con un cierre seguro."),
        ("VIS-18", "Menú mínimo y tarjeta de retorno", [
            "Menú mínimo — Elige unas pocas funciones protegidas.",
            "Señal temprana — Observa qué suele bloquearse después.",
            "Pausa con intención — Deja una condición de cierre segura.",
            "Señal de retorno — Haz visible la siguiente acción.",
            "Primer paso al volver — Revisa capacidad y elige un modo.",
            "Cierra sin ponerte al día — Una unidad funcional basta.",
        ], ["Mantener", "Pausar", "Regresar", "Cerrar"], "Ejercicio: crea un menú mínimo y una tarjeta de retorno",
         "Menú mínimo de mantenimiento y protocolo de retorno sin presión de ponerse al día."),
        ("VIS-20", "Registro funcional de una línea", [
            "Modo — ¿Qué modo encajó hoy?", "Función — ¿Qué uso protegiste?",
            "Unidad cerrada — ¿Qué terminaste?", "Condición de parada — ¿Por qué fue suficiente?",
            "Punto de retorno — ¿Qué queda visible?",
            "Sin puntuación ni racha — El registro sirve al regreso.",
        ], ["Modo", "Función", "Parada", "Retorno"], "Revisa sin puntuar",
         "Registro de una línea con modo, función, unidad, condición de parada y punto de retorno."),
    ],
}


def font_paths() -> tuple[Path, Path]:
    import reportlab
    root = Path(reportlab.__file__).parent / "fonts"
    return root / "Vera.ttf", root / "VeraBd.ttf"


def fitted_font(path: Path, text: str, max_width: int, start: int, minimum: int = 34) -> ImageFont.FreeTypeFont:
    for size in range(start, minimum - 1, -2):
        f = ImageFont.truetype(str(path), size)
        if f.getlength(text) <= max_width:
            return f
    return ImageFont.truetype(str(path), minimum)


def wrap(draw: ImageDraw.ImageDraw, text: str, font: ImageFont.FreeTypeFont, max_width: int) -> list[str]:
    words, lines, current = text.split(), [], ""
    for word in words:
        trial = (current + " " + word).strip()
        if current and draw.textlength(trial, font=font) > max_width:
            lines.append(current); current = word
        else:
            current = trial
    if current: lines.append(current)
    return lines


def draw_visual(spec, path: Path) -> None:
    vid, title, rows, labels, _trigger, _alt = spec
    regular, bold = font_paths()
    im = Image.new("RGB", CANVAS, "white")
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((75, 70, 1725, 2630), radius=38, fill="white", outline=RULE, width=6)
    d.rectangle((75, 70, 1725, 390), fill=PALE)
    title_font = fitted_font(bold, title, 1450, 112, 68)
    box = d.textbbox((0, 0), title, font=title_font)
    d.text(((1800 - (box[2]-box[0]))/2, 155), title, font=title_font, fill=INK)
    y, row_h = 470, 300
    num_font = ImageFont.truetype(str(bold), 88)
    body_font = ImageFont.truetype(str(bold), 58)
    for i, text in enumerate(rows, 1):
        top = y + (i-1)*row_h
        d.rounded_rectangle((310, top, 1635, top+225), radius=24, fill="#F8FAF9", outline=RULE, width=4)
        d.ellipse((135, top+40, 285, top+190), fill=ACCENT)
        ns = str(i); nb = d.textbbox((0,0), ns, font=num_font)
        d.text((210-(nb[2]-nb[0])/2, top+62), ns, font=num_font, fill="white")
        lines = wrap(d, text, body_font, 1200)
        if len(lines) > 2:
            smaller = ImageFont.truetype(str(bold), 50); lines = wrap(d, text, smaller, 1200); f = smaller
        else: f = body_font
        total = len(lines) * int(f.size*1.12)
        ty = top + (225-total)/2
        for line in lines:
            d.text((365, ty), line, font=f, fill=INK); ty += int(f.size*1.12)
    d.rounded_rectangle((135, 2315, 1665, 2545), radius=28, fill=PALE, outline=RULE, width=4)
    label_font = ImageFont.truetype(str(bold), 44)
    for i, label in enumerate(labels):
        x0 = 135 + i*(1530/4); x1 = 135 + (i+1)*(1530/4)
        if i: d.line((x0, 2340, x0, 2520), fill=RULE, width=4)
        bb = d.textbbox((0,0), label, font=label_font)
        d.text(((x0+x1-(bb[2]-bb[0]))/2, 2405), label, font=label_font, fill=INK)
    path.parent.mkdir(parents=True, exist_ok=True)
    im.save(path, format="PNG", dpi=(300,300), optimize=True)


def visual_map(lang: str, outdir: Path, *, generate: bool = True):
    mapping = {}
    for spec in VISUALS[lang]:
        p = outdir / f"{spec[0].lower()}-{lang}.png"
        if generate:
            draw_visual(spec, p)
        elif not p.is_file():
            raise FileNotFoundError(p)
        mapping[spec[4].casefold()] = (p, spec[5], spec[0])
    return mapping


def set_cell_shading(cell, fill: str):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd"); shd.set(qn("w:fill"), fill); tc_pr.append(shd)


def add_field(paragraph, code: str):
    run = paragraph.add_run()
    begin = OxmlElement("w:fldChar"); begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = code
    sep = OxmlElement("w:fldChar"); sep.set(qn("w:fldCharType"), "separate")
    end = OxmlElement("w:fldChar"); end.set(qn("w:fldCharType"), "end")
    run._r.extend([begin, instr, sep, end])


def add_picture_alt(run, alt: str):
    doc_pr = run._r.xpath(".//wp:docPr")
    if doc_pr:
        doc_pr[0].set("descr", alt); doc_pr[0].set("title", alt[:80])


def add_docx_runs(paragraph, text: str):
    for part in re.split(r"(\*\*.*?\*\*|(?<!\*)\*[^*]+?\*(?!\*))", text):
        if part.startswith("**") and part.endswith("**"): paragraph.add_run(part[2:-2]).bold = True
        elif part.startswith("*") and part.endswith("*"): paragraph.add_run(part[1:-1]).italic = True
        else: paragraph.add_run(part.replace("`", ""))


def build_docx(items, output: Path, lang: str, visuals, author: str | None = None):
    author = resolve_author(output, author)
    doc = Document(); sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(6), Inches(9)
    sec.top_margin, sec.bottom_margin = Inches(.72), Inches(.68)
    sec.left_margin, sec.right_margin = Inches(.72), Inches(.58)
    settings = doc.settings._element
    settings.append(OxmlElement("w:mirrorMargins"))
    doc.settings.odd_and_even_pages_header_footer = True
    sec.different_first_page_header_footer = True
    sec.footer_distance = Inches(.40)
    styles = doc.styles
    normal = styles["Normal"]; normal.font.name = "Arial"; normal.font.size = Pt(10.2)
    normal.paragraph_format.line_spacing = 1.16; normal.paragraph_format.space_after = Pt(5)
    normal.paragraph_format.widow_control = True
    for name, size, color in [("Title",25,"203238"),("Subtitle",13,"52666D"),("Heading 1",19,"203238"),("Heading 2",14,"315E63"),("Heading 3",11.5,"203238"),("Heading 4",10.5,"315E63")]:
        s=styles[name]; s.font.name="Arial"; s.font.size=Pt(size); s.font.bold=name!="Subtitle"; s.font.color.rgb=RGBColor.from_string(color)
        s.paragraph_format.space_before=Pt(10); s.paragraph_format.space_after=Pt(6); s.paragraph_format.keep_with_next=True
    if "Functional Quote" not in styles:
        q=styles.add_style("Functional Quote",WD_STYLE_TYPE.PARAGRAPH); q.base_style=normal
    styles["Functional Quote"].paragraph_format.left_indent=Inches(.24)
    styles["Functional Quote"].paragraph_format.right_indent=Inches(.12)
    for header in (sec.header, sec.even_page_header, sec.first_page_header):
        paragraph = header.paragraphs[0]; paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
        paragraph.add_run("NICOLE QUEEN").bold = True
    odd_footer = sec.footer.paragraphs[0]
    odd_footer.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    add_field(odd_footer, "PAGE")
    even_footer = sec.even_page_footer.paragraphs[0]
    even_footer.alignment = WD_ALIGN_PARAGRAPH.LEFT
    add_field(even_footer, "PAGE")
    first_h1=True
    for kind,data in items:
        if kind=="h1":
            if not first_h1: doc.add_page_break()
            p=doc.add_paragraph(style="Title" if first_h1 else "Heading 1"); p.alignment=WD_ALIGN_PARAGRAPH.CENTER if first_h1 else WD_ALIGN_PARAGRAPH.LEFT; add_docx_runs(p,data); first_h1=False
        elif kind=="h2":
            p=doc.add_paragraph(style="Subtitle" if len(doc.paragraphs)<5 else "Heading 2"); add_docx_runs(p,data)
        elif kind in ("h3","h4"):
            p=doc.add_paragraph(style="Heading "+kind[-1]); add_docx_runs(p,data)
        elif kind=="p": p=doc.add_paragraph(); add_docx_runs(p,data)
        elif kind=="quote": p=doc.add_paragraph(style="Functional Quote"); add_docx_runs(p,data)
        elif kind=="ul": p=doc.add_paragraph(style="List Bullet"); add_docx_runs(p,data)
        elif kind=="ol": p=doc.add_paragraph(style="List Number"); add_docx_runs(p,data[1])
        elif kind=="table":
            cols=max(len(r) for r in data); t=doc.add_table(rows=len(data),cols=cols); t.style="Table Grid"
            for i,row in enumerate(data):
                for j,cell in enumerate(row): add_docx_runs(t.cell(i,j).paragraphs[0],cell)
                if i==0:
                    for c in t.rows[i].cells:
                        set_cell_shading(c,"EEF2F1")
                        for run in c.paragraphs[0].runs: run.bold=True
                    tr_pr=t.rows[i]._tr.get_or_add_trPr(); tr_pr.append(OxmlElement("w:tblHeader"))
        elif kind=="hr": doc.add_paragraph()
        if kind in ("h2","h3","h4") and str(data).casefold() in visuals:
            path, alt, vid=visuals[str(data).casefold()]
            pic=doc.add_paragraph(); pic.alignment=WD_ALIGN_PARAGRAPH.CENTER
            run=pic.add_run(); run.add_picture(str(path),width=Inches(4.55)); add_picture_alt(run,alt)
            cap=doc.add_paragraph(f"{vid} · {alt}"); cap.alignment=WD_ALIGN_PARAGRAPH.CENTER
            for r in cap.runs: r.italic=True; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string("52666D")
    doc.core_properties.title = next((d for k,d in items if k=="h1"),"")
    doc.core_properties.author=author; doc.core_properties.language=lang
    output.parent.mkdir(parents=True,exist_ok=True); doc.save(output)


class VisualPage(Flowable):
    def __init__(self, path: Path, alt: str, vid: str):
        super().__init__(); self.path=path; self.alt=alt; self.vid=vid; self.width=4.55*inch; self.height=6.825*inch
    def draw(self):
        self.canv.drawImage(str(self.path),0,0,width=self.width,height=self.height,preserveAspectRatio=True,mask='auto')


class BookDoc(BaseDocTemplate):
    pass


def build_pdf(items, output: Path, lang: str, visuals, author: str | None = None):
    author = resolve_author(output, author)
    regular,bold=font_paths(); pdfmetrics.registerFont(TTFont("Vera",str(regular))); pdfmetrics.registerFont(TTFont("Vera-Bold",str(bold)))
    styles={
      "p":ParagraphStyle("p",fontName="Vera",fontSize=9.6,leading=13.5,spaceAfter=5.5,alignment=TA_JUSTIFY,splitLongWords=True,allowWidows=0,allowOrphans=0),
      "quote":ParagraphStyle("quote",fontName="Vera",fontSize=9.1,leading=13,leftIndent=15,rightIndent=8,spaceBefore=4,spaceAfter=7,textColor=colors.HexColor(MID)),
      "h1":ParagraphStyle("h1",fontName="Vera-Bold",fontSize=21,leading=25,spaceAfter=16,textColor=colors.HexColor(INK)),
      "h2":ParagraphStyle("h2",fontName="Vera-Bold",fontSize=14,leading=18,spaceBefore=9,spaceAfter=7,textColor=colors.HexColor(ACCENT),keepWithNext=True),
      "h3":ParagraphStyle("h3",fontName="Vera-Bold",fontSize=11.2,leading=14.5,spaceBefore=8,spaceAfter=4,textColor=colors.HexColor(INK),keepWithNext=True),
      "h4":ParagraphStyle("h4",fontName="Vera-Bold",fontSize=9.8,leading=13,spaceBefore=6,spaceAfter=3,textColor=colors.HexColor(ACCENT),keepWithNext=True),
      "li":ParagraphStyle("li",fontName="Vera",fontSize=9.4,leading=13,leftIndent=16,firstLineIndent=-9,spaceAfter=3.5),
      "cap":ParagraphStyle("cap",fontName="Vera",fontSize=7.7,leading=10,alignment=TA_CENTER,textColor=colors.HexColor(MID),spaceBefore=4),
      "cell":ParagraphStyle("cell",fontName="Vera",fontSize=7.7,leading=10,spaceAfter=0),
      "cellh":ParagraphStyle("cellh",fontName="Vera-Bold",fontSize=7.7,leading=10,spaceAfter=0),
    }
    PAGE=(6*inch,9*inch); top=.62*inch; bottom=.60*inch; inner=.67*inch; outer=.52*inch
    def footer(canvas,doc):
        canvas.saveState(); canvas.setFont("Vera",7.2); canvas.setFillColor(colors.HexColor(MID))
        draw_mirrored_page_number(canvas, doc.page, PAGE[0], "Vera", 7.2)
        canvas.restoreState()
    right=Frame(inner,bottom,PAGE[0]-inner-outer,PAGE[1]-top-bottom,id="right")
    left=Frame(outer,bottom,PAGE[0]-inner-outer,PAGE[1]-top-bottom,id="left")
    doc=BookDoc(str(output),pagesize=PAGE,title=next((d for k,d in items if k=="h1"),""),author=author,subject="Practical household-function guide")
    doc.addPageTemplates([PageTemplate(id="right",frames=[right],onPage=footer,autoNextPageTemplate="left"),PageTemplate(id="left",frames=[left],onPage=footer,autoNextPageTemplate="right")])
    story=[]; first_h1=True
    for kind,data in items:
        if kind=="h1":
            if not first_h1: story.append(PageBreak())
            st=styles["h1"].clone("first" if first_h1 else "h1x")
            if first_h1: st.fontSize=23; st.leading=28; st.alignment=TA_CENTER; story.append(Spacer(1,1.7*inch))
            story.append(Paragraph(inline(data),st)); first_h1=False
        elif kind in ("h2","h3","h4","p","quote"): story.append(Paragraph(inline(data),styles[kind]))
        elif kind=="ul": story.append(Paragraph("• "+inline(data),styles["li"]))
        elif kind=="ol": story.append(Paragraph(f"{data[0]}. "+inline(data[1]),styles["li"]))
        elif kind=="table":
            cols=max(len(r) for r in data); avail=PAGE[0]-inner-outer
            rows=[]
            for i,row in enumerate(data): rows.append([Paragraph(inline(c),styles["cellh" if i==0 else "cell"]) for c in row]+[Paragraph("",styles["cell"])]*(cols-len(row)))
            t=LongTable(rows,colWidths=[avail/cols]*cols,repeatRows=1,hAlign="LEFT")
            t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.5,colors.HexColor(RULE)),("BACKGROUND",(0,0),(-1,0),colors.HexColor(PALE)),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)])); story.extend([t,Spacer(1,6)])
        elif kind=="hr": story.append(Spacer(1,7))
        if kind in ("h2","h3","h4") and str(data).casefold() in visuals:
            path,alt,vid=visuals[str(data).casefold()]
            story.extend([PageBreak(),VisualPage(path,alt,vid),Paragraph(f"{vid} · {html.escape(alt)}",styles["cap"]),PageBreak()])
    output.parent.mkdir(parents=True,exist_ok=True); doc.build(story)
    reader=PdfReader(str(output)); writer=PdfWriter()
    for p in reader.pages:
        # ReportLab inserts an unused Helvetica text-state preamble.  Remove it
        # so the exact print artifact exposes only embedded production fonts.
        content=p.get_contents()
        if content is not None:
            data=re.sub(rb"BT\s+/F1\s+[\d.]+\s+Tf\s+[\d.]+\s+TL\s+ET",b"",content.get_data())
            stream=DecodedStreamObject(); stream.set_data(data); p[NameObject("/Contents")]=stream
            fonts=p.get("/Resources",{}).get("/Font",{})
            if hasattr(fonts,"get_object"): fonts=fonts.get_object()
            if NameObject("/F1") in fonts and b"/F1 " not in data: del fonts[NameObject("/F1")]
        writer.add_page(p)
    if len(reader.pages)%2:
        blank = io.BytesIO()
        blank_canvas = Canvas(
            blank,
            pagesize=PAGE,
            initialFontName="Vera",
            initialFontSize=7.2,
            initialLeading=9,
        )
        blank_canvas.setFont("Vera", 7.2)
        blank_canvas.setFillColor(colors.HexColor(MID))
        draw_mirrored_page_number(blank_canvas, len(reader.pages) + 1, PAGE[0], "Vera", 7.2)
        blank_canvas.save(); blank.seek(0)
        writer.add_page(PdfReader(blank).pages[0])
    writer.add_metadata({"/Title":next((d for k,d in items if k=="h1"),""),"/Author":author,"/Language":lang,"/Subject":"Practical household-function guide"})
    tmp=output.with_suffix(".tmp.pdf")
    with tmp.open("wb") as f: writer.write(f)
    tmp.replace(output)


def epub_inline(text: str) -> str:
    return inline(text)


def build_epub(items, output: Path, lang: str, visuals, cover: Path | None = None, author: str | None = None):
    author = resolve_author(output, author)
    title=next((d.replace("**","") for k,d in items if k=="h1"),"Book")
    chunks=[]; current=[]
    for item in items:
        if item[0]=="h1" and current: chunks.append(current); current=[]
        current.append(item)
    if current: chunks.append(current)
    uid=hashlib.sha256((title+lang+"final").encode()).hexdigest()[:24]
    files={}; manifest=[]; spine=[]; nav=[]
    cover_manifest=""; cover_spine=""
    if cover is not None:
        files["OEBPS/images/cover.jpg"]=cover.read_bytes()
        files["OEBPS/cover.xhtml"]=(
            '<?xml version="1.0" encoding="utf-8"?>'
            f'<html xmlns="http://www.w3.org/1999/xhtml" xml:lang="{lang}">'
            '<head><title>Cover</title><style>html,body{margin:0;padding:0;text-align:center}'
            'img{max-width:100%;height:auto}</style></head>'
            f'<body><img src="images/cover.jpg" alt="{html.escape(title)} cover"/></body></html>'
        )
        cover_manifest=(
            '<item id="cover-page" href="cover.xhtml" media-type="application/xhtml+xml"/>'
            '<item id="cover-image" href="images/cover.jpg" media-type="image/jpeg" properties="cover-image"/>'
        )
        cover_spine='<itemref idref="cover-page" linear="yes"/>'
    css="body{font-family:serif;line-height:1.5;margin:5%;color:#203238}h1{page-break-before:always}h2,h3,h4{color:#315e63}table{border-collapse:collapse;width:100%}th,td{border:1px solid #8b9b9d;padding:.35em;vertical-align:top}blockquote{border-left:.25em solid #9cadae;margin-left:.5em;padding-left:.8em;color:#52666d}figure{margin:1em 0}figure img{max-width:100%;height:auto}figcaption{font-size:.8em;color:#52666d;text-align:center}"
    for i,ch in enumerate(chunks,1):
        body=[]; heading=next((d for k,d in ch if k=="h1"),f"Section {i}")
        in_ul=False; in_ol=False
        for kind,data in ch:
            if kind!="ul" and in_ul: body.append("</ul>"); in_ul=False
            if kind!="ol" and in_ol: body.append("</ol>"); in_ol=False
            if kind.startswith("h"): body.append(f"<{kind}>{epub_inline(data)}</{kind}>")
            elif kind=="p": body.append(f"<p>{epub_inline(data)}</p>")
            elif kind=="quote": body.append(f"<blockquote><p>{epub_inline(data)}</p></blockquote>")
            elif kind=="ul":
                if not in_ul: body.append("<ul>"); in_ul=True
                body.append(f"<li>{epub_inline(data)}</li>")
            elif kind=="ol":
                if not in_ol: body.append("<ol>"); in_ol=True
                body.append(f"<li>{epub_inline(data[1])}</li>")
            elif kind=="table":
                body.append("<table>"+"".join("<tr>"+"".join(f"<{'th' if r==0 else 'td'}>{epub_inline(c)}</{'th' if r==0 else 'td'}>" for c in row)+"</tr>" for r,row in enumerate(data))+"</table>")
            elif kind=="hr": body.append("<hr/>")
            if kind in ("h2","h3","h4") and str(data).casefold() in visuals:
                path,alt,vid=visuals[str(data).casefold()]; imgname=path.name
                files[f"OEBPS/images/{imgname}"]=path.read_bytes()
                body.append(f'<figure><img src="images/{imgname}" alt="{html.escape(alt)}"/><figcaption>{vid} · {html.escape(alt)}</figcaption></figure>')
        if in_ul: body.append("</ul>")
        if in_ol: body.append("</ol>")
        name=f"text-{i:02d}.xhtml"
        files[f"OEBPS/{name}"]=f'<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" xml:lang="{lang}"><head><title>{html.escape(heading)}</title><link rel="stylesheet" href="style.css"/></head><body>{"".join(body)}</body></html>'
        manifest.append(f'<item id="s{i}" href="{name}" media-type="application/xhtml+xml"/>'); spine.append(f'<itemref idref="s{i}"/>'); nav.append(f'<li><a href="{name}">{html.escape(heading)}</a></li>')
    image_items=[]
    for n in sorted(k for k in files if k.startswith("OEBPS/images/") and not k.endswith("/cover.jpg")):
        iid=re.sub(r"\W+","-",Path(n).stem); image_items.append(f'<item id="{iid}" href="images/{Path(n).name}" media-type="image/png"/>')
    files["OEBPS/style.css"]=css
    files["OEBPS/nav.xhtml"]=f'<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}"><head><title>Contents</title></head><body><nav epub:type="toc"><h1>Contents</h1><ol>{"".join(nav)}</ol></nav></body></html>'
    files["OEBPS/content.opf"]=f'<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="{lang}"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uid">urn:uuid:{uid}</dc:identifier><dc:title>{html.escape(title)}</dc:title><dc:language>{lang}</dc:language><dc:creator>{html.escape(author)}</dc:creator><meta property="dcterms:modified">2026-11-29T00:00:00Z</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="style.css" media-type="text/css"/>{cover_manifest}{"".join(manifest)}{"".join(image_items)}</manifest><spine>{cover_spine}{"".join(spine)}</spine></package>'
    files["META-INF/container.xml"]='<?xml version="1.0"?><container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,"w") as z:
        z.writestr("mimetype","application/epub+zip",compress_type=zipfile.ZIP_STORED)
        for name,data in files.items(): z.writestr(name,data,compress_type=zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(output) as z:
        assert z.namelist()[0]=="mimetype"
        for n in z.namelist():
            if n.endswith((".xml",".xhtml",".opf")): ET.fromstring(z.read(n))


def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",type=Path,required=True); ap.add_argument("--outdir",type=Path,required=True); ap.add_argument("--lang",choices=["en-US","es"],required=True); ap.add_argument("--slug",required=True); ap.add_argument("--author"); ap.add_argument("--cover",type=Path); ap.add_argument("--assets-dir",type=Path); ap.add_argument("--only-epub",action="store_true"); ap.add_argument("--only-pdf",action="store_true"); a=ap.parse_args()
    author=resolve_author(a.input,a.author)
    if a.only_epub and a.only_pdf:
        ap.error("--only-epub and --only-pdf are mutually exclusive")
    items=parse(a.input); assets=a.assets_dir or a.outdir/"assets"; visuals=visual_map(a.lang,assets,generate=a.assets_dir is None)
    if not a.only_epub and not a.only_pdf:
        build_docx(items,a.outdir/(a.slug+".docx"),a.lang,visuals,author)
    if not a.only_epub:
        build_pdf(items,a.outdir/(a.slug+"-6x9-print.pdf"),a.lang,visuals,author)
    if not a.only_pdf:
        build_epub(items,a.outdir/(a.slug+".epub"),a.lang,visuals,a.cover,author)
    for p in sorted(a.outdir.glob("*")):
        if p.is_file(): print(f"{p}\t{p.stat().st_size}\t{hashlib.sha256(p.read_bytes()).hexdigest()}")


if __name__=="__main__": main()
