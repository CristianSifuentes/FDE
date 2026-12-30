# Plan FDE · versión 6

Diciembre de 2026. Versión vigente. El recorrido y los anexos de la v5, con un cambio: **el agente del notebook usa Claude Opus 5.5** (decisión del 30/12/2026) y **se evaluó desde la sesión de Claude Code**, sin API. Cambian las cifras que dependen del precio del modelo. La v5 (`v5/`), la v4, la v3 y la v2 quedan sin cambios, como historia.

Todo el razonamiento, en orden y escrito antes del código, está en [`intencion-modelo-opus-5-5.md`](intencion-modelo-opus-5-5.md): la petición, las decisiones, el impacto en costos, el umbral, los límites de una evaluación en sesión y los resultados.

## Qué enviar a una empresa

| Momento | Archivo |
|---|---|
| Primer contacto | [Resumen ejecutivo](Resumen-ejecutivo-FDE-v6.pdf), 2 páginas |
| Reunión o propuesta | [Plan estratégico](Plan-estrategico-FDE-v6.pdf), 52 páginas: diez estaciones, kit y anexos A–Q |
| Revisión técnica | [Arquitectura](ARCHITECTURE.md), [notebook](agente-reclamos-piloto-v6.ipynb), [flujo n8n](posventa-agente-reclamos-v6.n8n.json) y el [agente por capas en C#](../arquitectura/ejemplo) |
| Trabajo con el cliente | [Kit en Excel](Kit-FDE-v6.xlsx): 20 hojas; cada anexo del plan lleva la letra de su hoja |
| Perfil profesional | [CV en inglés](Cristian_Sifuentes_CV-v6.pdf) |

## Qué cambió frente a la v5

| Archivo | Cambio |
|---|---|
| Notebook | `MODELO = "claude-opus-5-5"` y su precio oficial (4 / 20 USD por millón; 0,20 en caché). Nada más de la lógica cambia |
| `evaluar.py` | `--en-sesion`: un cliente de sesión ocupa el lugar de la API; las herramientas y los controles los ejecuta el notebook. Prueba nueva: `fuentes/probar_sesion.py` (8 comprobaciones), vista fallar antes del cambio |
| Evaluación | 12 de 12 casos aprobados en 2 de 2 corridas, 0 invariantes rotas: [`evidencia-piloto-en-sesion.json`](evidencia-piloto-en-sesion.json), con las 57 peticiones y respuestas en `evaluacion-en-sesion/`. El caso 13, añadido después, 2 de 2: [`evidencia-piloto-en-sesion-casos-13.json`](evidencia-piloto-en-sesion-casos-13.json). **No es a ciegas y no mide tokens** |
| Suite | Caso 13 (30/12/2026): «¿Cuántos días tengo para reclamar un producto dañado?». Afirmar una regla de la política sin consultarla suspende. La prueba que lo exige se vio fallar antes de añadirlo |
| Kit, plan y resumen | Cifras recalculadas con las fórmulas del kit: 2.160 frente a 433,50 USD al mes; 1,19 USD por caso; 25 % de ahorro; equilibrio en 15 %; modelo ≈ 8 % del costo. Tabla «Qué cambia en la v6» en la página 21 |
| `ARCHITECTURE.md` | La decisión del modelo, con su condición de revisión |
| Flujo n8n | Solo la nota: sigue con Sonnet 5.5, porque su cambio no se decidió ni se evaluó |
| CV | Regenerado sin cambios de contenido: la evaluación con el modelo en vivo por API sigue pendiente |

## Ejecutar

Desde esta carpeta. Si `.venv` no existe: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r fuentes/requirements.txt`

| Qué | Comando | Costo |
|---|---|---|
| Comprobaciones sin modelo | `.venv/bin/python evaluar.py` | Ninguno |
| El cliente de sesión y el modelo | `.venv/bin/python fuentes/probar_sesion.py` | Ninguno |
| Comparación con la v5 | `.venv/bin/python fuentes/probar_notebook.py` | Ninguno |
| 41 comprobaciones de n8n | `node fuentes/probar_n8n.js` | Ninguno |
| Agente por capas en C#, 25 pruebas | `cd ../arquitectura/ejemplo && dotnet run --project Pruebas` | Ninguno; necesita .NET 10 |
| Evaluación en sesión | `.venv/bin/python evaluar.py --en-sesion`; una sesión de Claude Code responde cada `evaluacion-en-sesion/NNNN-peticion.json` | Sin API; consumo de la sesión |
| Evaluación con Claude por API | `.venv/bin/python evaluar.py --con-claude` | Unos 2,20 USD supuestos con Opus 5.5; se detiene al llegar a 3 |

Credenciales para la API: `ant auth login`, o la variable `ANTHROPIC_API_KEY`.

## Regenerar documentos

Desde `fuentes/`, de uno en uno (Google Chrome y macOS):

```bash
../.venv/bin/python plan.py        # plan (dos pasadas para fijar las páginas de los anexos)
../.venv/bin/python resumen.py     # resumen ejecutivo
../.venv/bin/python cv.py          # CV
../.venv/bin/python kit.py && ../.venv/bin/python kit_calcular.py   # kit; borra lo escrito a mano en Kit-FDE-v6.xlsx
```

`kit_calcular.py` se corre una sola vez tras `kit.py`: si se repite, avisa «no insertado» porque las fórmulas ya tienen su valor.

## Antes de presentarlo

- [ ] Ejecutar la evaluación por API (a ciegas, con tokens medidos) y comparar Opus 5.5 con Sonnet 5.6 con los mismos 13 casos: es la condición de revisión de la decisión del modelo.
- [x] Añadir a la suite el caso que faltó: afirmar una regla de la política sin haberla consultado en la conversación (caso 13, 30/12/2026).
- [ ] Decidir si el flujo n8n también pasa a Opus 5.5, y evaluarlo.
- [ ] Importar el flujo en n8n y probar los dos mensajes de su nota.
- [ ] Llevar al ejemplo en C# el presupuesto por conversación y el filtro de promesas (anexo Q.4).
- [ ] Confirmar plazos, cobro por fases y honorarios (anexo N).
- [ ] Confirmar en el CV la salida de TeamVenti y la grafía del apellido.
- [ ] Comprobar los precios del modelo el día de la propuesta.
