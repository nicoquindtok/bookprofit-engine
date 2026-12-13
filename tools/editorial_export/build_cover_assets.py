#!/usr/bin/env python3
"""Create deterministic Kindle and paperback cover candidates for Book 001."""

from __future__ import annotations

import argparse, hashlib, textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from reportlab.lib.pagesizes import inch
from reportlab.pdfgen.canvas import Canvas
from pypdf import PdfReader

from build_final_artifacts import font_paths

BG="#153A3E"; BG2="#1F4D51"; CREAM="#F4F0E7"; MINT="#BFD7D2"; GOLD="#D6AE65"; DARK="#203238"

COPY={
"en-US":{
"title":"Cleaning When You're\nMentally Exhausted",
"subtitle":"A Practical System for Keeping Your Home\nFunctional on Low-Energy Days",
"short":"Cleaning When You're Mentally Exhausted",
"blurb":"Cleaning does not have to begin with a whole-house plan. This practical guide helps you protect the functions you need most, choose a mode that matches today's capacity, close one manageable unit, and leave a clear return point.",
"bullets":["Four functional home modes","Room-by-room strategies for low-energy days","Clear safety boundaries and help points","A flexible thirty-session practice"],
"label":"A calm, practical method for a home you can return to",
},
"es":{
"title":"Cómo limpiar cuando estás\nmentalmente agotado",
"subtitle":"Un método práctico para mantener tu hogar en orden\ncuando te faltan las fuerzas",
"short":"Cómo limpiar cuando estás mentalmente agotado",
"blurb":"Limpiar no tiene que empezar con un plan para toda la casa. Esta guía práctica te ayuda a proteger las funciones que más necesitas, elegir un modo que encaje con tu capacidad de hoy, cerrar una unidad manejable y dejar un punto de retorno claro.",
"bullets":["Cuatro modos del hogar funcional","Estrategias por espacios para días de poca energía","Límites claros de seguridad y puntos de ayuda","Una práctica flexible de treinta jornadas"],
"label":"Un método sereno y práctico para un hogar al que puedes regresar",
}}

def fit(path,text,maxw,start,minsize=28):
    for s in range(start,minsize-1,-2):
        f=ImageFont.truetype(str(path),s)
        if max((f.getlength(line) for line in text.splitlines()),default=0)<=maxw:return f
    return ImageFont.truetype(str(path),minsize)

def motif(d, x, y, scale=1.0):
    # Deliberately incomplete grid: the open path is the visual metaphor.
    size=int(122*scale); gap=int(30*scale); r=int(20*scale)
    pts=[(0,0),(1,0),(2,0),(0,1),(2,1),(0,2),(1,2)]
    for cx,cy in pts:
        box=(x+cx*(size+gap),y+cy*(size+gap),x+cx*(size+gap)+size,y+cy*(size+gap)+size)
        d.rounded_rectangle(box,radius=r,fill=BG2,outline=MINT,width=max(2,int(5*scale)))
    d.line((x+size+gap+size/2,y+size+gap+size/2,x+2*(size+gap)+size/2,y+2*(size+gap)+size/2),fill=GOLD,width=max(4,int(12*scale)))
    d.ellipse((x+2*(size+gap)+size/2-int(15*scale),y+2*(size+gap)+size/2-int(15*scale),x+2*(size+gap)+size/2+int(15*scale),y+2*(size+gap)+size/2+int(15*scale)),fill=GOLD)

def front(lang,w=1600,h=2560):
    reg,bold=font_paths(); c=COPY[lang]; im=Image.new("RGB",(w,h),BG); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w,int(h*.055)),fill=GOLD)
    d.text((120,190),"THE FUNCTIONAL HOME LOOP" if lang=="en-US" else "EL CICLO DEL HOGAR FUNCIONAL",font=ImageFont.truetype(str(bold),40),fill=MINT)
    tf=fit(bold,c["title"],w-240,142 if lang=="en-US" else 128,72)
    y=360
    for line in c["title"].splitlines(): d.text((120,y),line,font=tf,fill=CREAM); y+=int(tf.size*1.08)
    d.rectangle((120,y+55,420,y+67),fill=GOLD)
    sf=fit(reg,c["subtitle"],w-240,54,36); sy=y+125
    for line in c["subtitle"].splitlines(): d.text((120,sy),line,font=sf,fill=MINT); sy+=int(sf.size*1.35)
    motif(d,870,1560,1.05)
    d.text((120,h-260),c["label"],font=fit(bold,c["label"],w-240,34,26),fill=CREAM)
    d.text((120,h-140),"NICOLE QUEEN",font=ImageFont.truetype(str(bold),42),fill=GOLD)
    return im

def wrapped(draw,text,font,maxw):
    lines=[]
    for para in text.split("\n"):
        cur=""
        for word in para.split():
            trial=(cur+" "+word).strip()
            if cur and draw.textlength(trial,font=font)>maxw: lines.append(cur); cur=word
            else: cur=trial
        if cur: lines.append(cur)
    return lines

def wrap_cover(lang,pages,ppi=300,template_size=None):
    # Approved production assumption: paperback, 6x9, black ink, cream paper.
    formula_spine=pages*0.0025; width_in=.125+6+formula_spine+6+.125; height_in=9.25
    w,h=template_size or (round(width_in*ppi),round(height_in*ppi)); bleed=round(.125*ppi); panel=round(6*ppi)
    im=Image.new("RGB",(w,h),BG); d=ImageDraw.Draw(im); reg,bold=font_paths(); c=COPY[lang]; s=ppi/300
    back_left=bleed; spine_left=bleed+panel; front_left=w-bleed-panel; spine_px=front_left-spine_left
    d.rectangle((0,0,w,round(.17*ppi)),fill=GOLD)
    # Back cover.
    d.text((back_left+round(125*s),round(200*s)),"A FUNCTIONAL HOME,\nONE CLOSED UNIT AT A TIME" if lang=="en-US" else "UN HOGAR FUNCIONAL,\nUNA UNIDAD CERRADA CADA VEZ",font=ImageFont.truetype(str(bold),round(62*s)),fill=CREAM,spacing=round(10*s))
    bf=ImageFont.truetype(str(reg),round(37*s)); y=round(480*s)
    for line in wrapped(d,c["blurb"],bf,panel-round(250*s)): d.text((back_left+round(125*s),y),line,font=bf,fill=MINT); y+=round(53*s)
    y+=round(75*s); d.text((back_left+round(125*s),y),"INSIDE" if lang=="en-US" else "EN ESTE LIBRO",font=ImageFont.truetype(str(bold),round(39*s)),fill=GOLD); y+=round(70*s)
    bullet=ImageFont.truetype(str(reg),round(34*s))
    for b in c["bullets"]:
        d.ellipse((back_left+round(130*s),y+round(12*s),back_left+round(146*s),y+round(28*s)),fill=GOLD); d.text((back_left+round(170*s),y),b,font=bullet,fill=CREAM); y+=round(72*s)
    # Barcode reserve: 2 x 1.2 in with white quiet zone.
    bx=spine_left-round(.25*ppi)-round(2*ppi); by=h-bleed-round(.25*ppi)-round(1.2*ppi)
    d.rectangle((bx,by,bx+round(2*ppi),by+round(1.2*ppi)),fill="white")
    d.text((bx+round(18*s),by+round(18*s)),"BARCODE AREA",font=ImageFont.truetype(str(bold),round(25*s)),fill="#777777")
    # Spine.
    d.rectangle((spine_left,0,front_left,h),fill=BG2)
    spine_layer=Image.new("RGBA",(h,spine_px),(0,0,0,0)); sd=ImageDraw.Draw(spine_layer)
    st=fit(bold,c["short"],h-round(330*s),min(round(31*s),max(round(22*s),spine_px-round(28*s))),round(18*s))
    sd.text((round(165*s),max(0,(spine_px-st.size)//2)),c["short"],font=st,fill=CREAM)
    af=fit(bold,"NICOLE QUEEN",round(520*s),min(round(24*s),max(round(17*s),spine_px-round(38*s))),round(15*s))
    sd.text((h-round(650*s),max(0,(spine_px-af.size)//2)),"NICOLE QUEEN",font=af,fill=GOLD)
    spine_layer=spine_layer.rotate(90,expand=True); im.paste(spine_layer,(spine_left,0),spine_layer)
    # Front composition at exact panel size.
    fr=front(lang,1800,2700).resize((panel,round(9*ppi)),Image.Resampling.LANCZOS)
    im.paste(fr,(front_left,bleed))
    return im,width_in,height_in,formula_spine,spine_px/ppi

def save_pdf(image,path,width_in,height_in):
    tmp=path.with_suffix(".cover.jpg"); image.save(tmp,"JPEG",quality=95,dpi=(300,300),subsampling=0)
    c=Canvas(str(path),pagesize=(width_in*inch,height_in*inch)); c.drawImage(str(tmp),0,0,width=width_in*inch,height=height_in*inch); c.showPage(); c.save(); tmp.unlink()

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--lang",choices=["en-US","es"],required=True); ap.add_argument("--pages",type=int,required=True); ap.add_argument("--outdir",type=Path,required=True); ap.add_argument("--template-png",type=Path); ap.add_argument("--template-pdf",type=Path); a=ap.parse_args(); a.outdir.mkdir(parents=True,exist_ok=True)
    f=front(a.lang); jpg=a.outdir/"PORTADA.jpg"; f.save(jpg,"JPEG",quality=96,dpi=(72,72),subsampling=0)
    ppi=300; template_size=None
    if a.template_png:
        ti=Image.open(a.template_png); template_size=ti.size; ppi=round(ti.info.get("dpi",(600,600))[0])
    wi=.125+6+a.pages*0.0025+6+.125; hi=9.25
    if a.template_pdf:
        tp=PdfReader(str(a.template_pdf)).pages[0]; wi=float(tp.mediabox.width)/72; hi=float(tp.mediabox.height)/72
    wrap,formula_wi,formula_hi,formula_sp,actual_sp=wrap_cover(a.lang,a.pages,ppi,template_size); preview=a.outdir/"CUBIERTA_COMPLETA.jpg"; wrap.save(preview,"JPEG",quality=95,dpi=(ppi,ppi),subsampling=0)
    pdf=a.outdir/"CUBIERTA_COMPLETA.pdf"; save_pdf(wrap,pdf,wi,hi)
    for p in (jpg,preview,pdf): print(f"{p}\t{p.stat().st_size}\t{hashlib.sha256(p.read_bytes()).hexdigest()}")
    print(f"pages={a.pages} formula_spine_in={formula_sp:.4f} template_spine_in={actual_sp:.4f} width_in={wi:.6f} height_in={hi:.4f} pixels={wrap.width}x{wrap.height} ppi={ppi}")

if __name__=="__main__": main()
