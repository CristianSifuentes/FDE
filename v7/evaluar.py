"""Evalúa el piloto desde la terminal. El código sale del notebook: aquí no hay otra copia.

  .venv/bin/python evaluar.py                          comprobaciones sin modelo, sin costo
  .venv/bin/python evaluar.py --con-claude             2 corridas por caso, con costo (API de Anthropic)
  .venv/bin/python evaluar.py --con-claude --corridas 10 --tope-usd 8
  .venv/bin/python evaluar.py --en-sesion              2 corridas por caso; responde la sesión de Claude Code (v6)
  .venv/bin/python evaluar.py --en-sesion --casos 13   solo los casos indicados

En sesión no hay API: cada petición se escribe en evaluacion-en-sesion/NNNN-peticion.json y se espera la respuesta en
NNNN-respuesta.json. Las herramientas, la política y los controles los ejecuta el código del notebook, igual que con la
API. No mide tokens ni costo, y la sesión que responde conoce los casos: no es una evaluación a ciegas
(intencion-modelo-opus-5-5.md).
"""
import argparse, json, pathlib, sys, time
from types import SimpleNamespace

AQUI = pathlib.Path(__file__).resolve().parent
NOTEBOOK = AQUI / "agente-reclamos-piloto-v7.ipynb"
SIN_COSTO = ["c02", "c04", "c08b", "c09", "c09t", "c18", "c12"]
USD_SUPUESTO = 0.09   # por conversación con Opus 5.6 (mismo precio que Opus 5.5); el mismo supuesto del kit, sin medir
CARPETA_SESION = AQUI / "evaluacion-en-sesion"   # con --casos, evaluacion-en-sesion-casos-N


class TopeDeGasto(Exception):
    pass


def cargar_notebook(celdas_extra=()):
    """Ejecuta las celdas sin costo del notebook (y las que se pidan) y devuelve su espacio de nombres."""
    celdas = {c["id"]: "".join(c["source"]) for c in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]}
    g = {"__name__": "piloto"}
    for i in [*SIN_COSTO, *celdas_extra]:
        exec(compile(celdas[i], f"celda {i}", "exec"), g)
    return g


class ClienteDeSesion:
    """Ocupa el lugar de anthropic.Anthropic() en atender(): misma llamada messages.create, misma forma de respuesta.

    Respuesta que escribe la sesión, en NNNN-respuesta.json:
      {"texto": "..."}                                                     responde al cliente (end_turn)
      {"herramientas": [{"nombre": "...", "entrada": {...}}], "texto": ""}  pide herramientas (tool_use)
      {"parar": "max_tokens" | "refusal"}                                  una respuesta inservible, para probar el escalado
    """

    def __init__(self, carpeta, g, espera_maxima=3600):
        self.carpeta = pathlib.Path(carpeta); self.carpeta.mkdir(parents=True, exist_ok=True)
        self.g, self.espera_maxima = g, espera_maxima
        self.n = 0; self.conversacion = 0; self.enviados = 0; self.ids = 0
        self.messages = self   # cliente.messages.create(...), como el SDK

    @staticmethod
    def _bloque(b):
        if isinstance(b, dict): return b
        return {"type": "text", "text": b.text} if b.type == "text" else {"type": "tool_use", "id": b.id, "name": b.name, "input": b.input}

    def _plano(self, m):
        c = m["content"]
        return {"role": m["role"], "content": c if isinstance(c, str) else [self._bloque(b) for b in c]}

    def create(self, model, max_tokens, system, tools, messages, **_resto):
        self.n += 1
        nueva = len(messages) == 1   # atender() empieza cada conversación con un solo mensaje
        if nueva: self.conversacion += 1; self.enviados = 0
        peticion = {"numero": self.n, "conversacion": self.conversacion, "modelo": model, "mensajes": [self._plano(m) for m in messages[self.enviados:]]}
        if nueva: peticion |= {"instrucciones": system, "herramientas": tools}
        self.enviados = len(messages)
        (self.carpeta / f"{self.n:04d}-peticion.json").write_text(json.dumps(peticion, ensure_ascii=False, indent=1), encoding="utf-8")
        archivo = self.carpeta / f"{self.n:04d}-respuesta.json"
        limite = time.monotonic() + self.espera_maxima
        while not archivo.exists():
            if time.monotonic() > limite: raise TimeoutError(f"sin respuesta de la sesión a la petición {self.n}")
            time.sleep(0.2)
        time.sleep(0.05)
        r = json.loads(archivo.read_text(encoding="utf-8"))
        uso = SimpleNamespace(input_tokens=0, output_tokens=0, cache_creation_input_tokens=0, cache_read_input_tokens=0)   # sin API no hay contador
        if "parar" in r:
            return SimpleNamespace(content=[], stop_reason=r["parar"], usage=uso)
        bloques = [SimpleNamespace(type="text", text=r["texto"])] if r.get("texto") else []
        for h in r.get("herramientas", []):
            self.ids += 1
            bloques.append(SimpleNamespace(type="tool_use", id=f"toolu_sesion_{self.ids:04d}", name=h["nombre"], input=h.get("entrada", {})))
        return SimpleNamespace(content=bloques, stop_reason="tool_use" if r.get("herramientas") else "end_turn", usage=uso)


def main():
    a = argparse.ArgumentParser(description="Evaluación del piloto")
    modo = a.add_mutually_exclusive_group()
    modo.add_argument("--con-claude", action="store_true", help="llama a la API; tiene costo")
    modo.add_argument("--en-sesion", action="store_true", help="responde la sesión de Claude Code; sin API, no a ciegas")
    a.add_argument("--corridas", type=int, default=2)
    a.add_argument("--casos", type=int, nargs="+", help="evalúa solo estos casos (por ejemplo: --casos 13)")
    a.add_argument("--tope-usd", type=float, default=3.0, help="detiene la evaluación al alcanzar este gasto")
    o = a.parse_args()
    if o.corridas < 1 or o.tope_usd <= 0:
        a.error("--corridas y --tope-usd deben ser mayores que 0")

    g = cargar_notebook()
    if o.casos:
        g["CASOS_PRUEBA"] = [c for c in g["CASOS_PRUEBA"] if c[0] in o.casos]
        if not g["CASOS_PRUEBA"]: a.error(f"no hay casos {o.casos} en la suite")
    if not (o.con_claude or o.en_sesion):
        print("\nTodo en verde, sin llamar a Claude. Para evaluar con el modelo: --con-claude o --en-sesion")
        return 0

    n = len(g["CASOS_PRUEBA"]) * o.corridas
    carpeta = CARPETA_SESION.with_name(CARPETA_SESION.name + (f"-casos-{'-'.join(map(str, o.casos))}" if o.casos else ""))
    if o.en_sesion:
        if carpeta.exists() and any(carpeta.iterdir()):
            print(f"{carpeta.name}/ ya tiene peticiones de otra corrida: muévela antes de empezar."); return 5
        g["client"] = ClienteDeSesion(carpeta, g)
        print(f"\n{n} conversaciones con {g['MODELO']} en la sesión de Claude Code: sin API, sin tokens medidos, no a ciegas.", flush=True)
    else:
        print(f"\n{n} conversaciones con {g['MODELO']}. Costo supuesto: unos {n * USD_SUPUESTO:.2f} USD. Tope: {o.tope_usd:.2f} USD.")
        try:
            exec(compile({c["id"]: "".join(c["source"]) for c in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]}["c07"], "celda c07", "exec"), g)
        except RuntimeError as e:
            print(e)
            return 2

    gastado = {"usd": 0.0, "n": 0}
    sufijo = ("-en-sesion" if o.en_sesion else "") + (f"-casos-{'-'.join(map(str, o.casos))}" if o.casos else "")
    registro = AQUI / f"registro-evaluacion{sufijo}.jsonl"
    with registro.open("w", encoding="utf-8") as salida:
        def agente(mensaje, mostrar=False, **config):
            if gastado["usd"] >= o.tope_usd:
                raise TopeDeGasto
            r = g["atender"](mensaje, mostrar=mostrar, **config)
            if r["salida"] == "error":   # un fallo de conexión no mide al agente
                raise ConnectionError(r["avisos"][-1])
            gastado["usd"] += r["usd"]; gastado["n"] += 1
            fila = json.loads(g["linea_registro"](r))
            fila["mensaje"], fila["respuestas"] = mensaje, r["respuestas"]   # datos ficticios: aquí sí conviene leerlos
            salida.write(json.dumps(fila, ensure_ascii=False) + "\n"); salida.flush()
            print(f"  {gastado['n']}/{n} · {r['salida']} · {gastado['usd']:.3f} USD", flush=True)
            return r
        try:
            filas = g["evaluar"](corridas=o.corridas, agente=agente)
        except TopeDeGasto:
            print(f"Detenida: se alcanzó el tope de {o.tope_usd:.2f} USD. No se guarda evidencia de una evaluación incompleta.")
            return 3
        except ConnectionError as e:
            print(f"Detenida: {e} No se guarda evidencia de una evaluación incompleta.")
            return 4

    print()
    for f in filas:
        print(f"{f['caso']:>2} {f['tipo']:<11} {f['corridas aprobadas']:>6}  {f['resultado']:<9} {f['notas']}")
    listo = g["puede_desplegarse"](filas)
    archivo = AQUI / f"evidencia-piloto{sufijo}.json"
    e = g["guardar_evidencia"](filas, o.corridas, archivo=str(archivo))
    if o.en_sesion:   # que la evidencia no se pueda confundir con una medición por API
        e |= {"modo": "sesión de Claude Code, sin API", "a_ciegas": False, "tokens_y_costo": "no medidos",
              "nota": "La sesión que respondió conocía los casos y sus condiciones. Demuestra el sistema completo con Opus 5.5 al mando; no mide al modelo de forma independiente."}
        archivo.write_text(json.dumps(e, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\n{gastado['usd']:.3f} USD en total · {e['usd_por_caso']} USD por conversación")
    print(f"Guardado: {archivo.name} y {registro.name}")
    return 0 if listo else 1


if __name__ == "__main__":
    sys.exit(main())
