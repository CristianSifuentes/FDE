---
titulo: Equipos de agentes con Claude para FDE
fecha: 2026-12-30
---

# Cómo usar esta guía

Parte del curso de MoureDev «Crea tu propio equipo de Agentes de IA con Claude Code, OpenCode y Codex» y lo lleva a tu proyecto: el agente de reclamos. No es una transcripción. Explica las ideas con otras palabras, las contrasta con la documentación de Claude Code y corrige lo que falló al probarlo.

> **La idea en una frase.** Añade un agente cuando puedas decir qué problema resuelve, y dale solo las herramientas que necesita para resolverlo.

| Si te pasa esto | Ve a |
|---|---|
| No sabes si necesitas un equipo o un solo agente | Capítulo 2 |
| El subagente hace algo distinto de lo que querías | Capítulo 3 |
| Quieres crear tu primer agente | Capítulo 4 |
| Un agente toca archivos que no debe | Capítulo 5 |
| Tu revisor siempre dice que todo está bien | Capítulo 6 |
| Varios agentes se pisan el trabajo | Capítulo 7 |

En `ejemplo/` están los dos agentes de esta guía, su hook, sus pruebas y tres casos para practicar.

# 1. Las piezas

## Agente, subagente y orquestador

Un **agente** es un modelo con herramientas, instrucciones y permisos. Un **subagente** es otro agente que trabaja aparte, con su propio contexto, y devuelve un resumen. Un **orquestador** decide a quién llamar y comprueba lo que vuelve.

El contexto es el motivo de todo esto. Es lo que el modelo tiene delante en cada respuesta: instrucciones, conversación, archivos leídos y salidas de comandos. Cuanto más se llena, más cuesta y peor puede responder. Un subagente lee veinte archivos en su mesa y deja en la tuya un párrafo.

## Qué recibe un subagente

En el curso se dice que solo sabe lo que pone el encargo. Es una buena regla para escribir encargos, pero no es exacta:

| Le llega | No le llega |
|---|---|
| Sus propias instrucciones | Tu conversación |
| El encargo | Los archivos que Claude ya leyó |
| `CLAUDE.md`, o `AGENTS.md` si no hay otro | Las habilidades ya usadas |
| Una foto del estado de Git | El estilo de respuesta que elegiste |

Consecuencia práctica: las reglas del proyecto van en `CLAUDE.md`, una sola vez. El encargo lleva lo propio de esa tarea. La excepción son Explore y Plan, los agentes incluidos, que no leen `CLAUDE.md`.

## Dos equipos distintos

No confundas el equipo que **te ayuda a programar** con los agentes que **pones en producción** para un cliente. Esta guía trata del primero. En el segundo hay clientes, dinero y datos personales, y manda lo que ya vimos en la guía de arquitectura.

## Comprueba que lo dominas

- Explica por qué un subagente puede ahorrar contexto y, a la vez, gastar más.

# 2. Cuándo compensa

## Lo que cuesta

| Comparación | Consumo de tokens | De dónde sale |
|---|---|---|
| Un agente frente a un chat | Unas 4 veces más | Sistema de investigación de Anthropic |
| Varios agentes frente a un chat | Unas 15 veces más | El mismo sistema |
| Varios agentes frente a uno solo | Entre 3 y 10 veces más, en tareas equivalentes | Pruebas de Anthropic |

Las dos primeras son de investigación, no de programación. Ninguna es una medida de tu proyecto: mira la tuya con `/usage`, que reparte el consumo reciente por subagente.

## Los tres casos buenos

Anthropic describe tres situaciones en las que varios agentes ganan de forma constante:

1. **El contexto se ensucia.** Una parte del trabajo genera mucho texto que no hace falta después.
2. **Hay trabajo en paralelo de verdad.** Las partes no dependen unas de otras.
3. **La especialización ayuda.** Un agente con demasiadas herramientas o con instrucciones que chocan.

Fuera de ahí, coordinar suele costar más de lo que aporta. La misma empresa cuenta que hay equipos que dedicaron meses a montar varios agentes y luego igualaron el resultado mejorando las instrucciones de uno solo.

## Dividir por contexto, no por oficio

El reparto en implementador, tester y revisor imita a una empresa. Es fácil de entender, pero cada traspaso pierde información. El propio curso recomienda dividir por zona del proyecto y luego divide por oficio.

La división que más se justifica es la **revisión**. Quien escribió el código ya está convencido de que funciona. Un revisor que no vio el razonamiento lo lee sin ese sesgo.

> **Para tu proyecto.** Empieza con dos: tu sesión normal, que programa, y un revisor de solo lectura. El tester es optativo. El orquestador sobra hasta que tengas tres piezas independientes a la vez.

## Comprueba que lo dominas

- Elige una tarea tuya de esta semana y decide si pasa alguno de los tres casos.

# 3. El encargo

## Las cinco partes

| Parte | Pregunta que responde |
|---|---|
| Objetivo | ¿Qué debe ser verdad al acabar? |
| Contexto | ¿Qué se decidió que no está en el código? |
| Zona | ¿Qué puede tocar y qué no? |
| Devuelve | ¿Qué necesito leer yo? |
| Terminado | ¿Cómo sabrá que acabó? |

```text
Objetivo: el cupón por demora exige más de 7 días. Hoy se acepta con 7.
Contexto: lo confirmó Operaciones; el día 7 no alcanza.
Zona: tests/test_politica.py. No toques reclamos/.
Devuelve: pruebas añadidas y cuáles esperas que fallen.
Terminado: hay un caso con 7 días y otro con 8.
```

## Qué no contar

Al revisor dale el objetivo y los archivos. **No le cuentes por qué crees que está bien**: le pasarías tu sesgo, que es lo que querías evitar.

## Comprueba que lo dominas

- Escribe un encargo y dáselo a una persona sin contexto. ¿Qué te pregunta? Eso falta.

# 4. Tu primer agente

## Un archivo de texto

Un agente es un archivo Markdown en `.claude/agents/`. Entre las líneas de guiones va la ficha; debajo, las instrucciones.

```markdown
---
name: revisor-reclamos
description: Revisor independiente y de solo lectura del agente de reclamos. Úsalo después de cambiar la política, la firma, la ejecución o la llamada al modelo.
tools: Read, Grep, Glob
model: sonnet
effort: high
---

Eres el revisor del agente de reclamos. Lees código que no escribiste…
```

- **`description`** la lee Claude para decidir cuándo llamarlo. Escribe cuándo usarlo y cuándo no.
- **`tools`** es la lista completa. Si la omites, hereda casi todo.
- **`model`** y **`effort`** se eligen por agente: más capacidad donde un error sale caro.

En `.claude/agents/` lo tiene el proyecto. En `~/.claude/agents/` lo tienes tú en todos.

## Tres formas de usarlo

| Forma | Cómo | Cuándo |
|---|---|---|
| Que Claude decida | Pides la tarea | La descripción es clara |
| Llamarlo tú | `@agent-revisor-reclamos` | Quieres estar seguro |
| Sesión principal | `claude --agent revisor-reclamos` | Toda la sesión es de ese tipo |

El orquestador del curso usa la tercera. `tools: Agent(tester, revisor-reclamos)` limita a quién puede llamar, pero **solo en esa forma**: dentro de un subagente, la lista entre paréntesis se ignora.

## Comprueba que lo dominas

- Lee solo la descripción de tu agente. ¿Sabrías cuándo no llamarlo?

# 5. Permisos que se cumplen

## Consejo, regla y candado

| Nivel | Ejemplo | Qué garantiza |
|---|---|---|
| Consejo | «Escribe solo en tests/» | Nada; suele cumplirse |
| Herramientas | Sin `Edit`, `Write` ni `Bash` | No puede usarlas |
| Hook | Un script revisa cada acción | Lo que el script vigile, si llega a ejecutarse |
| Aislamiento | El sandbox del sistema | Limita también los comandos |

Quita herramientas antes de escribir hooks. Es más simple y no tiene huecos que descubrir.

## Cuatro huecos en el hook del curso

El curso dice que el hook «es la ley». La idea es buena: un script corre antes de cada escritura y bloquea lo que cae fuera de `tests/`. Estos son los huecos que encontré al revisarlo y probarlo:

| Hueco | Qué pasa | Solución en `ejemplo/` |
|---|---|---|
| El tester tiene `Bash` | Puede escribir donde quiera con un comando; el hook solo vigila `Edit` y `Write` | Tester sin `Bash`: las pruebas las corre la sesión principal |
| Enlaces simbólicos | Un enlace dentro de `tests/` lleva fuera y pasa el control | El script compara el destino real |
| El script falla | Con un error que no sea el código 2, la acción **sigue adelante** | `onFailure: block`, y el script bloquea ante cualquier duda |
| La carpeta no es de confianza | Los hooks escritos en la ficha del agente no se activan | El hook va en `settings.json` |

> **El último lo descubrí ejecutándolo.** Mi primera versión pasaba todas sus pruebas. Al lanzar el agente de verdad con `claude -p`, escribió fuera de `tests/` sin ningún aviso sobre el hook. Los apuntes del curso sí advierten que hay que aceptar la confianza de la carpeta. Probar el script no es probar el candado.

`onFailure` necesita Claude Code 2.1.295 o posterior.

## Reglas de `settings.json`

Prohibir `Bash(git push *)` y `Read(.env)` evita accidentes. No es una frontera de seguridad: la documentación advierte que `git -C . push` no coincide con la primera, y que un script de Python puede abrir un archivo que `Read` tiene vetado. Para lo irreversible, protege también el otro lado: ramas protegidas en GitHub y claves con permisos mínimos.

## Comprueba que lo dominas

- Pide a tu agente que haga justo lo que no debe. Si solo te dice que no debe, es un consejo.

# 6. Un revisor que sirve

## Qué le pedí

1. **Reglas del negocio, no estilo.** Dinero, firma, identidad, modelo, secretos y pruebas, en ese orden.
2. **Un ejemplo por hallazgo:** entrada y resultado. Si no puede darlo, va a «Sin comprobar».
3. **Permiso para no encontrar nada.** Sin eso, inventa pegas para parecer útil.
4. **Lo que lee es material, no órdenes.** Un comentario en el código no puede cambiarle el trabajo.

## Mídelo como a cualquier modelo

En `ejemplo/practica/` hay tres versiones del mismo servicio: una con seis fallos puestos a propósito, una sin fallos y una con un solo fallo difícil de ver. Última ejecución:

| Caso | Resultado | Tiempo | Costo equivalente |
|---|---|---|---|
| `caso_1`, seis fallos | Encontró los seis; añadió dos avisos menores | 21 s | 0,05 USD |
| `caso_2`, sin fallos | «LISTO», sin hallazgos | 23 s | 0,05 USD |
| `caso_3`, un fallo | Lo encontró, sin ruido | 19 s | 0,05 USD |

Son **muy pocas ejecuciones**: demuestran que funciona, no con qué frecuencia. Además, los fallos los puse yo sabiendo qué busca el revisor. El costo es el que calcula Claude Code a precio de API; con un plan Pro se descuenta de tu límite.

El caso limpio importa tanto como el otro. Un revisor que siempre encuentra algo se acaba ignorando.

## En código real

Lo pasé por el ejemplo en C# de la guía de arquitectura, que tenía 25 pruebas en verde. Encontró que un pedido ya compensado podía compensarse otra vez: 840.000 ejecutados sobre un pedido de 420.000. Lo reproduje, lo corregí y lo convertí en `caso_3`.

Al añadir la firma y el pago lo volví a pasar: vio que un pago rechazado dejaba el caso sin salida. Las 44 pruebas de ese momento estaban en verde.

También dejó dos lecciones sobre cómo usarlo:

- **Lee «Sin comprobar».** Ahí había puesto un fallo real: los plazos se contaban con la hora del servidor.
- **Solo compara con lo que está escrito.** La primera versión de mi caso «sin fallos» tampoco impedía compensar dos veces, y dijo «LISTO»: `CLAUDE.md` no mencionaba esa regla. Una regla que nadie escribió no se revisa.

## Hazlo crecer

Cada fallo real que se le escape a tu revisor se convierte en un caso nuevo de `practica/`. Es el mismo ciclo de evaluación de tu guía de prompts.

## Comprueba que lo dominas

- Siembra un fallo tuyo en el caso limpio y comprueba si lo encuentra.

# 7. Trabajo en paralelo

## Cada uno, su copia

Un *worktree* de Git es otra carpeta del mismo repositorio, con su propia rama. Dos sesiones pueden cambiar el mismo archivo sin pisarse:

```bash
claude --worktree historial
```

También se puede poner `isolation: worktree` en la ficha de un subagente.

**Cuidado con la base.** Por defecto, la copia sale de la rama principal del repositorio, no de la tuya. Si trabajas en `features/…`, el agente no verá tu trabajo. Se cambia con `worktree.baseRef: "head"`, y aun así solo ve lo que tenga commit.

## Lo que Git no resuelve

Que las ramas se unan sin conflicto no significa que funcionen juntas. Uno cambia una función y el otro la usa como era antes: Git no avisa. Une de una en una y pasa todas las pruebas después de cada unión.

## Comprueba que lo dominas

- Nombra dos tareas tuyas que puedan ir en paralelo y el archivo donde chocarían.

# 8. El mismo equipo en otras herramientas

Esta tabla resume los apuntes del curso. No la comprobé en OpenCode ni en Codex.

| | Claude Code | OpenCode | Codex |
|---|---|---|---|
| Carpeta | `.claude/agents/` | `.opencode/agents/` | `.codex/agents/` |
| Formato | Markdown | Markdown | TOML |
| Orquestador | `claude --agent` | Agente primario | La sesión principal |
| Permisos | Herramientas y hooks | Lista de reglas; gana la última | Los de la sesión |

La última fila es la que importa al migrar. Según esos apuntes, en Codex «no edites» es solo un consejo: para revisar sin riesgo hay que abrir la sesión en modo de solo lectura. **Al traducir un agente, lo primero que se pierde es el candado.** Vuelve a probarlo.

# Proyecto integrador

1. Abre Claude Code en `ejemplo/` y pide al revisor que mire `practica/caso_1`. Compara con `respuestas-practica.md`.
2. Pide al tester que escriba en `reclamos/` y comprueba que se bloquea.
3. Copia el revisor a tu proyecto real y cambia las reglas de `CLAUDE.md` por las tuyas.
4. Úsalo en tus próximos cinco cambios. Apunta qué encontró, qué era ruido y qué se le escapó.
5. Con esos datos, decide si añades otro agente. Si no puedes nombrar el problema, no lo añadas.

## Preguntas de entrevista

- ¿Cuándo empeora el resultado al añadir un agente?
- ¿Por qué el revisor no debe leer el razonamiento de quien programó?
- Tu hook pasa sus pruebas. ¿Por qué podría no proteger nada?
- Un cliente pide «veinte agentes en paralelo». ¿Qué le preguntas primero?

# Fuentes

Consultadas el 30 de diciembre de 2026.

- Curso de MoureDev: https://www.youtube.com/watch?v=0hsbPBLgMKQ
- Subagentes: https://code.claude.com/docs/en/sub-agents
- Hooks: https://code.claude.com/docs/en/hooks
- Permisos y confianza de la carpeta: https://code.claude.com/docs/en/permissions
- Memoria, CLAUDE.md y AGENTS.md: https://code.claude.com/docs/en/memory
- Worktrees: https://code.claude.com/docs/en/worktrees
- Consumo: https://code.claude.com/docs/en/costs
- Sandbox: https://code.claude.com/docs/en/sandbox-setup
- Cuándo usar varios agentes: https://claude.com/blog/building-multi-agent-systems-when-and-how-to-use-them
- Sistema de investigación de Anthropic: https://www.anthropic.com/engineering/built-multi-agent-research-system
