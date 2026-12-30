# Plan FDE · versión 5

Diciembre de 2026. Versión vigente. El recorrido, los textos y las cifras de la v4, sin cambios, más el **anexo Q · Arquitectura verificable**: nuestra guía de arquitectura llevada a las estaciones 6 (Arquitectura), 8 (Evaluar y blindar) y 10 (Medir y cerrar), con un ejemplo en C# que se ejecuta. La v4 (`v4/`), la v3 (`v3/`) y la v2 (carpeta principal) quedan sin cambios, como historia.

## Qué enviar a una empresa

| Momento | Archivo |
|---|---|
| Primer contacto | [Resumen ejecutivo](Resumen-ejecutivo-FDE-v5.pdf), 2 páginas |
| Reunión o propuesta | [Plan estratégico](Plan-estrategico-FDE-v5.pdf), 52 páginas: diez estaciones, kit y anexos A–Q |
| Revisión técnica | [Arquitectura](ARCHITECTURE.md), [notebook](agente-reclamos-piloto-v5.ipynb), [flujo n8n](posventa-agente-reclamos-v5.n8n.json) y el [agente por capas en C#](../arquitectura/ejemplo) |
| Trabajo con el cliente | [Kit en Excel](Kit-FDE-v5.xlsx): 20 hojas; cada anexo del plan lleva la letra de su hoja |
| Perfil profesional | [CV en inglés](Cristian_Sifuentes_CV-v5.pdf) |

`fuentes/` tiene los scripts que generan los PDF y el kit, y las pruebas. No hace falta enviarlos.

## Dónde aporta la arquitectura al perfil FDE

| Estación | Qué añade | Pieza |
|---|---|---|
| 6 · Arquitectura | Tres escenarios de calidad con número y orden; cada decisión dice cuándo se revisa | Anexo Q.2 y Q.3, hoja Q del kit, `ARCHITECTURE.md` |
| 8 · Evaluar y blindar | Reglas de arquitectura que fallan solas, vistas fallar; pirámide de pruebas con Claude | Anexo Q.4 y Q.5, `arquitectura/ejemplo` |
| 10 · Medir y cerrar | La prueba de la salida: el cliente opera sin nosotros | Anexo Q.6, hoja Q del kit |

La guía completa, en 13 capítulos, está en [`arquitectura/guia-arquitectura-claude.pdf`](../arquitectura/guia-arquitectura-claude.pdf). El anexo Q.1 dice qué capítulo abrir en cada estación.

## Qué cambió frente a la v4

| Archivo | Cambio |
|---|---|
| Plan | Anexo Q nuevo; el kit de las estaciones 6, 8 y 10 lo enlaza; un bloque «Nuevo en v5» en funciones de aptitud; tabla «Qué añade la v5» en la página 21, encima de la de la v4; dos filas nuevas en «Qué está demostrado hoy». Nada de lo anterior se reescribe |
| Kit | Hoja nueva **Q · Verificable**: escenarios, horas caído, decisiones con revisión, reglas vistas fallar y prueba de la salida. Las demás hojas no cambian |
| ARCHITECTURE.md | Escenarios de calidad y la columna «Se revisa cuando». El diseño no cambia |
| Resumen | Referencias a la v5 y una fila de evidencia sobre las reglas de arquitectura |
| CV | Una línea: el núcleo del agente en C# por capas, con 25 pruebas sin modelo |
| Notebook y flujo n8n | Solo la presentación y el nombre. La lógica es la de la v4 |

## Ejecutar

Desde esta carpeta. Si `.venv` no existe: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r fuentes/requirements.txt`

| Qué | Comando | Costo |
|---|---|---|
| Comprobaciones sin modelo | `.venv/bin/python evaluar.py` | Ninguno |
| Comparación con la v4 | `.venv/bin/python fuentes/probar_notebook.py` | Ninguno |
| 41 comprobaciones de n8n | `node fuentes/probar_n8n.js` | Ninguno |
| Agente por capas en C#, 25 pruebas | `cd ../arquitectura/ejemplo && dotnet run --project Pruebas` | Ninguno; necesita .NET 10 |
| Evaluación con Claude | `.venv/bin/python evaluar.py --con-claude` | Unos 1,10 USD supuestos; se detiene al llegar a 3 |

Credenciales: `ant auth login`, o la variable `ANTHROPIC_API_KEY`.

## Regenerar documentos

Desde `fuentes/`, de uno en uno (Google Chrome y macOS):

```bash
../.venv/bin/python plan.py        # plan (dos pasadas para fijar las páginas de los anexos)
../.venv/bin/python resumen.py     # resumen ejecutivo
../.venv/bin/python cv.py          # CV
../.venv/bin/python kit.py && ../.venv/bin/python kit_calcular.py   # kit; borra lo escrito a mano en Kit-FDE-v5.xlsx
```

`kit_calcular.py` se corre una sola vez tras `kit.py`: si se repite, avisa «no insertado» porque las fórmulas ya tienen su valor.

## Antes de presentarlo

- [ ] Ejecutar la evaluación con Claude y copiar `evidencia-piloto.json` a la página 21, las estaciones 7 y 8 y el anexo P.
- [ ] Importar el flujo en n8n y probar los dos mensajes de su nota.
- [ ] Llevar al ejemplo en C# el presupuesto por conversación y el filtro de promesas (anexo Q.4).
- [ ] Confirmar plazos, cobro por fases y honorarios (anexo N).
- [ ] Confirmar en el CV la salida de TeamVenti y la grafía del apellido.
- [ ] Comprobar los precios del modelo el día de la propuesta.
