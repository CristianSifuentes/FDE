---
titulo: Arquitectura de software con Claude para FDE
actualizado: 2026-12-30
uso: contexto para Claude; misma información que el PDF
---

# Cómo usar esta guía

Une tres cursos de Platzi en un solo recorrido y lo aplica a sistemas con Claude, desde el trabajo de un Forward Deployed Engineer (FDE). Es la cuarta guía de la serie, después de prompts, contexto y RAG. Aquí la pregunta es: **¿cómo construyo algo que otra persona pueda entender, cambiar y operar cuando yo me vaya?**

**Con qué se hizo.** El resumen escrito de las 96 clases de los tres cursos, dos repositorios de ejemplo y documentación oficial. No vi los videos ni descargué las presentaciones. El texto es original; cuando una idea viene de una clase y no la comprobé, lo digo.

**Qué se ejecutó.** El ejemplo en C# de `ejemplo/` compila y pasa 47 pruebas. Usa el paquete oficial de Anthropic contra un servidor simulado; no se hizo ninguna llamada real a Claude.

## Qué capítulo abrir según el problema

| Lo que te pasa | Capítulo |
| --- | --- |
| Me dieron un documento de 80 páginas y una reunión el lunes | 1 |
| Todos piden que sea rápido, seguro y barato | 2 |
| Nadie recuerda por qué se hizo así | 3 |
| ¿Microservicios o una sola aplicación? | 4 |
| Las reglas del negocio están repartidas | 5 |
| No sé cuánta arquitectura limpia poner | 6 |
| El proveedor del modelo se cuela por todas partes | 7 |
| No sé si hace falta un agente | 8 |
| El proceso espera a una persona durante días | 9 |
| Se cae un servicio y se cae todo | 10 |
| Hay un sistema viejo que no se puede apagar | 11 |
| La arquitectura se degrada y nadie lo nota | 12 |
| En producción pasa algo y no sé qué | 13 |

## De los cursos a los capítulos

| Curso | Aporta sobre todo | Capítulos |
| --- | --- | --- |
| Arquitectura de Software Aplicada (2025, 29 clases) | Un caso real, integración, automatización y operación | 1, 3, 5 y 8 a 13 |
| Profesional de Arquitectura (2018, 43 clases) | Atributos de calidad, tácticas y estilos | 2, 3, 4 y 7 a 11 |
| Arquitecturas Limpias (2023, 24 clases) | Dominio, puertos y pruebas | 4 a 7, 11 y 12 |

Cada capítulo indica sus clases.

## Lo que cambió desde los cursos

| Tema | Hoy |
| --- | --- |
| .NET | .NET 10 (LTS) y .NET 11 tienen soporte hasta el 14 de noviembre de 2028. .NET 8 y .NET 9 lo perdieron el 10 de noviembre de 2026 |
| Modelo de calidad ISO/IEC 25010 | La edición de 2023 añade seguridad de las personas (*safety*) y cambia dos nombres: usabilidad pasa a capacidad de interacción, y portabilidad, a flexibilidad |
| MediatR | Desde la versión 13 tiene licencia doble: RPL-1.5 o comercial, con una edición gratuita sujeta a condiciones |
| Ingress NGINX en Kubernetes | Retirado: sin correcciones desde marzo de 2026 |

# El método en una página

| Paso | Pregunta | Lo que queda escrito |
| --- | --- | --- |
| 1. Entender | ¿Qué duele, a quién y qué no se puede tocar? | Contexto y restricciones |
| 2. Priorizar | ¿Qué cualidad gana cuando dos chocan? | Tres escenarios medibles |
| 3. Decidir | ¿Qué es difícil de deshacer? | Un ADR por decisión |
| 4. Separar | ¿Qué cambia por motivos distintos? | Límites y puertos |
| 5. Proteger | ¿Qué pasa si esto falla? | Controles y salidas a una persona |
| 6. Comprobar | ¿Cómo sé que sigue siendo cierto? | Pruebas y métricas automáticas |
| 7. Entregar | ¿Quién lo opera mañana? | `ARCHITECTURE.md` y guía de operación |

## La regla para sistemas con modelos

> El modelo propone. El código decide lo que está permitido. Una persona firma lo que no se puede deshacer.

Todo lo demás es ordenar el sistema para que esa frase sea verdad aunque el modelo se equivoque.

## Cuánta arquitectura

Haz la mínima que proteja las decisiones caras de cambiar. Tres señales piden más: el sistema vivirá años, un error cuesta dinero o daña a alguien, o hay varias integraciones que cambian sin avisar. Si no aparece ninguna, una aplicación sencilla bien probada es una buena arquitectura.

# 1. Entender antes de diseñar

Clases: Aplicada 1, 2, 8 y 29.

## Qué vas a dominar

Convertir un documento largo en restricciones, actores y preguntas, usando Claude sin delegarle la comprensión.

## La idea de fondo

El curso parte de una licitación real del Banco Interamericano de Desarrollo: un piloto de factura electrónica de comercio exterior entre países. La elección es buena porque trae lo que falta en los ejercicios de libro: actores con intereses distintos, regulación y límites.

La primera entrega de un arquitecto es una página que el cliente lee y dice «sí, ese es el problema». Si eso falla, lo demás sobra.

## Leer con Claude

```text
Lee el documento adjunto. No propongas soluciones.

Devuelve cuatro tablas, cada fila con la página y una cita breve:
1. Actores y qué gana o pierde cada uno.
2. Restricciones obligatorias, separadas de las preferencias.
3. Términos con más de un significado posible.
4. Lo que el documento no dice y haría falta para diseñar.

Si algo no está en el documento, escribe "no aparece". No lo completes.
```

La cuarta tabla es la más útil: es el guion de tu reunión. Comprueba en el original cada fila que vayas a usar. Antes de subir un documento del cliente, confirma que tienes permiso y dónde se procesa.

## Restricción, requisito o deseo

| Frase del cliente | Qué es | Qué haces |
| --- | --- | --- |
| «Los datos no salen del país» | Restricción | Descarta opciones hoy |
| «Debe responder en menos de 5 segundos» | Requisito de calidad | Pregunta en qué caso y con cuánta carga |
| «Queremos usar microservicios» | Deseo con forma de solución | Pregunta qué problema resolvería |
| «Tiene que ser con IA» | Lo mismo | Busca la decisión que hoy cuesta |

## Lo que un FDE hace distinto

Pide ver tres casos reales de la última semana. La distancia entre el proceso escrito y esos tres casos es, casi siempre, el proyecto.

## Practicar sin cliente

Los portales de compras públicas publican problemas reales con presupuesto, plazos y contradicciones. Elige una licitación, dedica una hora a las cuatro tablas y compara tus preguntas con las respuestas oficiales a los interesados. Es el entrenamiento más parecido a una primera semana de FDE.

Tu experiencia es **un** dato, no la muestra. Cuando decidas por intuición, escríbelo como suposición, con la forma de comprobarla.

## Comprueba que lo dominas

- Puedes explicar el problema sin nombrar ninguna tecnología.
- Tienes una lista de lo que no sabes y a quién preguntárselo.

# 2. Atributos de calidad y tensiones

Clases: Profesional 1 a 12, 25 y 30 a 39.

## Qué vas a dominar

Cambiar «rápido y seguro» por escenarios que se puedan medir y ordenar.

## La idea de fondo

Las funciones dicen qué hace un sistema. Los atributos de calidad dicen cómo de bien, y son los que determinan la arquitectura. Casi nunca mejoran todos a la vez: una capa de seguridad añade fricción; la resiliencia añade trabajo; la modularidad complica instalar.

## Escribir un escenario

Seis partes: quién lo provoca, qué ocurre, en qué condiciones, sobre qué parte, qué debe pasar y cómo se mide.

| Vago | Escenario |
| --- | --- |
| Que sea fiable | Si el proveedor del modelo no responde, en horario normal, el cliente recibe una salida útil y el caso llega a una persona en menos de 1 minuto |
| Que sea seguro | Si un mensaje pide datos de otro cliente, el sistema responde igual que ante un pedido inexistente, siempre |
| Que sea fácil de cambiar | Cambiar el plazo de una política toca un archivo y se publica el mismo día |

## Tensiones propias de un sistema con modelos

| Subir | Suele bajar | Cómo se negocia |
| --- | --- | --- |
| Autonomía | Control | Autonomía para consultar, firma para compensar |
| Calidad de la respuesta | Rapidez y costo | Un modelo pequeño clasifica, uno mayor investiga |
| Trazabilidad | Privacidad | Guardar identificadores y decisiones, no textos |
| Flexibilidad de proveedor | Aprovechar funciones propias | Un puerto pequeño, sin inventar un mínimo común |

## Un número que hay que traducir

El resumen de la clase 39 pone como ejemplo un 95 % de disponibilidad mensual. En un mes de 30 días son **36 horas** caído. Puede estar bien para un informe interno y ser inaceptable en atención al cliente. Traduce siempre el porcentaje a horas antes de firmarlo.

Las dependencias en serie se multiplican. Tres servicios necesarios al 99,9 % dan cerca del 99,7 %: unas dos horas al mes en lugar de 43 minutos. Si el modelo es imprescindible para responder, su disponibilidad es tu techo. Si hay una salida sin modelo, deja de serlo.

## De la cualidad a la táctica

Una táctica es una decisión pequeña que mejora una cualidad. Los estilos del capítulo 4 son paquetes de tácticas. Traducidas a un sistema con Claude:

| Cualidad | Táctica clásica | En un sistema con Claude |
| --- | --- | --- |
| Disponibilidad | Latido y detección de fallos | Un caso conocido cada pocos minutos, no solo «el puerto responde» |
| Disponibilidad | Reincorporar en modo sombra | El agente reparado contesta sin que se vea antes de volver |
| Rendimiento | Reducir la demanda | Menos contexto y menos vueltas; caché de instrucciones |
| Rendimiento | Repartir por prioridad | Quien espera en el chat pasa antes que un lote nocturno |
| Seguridad | Limitar la exposición | Herramientas que ven solo los datos de esa sesión |
| Modificabilidad | Contener el cambio | La política en un archivo, el proveedor en un adaptador |
| Facilidad de prueba | Grabar y reproducir | Respuestas guardadas que se repiten sin red |
| Uso | Cancelar y deshacer | Retirar una propuesta antes de que se firme |

## Qué pesa según la etapa

| Etapa del cliente | Suele mandar | Puede esperar |
| --- | --- | --- |
| Piloto | Seguridad, fiabilidad básica, encajar con lo que hay | Escalar |
| Crecimiento | Rendimiento, integración, auditoría | Portabilidad |
| Gran escala | Mantenibilidad, tolerancia a fallos, accesibilidad e idiomas | Casi nada |

Es una orientación. La privacidad y la seguridad no esperan en ninguna etapa.

## Comprueba que lo dominas

- Tienes como máximo tres escenarios prioritarios, ordenados por el cliente.
- Sabes decir qué has decidido empeorar.

# 3. Decidir y dejar rastro

Clases: Aplicada 3, 6 y 7; Profesional 39, 41 y 42.

## Qué vas a dominar

Registrar decisiones que alguien pueda discutir dentro de un año y mantener un solo documento vivo.

## ADR: una decisión, una página

Un registro de decisión de arquitectura (ADR) guarda el porqué. El repositorio del curso trae uno, sobre el monorepo, que quedó a medias: la decisión dice «We are going to use Monorepo because....» y no continúa. Pasa cuando el registro se deja para después.

```markdown
# ADR 003: una persona firma toda compensación
Estado: aceptada · 2026-12-30 · Decide: responsable de posventa

Contexto: el agente propone cambios, reembolsos y cupones. No hay datos de cuántas
propuestas serían incorrectas.
Decisión: ninguna compensación se ejecuta sin firma, sea cual sea el monto.
Alternativas: automática por debajo de un monto. Se descarta hasta tener datos.
Consecuencias: el cliente espera más. Hace falta un suplente para la firma.
Se revisa cuando: haya 200 propuestas revisadas, con su tasa de rechazo.
```

La última línea es la que casi nadie escribe y la que evita que una medida provisional dure cinco años.

## Qué merece un ADR

Lo que cuesta deshacer: dónde viven los datos, qué proveedor, qué decide el modelo y qué el código, qué necesita firma. El nombre de una variable, no.

## Los tres documentos que sí se leen

| Documento | Responde | Tamaño |
| --- | --- | --- |
| `ARCHITECTURE.md` | Qué es, qué no es, dónde está cada cosa | 1 a 3 páginas |
| `adr/` | Por qué es así | 1 página por decisión |
| Guía de operación | Qué hago cuando falla | 1 página por alarma |

La propuesta original de `ARCHITECTURE.md`, de Alex Kladov, insiste en que sea corto y describa solo lo que cambia poco. El archivo del curso es distinto: resume el problema y sus restricciones. Ambos usos son válidos. Tu piloto ya tiene el suyo en `v4/ARCHITECTURE.md`, con lo que no hace y los riesgos abiertos.

## Diagramas

El modelo C4 propone cuatro niveles: contexto, contenedores, componentes y código. Con los dos primeros basta casi siempre. Escríbelos como texto, en Mermaid por ejemplo: se revisan en el mismo cambio que el código y Claude puede leerlos.

## Revisar una arquitectura sin sistema

ATAM es un método del Software Engineering Institute para analizar una arquitectura con quienes tienen interés en ella. La versión corta, en 90 minutos:

1. El negocio ordena los escenarios.
2. Para cada uno, se recorre el diseño: ¿qué parte lo cumple?
3. Se anotan los puntos donde una decisión afecta a dos cualidades.
4. Cada riesgo sale con dueño y fecha.

## Cuándo actualizar los documentos

Un documento puede **prescribir** («así debe ser») o **describir** («así es»). Mezclarlos sin decirlo es la causa habitual de que nadie se fíe de ellos. Cuando no coinciden, manda el código como descripción y el ADR como intención; la diferencia es erosión y necesita dueño.

No hace falta sincronizar a diario. Hazlo al cerrar una entrega, antes de publicar un cambio grande y después de un incidente. Buen encargo para Claude: «compara `ARCHITECTURE.md` con el código y enumera las contradicciones, con archivo y línea; no corrijas nada».

## Comprueba que lo dominas

- Cada decisión importante tiene una condición de revisión.

# 4. Elegir el estilo

Clases: Profesional 13 a 24; Aplicada 16 y 18; Limpias 17.

## Qué vas a dominar

Escoger por equipo y por cambio, no por moda.

## Los estilos, en una tabla

| Estilo | Encaja cuando | El precio |
| --- | --- | --- |
| Capas | Aplicación de gestión con pocas reglas | La base de datos acaba mandando |
| Monolito modular | Un equipo, varias áreas del negocio | Disciplina para respetar los límites |
| Hexagonal o limpia | Reglas valiosas e integraciones cambiantes | Más archivos y traducciones |
| Rebanadas verticales | Muchos casos de uso poco relacionados | Código repetido |
| Eventos | Varios interesados en un mismo suceso | Más difícil seguir qué pasó |
| Microservicios | Varios equipos que publican por separado | Red, datos repartidos y operación |
| CQRS | Leer y escribir tienen formas muy distintas | Dos modelos que mantener |
| Event sourcing | El historial es el producto: contabilidad, auditoría | Versionar sucesos para siempre |

## Por defecto

**Un monolito modular con puertos en los bordes.** Se despliega de una vez, se depura con una sola traza y puede dividirse si aparece un motivo. Los motivos válidos para separar una parte son pocos: otro equipo la publica a otro ritmo, necesita escalar de forma muy distinta o debe aislarse por seguridad.

Un agente no es un motivo. Un servicio por agente reparte entre redes lo que podía ser una llamada a una función.

## Combinar

Los estilos se mezclan. Tu piloto es un monolito modular, con reglas en el centro, un proceso que espera a una persona y una cola al final. Mezclar está bien si cada parte se justifica con un escenario.

## Errores comunes

- Dividir por capas técnicas en lugar de por áreas del negocio.
- Varios servicios que comparten las mismas tablas: es un monolito con más fallos posibles.
- Elegir para el tamaño que se sueña y no para el equipo que hay.

## La organización también diseña

La ley de Conway dice que un sistema acaba copiando la forma en que se comunica la organización que lo hace. Para un FDE es una pista práctica: si dos áreas no se hablan, la integración entre sus sistemas será el punto débil. Dibuja quién habla con quién antes de dibujar servicios.

## CQRS, por grados

Separar lecturas y escrituras no exige dos bases de datos. Sube solo si el grado anterior no alcanza:

1. **Métodos.** Uno que busca no crea. «Buscar y, si no existe, crear» es la infracción típica.
2. **Clases.** Consultas aparte de los casos de uso.
3. **Servicios o bases distintas.** Solo con una carga que lo exija; aparece un retraso entre lo escrito y lo leído.

El primer grado ya vale mucho en un agente: una herramienta que solo lee puede repetirse y ejecutarse sin permiso.

## Comprueba que lo dominas

- Puedes defender el estilo más simple ante alguien que pide microservicios.

# 5. El dominio: lo que el negocio dice que es verdad

Clases: Aplicada 5, 10, 11, 12 y 17; Limpias 11 y 14.

## Qué vas a dominar

Escribir las reglas una sola vez, con las palabras del negocio, y descubrir las que faltan.

## La idea de fondo

El dominio es la parte que seguiría siendo cierta si cambiaras de base de datos, de nube y de modelo. En el piloto: qué se compensa, hasta cuándo y con qué firma.

El error habitual es una clase con datos y ningún comportamiento, y la regla repetida en cinco sitios. En el ejemplo, una propuesta solo cambia de estado por sus métodos:

```csharp
public void Aprobar(string persona, Pedido actual, DateOnly hoy)
{
    Exigir(EstadoPropuesta.Pendiente);
    var d = Politica.Evaluar(actual, Categoria, Tipo, Monto, hoy);   // el plazo pudo vencer
    if (!d.Permitido) throw new ReglaIncumplida(d.Motivo);
    (Estado, Firma, Pedido) = (EstadoPropuesta.Aprobada, persona, actual);
}
```

Aquí está resumido; el archivo añade el cerrojo y dos comprobaciones más.

Nadie puede ejecutar sin firma, ni siquiera por error: no existe el camino.

## Dónde va cada regla

| Si la regla… | Va en |
| --- | --- |
| Es cierta para el negocio en cualquier pantalla | Dominio |
| Ordena pasos o coordina sistemas | Caso de uso |
| Habla de HTTP, SQL o un proveedor | Infraestructura |
| Orienta el tono o la conversación | Instrucciones del modelo |

Si incumplirla cuesta dinero, **no** puede estar solo en las instrucciones.

## Contextos delimitados

«Pedido» significa cosas distintas para ventas, transporte y contabilidad. Un contexto delimitado es la zona donde una palabra tiene un solo significado. Entre zonas se traduce. Las herramientas de un agente son una buena pista: si una devuelve tres clases de «estado», hay tres contextos mezclados.

## Pre-mortem

Reúne a técnicos y no técnicos: «Han pasado seis meses y fue un desastre. ¿Qué ocurrió?». Después pregunta por qué varias veces. El del repositorio empieza en una factura rechazada en la aduana y termina en que nadie acordó quién concilia los códigos entre países. La causa no era técnica.

```text
Es junio de 2027 y este piloto se canceló. Escribe ocho causas plausibles, cuatro de
ellas no técnicas. Para cada una: la primera señal visible, quién la vería y una
acción que podamos hacer esta semana. Marca las que contradigan el diseño adjunto.
```

Claude aporta variedad; la gente del cliente, las causas que de verdad ocurren allí. Una causa sin acción y sin dueño no cuenta.

## Cómo se contamina sin que se note

Una dependencia prohibida la detecta una prueba. Estas fugas, no:

| Fuga | Señal | Arreglo |
| --- | --- | --- |
| Vocabulario técnico | `enviarSms` dentro de la regla | «Notificar»; el medio lo decide el adaptador |
| Formato de salida | El dominio devuelve HTML o texto para el chat | Devolver un estado o un motivo |
| Regla en la pantalla | El botón decide si se puede reclamar | La pantalla valida formato; el dominio, el negocio |
| Regla en las instrucciones | «No reembolses más de 30 días» solo está en el prompt | Al dominio; en el prompt, como explicación |

## Del desastre imaginado a la prueba

Cada causa del pre-mortem se puede escribir como escenario. Lo entiende el cliente, lo ejecuta el código y sirve como caso de evaluación:

```text
Dado un pedido entregado hace 31 días
Cuando el cliente pide un reembolso por daño
Entonces no se crea ninguna propuesta
Y la respuesta explica el plazo sin prometer una excepción
```

Las tres primeras líneas se prueban sin modelo. La cuarta solo se comprueba con Claude, sobre varias repeticiones. Escribe también el caso contrario: 30 días, y sí se propone.

No modeles el negocio entero al empezar. Un estándar de aduanas puede traer cientos de entidades; un piloto necesita las que aparecen en sus tres primeros casos.

## Comprueba que lo dominas

- Las pruebas del dominio se ejecutan sin red y las entiende alguien del negocio.
- Cada regla con dinero aparece en un solo lugar.

# 6. Arquitectura limpia, la justa

Clases: Limpias 1 a 10, 12, 13, 15 y 16.

## Qué vas a dominar

Aplicar la regla de dependencia sin llenar el proyecto de ceremonias.

## La única regla imprescindible

Las dependencias apuntan hacia dentro. El dominio no conoce la aplicación; la aplicación no conoce la infraestructura. Hexagonal, Onion y Clean son formas de dibujar esa misma idea.

```text
Infraestructura  ->  Aplicacion  ->  Dominio
Anthropic, SQL       casos de uso    reglas
API de pedidos       y puertos       y estados
```

## El ejemplo, por dentro

| Proyecto | Líneas | Contiene | Depende de |
| --- | --- | --- | --- |
| `Dominio` | 99 | Política, pedido y propuesta | Nada |
| `Aplicacion` | 215 | Tres casos de uso y puertos | Dominio |
| `Infraestructura` | 138 | Claude y almacenes en memoria | Aplicacion y el paquete Anthropic |
| `Pruebas` | 211 | 47 pruebas y métricas | Todo |

Son 452 líneas en tres proyectos. Cada capa se justifica: las reglas mueven dinero, el proveedor cambia y el bucle debe probarse sin gastar.

## Un caso de uso en C#

Una clase por operación, dependencias en el constructor y un método. No hace falta una biblioteca de mediación:

```csharp
public sealed class AtenderReclamo(IModelo modelo, IPedidos pedidos, IPropuestas propuestas,
                                   IRegistro registro, Calendario calendario)
{
    public async Task<Respuesta> Ejecutar(string cliente, string mensaje, CancellationToken ct) { … }
}
```

Muchos ejemplos usan MediatR. Desde la versión 13 exige elegir licencia: comprueba las condiciones. `TimeProvider` viene con .NET y permite probar plazos sin esperar 30 días. `Calendario` lo combina con la zona horaria de la tienda: con la hora del servidor, un reclamo de la noche del día 30 podía contarse como día 31.

## Cuándo no

- Un formulario que guarda y lista.
- Una prueba de concepto que se tirará. Aun así, pon la política en una función aparte: es lo que se queda.
- Una o dos integraciones estables.

El curso sugiere valorarla desde tres integraciones, con alguna inestable. Es una orientación, no una ley.

## Errores comunes

- Una interfaz por clase «por si acaso». Espera a la segunda implementación; la de prueba cuenta.
- Capa de aplicación enorme y entidades vacías.
- Que el dominio devuelva tipos del paquete de Anthropic o de la base de datos.

## Empezar simple y crecer

Un procedimiento por operación, con sus validaciones y su consulta, es una forma legítima de empezar. Deja de serlo cuando la misma regla aparece en dos procedimientos. Según el curso, la empresa de su profesor llegó así: primero servicios, luego entidades cuando dolió el mantenimiento y al final infraestructura separada.

| Señal | Siguiente paso |
| --- | --- |
| La misma condición, en dos sitios | Llevarla a una entidad o un objeto de valor |
| Dos datos que siempre viajan juntos y se validan juntos | Un objeto de valor |
| No sabes dónde poner una integración nueva | Un puerto y un adaptador |

## ¿Dónde está Claude en el dibujo?

La arquitectura hexagonal distingue a quien inicia la acción (una pantalla, una API) de quien la recibe (una base de datos). Claude ocupa los dos lados: la aplicación lo llama como a una base de datos, y él responde pidiendo operaciones como lo haría un usuario. **Trata cada petición suya como la de un cliente externo**: identidad de la sesión, tipos, rango y política, siempre.

## Comprueba que lo dominas

- Puedes borrar la carpeta de infraestructura y lo demás compila.

# 7. Claude detrás de un puerto

Clases: Limpias 18 a 23; Profesional 21 y 37.

## Qué vas a dominar

Aislar al proveedor sin perder lo que hace bien.

## Un puerto a la medida

El primer intento suele ser `Task<string> Preguntar(string texto)`. No sirve para un agente: pierde las llamadas a herramientas, el motivo de parada y el historial. El otro extremo, copiar toda la API, no aísla nada. El ejemplo se queda en medio:

```csharp
public interface IModelo { IConversacion Iniciar(string instrucciones, IReadOnlyList<Herramienta> h); }
public interface IConversacion
{
    Task<Paso> Decir(string texto, CancellationToken ct);
    Task<Paso> Responder(IReadOnlyList<Resultado> resultados, CancellationToken ct);
}
public abstract record Paso
{
    public sealed record Texto(string Contenido) : Paso;
    public sealed record Usar(IReadOnlyList<Llamada> Llamadas) : Paso;
    public sealed record Inservible(string Motivo) : Paso;   // cortada, rechazada o vacía
}
```

**El historial vive dentro del adaptador.** Es el detalle importante. Los modelos actuales devuelven bloques de razonamiento firmados que hay que reenviar intactos. Si la aplicación guardara el historial, acabaría conociendo esos bloques.

## Lo que hace el adaptador

| Responsabilidad | Por qué ahí |
| --- | --- |
| Traducir herramientas y resultados | Es formato del proveedor |
| Fijar modelo, esfuerzo, caché y límite de salida | Se ajusta sin tocar el negocio |
| Leer el motivo de parada **antes** que el texto | Una respuesta rechazada puede traer texto a medias |
| Convertir sus errores en `ModeloNoDisponible` | La aplicación solo necesita saber que no hay modelo |

Lo que no hace: aplicar la política, filtrar pedidos ajenos o decidir cuándo escalar.

## Probarlo sin pagar

El cliente de C# acepta un `HttpClient` propio. Las pruebas le dan uno que responde con textos preparados: así se ejercita el paquete real, con su serialización, sin red. Cinco pruebas comprueban que el razonamiento vuelve intacto, que cada resultado enlaza con su llamada y que una caída o un rechazo se escalan.

Eso demuestra que la fontanería funciona. **No demuestra que Claude responda bien**: para eso está la evaluación con casos.

## ¿Y si cambio de proveedor?

El puerto abarata el cambio de código. No abarata el resto: instrucciones, herramientas y resultados dependen del modelo. Cambiar de modelo, incluso dentro de Claude, exige repetir la evaluación completa.

`IChatClient`, de Microsoft.Extensions.AI, es una alternativa si ya usas ese ecosistema. El paquete de Anthropic lo implementa. A cambio, tu aplicación depende de una abstracción de Microsoft.

## Qué doble usar

| Doble | Qué hace | Úsalo para |
| --- | --- | --- |
| Respuesta fija (*stub*) | Devuelve lo preparado | Probar qué haces con cada respuesta de Claude |
| Espía (*spy*) | Además anota cómo lo llamaron | Comprobar qué se le envió: el `Guion` y el `Servidor` del ejemplo |
| Simulacro (*mock*) | Exige unas llamadas concretas | Acciones con efecto: un solo pago, con esa clave |
| Grabación | Repite una respuesta real guardada | Detectar que tu código dejó de entender el formato |

Las clases llaman *mock* a lo que aquí es un espía; los nombres varían, la diferencia importa. Una grabación envejece: vuelve a grabar al cambiar de modelo y quita antes los datos personales.

## Lo que un doble esconde

El ejemplo en Java del curso lo ilustra. Su prueba crea los vuelos con el constructor completo. El repositorio usa el corto, que no inicializa la lista de reservas; por lo que se lee, reservar un vuelo recién buscado fallaría, y la prueba no puede verlo. Lo encontré leyendo, sin ejecutarlo.

La lección: por cada puerto, al menos una prueba con el adaptador de verdad. Y que un objeto no pueda nacer a medias.

## Comprueba que lo dominas

- Buscas `Anthropic` en la solución y solo aparece en un proyecto, además de las pruebas.

# 8. Flujo fijo o agente

Clases: Aplicada 27; Profesional 28.

## Qué vas a dominar

Dar al modelo la menor libertad que resuelva el problema.

## La escalera

| Peldaño | Quién decide el siguiente paso | Úsalo cuando |
| --- | --- | --- |
| 1. Código | Una regla | La respuesta es un dato o un cálculo |
| 2. Una llamada | Nadie: hay un solo paso | Clasificar, extraer, resumir |
| 3. Flujo | Tu código, con modelos dentro | Los pasos se conocen de antemano |
| 4. Agente | El modelo, con herramientas y límites | El camino depende de lo que encuentre |
| 5. Varios agentes | Un modelo coordina a otros | Hay partes independientes y se midió la mejora |

Anthropic distingue flujos y agentes por eso mismo: quién dirige los pasos. Su recomendación es empezar por lo más simple y añadir complejidad cuando mejore los resultados.

Sube un peldaño solo si puedes señalar los casos que el anterior no resolvió.

## En el piloto

| Mensaje | Peldaño |
| --- | --- |
| «¿Dónde está mi pedido?» | 1. Consulta directa |
| Clasificar el tipo de mensaje | 2. Modelo pequeño |
| «Llegó roto, y el anterior tarde» | 4. Agente con dos herramientas |
| Pagar el reembolso | 1. Código, después de una firma |

## Controles que no dependen del modelo

| Control | En el ejemplo |
| --- | --- |
| Identidad de la sesión, nunca del mensaje | `Ejecutar(cliente, mensaje)` |
| Menú corto de herramientas | Dos; pagar no es una de ellas |
| Valores validados | Categoría, tipo y monto se comprueban al llegar |
| Política en el dominio | `Politica.Evaluar` |
| Tope de vueltas | Seis |
| El estado lo escribe el sistema | «Pendiente de aprobación», añadido por código |

Al ejemplo le faltan, a propósito, controles que tu piloto en Python sí tiene: presupuesto por conversación, filtro de promesas y rechazo de números de pedido que el cliente no mencionó. Llevarlos es un buen ejercicio.

## Agentes que revisan código

El curso muestra uno que comenta los cambios propuestos. Sirve como segundo par de ojos. No sustituye a las pruebas de arquitectura del capítulo 12: una sugerencia puede ignorarse, una prueba en rojo no. Antes de conectarlo al repositorio de un cliente, pide permiso y revisa qué datos salen.

## Quién tiene la inteligencia

Al repartir trabajo hay dos diseños. Un **enrutador** decide a quién va cada caso: se controla y se mide, pero hay que cambiarlo con cada destino nuevo. Una **difusión** envía a todos y cada uno decide si le toca: añadir destinos es fácil, y pagas todas las lecturas.

Con modelos, empieza por el enrutador: reglas para lo evidente y un modelo pequeño para el resto, con la salida «no lo sé» hacia una persona. Mide sus errores aparte. Un caso mal enviado parece después un fallo del agente que lo recibió.

## Comprueba que lo dominas

- Sabes qué parte de tu agente podría ser un `if`.

# 9. Procesos largos y firma humana

Clases: Aplicada 23 a 25; Profesional 38.

## Qué vas a dominar

Diseñar un proceso que espera días a una persona sin mantener nada abierto.

## La idea de fondo

El modelo contesta en segundos; quien firma, mañana. Un gestor de procesos guarda en qué punto va cada caso y qué falta. No tiene por qué ser un producto: para un caso con cinco estados basta una tabla y una clase.

```text
Pendiente --aprobar--> Aprobada --se entrega-----> Ejecutada
    |                      |
    |                      +------el pago dice no-> NoEntregada
    |                                                   |
    +------rechazar--> Rechazada <-----rechazar---------+
```

## Cuándo comprar un motor

| Una tabla de estados | Un motor de procesos |
| --- | --- |
| Pocos estados y un responsable | Muchos pasos, ramas y plazos |
| El proceso cambia una vez al año | El negocio lo cambia cada mes |
| Un equipo | Varias áreas y auditoría formal |

Si el cliente es una entidad pública, pregunta si exige BPMN 2.0: limita qué motores puedes usar.

## Cinco preguntas que evitan sorpresas

1. ¿Qué pasa si nadie firma? Plazo, suplente y qué se le dice al cliente.
2. ¿Y si las condiciones cambian mientras espera? Por eso `Aprobar` consulta otra vez el pedido y vuelve a evaluar la política.
3. ¿Y si se ejecuta dos veces? Estado comprobado y clave de idempotencia en el pago.
4. ¿Y si el pago sale y la respuesta se pierde? Repite con la misma clave: quien paga la reconoce y no paga otra vez.
5. ¿Qué ve quien firma? Un resumen escrito por el sistema con datos del sistema, no el argumento del modelo.

## Dos propuestas a la vez

«Comprobar y luego guardar» falla cuando dos procesos lo hacen al mismo tiempo. En el ejemplo son una sola operación, y una prueba lanza 50 intentos simultáneos: se crea una propuesta. En una base de datos real, usa un índice único por pedido que excluya las propuestas rechazadas.

**Un error que tuvo este ejemplo.** La primera versión solo miraba las propuestas pendientes y aprobadas. Al ejecutarse una, el pedido quedaba libre y se podía compensar otra vez: un pedido de 420.000 llegó a sumar 840.000. Las 25 pruebas de entonces no lo veían. Lo encontró el revisor de `../agentes/`. Pregunta siempre por el estado final, no solo por los intermedios.

Firmar y ejecutar tienen el mismo riesgo: comprobar el estado y cambiarlo debe ser una sola operación. En el ejemplo es un cerrojo; entre varios servidores, un `UPDATE` condicionado al estado esperado.

## Firmar y entregar, en el ejemplo

`FirmarPropuesta` y `EjecutarPropuesta` son dos casos de uso aparte. El modelo no tiene ninguna herramienta que los llame.

| Situación | Qué hace |
| --- | --- |
| Firma alguien sin permiso | Se niega y queda anotado |
| El pedido cambió mientras esperaba | Decide con los datos de ahora |
| Se pierde la respuesta del pago | Sigue aprobada; se repite con la misma clave |
| El pago se rechaza | `NoEntregada`: una persona la cierra y el pedido queda libre |

**Primero se paga y luego se anota.** Al revés, un corte dejaría como entregado algo que nadie recibió. A cambio hay que poder repetir sin pagar dos veces, y eso lo garantiza quien paga: compruébalo con tu proveedor.

**Una aprobada no se puede rechazar.** Con la respuesta perdida, quizá ya se pagó; liberar el pedido permitiría pagar otra vez. Mi primera versión no tenía `NoEntregada`, y un pago rechazado dejaba el caso sin salida. Lo encontró el revisor.

## Guardar el estado o guardar la historia

| | Estado durable | Fuente de eventos |
| --- | --- | --- |
| Se guarda | Cómo está ahora, y un registro de cambios | Cada suceso; el estado se calcula |
| Responde bien a | ¿Qué falta por firmar? | ¿Cómo estaba el 3 de marzo, y por qué? |
| Precio | La auditoría hay que añadirla | Versionar sucesos y mantener vistas; es caro entrar y salir |

Para aprobaciones suele bastar el estado con una tabla de cambios: quién, cuándo, de qué a qué. Usar eventos para avisar a otros sistemas **no** obliga a guardar el estado como eventos.

## Cancelar, deshacer, ver

Un proceso con un agente tarda lo suficiente para que alguien cambie de idea. Decide para cada estado:

- **Cancelar:** el cliente retira su reclamo. Pendiente, sí; ejecutada, ya no.
- **Deshacer:** si no existe, dilo antes de firmar.
- **Ver:** en qué paso está y quién lo tiene. «Procesando» no es un estado.

El ejemplo no tiene cancelación. Añadirla, con sus pruebas, es un ejercicio corto que obliga a tocar las tres capas.

## Comprueba que lo dominas

- Puedes apagar el servicio con diez casos pendientes, encenderlo y no perder ninguno. El ejemplo, que guarda en memoria, **no** lo cumple.

# 10. Integrar y resistir fallos

Clases: Aplicada 19 a 22; Profesional 26 a 35.

## Qué vas a dominar

Que la caída de una parte no se lleve el conjunto.

## Mensajes y eventos

| | Mensaje u orden | Evento |
| --- | --- | --- |
| Dice | «Haz esto» | «Esto ocurrió» |
| Destinatario | Uno | Los que quieran |
| Ejemplo | Ejecutar reembolso P-001 | Propuesta aprobada |
| Si nadie lo atiende | Es un error | Puede ser normal |
| Para echarse atrás | Retirarla, si aún no se ejecutó | Compensar con otra acción: lo ocurrido no se borra |

## Tácticas

| Fallo | Táctica | Cuidado |
| --- | --- | --- |
| Error pasajero | Reintentar con espera creciente | Solo si repetir no duplica efectos |
| Servicio caído | Cortar las llamadas un tiempo | Decide qué ve el cliente mientras |
| Llamada lenta | Límite de tiempo | Menor que la paciencia de quien espera |
| Mensaje que siempre falla | Cola de fallidos | Alguien la mira, con alarma |
| Guardar y avisar | Bandeja de salida en la misma transacción | El receptor debe tolerar repetidos |
| Varios sistemas en un proceso | Saga con compensaciones | Hay acciones que no se deshacen |

## Con Claude

El paquete de C# ya reintenta dos veces los errores de conexión, los límites de uso y los fallos del servidor, y respeta la espera que indica la API. Dos consecuencias:

- **No añadas otra capa de reintentos encima.** Tres intentos por fuera de tres por dentro son nueve peticiones.
- Sin entrega por partes, el límite de tiempo es de 10 minutos, y menor si pides menos de 20.000 tokens de salida. En una conversación, fija tú el que tolera quien espera.

Separa las herramientas: las que consultan se pueden repetir; las que cambian algo llevan una clave que impide hacerlo dos veces.

## Capa anticorrupción

El sistema del cliente llama `ST_CD = 7` a «retenido en aduana». Tradúcelo en el adaptador. Si llega así al modelo, tendrás que explicarlo en las instrucciones, pagarlo en cada petición y esperar que lo recuerde.

## Varios trabajadores, una cola

Cuando se acumulan casos, varios trabajadores leen de la misma cola. Dos condiciones: el mismo mensaje puede llegar dos veces, así que procesarlo dos veces debe dar lo mismo; y el orden no está garantizado. Con Claude hay un tercer límite: más trabajadores no ayudan si ya alcanzaste tu cuota de la API.

## Qué hacer con la cola de fallidos

| Decisión | Cuándo |
| --- | --- |
| Reintentar | El fallo era de un servicio que ya volvió |
| Tratar aparte | El mensaje trae algo que nadie previó: lo ve una persona |
| Descartar y avisar | Ya no sirve: el pedido se canceló |

Decídelo por tipo de fallo antes de publicar. Una respuesta de Claude rechazada o cortada **no** es un error pasajero: repetir lo mismo suele costar lo mismo y terminar igual. Va a una persona.

## Comprueba que lo dominas

- Has apagado cada dependencia, una a una, y sabes qué ve el cliente.

# 11. Cambiar un sistema que ya funciona

Clases: Aplicada 13 a 15; Profesional 24 y 32; Limpias 8.

## Qué vas a dominar

Sustituir por partes, con vuelta atrás en cada una.

## La idea de fondo

El patrón estrangulador pone una fachada delante del sistema viejo y desvía función por función. Reescribirlo todo obliga a acertar una vez con todo; esto permite equivocarse en pequeño.

## Meter un agente en un proceso existente

| Fase | Qué hace el agente | Quién responde | Se avanza cuando |
| --- | --- | --- | --- |
| Sombra | Contesta sin que nadie lo vea | La persona de siempre | Coincide en los casos revisados |
| Borrador | Prepara la respuesta | La persona edita y envía | Se edita poco |
| Parcial | Atiende un tipo de caso | El agente, con firma | Los escenarios se cumplen |
| General | Atiende lo aprobado | El agente, con muestreo | Nunca del todo: se sigue midiendo |

Es el mismo patrón: el proceso antiguo es la red de seguridad. No lo apagues hasta que el nuevo haya pasado un cierre de mes.

## Bases de datos sin cortes

Ampliar, migrar, retirar:

1. Añade la columna nueva sin quitar la vieja.
2. Escribe en las dos y copia lo anterior.
3. Lee de la nueva.
4. Retira la vieja en otra publicación.

Cada paso es compatible con la versión anterior del código. El ejemplo de migraciones del curso crea su tabla con el tipo `STRING` en SQLite, que lo trata como **numérico**: un código como `007` se guardaría como 7. Usa `TEXT`, y prueba las migraciones con el mismo motor que en producción.

## Rebanadas verticales

Cuando seguir un caso de uso obliga a abrir ocho carpetas, agrupa por función: todo lo de «proponer compensación» junto. Se repite algo de código a cambio de leerlo de una vez. Puedes empezar por un solo caso.

## Lo que hace barato el cambio

El curso de Limpias cita a Netflix: cambió una fuente de datos de una API a otra en horas porque la aplicación solo conocía la interfaz. No pude abrir el artículo original, así que tómalo como referido. La idea se comprueba en tu código: ¿cuántos archivos tocas para sustituir un proveedor?

Si el sistema del cliente es viejo, no lo reescribas en hexagonal para integrarte. Pon tu módulo limpio al lado y un adaptador en medio.

## Migraciones con número

Cada cambio de esquema es un archivo numerado que se aplica una vez y queda anotado en la propia base. Nunca edites uno ya aplicado: corrige con otro. No cuentes con «deshacer» en producción, porque recuperar una columna borrada no recupera sus datos. Si Claude escribe la migración, una persona la lee: es de lo poco que no se arregla volviendo a la versión anterior.

## Comprueba que lo dominas

- En cada fase sabes volver atrás en minutos, y lo has probado.

# 12. Vigilar la arquitectura

Clases: Aplicada 4, 9, 12 y 14; Limpias 24.

## Qué vas a dominar

Convertir una decisión en una prueba que falla sola.

## Funciones de aptitud

Una función de aptitud (*fitness function*) comprueba de forma objetiva una característica de la arquitectura. La más útil es la más simple:

```csharp
Prueba("El dominio no depende de nadie", Externas(dom).Length == 0);
Prueba("La aplicación solo depende del dominio", Externas(app) is ["Dominio"]);
```

Comprobé que sirven rompiendo el diseño en una copia: al usar Anthropic desde la aplicación falla una; al usar `HttpClient` en el dominio y abrir el estado de la propuesta fallan dos. Una regla que nunca has visto fallar no es una regla.

Para proyectos grandes, ArchUnitNET o NetArchTest permiten escribir reglas más finas.

## Qué vigilar en un sistema con modelos

| Decisión | Comprobación automática |
| --- | --- |
| Solo un módulo conoce al proveedor | Dependencias entre proyectos |
| Pagar no es una herramienta | El menú coincide con una lista aprobada |
| La política vive en un sitio | Si hay copias, una prueba las compara |
| No se guarda texto del cliente | Buscar un dato de prueba en los registros |
| El costo por caso no se dispara | Umbral en la evaluación |
| La calidad no baja | Los mismos casos antes de publicar |

## Las métricas de Robert C. Martin, con cuidado

La inestabilidad mide cuánto depende un módulo de otros. La abstracción, qué parte son interfaces. La distancia dice cuánto se aleja del equilibrio. Medidas en el ejemplo, contando solo los tres proyectos:

| Proyecto | Inestabilidad | Abstracción | Distancia |
| --- | --- | --- | --- |
| Dominio | 0,00 | 0,00 | **1,00** |
| Aplicacion | 0,50 | 0,30 | 0,20 |
| Infraestructura | 1,00 | 0,00 | 0,00 |

El dominio obtiene la peor nota posible: muchos dependen de él y no tiene interfaces. La fórmula lo coloca en la «zona de dolor». ¿Hay que llenarlo de interfaces? **No.** Son reglas concretas, pequeñas y probadas. La señal es real, porque cambiarlo afecta a todos, pero la respuesta correcta son más pruebas, no más abstracción.

Por eso no conviene sumar todo en una nota única con pesos, como propone la clase, sin mirar las partes: un total aceptable puede esconder un fallo de seguridad. Usa el total para ver tendencias y reglas de sí o no para lo que nunca debe pasar.

## Cuando el código lo escribe un agente

Llegan más cambios y más rápido. La defensa es la de siempre, pero obligatoria:

- **Ramas de uno o dos días.** Un cambio de 2.000 líneas no se revisa, se acepta.
- **Reglas en el repositorio, no en la buena voluntad.** En GitHub, un *ruleset* impide integrar sin revisión y sin pruebas en verde. En repositorios privados requiere un plan de pago.
- **Quien escribe no aprueba.** Tampoco si ambos son agentes.
- **Las pruebas de arquitectura se protegen.** Si un cambio modifica la regla y el código a la vez, exige una segunda persona.

## La forma de la pirámide

| Nivel | En un sistema con Claude | Cuándo |
| --- | --- | --- |
| Muchas | Dominio, sin red | En cada cambio |
| Bastantes | Caso de uso con modelo simulado | En cada cambio |
| Algunas | Adaptadores contra un servidor simulado o una grabación | En cada cambio |
| Pocas | Evaluación con Claude real, con presupuesto | Al cambiar instrucciones, herramientas o modelo |

La última fila no da verde o rojo: da una tasa. Fija el umbral antes de mirar el resultado.

## Comprueba que lo dominas

- Tus tres decisiones más importantes tienen una prueba.

# 13. Operar y entregar

Clases: Aplicada 18, 26, 28 y 29; Profesional 40.

## Qué vas a dominar

Saber qué ocurre en producción y poder irte.

## Qué registrar en cada caso

| Dato | Para responder |
| --- | --- |
| Identificador del caso y de la petición a la API | ¿Qué pasó exactamente? |
| Versión de instrucciones, herramientas y modelo | ¿Qué cambió? |
| Herramientas usadas y si se rechazaron | ¿Por dónde fue? |
| Tokens, costo y tiempo | ¿Cuánto cuesta un caso resuelto? |
| Salida: resuelto, escalado, tope, error | ¿Funciona? |

Sin texto del cliente por defecto. El paquete de Anthropic puede emitir trazas de OpenTelemetry por cada petición; en C# se activa añadiendo su fuente al proveedor de trazas. Revisa qué contienen antes de enviarlas a otra empresa.

## Alarmas que alguien atiende

| Alarma | Primera acción |
| --- | --- |
| Suben los escalados | ¿Cambió algo ayer? Volver a la versión anterior |
| Propuestas sin firmar fuera de plazo | Avisar al suplente |
| Costo por caso por encima del umbral | Buscar conversaciones largas |
| Bajan los casos sin motivo | Comprobar la entrada, no el modelo |

## Infraestructura como código

Describe el entorno en archivos revisables. Dos lecciones del repositorio del curso:

- Contiene un complemento de Terraform de **55 MB**. La carpeta `.terraform` no se guarda; el archivo de bloqueo, sí.
- Su recurso de entrada a Kubernetes usa un formato que dejó de servirse en la versión 1.22, un nombre con guion bajo que Kubernetes no admite y la clase `nginx`, cuyo controlador más común está retirado.

El código de infraestructura caduca. Fija versiones y vuelve a desplegar desde cero cada cierto tiempo.

## La prueba de la salida

Antes de despedirte, alguien del cliente hace esto sin tu ayuda:

1. Desplegar desde el repositorio.
2. Cambiar un plazo de la política y publicarlo.
3. Volver a la versión anterior.
4. Explicar por qué se escaló un caso de ayer.
5. Apagar el agente y seguir atendiendo.

Lo que no consiga es tu lista de pendientes.

## Seguridad antes de publicar

| Revisión | Encuentra |
| --- | --- |
| Análisis del código (SAST) | Claves escritas, consultas inseguras |
| Análisis de la aplicación en marcha (DAST) | Rutas abiertas, cabeceras |
| Dependencias | Versiones con fallos conocidos |
| Prueba de intrusión, con permiso escrito | Lo que las otras no combinan |

Para un agente añade una quinta: mensajes que intentan sacar datos ajenos o saltarse la firma, también escondidos en los datos que devuelve una herramienta.

## Romperlo a propósito

En un entorno de pruebas, apaga una dependencia cada vez y anota qué vio el cliente y qué alarma sonó. Si no sonó ninguna, ese es el hallazgo. Publica después de forma gradual: 5 % de los casos primero, el resto cuando las métricas aguanten.

## Comprueba que lo dominas

- El cliente puede operar un mes sin llamarte.

# Proyecto integrador

Lleva el piloto de reclamos de una demostración a un sistema que otro pueda recibir.

| Entrega | Está bien si |
| --- | --- |
| Contexto en una página | El cliente la corrige y la firma |
| Tres escenarios de calidad | Tienen número y orden |
| Cinco ADR | Cada uno dice cuándo se revisa |
| Código por capas | Las pruebas de arquitectura pasan y las has visto fallar |
| Pre-mortem | Cuatro causas no técnicas con dueño |
| Evaluación con Claude | Casos reales, coste y tasa de error |
| Operación | La prueba de la salida, superada |

## Siguientes pasos con el ejemplo

1. Añadir presupuesto por conversación, con su prueba.
2. Añadir el filtro de promesas y el rechazo de números no mencionados.
3. Guardar propuestas en SQL Server o PostgreSQL, con índice único.
4. Exponerlo con ASP.NET Core y trazas.
5. Añadir la cancelación de una propuesta pendiente.
6. Ejecutar la evaluación con Claude y comparar con el piloto en Python.

## Preguntas de entrevista

**¿Cómo diseñas un agente que maneja dinero?** El modelo investiga y propone. La política está en código, una persona firma y pagar no es una herramienta del modelo. Lo demuestro con pruebas que no llaman al modelo.

**¿Microservicios para los agentes?** Empiezo con un monolito modular. Separo cuando un equipo, una carga o un riesgo distinto lo exige.

**¿Cómo evitas depender de un proveedor?** Con un puerto pequeño y un conjunto de casos propio. El puerto permite cambiar el código; los casos me dicen si debo.

**¿Cómo cuidas la arquitectura sin estar presente?** Decisiones escritas con fecha de revisión y pruebas que fallan si alguien las rompe.

**Cuéntame un error de diseño.** Usa uno tuyo y real: qué decidiste, qué señal ignoraste y qué cambiaste. No lo inventes.

# Fuentes

Consultadas el 30 de diciembre de 2026.

- Building effective agents, Anthropic: https://www.anthropic.com/engineering/building-effective-agents
- SDK de C#: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/csharp
- Llamadas a herramientas: https://platform.claude.com/docs/en/agents-and-tools/tool-use/handle-tool-calls
- OpenTelemetry en el SDK: https://platform.claude.com/docs/en/manage-claude/opentelemetry/sdk
- Soporte de .NET: https://dotnet.microsoft.com/en-us/platform/support/policy/dotnet-core
- Cambios de ISO/IEC 25010:2023, arc42: https://quality.arc42.org/articles/iso-25010-update-2023
- Licencia de MediatR: https://github.com/LuckyPennySoftware/MediatR/blob/main/LICENSE.md
- ATAM, SEI: https://www.sei.cmu.edu/library/architecture-tradeoff-analysis-method-collection/
- Modelo C4: https://c4model.com/
- ADR: https://adr.github.io/
- ARCHITECTURE.md, Alex Kladov: https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html
- Arquitectura hexagonal, Alistair Cockburn: https://alistair.cockburn.us/hexagonal-architecture
- Patrón estrangulador: https://learn.microsoft.com/en-us/azure/architecture/patterns/strangler-fig
- Capa anticorrupción: https://learn.microsoft.com/en-us/azure/architecture/patterns/anti-corruption-layer
- Saga: https://learn.microsoft.com/en-us/azure/architecture/patterns/saga
- Bandeja de salida: https://microservices.io/patterns/data/transactional-outbox.html
- Gestor de procesos: https://www.enterpriseintegrationpatterns.com/patterns/messaging/ProcessManager.html
- APIs retiradas de Kubernetes: https://kubernetes.io/docs/reference/using-api/deprecation-guide/
- Retirada de Ingress NGINX: https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/
- Tipos de datos en SQLite: https://www.sqlite.org/datatype3.html
- Dobles de prueba, Martin Fowler: https://martinfowler.com/bliki/TestDouble.html
- Ley de Conway, Martin Fowler: https://martinfowler.com/bliki/ConwaysLaw.html
- Fuente de eventos: https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing
- Consumidores en competencia: https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers
- Reglas de repositorio en GitHub: https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-rulesets/about-rulesets
- Repositorio del curso Aplicada: https://github.com/platzi/curso-arquitectura-aplicada
- Repositorio del curso Limpias: https://github.com/manuelzapata/clean-architecture-example
