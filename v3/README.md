# Plan FDE · versión 3

Diciembre de 2026. Los archivos anteriores siguen en la carpeta principal, sin cambios.

## Qué enviar a una empresa

| Momento | Archivo |
|---|---|
| Primer contacto | [Resumen ejecutivo](Resumen-ejecutivo-FDE-v3.pdf), 2 páginas |
| Reunión o propuesta | [Plan estratégico](Plan-estrategico-FDE-v3.pdf) |
| Revisión técnica | [Arquitectura](ARCHITECTURE.md), [notebook](agente-reclamos-piloto-v3.ipynb) y [flujo n8n](posventa-agente-reclamos-v3.n8n.json) |
| Trabajo con el cliente | [Kit en Excel](Kit-FDE-v3.xlsx) |
| Perfil profesional | [CV en inglés](Cristian_Sifuentes_CV-v3.pdf) |

Los scripts que generan los PDF y el kit, y las pruebas de n8n, están en `fuentes/`. No hace falta enviarlos.

## Qué cambió y por qué

| En la v2 | En la v3 |
|---|---|
| 43 páginas sin resumen | Una página para decidir, nueve secciones para dirección y el método aparte |
| Citaba resultados del piloto sin evidencia guardada: casos aprobados y unos 5.800 tokens | Se retiraron. Hay una tabla de comprobado, estimado y pendiente |
| Precios de ejemplo | Precios vigentes y supuestos a la vista |
| El argumento era el ahorro en tokens | Costo por caso atendido, sensibilidad y punto de equilibrio |
| 8 casos y 4 invariantes en el plan; 10 y 5 en el notebook | 12 casos y 5 invariantes en todos los archivos |
| «14 días en aduana» en el plan; 10 en los datos | 10 días, calculados por el código |
| Citaba un ARCHITECTURE.md que no estaba | Incluido |
| Presupuesto por conversación y firma solo descritos | Construidos y probados en el notebook |
| Sin plazos, responsabilidades ni despliegue gradual | Seis fases con puertas, responsables y cuatro escalones |
| Sin plan de operación | Controles, dueños e interruptor de apagado |
| CV con texto oculto repetido y dos fechas para el último empleo | Una sola capa de texto y una sola fecha |

## Ejecutar el piloto

Desde esta carpeta. Si `.venv` no existe, créalo primero:

```bash
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

| Qué | Comando | Costo |
|---|---|---|
| Comprobaciones sin modelo | `.venv/bin/python evaluar.py` | Ninguno |
| Evaluación con Claude | `.venv/bin/python evaluar.py --con-claude` | Unos 1,10 USD supuestos; se detiene al llegar a 3 |
| Abrir el notebook | `.venv/bin/jupyter lab agente-reclamos-piloto-v3.ipynb` | Solo a partir de la vía 5 |

Credenciales: `ant auth login`, o la variable `ANTHROPIC_API_KEY`. La CLI `ant`: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart

## Antes de presentarlo

- [ ] Ejecutar la evaluación con Claude y actualizar «Qué está demostrado hoy» con `evidencia-piloto.json`.
- [ ] Importar el flujo en n8n y probar los dos mensajes de la nota.
- [ ] Confirmar plazos, contratación por fases y honorarios: son una propuesta de partida.
- [ ] Confirmar en el CV la fecha de salida de TeamVenti (noviembre de 2026).
- [ ] Comprobar los precios del modelo el día de la propuesta.
