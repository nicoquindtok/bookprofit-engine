#!/usr/bin/env python3
"""Local Photopea bridge for configurable PSD creation, QA and rendering."""
from __future__ import annotations

import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

QA_EDIT = 'var d=app.activeDocument;for(var i=0;i<d.artLayers.length;i++){if(d.artLayers[i].name=="QA_EDIT_MARKER"){d.artLayers[i].textItem.contents="EDITED_OK";}}'
INSPECT = 'var d=app.activeDocument,r=[];for(var i=0;i<d.artLayers.length;i++){var l=d.artLayers[i];if(l.kind==LayerKind.TEXT){r.push({name:l.name,text:l.textItem.contents,position:l.textItem.position,bounds:[l.bounds[0],l.bounds[1],l.bounds[2],l.bounds[3]],size:l.textItem.size,color:l.textItem.color.rgb.hexValue,visible:l.visible});}}app.echoToOE(JSON.stringify(r));'

def text_script(name: str, value: str, x: int, y: int, size: int,
                color: str, font: str = "Arial-BoldMT") -> str:
    return (f'txt({json.dumps(name)},{json.dumps(value)},{x},{y},{size},'
            f'{json.dumps(color)},{json.dumps(font)});')

def common_prefix(width: int, height: int, name: str, resolution: int) -> str:
    return f'''var d=app.documents.add({width},{height},{resolution},{json.dumps(name)},NewDocumentMode.RGB,DocumentFill.TRANSPARENT);
function c(h){{var x=new SolidColor();x.rgb.hexValue=h;return x;}}
function box(n,x,y,w,h,col){{var l=d.artLayers.add();l.name=n;d.activeLayer=l;d.selection.select([[x,y],[x+w,y],[x+w,y+h],[x,y+h]]);d.selection.fill(c(col));d.selection.deselect();}}
function txt(n,s,x,y,z,col,font){{var l=d.artLayers.add();l.name=n;l.kind=LayerKind.TEXT;l.textItem.contents=s;l.textItem.size=z;l.textItem.color=c(col);l.textItem.fauxBold=(font!="ArialMT");l.textItem.position=[x,y];}}
'''

def front_script(language: str, edition: dict) -> str:
    script = edition.get("front", {}).get("script")
    if not isinstance(script, str) or not script.strip():
        raise ValueError(f"{language}: front script required")
    return script

def wrap_script(language: str, edition: dict) -> str:
    script = edition.get("wrap", {}).get("script")
    if not isinstance(script, str) or not script.strip():
        raise ValueError(f"{language}: wrap script required")
    return script

def resolve_output(root: Path, value: str) -> Path:
    path = Path(value)
    return (path if path.is_absolute() else root / path).resolve()

def build_jobs(config: dict, output_root: Path, languages: set[str] | None) -> dict:
    editions = config.get("editions")
    if not isinstance(editions, dict) or not editions:
        raise ValueError("Configuration requires editions")
    if languages and languages - editions.keys():
        raise ValueError(f"Unknown languages: {sorted(languages - editions.keys())}")
    jobs: dict[str, dict] = {}
    for language, edition in editions.items():
        if languages and language not in languages: continue
        for kind, maker in (("front", front_script), ("wrap", wrap_script)):
            part = edition.get(kind, {})
            script = maker(language, edition)
            output = part.get("output")
            if not output: raise ValueError(f"{language}: {kind} output required")
            base = f"{kind}-{language}"
            target = resolve_output(output_root, output)
            jobs[base] = {"script": script, "output": target, "source": None, "format": None}
            qa_name = f"qa-{kind}-{language}"
            qa_output = resolve_output(output_root, part.get("qa_output", f"quality/{language}/{kind}-edit-test.psd"))
            jobs[qa_name] = {"script": QA_EDIT, "output": qa_output, "source": base, "format": None}
            render_name = f"render-{kind}-{language}"
            extension = "jpg"
            render_output = resolve_output(output_root, part.get("render_output", f"exports/{language}/{kind}.{extension}"))
            jobs[render_name] = {"script": "", "output": render_output,
                                 "source": base, "format": part.get("render_format", "jpg:0.95")}
            jobs[f"inspect-{kind}-{language}"] = {
                "script": INSPECT, "output": None, "source": base, "format": None}
    return jobs

HTML = '''<!doctype html><meta charset="utf-8"><title>Photopea PSD bridge</title>
<style>body{font:16px system-ui;margin:20px}iframe{width:100%;height:82vh;border:1px solid #bbb}</style>
<h1>Photopea PSD bridge</h1><p id="status">Loading Photopea…</p><iframe id="pp" src="https://www.photopea.com/#%7B%22environment%22%3A%7B%7D%7D"></iframe>
<script>
const job=JOB, script=SCRIPT, source=SOURCE, format=FORMAT, status=document.getElementById('status'), frame=document.getElementById('pp');let phase=0;
window.addEventListener('message',async(e)=>{if(e.source!==frame.contentWindow)return;if(typeof e.data==='string'&&e.data!=='done'){status.textContent=e.data;return;}if(e.data==='done'&&phase===0){if(source){phase=1;status.textContent='Opening exact source PSD…';let b=await (await fetch('/file?job='+encodeURIComponent(source))).arrayBuffer();frame.contentWindow.postMessage(b,'*');}else{phase=2;status.textContent='Building '+job+'…';frame.contentWindow.postMessage(script,'*');}return;}if(e.data==='done'&&phase===1){phase=2;status.textContent=format?'Preparing exact render…':'Editing native text layer…';frame.contentWindow.postMessage(script,'*');return;}if(e.data==='done'&&phase===2){if(job.indexOf('inspect-')===0)return;phase=3;status.textContent='Waiting for native font layout…';setTimeout(()=>frame.contentWindow.postMessage('app.activeDocument.saveToOE('+JSON.stringify(format||'psd:true')+');','*'),6000);return;}if(e.data instanceof ArrayBuffer){status.textContent='Receiving artifact…';let r=await fetch('/save?job='+encodeURIComponent(job),{method:'POST',body:e.data});status.textContent=await r.text();}});
</script>'''

class Handler(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        parsed = urlparse(self.path)
        jobs = self.server.jobs
        job = parse_qs(parsed.query).get("job", [next(iter(jobs))])[0]
        if parsed.path == "/file":
            entry = jobs.get(job)
            if not entry or entry["source"] or not entry["output"] or not entry["output"].is_file():
                self.send_error(404, "Unknown source job"); return
            data = entry["output"].read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "application/octet-stream")
            self.send_header("Content-Length", str(len(data)))
            self.end_headers(); self.wfile.write(data); return
        if job not in jobs:
            self.send_error(404, "Unknown job"); return
        entry = jobs[job]
        page = (HTML.replace("JOB", json.dumps(job), 1)
                .replace("SCRIPT", json.dumps(entry["script"]), 1)
                .replace("SOURCE", json.dumps(entry["source"]), 1)
                .replace("FORMAT", json.dumps(entry["format"]), 1).encode())
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(page)))
        self.end_headers(); self.wfile.write(page)

    def do_POST(self) -> None:
        job = parse_qs(urlparse(self.path).query).get("job", [""])[0]
        entry = self.server.jobs.get(job)
        if not entry or entry["output"] is None:
            self.send_error(404, "Unknown output job"); return
        length = int(self.headers.get("Content-Length", "0"))
        data = self.rfile.read(length)
        target = entry["output"]
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        message = f"Saved {job}: {target} ({len(data)} bytes)".encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(message)))
        self.end_headers(); self.wfile.write(message)

    def log_message(self, fmt: str, *args: object) -> None:
        print(fmt % args, flush=True)

def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--book-root", type=Path, required=True)
    parser.add_argument("--config", type=Path, required=True, help="Existing JSON with editions and front/wrap scripts")
    parser.add_argument("--output-root", type=Path, help="Defaults to book root")
    parser.add_argument("--languages", help="Comma-separated edition keys; default all")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--check-config", action="store_true", help="List jobs without starting server")
    args = parser.parse_args()
    book = args.book_root.resolve()
    output_root = (args.output_root or book).resolve()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    languages = set(args.languages.split(",")) if args.languages else None
    jobs = build_jobs(config, output_root, languages)
    if args.check_config:
        print(json.dumps({"book": str(book), "output_root": str(output_root),
                          "jobs": sorted(jobs)}, ensure_ascii=False)); return
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    server.jobs = jobs
    print(f"Photopea bridge listening on http://127.0.0.1:{args.port}", flush=True)
    server.serve_forever()

if __name__ == "__main__":
    main()
