# Vigencia y cobertura

Fecha: 30 de diciembre de 2026. Probado con Claude Code 2.1.332.

## Qué se leyó

- **Video:** la transcripción completa (1 h 58 min, 16 capítulos). Parece automática y confunde nombres. La imagen no se vio.
- **Apuntes:** el PDF de 19 páginas y las configuraciones de Claude Code. De OpenCode y Codex, los archivos generales y un agente de cada uno.
- **Documentación de Claude Code:** los apartados de subagentes, hooks, permisos, memoria, worktrees y consumo que cita la guía.

## Diferencias con el curso

| En el curso | Aquí |
|---|---|
| El subagente solo sabe lo que dice el encargo | También recibe `CLAUDE.md` y el estado de Git |
| El hook «es la ley» | Tenía huecos: ver el capítulo 5 |
| Cuatro agentes | Dos para empezar, y un tester optativo |
| Un agente y 15 veces más tokens | Se añade la comparación con un solo agente: de 3 a 10 |

## Ejecutado

| Prueba | Resultado |
|---|---|
| Hook del curso, con un enlace simbólico | Deja pasar la escritura |
| Pruebas de las dos ramas del curso | 76 y 61 en verde |
| Pruebas de `ejemplo/` | 10 en verde |
| Revisor con seis fallos, dos versiones del caso | Los seis, las dos veces |
| Revisor sin fallos, dos versiones del caso | Ningún hallazgo. **La primera versión sí tenía un hueco**, que `CLAUDE.md` no mencionaba |
| Revisor con un solo fallo | Encontrado. Hubo una ejecución previa que se descartó: una prueba con un nombre revelador le daba la pista |
| Revisor sobre `../arquitectura/ejemplo` | Un fallo grave y otros menores, reproducidos y corregidos. Después, «LISTO» |
| Revisor sobre la firma y el pago añadidos | Un caso sin salida y uno menor, corregidos. Después, «LISTO» |
| Tester con el hook en su ficha, carpeta sin confianza | **Escribió fuera de `tests/`** |
| Tester con el hook en `settings.json`, directo y delegado | Bloqueado en los dos casos |
| Sesión principal con ese hook | Escribe con normalidad |
| Hook sin su script | Se bloquean las escrituras |

Se ejecutó con `claude -p` en una copia temporal. El revisor usó `claude-sonnet-5-5` y el tester `claude-haiku-5-5`, que es lo que esa versión de Claude Code eligió para `sonnet` y `haiku`.

## Sin comprobar

- Que un comando de `Bash` del tester del curso escriba fuera: se deduce de su configuración y de la documentación; no se ejecutó ese agente.
- Una sesión interactiva, Windows, OpenCode y Codex.
- El orquestador del curso y los worktrees.
- El revisor sobre el cuaderno y el flujo de n8n.

## Revisar cuando

Cambie la versión de Claude Code, el modelo que hay detrás de `sonnet` o las reglas de confianza de las carpetas.
