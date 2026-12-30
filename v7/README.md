# Plan FDE · versión 7

Diciembre de 2026. Versión vigente. El recorrido, los anexos y las cifras de la v6, con un cambio: **el agente del notebook usa Claude Opus 5.6** (decisión del 30/12/2026), al mismo precio que Opus 5.5. La v6 (`v6/`), con Opus 5.5 y su evaluación en sesión, y las versiones anteriores quedan sin cambios, como historia.

El razonamiento, escrito antes del código, está en [`intencion-modelo-opus-5-6.md`](intencion-modelo-opus-5-6.md).

**La evaluación con Opus 5.6 está pendiente.** La sesión de Claude Code que hizo el cambio corre con Opus 5.5, y una evaluación hecha con un modelo no vale para otro. La evidencia de la v6 ([`../v6/evidencia-piloto-en-sesion.json`](../v6/evidencia-piloto-en-sesion.json)) es de Opus 5.5.

## Qué enviar a una empresa

| Momento | Archivo |
|---|---|
| Primer contacto | [Resumen ejecutivo](Resumen-ejecutivo-FDE-v7.pdf), 2 páginas |
| Reunión o propuesta | [Plan estratégico](Plan-estrategico-FDE-v7.pdf), 53 páginas: diez estaciones, kit y anexos A–Q |
| Revisión técnica | [Arquitectura](ARCHITECTURE.md), [notebook](agente-reclamos-piloto-v7.ipynb), [flujo n8n](posventa-agente-reclamos-v7.n8n.json) y el [agente por capas en C#](../arquitectura/ejemplo) |
| Trabajo con el cliente | [Kit en Excel](Kit-FDE-v7.xlsx): 20 hojas; cada anexo del plan lleva la letra de su hoja |
| Perfil profesional | [CV en inglés](Cristian_Sifuentes_CV-v7.pdf) |

## Qué cambió frente a la v6

| Archivo | Cambio |
|---|---|
| Notebook | `MODELO = "claude-opus-5-6"`. Su precio ya estaba en la tabla (4 / 20 USD por millón; 0,20 en caché). Nada más de la lógica cambia |
| `probar_sesion.py` | Espera `claude-opus-5-6`; falló antes del cambio en el modelo y en la petición de sesión, y pasa después |
| Kit, plan y resumen | Opus 5.6 en el anexo H, el J.2 y la estación 7. **Las cifras son idénticas a la v6**, comprobado al regenerar el kit. Tabla «Qué cambia en la v7» en la página 21 |
| Evidencia | Dos filas: con Opus 5.6, pendiente; con Opus 5.5 (v6), 13 de 13 en sesión, no a ciegas |
| `ARCHITECTURE.md` | La decisión, con su condición de revisión: si Opus 5.6 no aprueba los 13 casos, se vuelve a Opus 5.5 |
| Flujo n8n | Solo la nota: sigue con Sonnet 5.5 y Haiku 5.5 |

## Ejecutar

Desde esta carpeta. Si `.venv` no existe: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r fuentes/requirements.txt`

| Qué | Comando | Costo |
|---|---|---|
| Comprobaciones sin modelo | `.venv/bin/python evaluar.py` | Ninguno |
| El cliente de sesión y el modelo | `.venv/bin/python fuentes/probar_sesion.py` | Ninguno |
| Comparación con la v6 | `.venv/bin/python fuentes/probar_notebook.py` | Ninguno |
| 41 comprobaciones de n8n | `node fuentes/probar_n8n.js` | Ninguno |
| Agente por capas en C#, 25 pruebas | `cd ../arquitectura/ejemplo && dotnet run --project Pruebas` | Ninguno; necesita .NET 10 |
| Evaluación en sesión | Con la sesión de Claude Code en Opus 5.6 (`/model claude-opus-5-6`): `.venv/bin/python evaluar.py --en-sesion`, y la sesión responde cada `evaluacion-en-sesion/NNNN-peticion.json` | Sin API; consumo de la sesión |
| Evaluación con Claude por API | `.venv/bin/python evaluar.py --con-claude` | Unos 2,35 USD supuestos (26 conversaciones); se detiene al llegar a 3 |

Credenciales para la API: `ant auth login`, o la variable `ANTHROPIC_API_KEY`.

## Regenerar documentos

Desde `fuentes/`, de uno en uno (Google Chrome y macOS):

```bash
../.venv/bin/python plan.py        # plan (dos pasadas para fijar las páginas de los anexos)
../.venv/bin/python resumen.py     # resumen ejecutivo
../.venv/bin/python cv.py          # CV
../.venv/bin/python kit.py && ../.venv/bin/python kit_calcular.py   # kit; borra lo escrito a mano en Kit-FDE-v7.xlsx
```

`kit_calcular.py` se corre una sola vez tras `kit.py`: si se repite, avisa «no insertado» porque las fórmulas ya tienen su valor.

## Antes de presentarlo

- [ ] Evaluar los 13 casos con Opus 5.6: en una sesión de Claude Code con ese modelo, o por API (a ciegas y con tokens medidos). Es la condición de revisión de la decisión del modelo.
- [ ] Decidir si el flujo n8n también pasa a Opus 5.6, y evaluarlo.
- [ ] Importar el flujo en n8n y probar los dos mensajes de su nota.
- [ ] Llevar al ejemplo en C# el presupuesto por conversación y el filtro de promesas (anexo Q.4).
- [ ] Confirmar plazos, cobro por fases y honorarios (anexo N).
- [ ] Confirmar en el CV la salida de TeamVenti y la grafía del apellido.
- [ ] Comprobar los precios del modelo el día de la propuesta.
