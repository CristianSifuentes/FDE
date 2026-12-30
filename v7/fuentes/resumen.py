# Resumen ejecutivo v7: dos páginas para un primer contacto, con el formato y las cifras del plan v7.
import os, re, shutil
import plan
from plan import *

def sin_enlaces(h):
    return re.sub(r'<a href="#[^"]*"', '<a', h)

css = ".compacto .gantt{row-gap:3px}.compacto .gantt .f a{display:none}.compacto .gantt .f b{font-size:13px}" + CSS.replace("cristian_ · Plan estratégico · v7", "cristian_ · Resumen ejecutivo · v7").replace("@page:first{margin:0;@bottom-left{content:none}@bottom-right{content:none}}", "")
tipos = open(os.path.join(AQUI, "tipos", "tipos.css")).read().replace("url(", "url(tipos/")
ev = [[a, f'<span class="estado" {C(c)}>{e}</span>', v] for a, (e, c), v in EVIDENCIA if a not in ("La evaluación distingue a un mal agente", "El agente en C# atiende casos con Claude real", "Las reglas de arquitectura fallan si alguien toma un atajo", "Con Opus 5.5 (v6), el sistema completo funcionó")]

P1 = f"""<section style="padding-top:6px">
<div style="display:flex;justify-content:space-between;align-items:center"><div class="autor"><img src="avatar.jpg" alt=""><div><b>cristian_</b> · arte · código · ia<br>Forward Deployed Engineer</div></div><div class="mono" style="color:var(--mu);font-size:14px">Resumen ejecutivo · v7</div></div>
<h1 style="font-size:48px;margin:22px 0 10px">Llevar un proceso de su empresa<br>a producción con IA</h1>
<p class="lead" style="font-size:18px;color:var(--tx);opacity:.92;max-width:860px">Un problema real, una solución del tamaño justo y una persona al mando. En unas 15 semanas, con seis puntos donde puede parar.</p>
<div class="g g3" style="margin-top:20px"><div class="card top" {C(G)}><h3 style="font-size:22px;margin-bottom:6px">El problema</h3><p>Muchas empresas usan IA y pocas la ven en sus resultados. Suele faltar una cifra acordada, un proceso rediseñado y alguien que se quede hasta que funcione.</p></div>
<div class="card top" {C(Y)}><h3 style="font-size:22px;margin-bottom:6px">La propuesta</h3><p>Tomar <b>un</b> proceso, medir cómo funciona hoy, construir solo lo que haga falta y llevarlo a sus sistemas, con una persona al mando de lo que mueve dinero.</p></div>
<div class="card top" {C(L)}><h3 style="font-size:22px;margin-bottom:6px">El resultado</h3><p>Una decisión con datos: escalar, ajustar o detener. Y un sistema documentado que su equipo puede operar sin depender de quien lo hizo.</p></div></div>
<h3 class="sub">El recorrido: diez estaciones, cada una con un entregable y una puerta</h3>
<div style="transform:scale(.74);transform-origin:left top;height:292px;margin-top:-26px">{sin_enlaces(mapa())}</div>
<h3 class="sub" style="margin-top:4px">Seis fases y seis oportunidades de parar</h3>
<div class="compacto">{sin_enlaces(gantt())}</div>
{tabla(["Lo que obtiene", "Cuándo", "Para qué le sirve"], [["Diagnóstico con línea base", "Semana 3", "Saber cuánto cuesta hoy el proceso y qué parte merece IA. Es útil aunque decida no seguir"], ["Diseño y costo por caso", "Semana 4", "Aprobar riesgo y presupuesto antes de construir"], ["Piloto con sus propios casos", "Semana 7", "Ver una evaluación repetible, no una demostración preparada"], ["Sistema en su infraestructura", "Semana 11", "Atender casos reales, primero en sombra y luego por escalones"], ["Informe de cierre y traspaso", "Semana 15", "Decidir con la cifra que acordamos al principio"]], anchos=[30, 13, 57], c=G)}
<p class="cita" {C(G)}><b style="color:var(--tx)">«No construir» es un resultado válido.</b> Si el diagnóstico muestra que basta con un formulario, una regla o una herramienta que ya paga, esa será la recomendación. Los plazos son un punto de partida y se confirman al terminar el diagnóstico.</p></section>"""

P2 = f"""<section class="pb"><h2 class="big" style="margin-top:0">Por qué puede confiar en el proceso</h2>
<div class="g g3"><div class="card"><h3 style="color:{R};font-size:23px;margin-bottom:6px">El modelo propone</h3><p>Investiga el caso y sugiere. No tiene herramientas para pagar, modificar ni cancelar.</p></div>
<div class="card"><h3 style="color:{R};font-size:23px;margin-bottom:6px">El sistema comprueba</h3><p>Identidad, plazo, monto y duplicados se verifican en código, con datos del sistema y no con lo que diga el mensaje.</p></div>
<div class="card"><h3 style="color:{R};font-size:23px;margin-bottom:6px">Una persona firma</h3><p>Nada que mueva dinero se ejecuta sin un nombre y una decisión registrada, y se ejecuta una sola vez.</p></div></div>
<h3 class="sub">Lo que está demostrado hoy</h3>
{tabla(["Afirmación", "Estado", "Evidencia"], ev, anchos=[34, 13, 53])}
<h3 class="sub">Cómo se ve el costo, con un ejemplo ficticio</h3>
<p class="lead">Una tienda en línea con 800 mensajes al día. Poner cada solicitud en su escalón baja el costo del modelo unas cinco veces, pero la cifra que decide es otra: cuánto cuesta cada caso atendido, con personas, modelo y plataforma juntos.</p>
<div class="g g2"><div class="card"><span class="t">Un agente para todos los mensajes</span><p class="cifra">2.160 USD <span style="font-size:18px">al mes</span></p></div><div class="card ok" {C(Y)}><span class="t">Cada solicitud en su escalón</span><p class="cifra y">433,50 USD <span style="font-size:18px">al mes</span></p></div></div>
<div class="g g4"><div class="card"><span class="t">Costo por caso, hoy</span><p class="cifra" style="font-size:30px">1,60 USD</p></div><div class="card ok" {C(G)}><span class="t">Con agente que resuelve el 40 %</span><p class="cifra" style="font-size:30px;color:{G}">1,19 USD</p></div><div class="card"><span class="t">Deja de convenir por debajo del</span><p class="cifra" style="font-size:30px">15 %</p></div><div class="card"><span class="t">Peso del modelo en el total</span><p class="cifra" style="font-size:30px">≈8 %</p></div></div>
<p class="f">Precios de Anthropic comprobados el 30 de diciembre de 2026: Claude Opus 5.6, 4 y 20 USD por millón de tokens de entrada y salida; Claude Haiku 5.5, 0,10 y 0,50. Supuestos: 15.000 y 1.500 tokens por caso del agente, 4.800 reclamos al mes, 12 minutos por caso, 8 USD por hora, 30 % con propuesta que firmar en 2 minutos y 300 USD de plataforma. No incluye la construcción. No es un resultado ni una promesa.</p>
<h3 class="sub">Quién lo lleva a cabo</h3>
<p><b>Cristian Sifuentes</b>, 14 años en software empresarial. Ha trabajado en un centro de contacto en la nube sobre Azure (Teams Power Pack, TeamVenti), en el portal de pedidos CxGo de CEMEX México a través de Neoris y en integraciones con Salesforce, Zoho CRM y Chargebee. En agentes con Claude, la evidencia que se presenta es el piloto del plan, con los límites de la tabla de arriba; no se presenta como caso de cliente.</p>
<div class="g g3"><div class="card ok" {C(G)}><span class="t">El primer paso</span><p>Una hora con quien decide y quien opera, y diez casos recientes sin datos personales. Al terminar se sabrá si un diagnóstico vale la pena.</p></div>
<div class="card"><span class="t">El plan completo</span><p>Plan-estrategico-FDE-v7.pdf: las diez estaciones, el kit y los anexos A a Q, con el piloto, el notebook y el flujo n8n.</p></div>
<div class="card"><span class="t">Contacto</span><p>sifuentescovarrubiasitsl@gmail.com<br>github.com/CristianSifuentes</p></div></div></section>"""

if __name__ == "__main__":
    from pypdf import PdfReader
    os.chdir(AQUI)
    h = f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Resumen ejecutivo FDE v7</title><meta name="author" content="Cristian Sifuentes"><style>{tipos}{css}</style></head><body>{P1}{P2}</body></html>'
    imprime(h, "res.pdf")
    n = len(PdfReader("res.pdf").pages)
    shutil.copy("res.pdf", os.path.join(RAIZ, "v7", "Resumen-ejecutivo-FDE-v7.pdf"))
    print("resumen", n, "páginas")
