#!/usr/bin/env python3
"""Create numbered contact sheets from rendered page images for visual QA."""
import argparse, math
from pathlib import Path
from PIL import Image, ImageDraw

ap=argparse.ArgumentParser(); ap.add_argument("input",type=Path); ap.add_argument("output",type=Path); ap.add_argument("--per-sheet",type=int,default=20); a=ap.parse_args()
pages=sorted(a.input.glob("page-*.png")); a.output.mkdir(parents=True,exist_ok=True)
for start in range(0,len(pages),a.per_sheet):
    batch=pages[start:start+a.per_sheet]; thumb_w,thumb_h=180,270; cols=5; rows=math.ceil(len(batch)/cols)
    sheet=Image.new("RGB",(cols*thumb_w,rows*(thumb_h+22)),"#cfd8dc"); draw=ImageDraw.Draw(sheet)
    for i,path in enumerate(batch):
        im=Image.open(path).convert("RGB"); im.thumbnail((thumb_w-10,thumb_h-10)); x=(i%cols)*thumb_w+(thumb_w-im.width)//2; y=(i//cols)*(thumb_h+22)+5
        sheet.paste(im,(x,y)); draw.text(((i%cols)*thumb_w+6,(i//cols)*(thumb_h+22)+thumb_h),str(start+i+1),fill="black")
    sheet.save(a.output/f"sheet-{start+1:03d}-{start+len(batch):03d}.png")
print(f"pages={len(pages)} sheets={math.ceil(len(pages)/a.per_sheet)}")
