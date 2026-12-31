# Vigencia del Curso de RAG

Revisión del 30 de diciembre de 2026. El curso es de julio de 2025. Revisé el temario y el código del repositorio; **no pude leer el contenido de las clases**. Los archivos de `recursos/` se conservan sin modificar; la guía ya incorpora estas correcciones.

## Datos que cambiaron

| Dónde | En el curso | Vigente |
|---|---|---|
| Temario y notebooks | Azure AI Search | Se llama Foundry IQ desde noviembre de 2026. Código, direcciones y paquetes siguen igual |
| `clase7/deploy.sh` | gpt-4o 2024-11-20 | Heredado; se retira el 14 de abril de 2027 |
| `clase9/libro1.ipynb` | text-embedding-ada-002 | Disponible; se retira el 9 de febrero de 2028. Para un proyecto nuevo, compara modelos vigentes |
| `clase14`, `clase15` | `azure-search-documents` 11.6.0b9 y 11.6.0b8 | Versiones beta. Comprueba la estable antes de usarlas |
| LangGraph, `rag.py` | claude-3-5-sonnet-20240620 | Retirado el 28 de octubre de 2025. Anthropic recomienda Sonnet 5.5; el Sonnet actual es 5.6 |
| `libro1.ipynb` | `temperature=0.7` | Con Claude Sonnet 5.6, un valor distinto del predeterminado da error 400 |

## Fallos en el código

| Archivo | Qué ocurre | Corrección |
|---|---|---|
| `clase9/libro1.ipynb` | Recorre los resultados dos veces, pero el iterador se agota en la primera: el modelo recibe el contexto vacío. Deducido del código, no ejecutado en Azure | `list(...)` al guardar los resultados |
| `clase7/deploy.sh` | Permite acceso público a blobs, muestra claves, no se detiene ante errores y no despliega los embeddings | Capítulo 5 de la guía |
| Los tres notebooks | Las claves van escritas en una celda | Variables de entorno o identidad administrada |
| `clase15/libro3.ipynb` | Compara índices por tamaño, no por aciertos | Capítulo 9 |

## En los documentos de práctica

Los PDF son ficticios y se contradicen en deducibles, gasto máximo, plazos de apelación y cobertura fuera de la red. El capítulo 13 da las páginas. En `Benefit_Options.pdf`, la tabla de costos no aparece al extraer el texto.

## Sin verificar

- Lo que dice el profesor en las 22 clases y en la clase 8 de LangGraph.
- Las clases 11 y 15 del Reto AI-Native.
- El código de Azure, Voyage AI y Claude: no se ejecutó contra los servicios.
