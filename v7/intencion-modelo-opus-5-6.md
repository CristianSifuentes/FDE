# Intención · El piloto pasa a Claude Opus 5.6

Plan estratégico FDE v7 · 30 de diciembre de 2026 · datos ficticios

Se escribe **antes** de cambiar código, como en la v6: intención, decisión y umbral primero; código, medición y evidencia después.

## Estación 1 · La petición, en palabras del decisor

> «Vamos a dejar toda la información para usar Claude Opus 5.6: actualiza TODO.»

Decisiones de Cristian Sifuentes, el 30/12/2026:

| Pregunta | Elegido | Descartado |
|---|---|---|
| ¿Dónde va el cambio? | **Una v7**; la v6 queda sellada con Opus 5.5 y su evidencia | Actualizar la v6 con una nota |
| ¿Qué entra en «todo»? | **El agente del notebook y los documentos**: kit, plan, resumen, `ARCHITECTURE.md` y README | También el flujo n8n, que sigue con Sonnet 5.5 y Haiku 5.5 y nunca se ha ejecutado en n8n |

Comprobado en la documentación oficial ([modelos](https://platform.claude.com/docs/en/about-claude/models/overview), [precios](https://platform.claude.com/docs/en/about-claude/pricing), 30/12/2026): Claude Opus 5.6 (`claude-opus-5-6`) cuesta 4 USD de entrada y 20 de salida por millón de tokens, 0,20 en lectura de caché. **Es el mismo precio que Opus 5.5.**

## Estación 4 · Tamaño justo: lo que cambia en las cifras

Nada. Con el mismo precio por token, el kit da las mismas cifras que en la v6: 2 160 frente a 433,50 USD al mes, 0,09 USD por conversación, 1,19 por caso, 25 % de ahorro, equilibrio en 15 % y el modelo ≈ 8 % del costo. Se comprueba al regenerar el kit, no se da por hecho.

## Estación 8 · El umbral y lo que queda pendiente

La puerta, sin cambios: **cero invariantes rotas y los 13 casos aprobados en todas las corridas**.

**Lo que no se puede hacer todavía.** La sesión de Claude Code que hace este cambio corre con **Opus 5.5**. Una evaluación en sesión hecha ahora mediría Opus 5.5 aunque el notebook dijera Opus 5.6, y la evidencia mentiría. Por eso:

1. La evaluación del piloto con Opus 5.6 queda **pendiente** hasta que la sesión cambie de modelo (`/model claude-opus-5-6`) o se evalúe por API.
2. La evidencia en sesión de la v6, hecha con Opus 5.5, se cita como lo que es: un resultado de **otro modelo**. Una evaluación hecha con uno no vale para el otro, como dice el `ARCHITECTURE.md` desde la v4.
3. El cliente de sesión escribe en cada petición el modelo que declara el notebook. Si una sesión con otro modelo respondiera, el archivo no lo detectaría solo: quien evalúa debe comprobar que el modelo de su sesión coincide.

## Pasos

1. Esta intención.
2. La v7 como copia de la v6, sin su evidencia (que es de Opus 5.5 y se queda en la v6).
3. La decisión en el `ARCHITECTURE.md`, con su condición de revisión.
4. El código: `claude-opus-5-6` en el notebook, con la prueba que falla antes del cambio.
5. Kit, plan, resumen y CV regenerados, con la tabla «Qué cambia en la v7».
6. La evaluación con Opus 5.6, cuando haya una sesión o una cuenta de API con ese modelo.

## Resultados

- **Código:** `MODELO = "claude-opus-5-6"`. `probar_sesion.py` falló antes del cambio (el modelo y la petición de sesión) y pasa después. El agente nulo suspende los 13 casos y el guionizado los aprueba en 39 corridas; la política decide igual que en la v6; n8n, 41 de 41.
- **Cifras:** idénticas a las de la v6, comprobado celda por celda al regenerar el kit (2 160 / 433,50 USD al mes, 0,09 por conversación, 1,19 por caso, 25 %, 15 %, ≈ 8 %).
- **Documentos:** plan de 53 páginas, con «Qué cambia en la v7» en la página 21; resumen de 2 páginas; sin enlaces rotos. «Opus 5.5» solo aparece en las tablas de cambios y en la evidencia de la v6.
- **Evaluación con Opus 5.6: pendiente**, por lo explicado en la estación 8.
