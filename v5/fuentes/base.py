# Diseño de la v2 (tema oscuro, vías de colores, botones de anexo), reconstruido para regenerarse.
import os, subprocess, tempfile

G, Y, B, R, L = "#8FB08A", "#E2B84B", "#6B9AD0", "#E86B5A", "#AB9CDB"
LINEA = {"Entender": G, "Decidir": Y, "Construir": B, "Blindar": R, "Cerrar": L}
# id, nombre, línea, mitad, piezas de kit, letras que se ven en el mapa
EST = [("e1", "Intención", "Entender", "Personas", 4, "ABKN"),
       ("e2", "Descubrimiento", "Entender", "Personas", 4, "CDKM"),
       ("e3", "Auditoría", "Entender", "Personas + sistema", 1, "G"),
       ("e4", "Tamaño justo", "Decidir", "Sistema", 3, "GHM"),
       ("e5", "Spec de una página", "Decidir", "Personas + sistema", 2, "EF"),
       ("e6", "Arquitectura", "Construir", "Sistema", 5, "JIKQ"),
       ("e7", "Piloto", "Construir", "Personas + sistema", 4, "JP"),
       ("e8", "Evaluar y blindar", "Blindar", "Sistema", 3, "PQ"),
       ("e9", "Integrar y desplegar", "Blindar", "Sistema", 3, "IO"),
       ("e10", "Medir y cerrar", "Cerrar", "Personas", 6, "HDKMOQ")]
NOMBRE = {e[0]: e[1] for e in EST}
COLOR_EST = {e[0]: LINEA[e[2]] for e in EST}
COLOR_ANEXO = {"A": G, "B": G, "C": G, "D": G, "G": G, "K": G, "E": Y, "F": Y, "H": Y, "I": B, "J": B, "M": L, "N": G, "O": R, "P": R, "Q": B}
ANEXOS = "ABCDEFGHIJKMNOPQ"
PG = {}  # página de cada anexo y sección; se llena en la segunda pasada

CSS = """
@page{size:1100px 1556px;margin:46px 0 62px;background:#171716;
 @bottom-left{content:"cristian_ · Plan estratégico · v5";font:500 10.5px 'JetBrains Mono';color:#6f6a5f;padding-left:52px}
 @bottom-right{content:counter(page);font:500 10.5px 'JetBrains Mono';color:#6f6a5f;padding-right:52px}}
@page:first{margin:0;@bottom-left{content:none}@bottom-right{content:none}}
:root{--bg:#171716;--band:#1f1f1d;--card:#222220;--card2:#1b1b19;--tx:#EFE7D6;--mu:#AAA394;--dim:#7d776b;--ln:#3a3934}
*{box-sizing:border-box}html{-webkit-print-color-adjust:exact;print-color-adjust:exact;background:var(--bg)}
body{margin:0;background:var(--bg);color:var(--tx);font:300 15.5px/1.6 'Figtree',sans-serif}
b,strong{font-weight:600}a{color:inherit;text-decoration:none}
h1,h2,h3{font-family:'DM Serif Display',serif;font-weight:400;margin:0;line-height:1.08;color:var(--tx);break-after:avoid}
.mono{font-family:'JetBrains Mono',monospace;font-weight:500}
section{padding:0 52px}.pb{break-before:page}
.band{background:var(--band);padding-top:34px;padding-bottom:30px;margin:26px 0}
h2.big{font-size:38px;margin:30px 0 8px;max-width:900px}h3.sub{font-size:23px;margin:26px 0 10px}
p{margin:0 0 10px;orphans:3;widows:3}.lead{color:var(--mu);max-width:740px}.f{font-size:12.5px;color:var(--dim);line-height:1.5;max-width:740px}
ul{margin:0;padding-left:17px}li{margin:0 0 6px}
.card{background:var(--card);border-radius:8px;padding:16px 16px 14px;break-inside:avoid}.card p:last-child{margin:0}
.card .t{display:block;font-weight:600;font-size:12.5px;color:var(--c,var(--mu));margin-bottom:8px}
.card.top{border-top:4px solid var(--c)}.card.ok{border:1.6px solid var(--c);background:var(--card2)}
.g{display:grid;gap:10px;margin:12px 0 14px}.g2{grid-template-columns:1fr 1fr}.g3{grid-template-columns:1fr 1fr 1fr}.g4{grid-template-columns:repeat(4,1fr)}
.chip{display:inline-block;font:500 11.5px 'Figtree';padding:3px 9px;border-radius:20px;vertical-align:4px;margin-left:6px;background:#2c2c29;color:var(--tx)}
.chip.c{background:var(--c);color:#171716}
.l{display:inline-flex;align-items:center;justify-content:center;width:18px;height:18px;border-radius:4px;background:var(--c);color:#171716;font:700 11px 'Figtree'}
/* portada */
.port{height:1556px;padding:44px 52px;position:relative;break-after:page;overflow:hidden}
.autor{display:flex;align-items:center;gap:14px;font-family:'JetBrains Mono';font-size:14px;color:var(--mu)}
.autor img{width:56px;height:56px;border-radius:50%;border:1.5px solid #555}.autor b{color:var(--tx);font-weight:700}
.port .ver{position:absolute;right:52px;top:30px;font:500 14px 'JetBrains Mono';color:var(--mu)}
.port h1{font-size:62px;margin:40px 0 18px;line-height:1.02}.port .lead{font-size:19px;color:var(--tx);opacity:.92;max-width:820px}
.leyenda a,.leyenda span{display:inline-flex;align-items:center;gap:8px;background:#232321;border-radius:20px;padding:6px 13px 6px 8px;margin-right:6px;font-weight:500;font-size:14.5px}
.leyenda i{width:16px;height:16px;border-radius:50%;background:var(--c);display:inline-block}
.mapa{position:relative;height:400px;margin:30px 0 4px}.mapa svg{position:absolute;left:0;top:0}
.mapa a{position:absolute;width:176px;margin-left:-88px;text-align:center;line-height:1.3}
.mapa a b{display:block;font-weight:700;font-size:14.5px}.mapa a span{font-size:12px;color:var(--mu)}.mapa a .ls{display:flex;gap:4px;justify-content:center;margin-top:7px}.mapa a span.l{color:#171716;font-size:11px}
.nota-mapa{font-size:13px;color:var(--mu);display:flex;gap:22px;align-items:center}.nota-mapa i{display:inline-block;width:15px;height:15px;border-radius:50%;border:3px solid #ddd5c4;vertical-align:-3px;margin-right:6px;background:#9a9384}.nota-mapa i.d{box-shadow:0 0 0 2px #171716,0 0 0 3.5px #ddd5c4}
.port h1 a{color:inherit}.leyenda small{font:500 11px 'JetBrains Mono';color:var(--mu);margin-left:2px}
.mitades{display:grid;grid-template-columns:1fr 1.25fr;gap:10px;font-size:13px;color:var(--mu)}.mitades .card{padding:12px 14px}
.mitades a{color:var(--tx);border-bottom:1.5px solid var(--c);margin-right:9px;font-weight:500;white-space:nowrap}.mitades .t{color:var(--tx)!important;font-size:13px!important}
.mitades i{display:inline-block;width:15px;height:15px;border-radius:50%;border:3px solid #ddd5c4;vertical-align:-3px;margin-right:7px;background:#9a9384}.mitades i.d{box-shadow:0 0 0 2px #222220,0 0 0 3.5px #ddd5c4}
.indice{display:flex;flex-wrap:wrap;gap:8px;margin-top:18px}.indice a{border:1.4px solid #3f3e39;border-radius:20px;padding:6px 13px;font-size:13.5px;color:var(--tx);background:#1c1c1a}.indice a b{color:var(--c);font-weight:600}
.nav{display:flex;align-items:center;gap:16px;font:500 11.5px 'JetBrains Mono';color:var(--dim);margin:0 0 20px;padding:0 0 11px;border-bottom:1px solid #2b2b28}
.nav a{color:var(--mu)}.nav .sp{flex:1}.nav b{color:var(--tx);font-weight:500}
.mini{display:inline-flex;align-items:center}.mini a{width:12px;height:12px;border-radius:50%;background:#171716;border:2.5px solid var(--c);display:inline-block}
.mini a.cur{width:18px;height:18px;background:#e9e1cf;border-width:4px}.mini i{width:13px;height:3.5px;display:inline-block}
.letras{display:inline-flex;gap:3px}.letras a{width:19px;height:19px;border-radius:4px;display:inline-flex;align-items:center;justify-content:center;background:#2a2a27;color:var(--mu);font:700 10.5px 'Figtree'}.letras a.cur{background:var(--c);color:#171716}
.navw{padding-top:0;padding-bottom:0}
.gantt{display:grid;grid-template-columns:250px repeat(15,1fr);row-gap:9px;column-gap:0;align-items:center;margin:10px 0 16px}
.gantt .w{font:500 11px 'JetBrains Mono';color:var(--dim);text-align:center;border-left:1px solid #2b2b28}.gantt .f{grid-column:1}.gantt .f b{display:block;font-size:14px}.gantt .f a{font-size:11.5px;color:var(--mu);margin-right:6px;border-bottom:1px solid var(--c)}
.gantt .bar{height:24px;border-radius:4px;background:var(--c);position:relative;margin:0 2px;color:#171716;font:700 11px 'Figtree';padding:4px 8px}.gantt .bar::after{content:"";position:absolute;right:-7px;top:5px;width:13px;height:13px;background:#e9e1cf;transform:rotate(45deg);border:2px solid #171716}
.esc{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;align-items:end}
.v4{display:inline-flex;gap:10px;align-items:center;border:1.5px solid #4a4943;border-radius:22px;padding:6px 14px;font-size:13.5px;color:var(--mu);margin-top:18px}.v4 b{color:var(--tx)}
/* estación */
.est{position:relative;padding:0 52px 0 95px}.est::before{content:"";position:absolute;left:59px;top:14px;bottom:0;width:6px;background:var(--c);border-radius:3px}
.est .nodo{position:absolute;left:48px;top:2px;width:28px;height:28px;border-radius:50%;background:#e9e1cf;border:5px solid var(--c);box-shadow:0 0 0 3px var(--bg)}
.est h2{font-size:30px;display:inline}.est .intro{margin:10px 0 12px;max-width:800px;font-size:14.4px;line-height:1.52}
.tri{display:grid;grid-template-columns:1fr 1fr 1fr;gap:10px;margin-bottom:14px}.tri .card{font-size:13.4px;line-height:1.47;padding:13px 14px 12px}.tri li{margin-bottom:4px}.ej{break-inside:avoid}.tri .card .t{color:var(--c)}
.kit{border:1.2px dashed #4a4943;border-radius:8px;padding:14px 16px 4px;margin:0 0 12px}.kit>.t{font-weight:600;font-size:12.5px;color:var(--c);margin-bottom:6px}
.kfila{display:grid;grid-template-columns:1.05fr 1fr 1.7fr;gap:14px;padding:8px 0;border-top:1px solid #2e2e2b;break-inside:avoid;font-size:13px;line-height:1.45}.kit>.t+.kfila{border-top:0}
.kfila h4{margin:0;font:600 14.5px 'Figtree'}.kfila .s{font:500 11px 'JetBrains Mono';color:var(--mu);display:block;margin:1px 0 6px}.kfila .k{display:block;font-size:12px;color:var(--dim);margin-bottom:2px}
.btn{display:inline-flex;align-items:center;gap:7px;border:1.6px solid var(--c);border-radius:20px;padding:3px 11px 3px 4px;font-size:12px;color:var(--mu)}.btn b{color:var(--tx)}
.ej{font-size:13.5px;color:var(--mu);max-width:760px;margin:4px 0 0;break-before:avoid}.kit .uno{break-inside:avoid}.kit .uno .kfila{border-top:0}.ej b{color:var(--c)}
.nuevo{display:inline-block;font:600 10px 'JetBrains Mono';letter-spacing:.5px;color:#171716;background:var(--mu);border-radius:3px;padding:1px 5px;vertical-align:2px;margin-right:4px}
/* tablas */
table{width:100%;border-collapse:collapse;margin:10px 0 14px;font-size:13.5px;line-height:1.48}
th{text-align:left;font-weight:500;font-size:12px;color:var(--mu);padding:7px 10px 7px 8px;border-bottom:1.6px solid var(--c,#8FB08A);vertical-align:bottom}
td{padding:9px 10px 9px 8px;border-bottom:1px solid #2e2e2b;vertical-align:top}tr{break-inside:avoid}td:first-child{font-weight:600}td.n,th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
table.plano td:first-child{font-weight:300}
.estado{display:inline-block;font:600 11px 'Figtree';border-radius:12px;padding:2px 9px;color:#171716;background:var(--c)}
/* matriz del kit */
.mtz td,.mtz th{padding:7px 6px;text-align:center}.mtz td:first-child,.mtz th:first-child{text-align:left}.mtz .p{display:inline-block;width:13px;height:13px;border-radius:50%;background:var(--c)}
.mtz .s{display:block;font:500 11px 'JetBrains Mono';color:var(--mu);font-weight:500}
/* cifras */
.cifra{font:700 42px/1 'Figtree';margin:4px 0 6px}.cifra.y{color:#E2B84B}
.pal{border-left:3px solid #E2B84B;padding:2px 0 2px 12px;font-size:14px}
.barra{display:grid;grid-template-columns:220px 1fr;gap:14px;align-items:center;margin:8px 0}.barra .n b{display:block}.barra .n span{font-size:12px;color:var(--mu)}
.barra .r{height:22px;border-radius:3px;background:var(--c);color:#171716;font:700 12px 'Figtree';padding:3px 8px}
/* anexos */
.anx{border-top:5px solid var(--c);padding-top:26px}.cab-anx{display:flex;gap:16px;align-items:flex-start;margin-bottom:16px}
.cab-anx .L{width:52px;height:52px;border-radius:9px;background:var(--c);color:#171716;font:700 28px 'Figtree';display:flex;align-items:center;justify-content:center;flex:none}
.cab-anx h2{font-size:27px}.cab-anx .s{font:500 12px 'JetBrains Mono';color:var(--mu);margin:3px 0 6px}
.usos{font-size:12px;color:var(--mu);display:flex;align-items:center;gap:7px;flex-wrap:wrap}.usos .dots{display:inline-flex;gap:3px;margin-right:6px}.usos .dots i{width:11px;height:5px;border-radius:2px;background:#3a3934}
.usos a{color:var(--tx);border-bottom:1.6px solid var(--c);font-weight:500}
.anx h3{font-size:21px;margin:24px 0 8px}.anx .lead{color:var(--tx);opacity:.9;max-width:880px}
.hoja{border:1.2px dashed #4a4943;border-radius:7px;min-height:70px;padding:10px 12px;font-size:13px;color:var(--mu);break-inside:avoid}
.chk li{list-style:none;margin-left:-17px}.chk li::before{content:"☐  ";color:var(--mu)}
.cita{border-left:3px solid var(--c,#E2B84B);padding:2px 0 2px 14px;color:var(--mu);font-size:14px;max-width:860px;margin:10px 0 14px;break-inside:avoid}
"""


def C(c):
    return f'style="--c:{c}"'


def letra(x, c=None):
    return f'<span class="l" {C(c or COLOR_ANEXO[x])}>{x}</span>'


def boton(x):
    return f'<a class="btn" href="#anexo-{x.lower()}" {C(COLOR_ANEXO[x])}>{letra(x)}<b>Ver anexo {x}</b> · pág. {PG.get("anexo-"+x.lower(),"—")} del PDF</a>'


def tabla(cab, filas, n=(), anchos=None, clase="", c=None):
    cg = "".join(f'<col style="width:{a}%">' for a in anchos) if anchos else ""
    h = "".join(f'<th class="{"n" if i in n else ""}">{x}</th>' for i, x in enumerate(cab))
    b = "".join("<tr>" + "".join(f'<td class="{"n" if i in n else ""}">{x}</td>' for i, x in enumerate(f)) + "</tr>" for f in filas)
    return f'<table class="{clase}" {C(c) if c else ""}><colgroup>{cg}</colgroup><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'


def imprime(htm, pdf):
    p = os.path.abspath(pdf + ".tmp.html")
    open(p, "w").write(htm)
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu",
                    "--no-pdf-header-footer", "--generate-pdf-document-outline", "--virtual-time-budget=8000",
                    "--user-data-dir=" + os.path.join(tempfile.gettempdir(), "fde_v5_chr"),
                    "--print-to-pdf=" + os.path.abspath(pdf), "file://" + p], capture_output=True, timeout=120)
