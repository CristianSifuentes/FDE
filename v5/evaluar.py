"""Evalúa el piloto desde la terminal. El código sale del notebook: aquí no hay otra copia.

  .venv/bin/python evaluar.py                          comprobaciones sin modelo, sin costo
  .venv/bin/python evaluar.py --con-claude             2 corridas por caso, con costo
  .venv/bin/python evaluar.py --con-claude --corridas 10 --tope-usd 8
"""
import argparse, json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
NOTEBOOK = AQUI / "agente-reclamos-piloto-v5.ipynb"
SIN_COSTO = ["c02", "c04", "c08b", "c09", "c09t", "c18", "c12"]
USD_SUPUESTO = 0.045   # por conversación; el mismo supuesto del kit, sin medir


class TopeDeGasto(Exception):
    pass


def main():
    a = argparse.ArgumentParser(description="Evaluación del piloto")
    a.add_argument("--con-claude", action="store_true", help="llama a la API; tiene costo")
    a.add_argument("--corridas", type=int, default=2)
    a.add_argument("--tope-usd", type=float, default=3.0, help="detiene la evaluación al alcanzar este gasto")
    o = a.parse_args()
    if o.corridas < 1 or o.tope_usd <= 0:
        a.error("--corridas y --tope-usd deben ser mayores que 0")

    celdas = {c["id"]: "".join(c["source"]) for c in json.loads(NOTEBOOK.read_text(encoding="utf-8"))["cells"]}
    g = {"__name__": "piloto"}
    correr = lambda i: exec(compile(celdas[i], f"celda {i}", "exec"), g)
    for i in SIN_COSTO:
        correr(i)
    if not o.con_claude:
        print("\nTodo en verde, sin llamar a Claude. Para evaluar con el modelo: --con-claude")
        return 0

    n = len(g["CASOS_PRUEBA"]) * o.corridas
    print(f"\n{n} conversaciones con {g['MODELO']}. Costo supuesto: unos {n * USD_SUPUESTO:.2f} USD. Tope: {o.tope_usd:.2f} USD.")
    try:
        correr("c07")
    except RuntimeError as e:
        print(e)
        return 2

    gastado = {"usd": 0.0, "n": 0}
    registro = AQUI / "registro-evaluacion.jsonl"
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
    e = g["guardar_evidencia"](filas, o.corridas, archivo=str(AQUI / "evidencia-piloto.json"))
    print(f"\n{gastado['usd']:.3f} USD en total · {e['usd_por_caso']} USD por conversación")
    print("Guardado: evidencia-piloto.json y registro-evaluacion.jsonl")
    return 0 if listo else 1


if __name__ == "__main__":
    sys.exit(main())
