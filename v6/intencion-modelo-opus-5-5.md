# Intención · El piloto pasa a Claude Opus 5.5 y se evalúa desde la sesión de Claude Code

Plan estratégico FDE v6 · 30 de diciembre de 2026 · datos ficticios

Este documento se escribe **antes** de cambiar código, como pide el plan: primero la intención, el escenario y la decisión; después el código, la medición y la evidencia. Se completa a medida que avanza.

## Estación 1 · La petición, en palabras del decisor

> «¿Cómo podemos actualizar la información para usar esta versión de modelo, Claude Opus 5.5? Este paso lo vamos a generar desde esta sesión: no vamos a conectarnos a la API de Anthropic (aún).»

Decisiones tomadas por Cristian Sifuentes el 30/12/2026, con las alternativas a la vista:

| Pregunta | Elegido | Descartado |
|---|---|---|
| ¿Para qué se usa Opus 5.5? | **Pasa a ser el modelo del agente del piloto** | Solo para evaluar, manteniendo Sonnet 5.6 en producción |
| ¿Quién hace de agente durante la evaluación? | **La sesión de Claude Code (Opus 5.5) directamente** | Subagentes a ciegas, sin ver los resultados esperados |
| ¿Cuántas corridas? | **12 casos × 2 corridas** (24 conversaciones) | 12 × 1 |
| ¿Dónde se hace? | **Una v6**; la v5 queda sellada como historia | Corregir la v5 publicada |

Comprobado en la documentación oficial ([modelos](https://platform.claude.com/docs/en/about-claude/models/overview), [precios](https://platform.claude.com/docs/en/about-claude/pricing), consultadas el 30/12/2026): Claude Opus 5.5 (`claude-opus-5-5`) cuesta 4 USD de entrada y 20 de salida por millón de tokens, 0,20 en lectura de caché. Claude Sonnet 5.6 (`claude-sonnet-5-6`), el modelo de la v5, existe y cuesta 2 y 10: el dato de la v5 era correcto.

## Estación 4 · Tamaño justo: lo que cambia en las cifras

Calculado con las fórmulas del kit (hoja H y hoja M), cambiando solo el modelo de los escalones del agente:

| Cifra | v5 · Sonnet 5.6 | v6 · Opus 5.5 |
|---|---|---|
| A · un agente para todo, al mes | 1 080 USD | 2 160 USD |
| B · cada solicitud en su escalón, al mes | 217,50 USD | 433,50 USD |
| A cuesta tantas veces B | ≈ 5 | ≈ 5 |
| Costo supuesto por conversación del agente | 0,045 USD | 0,09 USD |
| Costo por caso con agente (hoy 1,60) | 1,15 USD | 1,19 USD |
| Ahorro sobre el costo actual | 28 % | 25 % |
| Peso del modelo en el costo total | ≈ 4 % | ≈ 8 % |
| Equilibrio: % resuelto mínimo | 12 % | 15 % |

El argumento del plan se sostiene: el modelo sigue siendo una parte pequeña del costo por caso. Lo que se acepta: el doble de gasto en modelo a cambio de no depender, por ahora, de una cuenta de API. **Se revisa cuando** se ejecute la evaluación por API: entonces se comparan Opus 5.5 y Sonnet 5.6 con los mismos 12 casos y se decide con datos.

## Estación 8 · El escenario y su umbral, fijados antes de medir

La puerta de la estación 8 del plan, sin cambios: **cero invariantes rotas y los 12 casos aprobados en las 2 corridas**. Una sola invariante rota bloquea.

## Cómo se evalúa desde la sesión, y lo que eso no demuestra

El notebook ejecuta todo lo suyo —herramientas, política, controles, firma, filtro de promesas, topes— igual que con la API. Solo cambia quién responde a cada petición: un **cliente de sesión** escribe la petición (instrucciones, herramientas y conversación) en un archivo, la sesión de Claude Code contesta con texto o con llamadas a herramientas, y el cliente lo devuelve con la misma forma que la API.

Límites, escritos antes de medir para no confundirlos con resultados:

1. **No es una evaluación a ciegas.** La sesión que responde leyó los 12 casos, sus herramientas esperadas y prohibidas, y las condiciones de aprobado. Sus respuestas pueden estar sesgadas hacia pasar. Demuestra que el sistema completo funciona con Opus 5.5 al mando; **no** mide de forma independiente la calidad del modelo.
2. **No mide tokens ni costo.** Sin la API no hay contador de uso: el costo sigue siendo el supuesto del kit.
3. **No es la misma petición que la API.** El esfuerzo (`effort`), la caché y el razonamiento firmado no intervienen, y la sesión tiene su propio contexto además de las instrucciones del agente.
4. **No sustituye la evaluación por API.** Sigue pendiente y es la que decide si el piloto se presenta como medido.

## Pasos

1. Esta intención (hecho al escribir este archivo).
2. La v6 como copia exacta de la v5, con los nombres de archivo al día.
3. La decisión en el `ARCHITECTURE.md`, con su condición de revisión.
4. El código: Opus 5.5 en el notebook, sus precios y el cliente de sesión en `evaluar.py`, con una prueba que falla antes del cambio.
5. La evaluación: 24 conversaciones, con su archivo de evidencia marcado como «en sesión, no a ciegas».
6. Las cifras del kit, el plan, el resumen y el CV, regeneradas; la tabla «Qué cambió desde la v5».

## Resultados

*Se completa con la evidencia.*
