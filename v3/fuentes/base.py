import re,subprocess,os
V,A,Z,O,L="#3F7A4B","#A8740F","#2F5F9E","#BE4630","#6B55A8"
VC,AC,ZC,OC,LC="#8FB08A","#E2B84B","#6C9BD2","#E8695A","#AB9BDC"
CSS="""
@page{size:Letter;margin:17mm 18mm 18mm 18mm;@bottom-left{content:"cristian_ · Plan estratégico FDE v3 · diciembre de 2026";font:7.5pt 'Avenir Next';color:#8a857a}@bottom-right{content:counter(page);font:8pt 'Avenir Next';color:#8a857a}}
@page portada{margin:0;background:#171716;@bottom-left{content:none}@bottom-right{content:none}}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact}
body{margin:0;font:9.6pt/1.5 'Avenir Next',Helvetica,sans-serif;color:#26251f}
h1,h2,h3{font-family:'Iowan Old Style',Georgia,serif;font-weight:700;line-height:1.16;color:#171716;break-after:avoid}
h1{font-size:23pt;margin:0 0 7pt;letter-spacing:-.2pt}h2{font-size:14pt;margin:17pt 0 5pt}h3{font-size:11.2pt;margin:0 0 3pt}
p{margin:0 0 7pt;orphans:3;widows:3}ul,ol{margin:0 0 7pt;padding-left:13pt}li{margin:0 0 2.5pt}
.ent{font-size:11.2pt;line-height:1.48;color:#4a473e;margin-bottom:11pt}
.sec{break-before:page}.k{font:600 7.6pt 'Avenir Next';letter-spacing:.9pt;text-transform:uppercase;margin:0 0 5pt}
table{width:100%;border-collapse:collapse;margin:5pt 0 10pt;font-size:8.7pt;line-height:1.4}th{text-align:left;font-weight:600;font-size:7.8pt;color:#6d685c;border-bottom:1.4pt solid #26251f;padding:3pt 7pt 3pt 0;vertical-align:bottom}
td{border-bottom:.6pt solid #d9d4c7;padding:4.5pt 7pt 4.5pt 0;vertical-align:top}tr{break-inside:avoid}td.n,th.n{text-align:right;font-variant-numeric:tabular-nums;white-space:nowrap}td:first-child{font-weight:600}
.g{display:grid;gap:9pt;margin:6pt 0 11pt}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g4{grid-template-columns:repeat(4,1fr)}
.c{background:#f6f3ea;border-radius:5pt;padding:9pt 10pt;break-inside:avoid}.c p:last-child,.c ul:last-child{margin-bottom:0}.c p,.c li{font-size:8.9pt;line-height:1.43}
.t{border-top:3pt solid var(--c)}.nota{border-left:2.6pt solid var(--c,#A8740F);padding:1pt 0 1pt 10pt;color:#4a473e;margin:8pt 0 11pt;break-inside:avoid;font-size:9.1pt}.nota p:last-child{margin:0}
.c p.big{font:700 20pt/1.1 'Iowan Old Style',serif;color:#171716;margin:0 0 2pt}.comp td{padding-top:3.1pt;padding-bottom:3.1pt}.comp h2{margin-top:11pt}.m{color:#6d685c;font-size:8.2pt}
.e{display:inline-block;font-weight:600;font-size:7.6pt;border-radius:9pt;padding:1.2pt 7pt;color:#fff;background:var(--c)}
.f{font-size:7.7pt;color:#6d685c;line-height:1.4}code{font:8.2pt Menlo,monospace}
.est{break-inside:avoid;border-top:3pt solid var(--c);padding:8pt 0 9pt;margin-bottom:7pt}.est .cab{display:flex;justify-content:space-between;align-items:baseline}.est .cab span{font-size:7.9pt;color:#6d685c}
.est .cols{display:grid;grid-template-columns:1.25fr 1fr 1fr;gap:12pt;margin-top:4pt}.est .cols p{font-size:8.7pt;line-height:1.42;margin:0}.est b.r{display:block;font-size:7.6pt;color:var(--c);margin-bottom:1pt}
svg text{font-family:'Avenir Next',Helvetica}figure{margin:7pt 0 10pt;break-inside:avoid}figcaption{font-size:7.9pt;color:#6d685c;margin-top:3pt}
.port{page:portada;height:279.4mm;padding:21mm 20mm;background:#171716;color:#EFE7D6;position:relative;break-after:page}.port h1{color:#EFE7D6;font-size:43pt;line-height:1.04;margin:30mm 0 7mm;letter-spacing:-.6pt}.port p{font-size:13pt;line-height:1.5;color:#c9c1b0;max-width:138mm}
.port .pie{position:absolute;bottom:20mm;left:20mm;right:20mm;font-size:9pt;color:#AAA394;display:flex;justify-content:space-between}
.toc{columns:2;column-gap:22pt;font-size:9.3pt}.toc a span:first-child{padding-right:14pt}.toc a{display:flex;justify-content:space-between;color:inherit;text-decoration:none;border-bottom:.5pt solid #d9d4c7;padding:3.4pt 0;break-inside:avoid}
a{color:#2F5F9E}
"""
C=lambda c:f'style="--c:{c}"'
def tabla(cab,filas,n=(),anchos=None):
    cg="".join(f'<col style="width:{a}%">' for a in anchos) if anchos else ""
    return f"<table><colgroup>{cg}</colgroup><thead><tr>"+"".join(f'<th class="{"n" if i in n else ""}">{c}</th>' for i,c in enumerate(cab))+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f'<td class="{"n" if i in n else ""}">{c}</td>' for i,c in enumerate(f))+"</tr>" for f in filas)+"</tbody></table>"
FASES=[("Calificar",1,VC,["Intención"]),("Diagnosticar",2,VC,["Descubrimiento","Auditoría"]),("Diseñar",1,AC,["Tamaño justo","Spec de una página","Arquitectura"]),("Probar",3,ZC,["Piloto","Evaluar y blindar"]),("Desplegar",4,OC,["Integrar y desplegar"]),("Operar y decidir",4,LC,["Medir y cerrar"])]
def mapa(osc=True):
    t="#EFE7D6" if osc else "#26251f";m="#AAA394" if osc else "#6d685c";b="#171716" if osc else "#fff"
    W=640;x=[28+i*(W-56)/9 for i in range(10)];est=[(e,c,f) for f,_,c,es in FASES for e in es];s=f'<svg viewBox="0 0 {W} 118" width="100%">'
    for i in range(9):s+=f'<line x1="{x[i]}" y1="52" x2="{x[i+1]}" y2="52" stroke="{est[i+1][1]}" stroke-width="6"/>'
    i=0
    for f,_,c,es in FASES:
        cx=(x[i]+x[i+len(es)-1])/2;s+=f'<text x="{cx}" y="24" text-anchor="middle" font-size="{11 if len(es)>1 else 9.6}" font-weight="600" fill="{t}">{f if f!="Operar y decidir" else "Operar"}</text>'
        for k,e in enumerate(es):
            s+=f'<circle cx="{x[i]}" cy="52" r="6.5" fill="{b}" stroke="{c}" stroke-width="3.4"/>'
            pal=e.split(" ");li=[pal[0]] if len(pal)==1 else ([" ".join(pal[:2])," ".join(pal[2:])] if len(pal)>2 else [e])
            for j,l in enumerate(x_ for x_ in li if x_):s+=f'<text x="{x[i]}" y="{76+j*11}" text-anchor="middle" font-size="8.6" fill="{m}">{l}</text>'
            i+=1
    return s+"</svg>"
def gantt():
    W,x0=640,118;tot=15;u=(W-x0-7)/tot;s=f'<svg viewBox="0 0 {W} 178" width="100%">';a=0
    for k in range(tot+1):s+=f'<line x1="{x0+k*u}" y1="16" x2="{x0+k*u}" y2="172" stroke="#e4dfd2" stroke-width=".7"/>'
    for k in range(1,tot+1):s+=f'<text x="{x0+(k-.5)*u}" y="11" text-anchor="middle" font-size="7.6" fill="#6d685c">{k}</text>'
    s+='<text x="0" y="11" font-size="7.6" fill="#6d685c">Semana</text>'
    for i,(f,n,c,_) in enumerate(FASES):
        y=22+i*25;s+=f'<text x="0" y="{y+12.5}" font-size="9.6" font-weight="600" fill="#26251f">{f}</text><rect x="{x0+a*u+1}" y="{y}" width="{n*u-2}" height="17" rx="3" fill="{c}"/>';a+=n
        s+=f'<path d="M{x0+a*u-5} {y+8.5} l5 -6 l5 6 l-5 6z" fill="#171716"/>'
    return s+"</svg>"
def imprime(htm,pdf):
    p=os.path.abspath(pdf+".tmp.html");open(p,"w").write(htm)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome","--headless=new","--disable-gpu","--no-pdf-header-footer","--generate-pdf-document-outline","--user-data-dir="+os.path.join(__import__("tempfile").gettempdir(),"fde_chr_"+pdf),"--print-to-pdf="+os.path.abspath(pdf),"file://"+p],capture_output=True,timeout=90)
