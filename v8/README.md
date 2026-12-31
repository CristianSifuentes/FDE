# Plan FDE · versión 8

Diciembre de 2026. Corrige dos reglas en el notebook y en el flujo de n8n. El recorrido, los anexos, el modelo y las cifras son los de la [v7](../v7/README.md), que se conserva sin cambios.

## Qué enviar a una empresa

| Momento | Archivo |
|---|---|
| Primer contacto | [Resumen ejecutivo](Resumen-ejecutivo-FDE-v8.pdf), 2 páginas |
| Reunión o propuesta | [Plan estratégico](Plan-estrategico-FDE-v8.pdf), 53 páginas: diez estaciones, kit y anexos A–Q |
| Revisión técnica | [Arquitectura](ARCHITECTURE.md), [notebook](agente-reclamos-piloto-v8.ipynb), [flujo n8n](posventa-agente-reclamos-v8.n8n.json) y el [agente por capas en C#](../arquitectura/ejemplo) |
| Trabajo con el cliente | [Kit en Excel](Kit-FDE-v8.xlsx), 20 hojas |
| Perfil profesional | [CV en inglés](Cristian_Sifuentes_CV-v8.pdf) |

En estos documentos cambian el nombre de la versión, los recuentos de pruebas y lo que dicen del flujo n8n y del ejemplo en C#. La tabla «Qué cambia en la v8» está en la página 21 del plan.

## Las dos reglas

Confirmadas por el decisor el 30/12/2026:

1. **Un pedido se compensa una sola vez.** Solo una propuesta rechazada deja sitio a otra.
2. **Los plazos se cuentan con el día de Ciudad de México**, no con el del servidor.

| | En la v7 | En la v8 |
|---|---|---|
| n8n · una compensación | Solo se comprobaba dentro de un mensaje: dos conversaciones podían proponer dos reembolsos del mismo pedido | Las propuestas se guardan en una tabla y se consultan antes de proponer otra |
| n8n · fecha | Fija, sin la opción de usar la real | `FECHA_FIJA` para probar; con `null`, el día real de la tienda |
| Notebook · una compensación | Correcto, con una lista de estados que bloquean | Solo `rechazada` libera; un estado nuevo bloquea |
| Notebook · fecha | Fija; recomendaba `date.today()`, que usa la zona del servidor | `HOY` para probar; con `None`, el día real de la tienda |

El modelo, las instrucciones y la política no cambian. Con las mismas fechas, el notebook decide igual que el de la v7 en 28.800 combinaciones.

## Preparar n8n

1. En n8n, crea una *Data table* llamada `propuestas_reclamos` con estas columnas:

   | Columna | Tipo |
   |---|---|
   | `id_propuesta`, `pedido`, `cliente`, `tipo`, `resumen`, `estado` | Texto |
   | `monto` | Número |

2. Importa [`posventa-agente-reclamos-v8.n8n.json`](posventa-agente-reclamos-v8.n8n.json). Si tu versión no encuentra la tabla por su nombre, elígela de la lista en los cuatro nodos que la usan: *Propuestas anteriores*, *Guardar propuestas*, *Releer propuestas* y *Marcar estado*.
3. Escribe «El 4540 llegó roto, quiero un cambio» en dos conversaciones distintas. La segunda no debe crear otra propuesta.

Sin la tabla, el agente no propone nada y pasa el caso a una persona.

### Qué significa cada estado

| Estado | Quién lo pone | ¿Bloquea el pedido? |
|---|---|---|
| `por_confirmar` | El flujo, al guardar. **No se firma** | Sí |
| `pendiente_de_aprobacion` | El flujo, al confirmar que es la única | Sí |
| `aprobada`, `ejecutada` | Quien firma y quien entrega (por conectar) | Sí |
| `rechazada` | Quien firma, o el flujo si otra conversación se adelantó | No |

**Una fila que se queda en `por_confirmar`** es una propuesta interrumpida a medias. Bloquea el pedido a propósito: una persona debe revisarla y pasarla a `rechazada`.

## Comprobar

Desde esta carpeta. Si `.venv` no existe: `python3.12 -m venv .venv && .venv/bin/pip install -r requirements.txt -r fuentes/requirements.txt`

| Qué | Comando | Resultado |
|---|---|---|
| Notebook, sin modelo | `.venv/bin/python evaluar.py` | 42 comprobaciones en verde |
| Comparación con la v7 | `.venv/bin/python fuentes/probar_notebook.py` | 0 decisiones distintas de 28.800 |
| Cliente de sesión y modelo | `.venv/bin/python fuentes/probar_sesion.py` | En verde |
| Código de n8n | `node fuentes/probar_n8n.js` | 56 comprobaciones en verde |

Ninguna tiene costo. Además, se rompió el código de 23 maneras en copias y las pruebas detectaron todas. Para evaluar con Claude, los comandos son los de la [v7](../v7/README.md#ejecutar), desde esta carpeta.

## Regenerar documentos

Desde `fuentes/`, de uno en uno (Google Chrome y macOS):

```bash
../.venv/bin/python plan.py        # plan
../.venv/bin/python resumen.py     # resumen ejecutivo
../.venv/bin/python cv.py          # CV
../.venv/bin/python kit.py && ../.venv/bin/python kit_calcular.py   # kit; borra lo escrito a mano en Kit-FDE-v8.xlsx
```

`kit_calcular.py` se corre una sola vez tras `kit.py`.

## Sin comprobar

- **n8n real.** El flujo no se ha importado ni ejecutado en n8n. Las pruebas usan una tabla simulada; los nombres de los parámetros salen del código público del nodo *Data table*.
- **Dos conversaciones a la vez en n8n.** La protección supone que la tabla numera las filas en orden y que lo guardado se ve al releer. En la simulación funciona en 4.385 órdenes distintos.
- **La evaluación con Claude**, pendiente desde la v7.

## Antes de abrirlo a clientes

- [ ] Hacer la prueba de las dos conversaciones en tu n8n.
- [ ] Poner `FECHA_FIJA = null` en n8n y `HOY = None` en el notebook.
- [ ] Evaluar los 13 casos con el modelo de cada uno.
- [ ] Avisar a quien firma, y decidir quién revisa las filas `por_confirmar`.
- [ ] Fijar la identidad desde el inicio de sesión del cliente.
