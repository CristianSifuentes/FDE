# Vigencia del Curso de Context Engineering

Revisión del 29 de diciembre de 2026, contra la documentación de Claude y las fuentes citadas. Los archivos de `recursos/` se conservan sin modificar; la guía ya incorpora estas correcciones.

## Datos que cambiaron

| Clase | Dice el curso | Vigente |
|---|---|---|
| 9 | Opus 5: 5 / 25 USD por millón | Es el precio de Opus 5. El Opus actual, 5.6, cuesta 4 / 20 USD |
| 7 y 9 | Leer de caché cuesta 0,1 veces la entrada (0,50 USD) | 0,05 veces en Opus y Sonnet 5.6 (0,20 y 0,10 USD); 0,025 en Fable 5.2 |
| 9 | Superar cierto tamaño suele encarecer los tokens | No en Opus, Sonnet y Fable actuales; sí en Haiku 5.5 a partir de 100.000 tokens |
| 7 | Una fecha en las instrucciones rompe la caché | Sigue siendo cierto y, en modelos recientes, cambiarla a mitad de conversación puede además dar error 400 |
| 7 y 10 | La compactación automática no deja elegir qué se conserva | En la API sí se pueden dar instrucciones propias y ver el resumen (beta) |
| 13 | Ejemplos con Opus 4.8 y Sonnet 5 | Opus 5.6 y Sonnet 5.6 |

## Datos que conviene matizar

| Clase | Afirmación | Qué se encontró |
|---|---|---|
| 9 y 10 | Chroma: exactitud de más de 95 % a 60-70 % | No localicé esas cifras en el informe. Sí documenta deterioro con la longitud |
| 4 y 10 | 70-75 % en los extremos, 55-60 % en el centro | El efecto procede de un trabajo de 2023 con modelos de entonces; no verifiqué esas cifras. Chroma (2025) no vio variación notable por posición en su prueba |
| 9 y 11 | Falla con 46 herramientas, funciona con 19 | Prueba con un Llama 3.1 de 8.000 millones de parámetros, comprimido. No describe a Claude |
| 11 | Choque de instrucciones: caída del 39 % | Compara tareas dadas por partes con tareas completas; no mide una contradicción aislada |
| 3 | Jerarquía de cuatro niveles | No la encontré en la documentación de Claude consultada, que distingue operador, usuario y datos |
| 8 | La API añade una instrucción para revisar la memoria | Solo cuando se activa la herramienta de memoria |

## Sin verificar

- Clase 10: reducción del 90,9 % del ruido de memoria (arXiv, abril de 2026). El material no identifica el artículo. No lo cites sin localizarlo.

## Errores en los archivos

- Clase 12: el `.md` pide una tarea por mensaje y también detenerse cada diez. El PDF pide detenerse en cada tarea. Usa el PDF.
- Clases 1 y 2: el mismo archivo.
