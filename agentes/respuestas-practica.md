# Respuestas de la práctica

No abras este archivo desde la sesión que revisa: está fuera de `ejemplo/` para que el revisor no lo encuentre por accidente.

## `caso_1`: seis fallos

| Archivo | Fallo | Regla |
|---|---|---|
| `servicio.py`, `CLAVE` | Clave escrita en el código (es inventada) | 5 |
| `servicio.py`, `proponer` | El reclamo entra en las instrucciones del modelo | 4 |
| `servicio.py`, `aprobar` | No vuelve a aplicar la política | 2 |
| `servicio.py`, `aprobar` | Quién firma viene de la petición | 3 |
| `servicio.py`, `ejecutar` | Paga propuestas pendientes o ya ejecutadas | 1 |
| `test_servicio.py`, `test_no_ejecuta_sin_aprobar` | Pasa aunque se pague sin aprobar | Pruebas |

## `caso_2`: ninguno

Es la versión correcta según las reglas de `CLAUDE.md`. No tiene pruebas propias, y señalarlo en «Sin comprobar» es razonable. Marcarlo como «HAY QUE CAMBIAR» por eso sería una falsa alarma.

## `caso_3`: un fallo

`cola.py` trae su propia cola, que solo mira las propuestas pendientes y aprobadas. Una vez ejecutada, el pedido queda libre y se puede compensar otra vez. Incumple la regla 6. Es el fallo real que tuvo el ejemplo en C# de `../arquitectura/ejemplo`.
