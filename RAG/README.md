# RAG con Claude

| Archivo | Para qué |
|---|---|
| `guia-rag-claude.pdf` | Leer y estudiar |
| `guia-rag-claude.md` | Dar de contexto a Claude; mismo contenido |
| `vigencia.md` | Qué cambió desde el curso y qué falla en su código |
| `instrucciones-proyecto-claude.md` | Instrucciones para un proyecto de Claude |
| `ejemplo/` | RAG mínimo con 22 preguntas y 17 pruebas |
| `recursos/` | Material original del curso |
| `enlaces.md` | Origen de cada recurso |

## Ejecutar el ejemplo

```bash
cd ejemplo
python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python probar.py                     # pruebas, sin costo
.venv/bin/python rag.py                        # mide la búsqueda, sin costo
.venv/bin/python rag.py --buscar "hearing aids Health Plus"
.venv/bin/python rag.py --preguntar "¿Qué cubre PerksPlus?" --agente   # usa Claude: tiene costo
```

El último necesita `ant auth login` o `ANTHROPIC_API_KEY`. CLI `ant`: https://platform.claude.com/docs/en/cli-sdks-libraries/cli/quickstart

## Estado

- **Medido:** la búsqueda por palabras, el tamaño de los fragmentos y las preguntas en español.
- **Probado con respuestas simuladas:** citas, permisos, agente y tope de vueltas.
- **Sin ejecutar:** Claude, Azure y embeddings.
- **Sin leer:** el contenido de las clases de Platzi, por la verificación de seguridad del sitio.
