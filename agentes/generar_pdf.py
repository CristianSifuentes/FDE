"""Convierte guia-equipos-agentes-claude.md en PDF. Necesita mistune, pypdf, Google Chrome y macOS."""
import html, os, pathlib, re, subprocess, tempfile
import mistune
from pypdf import PdfReader
R = pathlib.Path(__file__).resolve().parent
md = re.sub(r"\A---.*?---\n", "", (R / "guia-equipos-agentes-claude.md").read_text(encoding="utf-8"), flags=re.S)
CSS = """@page{size:A4;margin:14mm 20mm 15mm;@bottom-left{content:"Equipos de agentes con Claude para FDE";font:7.5pt Helvetica;color:#777}@bottom-right{content:counter(page);font:7.5pt Helvetica;color:#777}}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact}body{font:9.3pt/1.46 Helvetica,Arial,sans-serif;color:#222;margin:0}a{color:#9a442b;text-decoration:none;overflow-wrap:anywhere}
h1{font-size:17pt;line-height:1.2;margin:16pt 0 7pt;padding-top:9pt;border-top:1.5pt solid #9a442b;break-after:avoid}#s1{break-before:page;margin-top:0}h2{font-size:11.5pt;color:#9a442b;margin:10pt 0 3pt;break-after:avoid}p{margin:0 0 6pt;orphans:3;widows:3}li{margin-bottom:2pt}ul,ol{margin:0 0 7pt;padding-left:15pt}
h1+p{break-after:avoid}table{break-inside:avoid;width:100%;border-collapse:collapse;font-size:8.4pt;line-height:1.4;margin:4pt 0 9pt}th{background:#efebe3;text-align:left}th,td{padding:3.3pt 6pt;border-bottom:.6pt solid #ddd;vertical-align:top}tr{break-inside:avoid}thead{break-after:avoid}
pre{background:#f4f2ec;padding:7pt;font:7.2pt/1.45 Menlo,monospace;white-space:pre-wrap;break-inside:avoid;margin:5pt 0 9pt}code{font:.88em Menlo,monospace}pre code{font:inherit}
blockquote{border-left:2.5pt solid #9a442b;margin:7pt 0;padding:1pt 0 1pt 9pt;color:#444;break-inside:avoid}blockquote p{margin:0}.port h1{border:0;padding:0;font-size:25pt;break-before:auto;margin:12mm 0 3pt}.port p{font-size:12pt;color:#9a442b;margin-bottom:9mm}
#s11~ul{font-size:8.3pt;line-height:1.35}#s11~ul li{margin:0}.toc a{display:flex;justify-content:space-between;color:#222;padding:4.4pt 0;font-size:9.6pt}"""
cuerpo = mistune.create_markdown(plugins=["table", "url"])(md); titulos = []
def ancla(m):
    titulos.append(html.unescape(re.sub(r"<[^>]+>", "", m[1]))); return f'<h1 id="s{len(titulos)}">{m[1]}</h1>'
cuerpo = re.sub(r"<h1>(.*?)</h1>", ancla, cuerpo)
def imprimir(pag):
    toc = "".join(f'<a href="#s{i}"><span>{html.escape(t)}</span><span>{pag.get(i, "")}</span></a>' for i, t in enumerate(titulos, 1))
    d = pathlib.Path(tempfile.mkdtemp()); (d / "g.html").write_text(f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Equipos de agentes con Claude para FDE</title><style>{CSS}</style></head><body><div class="port"><h1>Equipos de agentes con Claude</h1><p>Guía en 8 capítulos para el perfil Forward Deployed Engineer</p><div class="toc">{toc}</div></div>{cuerpo}</body></html>', encoding="utf-8")
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--generate-pdf-document-outline", f"--user-data-dir={d}/c", f"--print-to-pdf={R}/guia-equipos-agentes-claude.pdf", f"file://{d}/g.html"], capture_output=True, timeout=90, check=True)
    pdf = PdfReader(R / "guia-equipos-agentes-claude.pdf"); caps = [x for x in pdf.outline if not isinstance(x, list)][1:]   # el primero es la portada
    assert len(caps) == len(titulos), (len(caps), len(titulos))
    return {i: pdf.get_destination_page_number(x) + 1 for i, x in enumerate(caps, 1)}, len(pdf.pages)
pag, _ = imprimir({}); pag2, n = imprimir(pag); assert pag == pag2; print(n, "páginas", pag)
