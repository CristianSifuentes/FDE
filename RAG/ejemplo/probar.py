"""Pruebas del ejemplo, sin clave ni costo. Claude se sustituye por respuestas simuladas."""
import json, re
from types import SimpleNamespace as O
import rag

docs = rag.leer_paginas(); fr = rag.fragmentar(docs); ind = rag.BM25(fr)
P = json.loads((rag.AQUI / "preguntas.json").read_text(encoding="utf-8")); bien = total = 0
def prueba(nombre, ok):
    global bien, total
    total += 1; bien += bool(ok); print("✓" if ok else "✗", nombre)

unido = " ".join(x["texto"] for x in fr)
prueba("ninguna frase se pierde al fragmentar", all(f in unido for p in docs.values() for t in p for f in re.split(r"(?<=[.?!])\s+", t) if f))
prueba("los datos de control siguen enteros en algún fragmento", all(any(rag.acierta(x, q) for x in fr) for q in P))
prueba("cada fragmento conserva una página válida", all(1 <= x["paginas"][0] <= x["paginas"][1] <= len(docs[x["doc"]]) for x in fr))

# Permisos
g = {"role_library": ["rrhh"]}
priv = rag.BM25(rag.fragmentar(docs, grupos=g)); q = "responsibilities of the chief executive officer"
prueba("RR. HH. encuentra el documento restringido", any(x["doc"] == "role_library" for x in priv.buscar(q, 5, ("todos", "rrhh"))))
sin = priv.buscar(q, 5)
prueba("los demás no lo reciben", all(x["doc"] != "role_library" for x in sin))
prueba("y aun así reciben 5 resultados permitidos", len(sin) == 5)

# Fusión
a, b, c = ({"id": i} for i in "abc")
prueba("la fusión premia lo que aparece en las dos listas", rag.fusionar([a, b], [b, c], k=1)[0]["id"] == "b")

# Bloques para la API
B = rag.bloques(ind.buscar("hearing aids Health Plus"))
prueba("todas las citas activadas, sin bloques vacíos", all(x["citations"]["enabled"] and x["content"] and all(t["text"].strip() for t in x["content"]) for x in B))

# Lectura de la respuesta
f = ind.buscar("hearing aids Health Plus"); fuente = rag.bloques(f)[0]["source"]
def resp(stop="end_turn", src=None):
    cs = [O(type="search_result_location", source=src, cited_text="…")] if src else None
    return O(stop_reason=stop, content=[O(type="thinking"), O(type="text", text="Respuesta", citations=cs)])
prueba("respuesta con cita comprobable", rag.leer_respuesta(resp(src=fuente), f)["estado"] == "con citas")
prueba("sin citas pasa a revisión", rag.leer_respuesta(resp(), f)["estado"].startswith("revisar"))
prueba("fuente que no se envió pasa a revisión", rag.leer_respuesta(resp(src="otro.pdf"), f)["estado"].startswith("revisar"))
prueba("respuesta cortada pasa a revisión", rag.leer_respuesta(resp("max_tokens", fuente), f)["texto"] == "")
llamadas = []
falso = O(messages=O(create=lambda **k: llamadas.append(k) or resp(src=fuente)))
prueba("sin resultados no se llama al modelo", rag.preguntar(ind, "zzz qqq", falso)["estado"] == "sin resultados" and not llamadas)
rag.preguntar(ind, "hearing aids Health Plus", falso); k = llamadas[0]
prueba("la petición no usa parámetros que Sonnet 5.6 rechaza", not {"temperature", "top_p", "top_k", "tool_choice"} & set(k))
# Agente
pasos = [O(stop_reason="tool_use", content=[O(type="tool_use", id="t1", input={"consulta": "chief executive officer responsibilities"})]), resp(src=fuente)]
hist = []
def crear(**k):
    hist.append(json.loads(json.dumps(k["messages"], default=lambda o: "obj"))); return pasos[len(hist) - 1]
r = rag.preguntar_agente(priv, "¿Qué hace la dirección?", O(messages=O(create=crear)))
prueba("el agente no recibe documentos sin permiso", "role_library" not in json.dumps(hist[1]))
prueba("y una cita de algo que no buscó pasa a revisión", r["estado"].startswith("revisar"))
sinfin = O(messages=O(create=lambda **k: pasos[0]))
prueba("el agente se detiene en el tope", rag.preguntar_agente(ind, "x", sinfin)["estado"] == "revisar: tope de vueltas")
print(f"\n{bien} de {total} pruebas en verde")
raise SystemExit(bien != total)
