# Vigencia y cobertura

Fecha: 30 de diciembre de 2026. Referencia: Angular 22.3.4.

## Qué se leyó

| Curso | Clases | Resúmenes leídos | Código leído |
|---|---|---|---|
| Angular: Creación de Aplicaciones Web | 71 | 16 (de la 3 a la 18) | No |
| Angular Avanzado | 36 | 0 | Parte de la rama final |
| Angular Forms | 37 | 0 | No |
| Angular Router y programación modular | 25 | 0 | No |
| Angular CDK y Tailwind | 24 | 0 | Parte de la última rama |
| Pruebas Unitarias en Angular | 23 | 0 | Solo la lista de pruebas |
| Unit Testing: Servicios | 25 | 0 | Parte de la última rama |
| Unit Testing: Componentes | 23 | 0 | Parte de la última rama |
| Unit Testing: Rutas | 20 | 0 | Parte de la última rama |
| Firebase con Angular 20 | 21 | 1, en parte | Servicios, guardián y configuración |
| Monorepositorios con NX | 17 | 0 | Configuración y flujo de integración |
| Laboratorio Lighthouse y SSR | 8 | 0 | Solo la presentación |
| Prueba técnica | 5 | 0 | Solo la presentación |
| **Total** | **335** | **17** | |

Los trece temarios se leyeron completos. De los resúmenes se tomó la idea principal y los apartados, no el texto entero. Los videos no se vieron. Del artículo de formularios reactivos del blog solo cargó un comentario, así que no se usó.

**Por qué tan pocos.** Avancé clases de forma automática en tres pestañas y Platzi respondió con el error 429 (demasiadas peticiones) y una verificación humana. Paré en ese punto. En varias clases de Avanzado y Firebase la página no mostró resumen al leerla; no pude confirmar si no existe o si tardaba en cargar. En las de Unit Testing para Servicios, la que abrí no lo tenía.

Los capítulos que dependen más de la documentación oficial que del curso son el 5, el 6 y el 9.

## Qué envejeció

| Curso | Versión del código | Qué sigue sirviendo | Qué no copies |
|---|---|---|---|
| Creación de Aplicaciones Web | 17 | Signals, componentes, rutas | `*ngIf`, `*ngFor`, decoradores |
| Avanzado | 19 | SSR, `@defer`, metadatos | Nombres experimentales: ya no compilan |
| Forms | 10 | Formularios reactivos, accesibilidad | Suscripciones para validar; los tipos eran débiles |
| Router | 12, estimada | Guardianes, precarga, URL | Módulos por función |
| CDK y Tailwind | 14 | Arrastrar, diálogos, tablas | Configuración de Tailwind 3 |
| Pruebas Unitarias | 19 | Qué probar y cómo aislar | Instalar Jest en un proyecto nuevo sin motivo |
| Unit Testing (tres) | 13 | Casos, dobles, errores HTTP | `fakeAsync`, módulos de prueba, Node 14 en el flujo |
| Firebase | 20 | Autenticación, tiempo real, publicación | La clave de Gemini en el navegador |
| NX | 20.1, con Nx 21.4 | Bibliotecas, etiquetas, caché | `--legacy-peer-deps`, la etiqueta duplicada |

Las versiones de Forms y Router salen de su fecha de publicación y su temario; el resto, de su `package.json`, salvo la del primer curso, que sale de su título.

## Errores encontrados en el código de los cursos

| Dónde | Qué pasa | Consecuencia |
|---|---|---|
| Firebase, `environment.ts` y `gemini.ts` | Clave de Gemini en el cliente y en la dirección | Cualquier visitante puede copiarla |
| Firebase, repositorio | No hay archivo de reglas de Firestore | El repositorio no muestra qué protege los mensajes |
| Firebase, `auth-guard.ts` | Navega y devuelve `false` | La documentación pide devolver `UrlTree` |
| NX, `packages/server/project.json` | `tags` definido dos veces; gana la vacía | Las fronteras no se aplican al servidor |
| NX, `ci.yml` | El comentario dice «afectados» y la orden ejecuta todos | Flujo más lento de lo que parece |
| Avanzado, `locations.component.ts` | No mira si la respuesta fue correcta | Un error de la API se trata como datos |

La clave del repositorio de Firebase no se usó ni se copió. No se ejecutó el código de los cursos.

## Comprobado aquí

- El ejemplo compila y sus 26 pruebas pasan con Angular 22.3 y Node 26.
- Seis roturas a propósito: las seis hicieron fallar alguna prueba.
- Recorrido en navegador: entrar, validar, aprobar y ver una propuesta fuera de plazo.
- `npm audit`: 0 vulnerabilidades conocidas ese día.
- Los nombres retirados de Angular se comprobaron con el compilador o con los tipos publicados.

## Sin comprobar

- Una API real, Claude, Firebase, Nx y la publicación en un servidor.
- Lector de pantalla y otros navegadores.

## Revisar cuando

Salga Angular 23 (prevista para junio de 2027), `debounced` o los recursos de ruta dejen de ser experimentales, o el servidor MCP cambie de estado.
