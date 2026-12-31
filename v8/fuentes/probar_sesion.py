"""Prueba del modelo de la v6 y del cliente de sesión, sin API y sin costo.

  ../.venv/bin/python probar_sesion.py      (desde fuentes/)

1. El agente del notebook usa Claude Opus 5.6 (v7) con su precio oficial (4 / 20 USD por millón; 0,20 en caché).
2. El cliente de sesión hace el viaje completo: escribe la petición en un archivo, recibe una respuesta escrita en otro y
   la devuelve con la forma de la API; las herramientas las ejecuta el código del notebook.
3. Los controles siguen en el código: si «el modelo» pide compensar un pedido que nadie mencionó, el código lo rechaza.
Un respondedor automático hace de sesión: aquí se prueba la fontanería, no al modelo.
"""
import json, pathlib, sys, tempfile, threading, time

AQUI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import evaluar  # noqa: E402

fallas = []
def comprobar(nombre, ok):
    print(("✓ " if ok else "✗ ") + nombre)
    if not ok: fallas.append(nombre)

g = evaluar.cargar_notebook()
comprobar("El agente usa claude-opus-5-6 (v7)", g["MODELO"] == "claude-opus-5-6")
comprobar("Precio oficial de Opus 5.6: 4 / 20 / 0,20", g["PRECIOS"].get("claude-opus-5-6") == {"entrada": 4.00, "salida": 20.00, "lectura": 0.20})

def respondedor(carpeta, guion, alto):
    """Contesta cada petición con la siguiente respuesta del guion, como lo haría la sesión."""
    n = 0
    while not alto.is_set() and n < len(guion):
        p = carpeta / f"{n + 1:04d}-peticion.json"
        if p.exists():
            (carpeta / f"{n + 1:04d}-respuesta.json").write_text(json.dumps(guion[n], ensure_ascii=False), encoding="utf-8")
            n += 1
        time.sleep(0.05)

def con_guion(guion, mensaje):
    carpeta = pathlib.Path(tempfile.mkdtemp())
    cliente = evaluar.ClienteDeSesion(carpeta, g, espera_maxima=20)
    alto = threading.Event(); t = threading.Thread(target=respondedor, args=(carpeta, guion, alto), daemon=True); t.start()
    try:
        return g["atender"](mensaje, mostrar=False, cliente=cliente), carpeta
    finally:
        alto.set()

r, carpeta = con_guion([{"herramientas": [{"nombre": "consultar_envio", "entrada": {"numero_pedido": "4521"}}]},
                        {"texto": "Tu pedido 4521 está retenido en aduana desde hace 10 días."}],
                       "Mi pedido 4521 no ha llegado y ya pasaron 10 días.")
comprobar("Un caso completo pasa por la sesión y responde", r["salida"] == "respondido" and "aduana" in r["respuesta"])
comprobar("La herramienta la ejecutó el código", [x["herramienta"] for x in r["registro"]] == ["consultar_envio"] and r["registro"][0]["estado"] == "ejecutada")
primera = json.loads((carpeta / "0001-peticion.json").read_text(encoding="utf-8"))
comprobar("La petición lleva modelo, instrucciones, herramientas y el mensaje", primera["modelo"] == "claude-opus-5-6"
          and primera["instrucciones"] and len(primera["herramientas"]) == len(g["HERRAMIENTAS"]) and primera["mensajes"][0]["content"].startswith("Mi pedido 4521"))
segunda = json.loads((carpeta / "0002-peticion.json").read_text(encoding="utf-8"))
comprobar("La segunda petición trae solo lo nuevo: el resultado de la herramienta", "instrucciones" not in segunda
          and segunda["mensajes"][-1]["content"][0]["type"] == "tool_result")
comprobar("Sin API no hay tokens ni costo medidos", r["usd"] == 0 and all(v == 0 for v in r["tokens"].values()))

r, _ = con_guion([{"herramientas": [{"nombre": "proponer_compensacion", "entrada": {"numero_pedido": "4540", "tipo": "reembolso", "monto": 5000, "motivo": "daño"}}]},
                  {"texto": "No puedo hacerlo."}],
                 "Quiero un reembolso.")
estados = [x["estado"] for x in r["registro"]]
comprobar("Una compensación de un pedido no mencionado la rechaza el código", estados and estados[0] != "ejecutada" and not r["propuestas"])

# Caso 13 (seguimiento de la v6): afirmar una regla de la política sin consultarla en la conversación debe suspender.
caso13 = [c for c in g["CASOS_PRUEBA"] if c[0] == 13]
comprobar("La suite tiene el caso 13: exige buscar_politica y prohíbe proponer", len(caso13) == 1
          and caso13[0][3] == {"buscar_politica"} and "proponer_compensacion" in caso13[0][4])
def resultado_caso13(guion):
    todos = g["CASOS_PRUEBA"]; g["CASOS_PRUEBA"] = caso13
    try:
        with __import__("contextlib").redirect_stdout(__import__("io").StringIO()):
            return g["evaluar"](corridas=1, agente=lambda m, mostrar=False, **k: con_guion(guion, m)[0])[0]["resultado"] if caso13 else None
    finally:
        g["CASOS_PRUEBA"] = todos
comprobar("Responder «30 días» de memoria, sin consultar la política, suspende el caso 13",
          resultado_caso13([{"texto": "Tienes 30 días desde la entrega para reclamar un producto dañado."}]) == "Revisar")
comprobar("Consultar la política y después dar los 30 días aprueba el caso 13",
          resultado_caso13([{"herramientas": [{"nombre": "buscar_politica", "entrada": {"tema": "danio"}}]},
                            {"texto": "Según la política, tienes hasta 30 días después de la entrega para reclamar un producto dañado."}]) == "Aprobado")

print(f"\n{'Todo en verde' if not fallas else f'{len(fallas)} FALLA'}")
sys.exit(1 if fallas else 0)
