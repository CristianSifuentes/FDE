# Equipos de agentes con Claude

| Archivo | Para qué |
|---|---|
| `guia-equipos-agentes-claude.pdf` | Leer y estudiar |
| `guia-equipos-agentes-claude.md` | Dar de contexto a Claude; mismo contenido |
| `ejemplo/` | Revisor, tester, hook, pruebas y tres casos de práctica |
| `respuestas-practica.md` | Solución de los casos |
| `vigencia.md` | Qué se leyó, qué se ejecutó y qué no |
| `enlaces.md` | Origen de cada recurso |

## Probarlo

Necesita Claude Code 2.1.295 o posterior y Python 3.11 o posterior. Las pruebas no gastan tu plan:

```bash
cd ejemplo && python3 -m unittest
```

El revisor sí gasta un poco. Desde esta carpeta:

```bash
cd ejemplo && claude --agent revisor-reclamos "Objetivo: servicio que propone, aprueba y ejecuta compensaciones. Archivos cambiados: practica/caso_1/. Revísalos."
```

## Llevarlo a tu proyecto

1. Copia `ejemplo/.claude/agents/revisor-reclamos.md` a `.claude/agents/` en la raíz del proyecto.
2. Pon tu política y tus reglas en el `CLAUDE.md` del proyecto: el revisor compara contra ellas.
3. Si quieres el tester, copia también el hook y el bloque `hooks` de `settings.json`. Si ya tienes un `settings.json`, une los dos; no lo sustituyas.
4. Pídele al tester que escriba fuera de `tests/` y comprueba que se bloquea.
