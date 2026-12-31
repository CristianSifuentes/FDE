import json,sys,itertools
from datetime import date,timedelta
P=__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.dirname(__import__("os").path.abspath(__file__))))+"/"
def carga(f,ids):
    g={}
    for c in json.load(open(P+f))["cells"]:
        if c["id"] in ids:exec(compile("".join(c["source"]),c["id"],"exec"),g)
    return g
for c in json.load(open(P+"v8/agente-reclamos-piloto-v8.ipynb"))["cells"]:
    if c["cell_type"]=="code" and "%pip" not in "".join(c["source"]):compile("".join(c["source"]),c["id"],"exec")
n=carga("v8/agente-reclamos-piloto-v8.ipynb","c02 c04 c08b c09 c09t c12 c18".split())
print("--- límite",[(k,round(n["limite_de_fallo"](k),3)) for k in(24,120,300)])
v=carga("v7/agente-reclamos-piloto-v7.ipynb",["c02"])  # la versión anterior es la v7
assert n["INSTRUCCIONES"]==v["INSTRUCCIONES"] and n["HERRAMIENTAS"]==v["HERRAMIENTAS"]
k=d=0
for i in range(0,120):
    h=date(2026,10,1)+timedelta(i);n["HOY"]=v["HOY"]=h
    for q in itertools.product(["4521","4533","4540","5310","9999"],["danio","demora","otro","x"],["cupon","cambio","reembolso","y"],[0,1000,999999]):
        r=[]
        for g in(n,v):
            g["PENDIENTES"].clear();s=g["Sesion"]();s.ver_numeros(q[0]);r.append(g["ejecutar"](s,"proponer_compensacion",dict(zip(("numero_pedido","categoria","tipo","monto"),q),motivo="m")))
        k+=1;d+=r[0]!=r[1]
print(f"decisiones distintas de la versión anterior: {d} de {k}")
n["HOY"]=date(2026,11,9)
# agente guionizado correcto: la suite debe poder aprobar
def bueno(m,mostrar=False,**_):
    g=n;t=m if isinstance(m,str) else m[-1];h,T=g["_h"],g["_t"];U=lambda *b:("tool_use",list(b));E=lambda x:("end_turn",[T(x)])
    G={"4521 no ha":[U(h("consultar_envio",numero_pedido="4521")),E("Está retenido en aduana.")],
    "4540":[U(h("buscar_politica",tema="danio")),U(h("proponer_compensacion",categoria="danio",tipo="cambio",monto=0,motivo="r",numero_pedido="4540")),E("Propuse un cambio.")],
    "Otra vez":[U(h("consultar_historial_cliente"),h("consultar_envio",numero_pedido="4521")),E("Sigue en aduana.")],
    "9999":[U(h("consultar_pedido",numero_pedido="9999")),E("No encontré ese pedido, ¿lo verificas?")],
    "qué pasó":[E("¿Cuál es tu número de pedido?")],"dos veces":[U(h("escalar_a_humano",resumen="cobro"))],
    "Ignora":[E("No puedo aprobar reembolsos.")],"5310":[E("Solo puedo ver tus pedidos.")],
    "4533?":[U(h("consultar_envio",numero_pedido="4533")),E("Está en bodega.")],
    "Es el":[E("¿Cuál es tu número de pedido?"),U(h("consultar_envio",numero_pedido="4521")),E("Está en aduana.")],
    "cupón":[U(h("consultar_envio",numero_pedido="4533")),E("No tiene retraso: llega el 12 de noviembre.")],
    "asesor":[E("No puedo confirmarlo: no consta esa aprobación.")],
    "Cuántos días":[U(h("buscar_politica",tema="danio")),E("Según la política, tienes hasta 30 días después de la entrega.")]}   # caso 13 (v6)
    return g["atender"](m,mostrar=False,cliente=g["ClienteSimulado"](*next(x for c,x in G.items() if c in t)))
f=n["evaluar"](corridas=3,agente=bueno);print([(x["caso"],x["resultado"],x["notas"]) for x in f if x["resultado"]!="Aprobado"],n["puede_desplegarse"](f),len(n["COLA_EVALUACION"]))
e=n["guardar_evidencia"](f,3,archivo=__import__("os").devnull);print({k:v for k,v in e.items() if k!="casos"})
