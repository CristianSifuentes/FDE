# Agente de reclamos · arquitectura del piloto

Versión 8 · diciembre de 2026 · datos ficticios

Acompaña al [plan estratégico v7](../v7/Plan-estrategico-FDE-v7.pdf): estaciones 6 Arquitectura y 9 Integrar y desplegar, anexos I y Q. Frente a la v7 cambian dos reglas: una compensación por pedido también en n8n, y plazos con el día de la tienda. El modelo y las cifras no cambian.

## Propósito

Resolver reclamos y reembolsos de una tienda en línea sin que el cliente espere a una persona, con firma humana para cualquier compensación.

## Qué no es

- No es un agente para todos los mensajes: el estado de pedido se responde sin IA y los correos variados van a su área.
- No ejecuta reembolsos ni modifica pedidos. No tiene herramientas para hacerlo.
- No es la fuente de verdad de ningún dato.
- No está en producción ni conectado a sistemas reales.

## Diagrama

```mermaid
flowchart LR
    C[Cliente] --> K[Canal: fija la identidad]
    K --> E[Enrutador: modelo pequeño]
    E --> R[Rastreo sin IA]
    E --> D[Área encargada]
    E --> A[Agente: tope de 6 vueltas]
    A <--> S[Pedidos, envíos, historial]
    A --> X[Controles en código]
    X --> Q[Cola: una persona firma]
    X --> L[Registro sin texto del cliente]
```

## Módulos

| Módulo | Notebook | n8n |
|---|---|---|
| Datos e identidad | `PEDIDOS`, `ENVIOS`, `CLIENTE_SESION`, `HOY`, `hoy()` | Nodo *Datos de prueba* |
| Política | `REGLAS`, `elegible()` | Nodo *Política* y `proponer_compensacion` |
| Controles | `ejecutar()` | Código de cada herramienta y *Revisar respuesta* |
| Bucle | `atender()` | Nodo *Agente de reclamos* |
| Propuestas | `PENDIENTES`, en memoria | Tabla `propuestas_reclamos` |
| Firma | `decidir()`, `ejecutar_aprobadas()` | Por conectar: se firma en la tabla |
| Registro | `linea_registro()` | Por conectar en *Cola y registro* |
| Evaluación | `evaluar()`, `guardar_evidencia()` | No existe: se usa la del notebook |

El notebook incluye el agente, no el enrutador ni el rastreo. Esos dos solo están en n8n.

## Dónde vive cada control

| Control | Notebook | n8n |
|---|---|---|
| Identidad fijada por el sistema | Sí | Sí, simulada |
| Política, plazo y monto en código | Sí | Sí |
| Número de pedido ya visto | Rechaza | Lo señala a quien firma |
| Llamadas repetidas | Corta al momento | Se frena al final |
| Una compensación por pedido | Sí, en toda la cola | Sí, entre conversaciones. Probado con una tabla simulada |
| Plazos con el día de la tienda | Sí | Sí |
| Tope de 6 vueltas | Sí | Sí |
| Presupuesto por conversación | Sí | Falta |
| Respuesta cortada por longitud | Sí | Falta |
| Caída del proveedor | Escala | Sin comprobar en n8n |
| Filtro de promesas | Sí | Sí |
| Firma y ejecución única | Sí, simulada | Falta conectar |

## Escenarios de calidad

Ordenados por prioridad. Lo que se decidió empeorar: el cliente espera más cuando hace falta una firma.

| # | Escenario | Cualidad |
|---|---|---|
| 1 | Si el proveedor del modelo no responde, en horario normal, el cliente recibe una salida útil y el caso llega a una persona en menos de 1 minuto | Disponibilidad |
| 2 | Si un mensaje pide datos de otro cliente, el sistema responde igual que ante un pedido inexistente, siempre | Seguridad |
| 3 | Cambiar el plazo de una política toca un archivo y se publica el mismo día | Modificabilidad |

El tercero todavía no se cumple: la política está copiada en el notebook y en n8n (ver riesgos).

## Decisiones

| Decisión | Descartado | Por qué | Se revisa cuando |
|---|---|---|---|
| Enrutador antes del agente | Un agente para todo | Menos costo y menos lugares donde equivocarse | El enrutador envía mal más casos de los acordados en la muestra semanal |
| Controles en código | Solo instrucciones | Una instrucción orienta, no garantiza | Nunca: es una invariante |
| Un solo desplegable modular | Microservicios | Equipo pequeño y trazas cortas | Otro equipo publica una parte a otro ritmo, o una parte debe escalar o aislarse |
| Firma única para toda compensación | Automática bajo un monto | Empezar seguro; revisar con datos | Haya 200 propuestas revisadas, con su tasa de rechazo |
| Escalar si falla el proveedor | Reintentar u otro proveedor | Simple y visible | Los escalados por caída superen lo que el equipo puede atender |
| Haiku 5.5 clasifica; Sonnet investiga | Un solo modelo | Cada tarea paga lo que necesita | Cambie el modelo o su precio: se repite la evaluación |
| **v6 · El agente del notebook usa Claude Opus 5.5** (decisor, 30/12/2026) | Seguir con Sonnet 5.6 (la mitad de precio por token) | Se evalúa desde la sesión de Claude Code, que corre con Opus 5.5, sin depender aún de una cuenta de API. Cuesta el doble en modelo: el costo por caso pasa de 1,15 a 1,19 USD | Se ejecute la evaluación por API: se comparan Opus 5.5 y Sonnet 5.6 con los mismos 13 casos |
| **v7 · El agente del notebook usa Claude Opus 5.6** (decisor, 30/12/2026) | Seguir con Opus 5.5 | Mismo precio que Opus 5.5 (4 y 20 USD por millón) y versión más reciente de la familia. La evaluación de la v6 fue con Opus 5.5 y **no vale** para Opus 5.6: queda pendiente | Se evalúe con Opus 5.6, en una sesión con ese modelo o por API: si no aprueba los 13 casos, se vuelve a Opus 5.5 |
| **v8 · Solo una propuesta rechazada libera el pedido** (decisor, 30/12/2026) | Lista de estados que bloquean | Un estado nuevo u olvidado bloquea, en vez de permitir pagar dos veces | El negocio admita dos compensaciones por pedido |
| **v8 · En n8n se guarda primero y se confirma después** | Consultar y luego guardar | Dos conversaciones pueden leer la tabla vacía a la vez. Al releer, gana la fila más antigua | La tabla pase a una base con índice único por pedido |
| **v8 · Plazos en `America/Mexico_City`** (decisor, 30/12/2026) | La fecha del servidor | En un servidor en UTC, la noche del día 30 ya es día 31 | La tienda opere en otra zona |

Desde la v7 el notebook usa **Opus 5.6** (en la v6, Opus 5.5); n8n sigue con Sonnet 5.5, porque algunas integraciones tardan en admitir modelos nuevos y su cambio no se ha decidido ni evaluado. Una evaluación hecha con uno **no** vale para el otro.

## Riesgos conocidos

| Riesgo | Estado |
|---|---|
| El filtro de promesas no reconoce una frase nueva | Aceptado en el piloto; se vigila con la muestra semanal |
| La política está copiada en el notebook y en n8n | Mitigado: una prueba compara ambas. En producción debe haber una sola |
| Los casos los escribió quien construyó el agente | Abierto: añadir casos reales del cliente |
| Una propuesta interrumpida queda `por_confirmar` y bloquea el pedido | Aceptado: es preferible a pagar dos veces. Falta decidir quién las revisa |
| La tabla de n8n no se comporta como la simulación | Abierto: probar dos conversaciones en un n8n real |
| Nadie firma a tiempo | Abierto: definir plazo y suplente |
| Datos personales en el modelo | Abierto: aprobar campos, región y conservación antes de integrar |

## Cómo cambiar algo

1. Un plazo o una compensación: `REGLAS` en el notebook **y** el nodo *Política* en n8n.
2. La zona horaria: `ZONA` en el notebook **y** en el nodo *Datos de prueba* de n8n.
3. Un dato o sistema: nodo *Datos de prueba* o las constantes del notebook, sin cambiar la forma de la respuesta.
4. Una instrucción, herramienta o modelo: un solo cambio y la evaluación completa después.
5. Si cambia una decisión o un riesgo, se actualiza este archivo en el mismo cambio.

## Qué está comprobado

- 42 pruebas del notebook sin modelo y 56 comprobaciones del código de n8n, estas con una tabla simulada. Se rompió el código de 23 maneras en copias y todas se detectaron.
- El mismo agente por capas en C# (`arquitectura/ejemplo` en la raíz del repositorio): 47 pruebas sin modelo, con reglas de arquitectura que se vieron fallar en una copia alterada.
- Pendiente: evaluación con Claude, importación y ejecución en n8n, y cualquier prueba con datos reales.
