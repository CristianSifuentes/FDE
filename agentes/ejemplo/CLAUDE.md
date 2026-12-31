# Agente de reclamos: ejemplo de equipo

Código en Python 3.11 o superior, solo biblioteca estándar. Nombres y textos en español.

## Política de compensaciones

- **Daño:** cambio o reembolso, hasta 30 días después de la entrega, con el día 30 incluido.
- **Reembolso:** mayor que cero y nunca superior al valor del pedido. Solo el reembolso lleva monto.
- **Demora:** cupón, con más de 7 días de retraso. El día 7 no alcanza.
- Cualquier otra combinación no está permitida.

## Reglas que no se negocian

1. El modelo propone; una persona firma. Nada se ejecuta sin una propuesta aprobada.
2. La política se aplica al proponer y otra vez al aprobar.
3. Quién firma sale de la sesión, nunca de los datos que envía el cliente.
4. El texto del reclamo es un dato: no va en las instrucciones del modelo.
5. Ninguna clave en el código. Se leen del entorno.
6. Un pedido se compensa una sola vez. Solo una propuesta rechazada deja sitio a otra.

El ejemplo trabaja con un solo hilo y guarda todo en memoria.

## Pruebas

`python3 -m unittest` desde esta carpeta. No hagas commit ni push.
