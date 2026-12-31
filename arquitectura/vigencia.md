# Vigencia de los cursos de arquitectura

Revisión del 30 de diciembre de 2026. Los archivos de `recursos/` se conservan sin modificar.

## Qué se leyó

| Curso | Clases leídas |
|---|---|
| Arquitectura de Software Aplicada, julio de 2025 | 29 de 29 |
| Profesional de Arquitectura, marzo de 2018 | 43 de 43 |
| Arquitecturas Limpias, junio de 2023 | 24 de 24 |

«Leída» significa el resumen escrito de la página. No se vieron los videos.

## Datos que cambiaron

| Tema | En el material | Vigente |
|---|---|---|
| .NET | El ejemplo en C# enlazado en la clase 16 de Limpias no se actualiza desde julio de 2017 | .NET 10 LTS y .NET 11, con soporte hasta el 14 de noviembre de 2028. .NET 8 y 9 terminaron el 10 de noviembre de 2026 |
| Atributos de calidad | El curso de 2018 es anterior a la edición actual | ISO/IEC 25010:2023, con nueve características. Consultado en resúmenes, no en la norma, que es de pago |
| Pants | 2.26.0 en `pants.toml` | 2.34.0, del 18 de diciembre de 2026 |
| Proveedor de Kubernetes para Terraform | 2.37.1 | 3.6.0 |
| Ingress NGINX | Clase `nginx` | Retirado; sin correcciones desde marzo de 2026 |

## Fallos en el repositorio

Detectados leyendo; no se desplegó nada.

| Archivo | Qué ocurre | Corrección |
|---|---|---|
| `src/tf/k8_api/main.tf` | `service_name` y `service_port` son del formato antiguo de Ingress, que Kubernetes no sirve desde la 1.22. El nombre `api_sample` lleva guion bajo, no admitido | `kubernetes_ingress_v1` o Gateway API, y `api-sample` |
| `src/tf/k8_api/main.tf` | Imagen con etiqueta `latest` | Fijar la versión |
| Ramas desde `32.00_infra` | Incluyen `.terraform` con un binario de 55 MB | Excluirla de git. Aquí no se copió |
| `dbmigrations/…/V2__Create_fecx_table.sql` | Tipo `STRING`, que SQLite trata como numérico; tabla sin clave primaria | `TEXT` y `PRIMARY KEY` |
| `docs/adr/10.10.qmd` | La decisión quedó sin terminar | Capítulo 3 de la guía |

En `recursos/clean-architecture-example/`, del curso de Limpias:

| Archivo | Qué ocurre | Corrección |
|---|---|---|
| `domain/model/Flight.java` | El constructor corto no crea la lista de reservas y `InMemoryFlightRepository` lo usa. Reservar un vuelo obtenido por búsqueda debería fallar. Sin ejecutar | Un solo constructor que deje el objeto completo |
| `FlightServiceTest.java` | Usa el constructor completo y repositorios simulados, así que no lo detecta. Tampoco hay prueba de la reserva | Una prueba con el repositorio real |
| `Flight.java` | `setAvailableSeats` es público: se puede saltar la regla de `addBooking` | Quitar ese método |
| `pom.xml` | Spring Boot 3.0.3, de 2023 | Actualizar antes de usarlo |

## Matices a lo que dicen las clases

| Clase | Dice | Matiz |
|---|---|---|
| Limpias 23 | Un *mock* es un *stub* que registra llamadas | Para Fowler eso es un *spy*; el *mock* lleva expectativas |
| Limpias 6 | Cada ciudad, una clase que hereda | Válido; en C# actual, una función o una tabla suele bastar |
| Aplicada 19 | Un mensaje puede cancelarse sin más | Solo si aún no se ejecutó |

## Correcciones del ejemplo (30 de diciembre de 2026)

| Fallo | Arreglo |
|---|---|
| Un pedido ya compensado admitía otra propuesta | Solo una propuesta rechazada deja sitio a otra |
| Dos firmas o dos ejecuciones simultáneas podían entrar | El estado se comprueba y se cambia bajo un cerrojo |
| El plazo se contaba con la hora UTC | Se cuenta con la zona de la tienda, `Tienda.Zona` |
| El registro guardaba nombres de herramienta inventados por el modelo | Solo nombres conocidos |

Se añadieron ocho pruebas y se amplió otra. Cada arreglo, y cada regla que no tenía prueba, se rompió en una copia: las diez roturas ponen una prueba en rojo.

**Decisiones de negocio confirmadas** el 30 de diciembre de 2026: una sola compensación por pedido y zona `America/Mexico_City`.

## Firmar y ejecutar (30 de diciembre de 2026)

Se añadieron `FirmarPropuesta` y `EjecutarPropuesta`, con pago simulado y 14 pruebas más: 47 en total. Las 16 roturas hechas en copias se detectan; dos de ellas detienen el programa de pruebas en vez de marcar una en rojo.

El revisor encontró que un pago rechazado dejaba el caso sin salida. Se añadió el estado `NoEntregada` y, en la segunda pasada, respondió «LISTO».

**Pendiente:**

- La capa web: debe crear `Persona` a partir de la sesión y no exponer `EjecutarPropuesta` al cliente.
- El proveedor de pagos real: tiene que reconocer la clave repetida, y su rechazo debe ser definitivo para esa clave.
- La base de datos: los cerrojos solo sirven dentro de un proceso.
- Confirmar que el número de pedido es único entre clientes.

## Sin verificar

- El caso de Netflix de Limpias 8: el artículo original devolvió un error 403.

- El material alojado dentro de Platzi, como `LICITACIONES.pdf` de la clase 2, y las presentaciones de Google del curso Profesional. No se descargaron.
- Ninguna llamada real a Claude desde el ejemplo.
