#!/usr/bin/env python3
"""Build provisional DOCX, reflowable EPUB 3 and 6x9 PDF from canonical Markdown."""

from __future__ import annotations

import argparse, hashlib, html, re, zipfile
from functools import partial
from pathlib import Path
from xml.etree import ElementTree as ET

from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.style import WD_STYLE_TYPE
from docx.enum.text import WD_BREAK
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import inch
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen.canvas import Canvas
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

from page_numbering import draw_mirrored_page_number


def resolve_author(source: Path, explicit: str | None = None) -> str:
    if explicit and explicit.strip():
        return explicit.strip()
    for parent in (source.parent, *source.parents):
        brief = parent / "BOOK_BRIEF.md"
        if brief.is_file():
            match = re.search(r"(?m)^- Author:\s*(.+)$", brief.read_text(encoding="utf-8"))
            if match and not match.group(1).strip().startswith("["):
                return match.group(1).strip()
    local = Path(__file__).resolve().parents[2] / "EDITORIAL.local.md"
    if local.is_file():
        match = re.search(r"(?m)^- Author:\s*(.+)$", local.read_text(encoding="utf-8"))
        if match and match.group(1).strip():
            return match.group(1).strip()
    raise ValueError("Author missing: provide --author or record Author in BOOK_BRIEF.md or EDITORIAL.local.md")


def inline(text: str) -> str:
    text = html.escape(text.strip())
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+?)\*(?!\*)", r"<em>\1</em>", text)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    return text


def parse(path: Path):
    lines = path.read_text(encoding="utf-8").splitlines()
    out, para, table = [], [], []
    def flush_para():
        nonlocal para
        if para:
            out.append(("p", " ".join(x.strip() for x in para)))
            para = []
    def flush_table():
        nonlocal table
        if table:
            rows=[]
            for row in table:
                cells=[c.strip() for c in row.strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells): rows.append(cells)
            if rows: out.append(("table", rows))
            table=[]
    for line in lines:
        if line.startswith("|") and line.rstrip().endswith("|"):
            flush_para(); table.append(line); continue
        flush_table()
        if not line.strip(): flush_para(); continue
        if line.strip()=="---": flush_para(); out.append(("hr", "")); continue
        m=re.match(r"^(#{1,4})\s+(.+)$", line)
        if m: flush_para(); out.append(("h"+str(len(m.group(1))), m.group(2).strip())); continue
        m=re.match(r"^>\s?(.*)$", line)
        if m: flush_para(); out.append(("quote", m.group(1).strip())); continue
        m=re.match(r"^[-*]\s+(.+)$", line)
        if m: flush_para(); out.append(("ul", m.group(1).strip())); continue
        m=re.match(r"^(\d+)\.\s+(.+)$", line)
        if m: flush_para(); out.append(("ol", (int(m.group(1)),m.group(2).strip()))); continue
        para.append(line)
    flush_para(); flush_table(); return out


def add_docx_runs(paragraph, text):
    parts=re.split(r"(\*\*.*?\*\*|(?<!\*)\*[^*]+?\*(?!\*))", text)
    for part in parts:
        if part.startswith("**") and part.endswith("**"): paragraph.add_run(part[2:-2]).bold=True
        elif part.startswith("*") and part.endswith("*"): paragraph.add_run(part[1:-1]).italic=True
        else: paragraph.add_run(part.replace("`", ""))


def build_docx(items, output: Path, lang: str, author: str | None = None):
    author = resolve_author(output, author)
    doc=Document(); sec=doc.sections[0]
    sec.page_width,sec.page_height=Inches(6),Inches(9)
    sec.top_margin=sec.bottom_margin=Inches(.72); sec.left_margin=Inches(.78); sec.right_margin=Inches(.62)
    styles=doc.styles
    normal=styles["Normal"]; normal.font.name="Arial"; normal.font.size=Pt(10.5)
    normal.paragraph_format.line_spacing=1.15; normal.paragraph_format.space_after=Pt(5)
    for name,size,bold,color in [("Title",26,True,"263238"),("Subtitle",14,False,"455A64"),("Heading 1",20,True,"263238"),("Heading 2",15,True,"37474F"),("Heading 3",12,True,"455A64"),("Heading 4",10.5,True,"455A64")]:
        s=styles[name]; s.font.name="Arial"; s.font.size=Pt(size); s.font.bold=bold; s.font.color.rgb=RGBColor.from_string(color)
        s.paragraph_format.space_before=Pt(10); s.paragraph_format.space_after=Pt(6); s.paragraph_format.keep_with_next=True
    if "Block Quote" not in styles:
        q=styles.add_style("Block Quote",WD_STYLE_TYPE.PARAGRAPH); q.base_style=normal
    styles["Block Quote"].paragraph_format.left_indent=Inches(.25)
    first_h1=True
    for kind,data in items:
        if kind=="h1":
            if not first_h1: doc.add_page_break()
            p=doc.add_paragraph(style="Title" if first_h1 else "Heading 1"); add_docx_runs(p,data); first_h1=False
        elif kind=="h2": p=doc.add_paragraph(style="Subtitle" if len(doc.paragraphs)<4 else "Heading 2"); add_docx_runs(p,data)
        elif kind in ("h3","h4"): p=doc.add_paragraph(style="Heading "+kind[-1]); add_docx_runs(p,data)
        elif kind=="p": p=doc.add_paragraph(); add_docx_runs(p,data)
        elif kind=="quote": p=doc.add_paragraph(style="Block Quote"); add_docx_runs(p,data)
        elif kind=="ul": p=doc.add_paragraph(style="List Bullet"); add_docx_runs(p,data)
        elif kind=="ol": p=doc.add_paragraph(style="List Number"); add_docx_runs(p,data[1])
        elif kind=="table":
            cols=max(len(r) for r in data); t=doc.add_table(rows=len(data),cols=cols); t.style="Table Grid"
            for i,row in enumerate(data):
                for j,cell in enumerate(row): add_docx_runs(t.cell(i,j).paragraphs[0],cell)
                if i==0:
                    for c in t.rows[i].cells:
                        for run in c.paragraphs[0].runs: run.bold=True
                    tr_pr=t.rows[i]._tr.get_or_add_trPr(); tr_pr.append(OxmlElement("w:tblHeader"))
        elif kind=="hr": doc.add_paragraph().paragraph_format.space_after=Pt(2)
    doc.core_properties.language=lang; doc.core_properties.author=author
    doc.save(output)


def build_pdf(items, output: Path, lang: str, author: str | None = None):
    author = resolve_author(output, author)
    import reportlab
    font_dir=Path(reportlab.__file__).parent/"fonts"
    pdfmetrics.registerFont(TTFont("Vera",str(font_dir/"Vera.ttf")))
    pdfmetrics.registerFont(TTFont("Vera-Bold",str(font_dir/"VeraBd.ttf")))
    base=getSampleStyleSheet()
    styles={
      "p":ParagraphStyle("p",fontName="Vera",fontSize=9.2,leading=12.2,spaceAfter=5),
      "quote":ParagraphStyle("quote",fontName="Vera",fontSize=8.8,leading=11.5,leftIndent=14,textColor=colors.HexColor("#37474F")),
      "h1":ParagraphStyle("h1",fontName="Vera-Bold",fontSize=18,leading=22,spaceAfter=14,textColor=colors.HexColor("#263238")),
      "h2":ParagraphStyle("h2",fontName="Vera-Bold",fontSize=13,leading=16,spaceBefore=8,spaceAfter=7,textColor=colors.HexColor("#37474F")),
      "h3":ParagraphStyle("h3",fontName="Vera-Bold",fontSize=10.5,leading=13,spaceBefore=7,spaceAfter=4),
      "h4":ParagraphStyle("h4",fontName="Vera-Bold",fontSize=9.2,leading=12,spaceBefore=5,spaceAfter=3),
      "li":ParagraphStyle("li",fontName="Vera",fontSize=9,leading=12,leftIndent=14,firstLineIndent=-8,spaceAfter=3)
    }
    story=[]; first_h1=True
    for kind,data in items:
        if kind=="h1":
            if not first_h1: story.append(PageBreak())
            story.append(Paragraph(inline(data),styles["h1"])); first_h1=False
        elif kind in ("h2","h3","h4","p","quote"): story.append(Paragraph(inline(data),styles[kind]))
        elif kind=="ul": story.append(Paragraph("• "+inline(data),styles["li"]))
        elif kind=="ol": story.append(Paragraph(f"{data[0]}. "+inline(data[1]),styles["li"]))
        elif kind=="table":
            rows=[[Paragraph(inline(c),styles["p"]) for c in row] for row in data]
            t=Table(rows,repeatRows=1,hAlign="LEFT"); t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),.35,colors.HexColor("#78909C")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#ECEFF1")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),4),("RIGHTPADDING",(0,0),(-1,-1),4)])); story.append(t); story.append(Spacer(1,6))
        elif kind=="hr": story.append(Spacer(1,5))
    def footer(canvas,doc):
        canvas.saveState(); canvas.setFont("Vera",7); canvas.setFillColor(colors.HexColor("#607D8B"))
        draw_mirrored_page_number(canvas,doc.page,6*inch,"Vera",7)
        canvas.restoreState()
    pdf=SimpleDocTemplate(str(output),pagesize=(6*inch,9*inch),leftMargin=.72*inch,rightMargin=.62*inch,topMargin=.68*inch,bottomMargin=.62*inch,title="Cleaning When You're Mentally Exhausted",author=author)
    pdf.build(story,onFirstPage=footer,onLaterPages=footer,canvasmaker=partial(Canvas,initialFontName="Vera",initialFontSize=9,initialLeading=12,lang=lang))
    # ReportLab adds an empty Helvetica text-state preamble to every page. Remove
    # that unused resource so KDP font checks see only embedded Vera subsets.
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import DecodedStreamObject, NameObject
    reader=PdfReader(str(output)); writer=PdfWriter()
    for page in reader.pages:
        data=page.get_contents().get_data().replace(b"BT /F1 12 Tf 14.4 TL ET",b"")
        stream=DecodedStreamObject(); stream.set_data(data); page[NameObject("/Contents")]=stream
        fonts=page.get("/Resources",{}).get("/Font",{})
        if hasattr(fonts,"get_object"): fonts=fonts.get_object()
        if NameObject("/F1") in fonts and b"/F1 " not in data: del fonts[NameObject("/F1")]
        writer.add_page(page)
    writer.add_metadata({"/Title":"Cleaning When You're Mentally Exhausted","/Author":author,"/Language":lang})
    tmp=output.with_suffix(".tmp.pdf")
    with tmp.open("wb") as fh: writer.write(fh)
    tmp.replace(output)


def xhtml_body(items):
    body=[]
    for kind,data in items:
        if kind.startswith("h"): body.append(f"<{kind}>{inline(data)}</{kind}>")
        elif kind=="p": body.append(f"<p>{inline(data)}</p>")
        elif kind=="quote": body.append(f"<blockquote>{inline(data)}</blockquote>")
        elif kind=="ul": body.append(f"<ul><li>{inline(data)}</li></ul>")
        elif kind=="ol": body.append(f"<ol start=\"{data[0]}\"><li>{inline(data[1])}</li></ol>")
        elif kind=="table": body.append("<table>"+"".join("<tr>"+"".join(f"<{'th' if i==0 else 'td'}>{inline(c)}</{'th' if i==0 else 'td'}>" for c in row)+"</tr>" for i,row in enumerate(data))+"</table>")
        elif kind=="hr": body.append("<hr/>")
    return "\n".join(body)


def build_epub(items, output: Path, lang: str, author: str | None = None):
    author = resolve_author(output, author)
    title=next((d.replace("**","") for k,d in items if k=="h1"),"Book")
    chunks=[]; current=[]
    for item in items:
        if item[0]=="h1" and current: chunks.append(current); current=[]
        current.append(item)
    if current: chunks.append(current)
    css="body{font-family:serif;line-height:1.45;margin:5%;}h1{page-break-before:always}table{border-collapse:collapse;width:100%;}th,td{border:1px solid #777;padding:.3em;vertical-align:top}blockquote{margin-left:1em;color:#444}"
    uid=hashlib.sha256((title+lang).encode()).hexdigest()[:24]
    files={}
    nav=[]; manifest=[]; spine=[]
    for i,ch in enumerate(chunks,1):
        name=f"text-{i:02d}.xhtml"; heading=next((d for k,d in ch if k=="h1"),f"Section {i}")
        files["OEBPS/"+name]=f'''<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" xml:lang="{lang}"><head><title>{html.escape(heading)}</title><link rel="stylesheet" href="style.css"/></head><body>{xhtml_body(ch)}</body></html>'''
        nav.append(f'<li><a href="{name}">{html.escape(heading)}</a></li>'); manifest.append(f'<item id="s{i}" href="{name}" media-type="application/xhtml+xml"/>'); spine.append(f'<itemref idref="s{i}"/>')
    files["OEBPS/style.css"]=css
    files["OEBPS/nav.xhtml"]=f'''<?xml version="1.0" encoding="utf-8"?><html xmlns="http://www.w3.org/1999/xhtml" xmlns:epub="http://www.idpf.org/2007/ops" xml:lang="{lang}"><head><title>Contents</title></head><body><nav epub:type="toc"><h1>Contents</h1><ol>{''.join(nav)}</ol></nav></body></html>'''
    files["OEBPS/content.opf"]=f'''<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="{lang}"><metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uid">urn:uuid:{uid}</dc:identifier><dc:title>{html.escape(title)}</dc:title><dc:language>{lang}</dc:language><dc:creator>{html.escape(author)}</dc:creator><meta property="dcterms:modified">2026-11-29T00:00:00Z</meta></metadata><manifest><item id="nav" href="nav.xhtml" media-type="application/xhtml+xml" properties="nav"/><item id="css" href="style.css" media-type="text/css"/>{''.join(manifest)}</manifest><spine>{''.join(spine)}</spine></package>'''
    files["META-INF/container.xml"]='''<?xml version="1.0"?><container xmlns="urn:oasis:names:tc:opendocument:xmlns:container" version="1.0"><rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>'''
    output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,"w") as z:
        z.writestr("mimetype","application/epub+zip",compress_type=zipfile.ZIP_STORED)
        for name,data in files.items(): z.writestr(name,data,compress_type=zipfile.ZIP_DEFLATED)


def validate_epub(path: Path):
    with zipfile.ZipFile(path) as z:
        assert z.namelist()[0]=="mimetype" and z.read("mimetype")==b"application/epub+zip"
        for n in z.namelist():
            if n.endswith((".xml",".xhtml",".opf")): ET.fromstring(z.read(n))


def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--input",type=Path,required=True); ap.add_argument("--outdir",type=Path,required=True); ap.add_argument("--lang",required=True); ap.add_argument("--slug",required=True); ap.add_argument("--author"); a=ap.parse_args()
    author=resolve_author(a.input,a.author)
    a.outdir.mkdir(parents=True,exist_ok=True); items=parse(a.input)
    build_docx(items,a.outdir/(a.slug+".docx"),a.lang,author); build_pdf(items,a.outdir/(a.slug+"-6x9.pdf"),a.lang,author); build_epub(items,a.outdir/(a.slug+".epub"),a.lang,author); validate_epub(a.outdir/(a.slug+".epub"))
    for ext in (".docx",".epub","-6x9.pdf"):
        p=a.outdir/(a.slug+ext); print(f"{p}\t{p.stat().st_size}\t{hashlib.sha256(p.read_bytes()).hexdigest()}")
if __name__=="__main__": main()
