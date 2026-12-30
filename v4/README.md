# Plan FDE · versión 4

Diciembre de 2026. Versión vigente. El recorrido de la v2, con su formato y sus enlaces; los datos corregidos de la v3; lo que la v3 añadió, convertido en los anexos M a P; y todos los materiales en esta carpeta. La v2 (carpeta principal) y la v3 (`v3/`) quedan sin cambios, como historia.

## Qué enviar a una empresa

| Momento | Archivo |
|---|---|
| Primer contacto | [Resumen ejecutivo](Resumen-ejecutivo-FDE-v4.pdf), 2 páginas |
| Reunión o propuesta | [Plan estratégico](Plan-estrategico-FDE-v4.pdf), 48 páginas: diez estaciones, kit y anexos A–P |
| Revisión técnica | [Arquitectura](ARCHITECTURE.md), [notebook](agente-reclamos-piloto-v4.ipynb) y [flujo n8n](posventa-agente-reclamos-v4.n8n.json) |
| Trabajo con el cliente | [Kit en Excel](Kit-FDE-v4.xlsx): 19 hojas; cada anexo del plan lleva la letra de su hoja |
| Perfil profesional | [CV en inglés](Cristian_Sifuentes_CV-v4.pdf) |

`fuentes/` tiene los scripts que generan los PDF y el kit, y las pruebas. No hace falta enviarlos.

## Qué cambió frente a la v3

| Archivo | Cambio |
|---|---|
| Plan y resumen | Nuevos, con el formato de la v2. La lista completa de cambios frente a la v2 está en el plan, página 21 |
| Kit | El índice dice la estación y el anexo de cada hoja. Las hojas no cambian; 185 fórmulas calculan sin errores |
| Notebook | Solo la presentación: estaciones 7 y 8, anexos J y P. Comprobado: 0 decisiones distintas de la v3 en 28.800 combinaciones |
| Flujo n8n | Solo el nombre y la nota «Léeme». Comprobado: nodos y conexiones idénticos a la v3 |
| ARCHITECTURE.md | «Versión 4» y a qué estaciones y anexo pertenece. El diseño no cambia |
| CV | Regenerado sin cambios de contenido |

## Ejecutar el piloto

Desde esta carpeta. Si `.venv` no existe: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r fuentes/requirements.txt`

| Qué | Comando | Costo |
|---|---|---|
| Comprobaciones sin modelo | `.venv/bin/python evaluar.py` | Ninguno |
| Comparación con la v3 | `.venv/bin/python fuentes/probar_notebook.py` | Ninguno |
| 41 comprobaciones de n8n | `node fuentes/probar_n8n.js` | Ninguno |
| Evaluación con Claude | `.venv/bin/python evaluar.py --con-claude` | Unos 1,10 USD supuestos; se detiene al llegar a 3 |

Credenciales: `ant auth login`, o la variable `ANTHROPIC_API_KEY`.

## Regenerar documentos

Desde `fuentes/`, de uno en uno (Google Chrome y macOS):

```bash
../.venv/bin/python plan.py        # plan (dos pasadas para fijar las páginas de los anexos)
../.venv/bin/python resumen.py     # resumen ejecutivo
../.venv/bin/python cv.py          # CV
../.venv/bin/python kit.py && ../.venv/bin/python kit_calcular.py   # kit; borra lo escrito a mano en Kit-FDE-v4.xlsx
```

`kit_calcular.py` se corre una sola vez tras `kit.py`: si se repite, avisa «no insertado» porque las fórmulas ya tienen su valor.

## Antes de presentarlo

- [ ] Ejecutar la evaluación con Claude y copiar `evidencia-piloto.json` a la página 21, las estaciones 7 y 8 y el anexo P.
- [ ] Importar el flujo en n8n y probar los dos mensajes de su nota.
- [ ] Confirmar plazos, cobro por fases y honorarios (anexo N).
- [ ] Confirmar en el CV la salida de TeamVenti y la grafía del apellido.
- [ ] Comprobar los precios del modelo el día de la propuesta.
