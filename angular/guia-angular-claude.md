---
titulo: Angular con Claude para FDE
fecha: 2026-12-30
---

# Cómo usar esta guía

Esta guía reúne los trece cursos de Angular de tu lista en un solo recorrido, puesto al día con **Angular 22.3** y orientado a lo que hace un Forward Deployed Engineer: entregar pantallas que la gente usa para trabajar con un sistema de IA.

El hilo conductor es la **bandeja de reclamos** de la carpeta `ejemplo/`. Un agente propone una compensación y una persona la revisa y la firma. Es la pantalla que le faltaba al agente de tu guía de arquitectura, con la misma política de negocio.

> **De dónde sale.** De la documentación oficial de Angular 22, del código público de los cursos y de sus temarios completos. **Solo pude leer el resumen de 17 de las 335 clases**: Platzi limitó la lectura. No es una transcripción ni sustituye a los cursos. El detalle está en `vigencia.md`.

## Qué capítulo abrir según el problema

| Si te pasa esto | Ve a |
|---|---|
| Abres un proyecto Angular antiguo y no reconoces la sintaxis | Capítulo 1 |
| La pantalla no se actualiza, o se actualiza de más | Capítulo 2 |
| No sabes si algo va en un componente, un servicio o la URL | Capítulos 3 y 5 |
| Los datos llegan tarde, fallan o se pisan | Capítulo 4 |
| Un formulario tiene reglas que dependen de otros campos | Capítulo 6 |
| Las pruebas son frágiles o nadie se fía de ellas | Capítulo 7 |
| Tienes que hacer un diálogo, una tabla o un menú accesible | Capítulo 8 |
| La página carga lenta o no aparece bien en buscadores | Capítulo 9 |
| Vas a poner un modelo detrás de la interfaz | Capítulo 10 |
| Dos aplicaciones copian el mismo código | Capítulo 11 |

## De los cursos a los capítulos

| Curso | Publicado | Capítulos |
|---|---|---|
| Angular: Creación de Aplicaciones Web | 2023 | 1 a 6 |
| Angular Avanzado | 2025 | 2, 4, 9 |
| Angular Forms, y el artículo de formularios reactivos | 2020 | 6 |
| Angular Router: Lazy Loading y Programación Modular | 2021 | 5 |
| Maquetación con Angular CDK y Tailwind CSS | 2023 | 8 |
| Pruebas Unitarias en Angular (Jest y Spectator) | 2025 | 7 |
| Unit Testing para Servicios, Componentes y Rutas | 2022 | 7 |
| Firebase con Angular 20 | 2025 | 10 |
| Monorepositorios con NX | 2025 | 11 |
| Laboratorio Lighthouse y SSR | 2023 | 9 |
| Prueba técnica de Angular | 2023 | Proyecto integrador |

# 1. El Angular de hoy

Entre el curso más antiguo y hoy hay doce versiones mayores. La idea de Angular es la misma, pero la forma de escribirlo cambió. Empieza aquí para no aprender dos veces.

## Qué cambió

| En los cursos | En Angular 22 | Qué hacer |
|---|---|---|
| `NgModule` por cada función | Componentes independientes por defecto | No escribas `standalone: true`: sobra |
| `*ngIf`, `*ngFor`, `*ngSwitch` | `@if`, `@for`, `@switch` | Hay migración automática |
| `@Input()`, `@Output()` | `input()`, `output()`, `model()` | Hay migración automática |
| Constructor con dependencias | `inject()` | Hay migración automática |
| `@Injectable({ providedIn: 'root' })` | `@Service()` para servicios únicos | Los dos valen; el nuevo no admite constructor |
| Zone.js detecta los cambios | Sin Zone.js por defecto desde la 21 | Usa signals para el estado |
| `OnPush` se activa a mano | `OnPush` por defecto desde la 22 | No lo escribas |
| Karma y Jasmine | Vitest en proyectos nuevos | Karma sigue soportado |
| Formularios reactivos | Signal Forms, estable desde la 22 | Los reactivos siguen siendo válidos |
| `@angular/animations` | `animate.enter` y `animate.leave` | El paquete está en desuso desde la 20.2 |

## Versiones y soporte

Angular 22 tiene soporte activo hasta junio de 2027 y soporte largo hasta junio de 2028. La 21 está ya en soporte largo. **La 20, la del curso de Firebase, no aparece entre las versiones con soporte.** Desde la 22 sale una versión mayor al año, con 24 meses de soporte.

Angular 22 pide Node 22.22.3, 24.15 o 26, y TypeScript 6.0. TypeScript ya va por la 7.1: no lo subas por tu cuenta, porque Angular 22 no lo admite.

## Actualizar un proyecto de cliente

1. Sube **una versión mayor cada vez** con `ng update`. Compila, prueba y confirma antes de seguir.
2. Primero la versión, después la sintaxis. Mezclar ambas hace imposible saber qué rompió qué.
3. Pasa las migraciones automáticas de una en una: `ng generate @angular/core:control-flow`, `signal-input-migration`, `inject`.
4. Quita Zone.js al final, cuando el estado ya use signals.

> **Regla de FDE.** Actualizar no es el encargo. Si el cliente te contrató para una bandeja de revisión, actualiza solo lo que te bloquee y deja escrito el resto.

## Comprueba que lo dominas

- Explica qué tres cosas de la tabla afectan al comportamiento y no solo a la sintaxis.
- Di por qué un proyecto con `*ngIf` no es una urgencia.

# 2. Signals: el estado que avisa

Una signal es una caja con un valor. Quien la lee queda apuntado, y cuando cambia, Angular actualiza solo a los apuntados. Sin Zone.js, este es el mecanismo principal para que la pantalla se entere.

## Las cinco piezas

| Pieza | Para qué | En la bandeja |
|---|---|---|
| `signal` | Un valor que cambia | El texto de búsqueda |
| `computed` | Un valor que sale de otros | Las propuestas visibles |
| `linkedSignal` | Sale de otros, pero también se edita | Una selección que vuelve al inicio al cambiar la lista |
| `effect` | Avisar a algo de fuera de Angular | No se usa |
| `resource` | Un valor que llega de forma asíncrona | La lista de la API |

```ts
protected readonly busqueda = signal('');
protected readonly visibles = computed(() => {
  const texto = this.busqueda().trim().toLowerCase();
  return this.propuestas().filter((p) => p.pedido.cliente.toLowerCase().includes(texto));
});
```

Nadie llama a «actualizar la lista». Escribir en `busqueda` basta. Esa es la ganancia: desaparece una clase entera de olvidos.

## Tres errores que verás

**Mutar en lugar de reemplazar.** Hacer `lista().push(x)` no avisa a nadie: la caja sigue siendo la misma. Escribe `lista.update((l) => [...l, x])`.

**Usar `effect` para copiar estado.** Si un efecto escribe en otra signal, casi siempre querías un `computed`. La documentación oficial es tajante: no hay situaciones donde un efecto sea bueno, solo donde es apropiado. Vale para guardar en `localStorage`, registrar o hablar con una librería de gráficos.

**Cambiar una propiedad normal desde un temporizador.** Con Zone.js funcionaba por casualidad. Sin él, la pantalla no se entera.

## ¿Y RxJS?

Sigue siendo la mejor herramienta para **eventos en el tiempo**: reintentos con espera, combinar flujos, cancelar. Las signals son mejores para **estado que se pinta**. Se unen con `toSignal` y `toObservable`. Para esperar a que alguien deje de escribir, el curso usa `debounceTime` de RxJS; Angular 22 trae `debounced`, todavía experimental.

## Comprueba que lo dominas

- Convierte un `effect` que calcula un total en un `computed`.
- Explica por qué `push` no actualiza la pantalla.

# 3. Componentes con una sola tarea

## La división que más dura

El curso de Forms habla de componentes listos y tontos. La versión útil hoy tiene tres capas:

| Capa | Sabe de | No sabe de | En el ejemplo |
|---|---|---|---|
| Regla | El negocio | Angular | `politica.ts` |
| Servicio | La API | La pantalla | `propuestas.ts` |
| Componente | Lo que se ve | Cómo se guarda | `bandeja.ts`, `revision.ts` |

La regla en TypeScript puro es la pieza que más se olvida. Se prueba sin navegador, en milisegundos, y se compara línea a línea con la del servidor.

## Hablar entre componentes

- **Padre a hijo:** `input()`. Si es imprescindible, `input.required()`: el compilador avisa al que lo olvide.
- **Hijo a padre:** `output()`. Cuenta lo que pasó («elegida»), no lo que el padre debe hacer.
- **En los dos sentidos:** `model()`. Resérvalo para controles, como una casilla propia.
- **Entre pantallas lejanas:** un servicio con signals. Es la salida al paso de datos de componente en componente que el curso llama *prop drilling*.

## Organizar por función

La guía de estilo oficial recomienda carpetas por función de negocio, no por tipo de archivo. Evita `components/`, `services/` y `pipes/` en la raíz. El ejemplo usa `reclamos/` y `sesion/`: al borrar una función, borras una carpeta.

Los nombres también se acortaron: el archivo es `bandeja.ts` y la clase `Bandeja`, sin el sufijo `Component`.

## Detalles que evitan revisiones

- `protected` para lo que solo usa la plantilla y `readonly` para lo que no se reasigna.
- `class` y `style` directos en lugar de `ngClass` y `ngStyle`.
- En `@for`, `track` por identificador. Con el índice, al ordenar se mezclan los estados de las filas.

## Comprueba que lo dominas

- Señala en un componente tuyo una regla de negocio que debería salir a un archivo sin Angular.

# 4. Datos que vienen de fuera

## Los cuatro estados

Toda petición tiene cuatro finales: cargando, con datos, vacía y con error. Los tutoriales suelen pintar uno. El cliente te llamará por los otros tres.

```ts
readonly lista = httpResource<Propuesta[]>(() => '/api/propuestas');
```

```html
@if (lista.error()) {
  <p role="alert">No se pudieron cargar. <button (click)="lista.reload()">Reintentar</button></p>
} @else if (!lista.hasValue()) {
  <p role="status">Cargando…</p>
} @else {
  @for (p of lista.value(); track p.id) { … } @empty { No hay propuestas. }
}
```

**Trampa:** leer `value()` cuando hay error lanza una excepción. Pregunta antes con `hasValue()`.

## Leer y escribir no son lo mismo

`httpResource` y `resource` son para **leer**: cancelan la petición anterior cuando cambia el parámetro. Eso, en una escritura, sería un desastre. Para guardar usa `HttpClient`.

## Cuando hay dinero, espera al servidor

La actualización optimista pinta el resultado antes de tenerlo. Va bien para un «me gusta». En la bandeja no se usa, y además se recarga **siempre**, también si falla:

```ts
try {
  await firstValueFrom(this.http.post(url, decision));
} finally {
  this.lista.reload();
}
```

¿Por qué en `finally`? Porque un error de red no significa que no se guardara. La respuesta pudo perderse a la vuelta, o alguien pudo firmar antes que tú. La única forma de saberlo es preguntar.

## Lo que TypeScript no comprueba

`http.get<Propuesta[]>()` no valida nada: es una promesa tuya al compilador. Si la API cambia un campo, te enteras en la pantalla. En los límites con sistemas ajenos, usa la opción `parse` de `httpResource` con un esquema.

## Interceptores

Un interceptor ve todas las peticiones. Sirve para la cabecera de sesión, los reintentos de lectura o el registro. Si añades un token, **comprueba el destino**: un interceptor sin filtro manda tu token a cualquier dominio al que llames.

## Comprueba que lo dominas

- Enseña los cuatro estados de una pantalla tuya.
- Explica qué pasa si se corta la red justo después de firmar.

# 5. Rutas: la URL también es estado

## Qué guardar en la URL

Filtros, pestaña, página y registro abierto. Así se puede compartir, volver atrás y recargar. En la bandeja, `?estado=Aprobada` llega al componente como una entrada más gracias a `withComponentInputBinding()`:

```ts
readonly estado = input<string>();
protected readonly filtro = computed(() => ESTADOS.find((e) => e === this.estado()) ?? 'Pendiente');
```

La segunda línea importa: cualquiera puede escribir en la URL. Se compara con una lista cerrada y lo desconocido cae al valor por defecto.

## Cargar solo lo necesario

El curso de Router divide la aplicación con módulos. Hoy basta con `loadComponent` en cada ruta. En el ejemplo, la pantalla de entrada no descarga la de revisión, que con los formularios pesa 57 kB sin comprimir.

## Guardianes: comodidad, no seguridad

```ts
export const conSesion: CanActivateFn = (_ruta, estado) =>
  inject(Sesion).persona() ? true : inject(Router).createUrlTree(['/entrar'], { queryParams: { volver: estado.url } });
```

Dos lecciones que corrigen lo que verás en los cursos:

1. **Devuelve el destino; no navegues.** El curso de Firebase llama a `navigate()` y devuelve `false`. La documentación pide no hacerlo: devuelve un `UrlTree` o un `RedirectCommand`.
2. **Un guardián no protege datos.** Todo lo que corre en el navegador se puede modificar. La API comprueba la sesión y el permiso en cada petición.

## Comprueba que lo dominas

- Copia la URL de una pantalla filtrada en otra ventana. ¿Se ve lo mismo?
- Llama a tu API sin pasar por la pantalla. ¿Te deja?

# 6. Formularios con reglas

## Cuál elegir

| Situación | Elige |
|---|---|
| Aplicación nueva con signals en Angular 22 | Signal Forms |
| Ya hay formularios reactivos que funcionan | Reactivos: no los reescribas |
| Vas migrando poco a poco | Signal Forms con `compatForm` |
| Un campo suelto | Una signal y un evento |

El curso de Forms enseña los reactivos a fondo, y la mayoría de los proyectos de cliente los usa. Vale la pena dominarlos. Lo que cambió es la recomendación para código nuevo.

## Las reglas, juntas

```ts
formulario = form(this.modelo, (campo) => {
  required(campo.decision, { message: 'Elige aprobar o rechazar.' });
  required(campo.motivo, {
    message: 'Explica por qué la rechazas.',
    when: ({ valueOf }) => valueOf(campo.decision) === 'rechazar',
  });
});
```

La validación condicionada, que en el curso ocupa una clase entera de suscripciones, son tres líneas. Los tipos salen del modelo.

| En el curso | En Signal Forms |
|---|---|
| `FormGroup`, `FormBuilder` | Una signal con el objeto |
| `Validators.required` | `required(campo.x)` |
| Validador de grupo | `validate` leyendo otros campos |
| `setValidators` al cambiar un campo | `when` |
| Validador asíncrono | `validateAsync`, `validateHttp` |
| `FormArray` | Un arreglo en el modelo |
| `ControlValueAccessor` | Un componente con `value = model()` |

## Enviar bien

- `submit` marca los campos, valida, ejecuta y evita el doble envío.
- No desactives el botón porque el formulario sea inválido: la persona no sabrá qué falta. Deja pulsar y enseña los errores. Desactívalo solo mientras se envía.
- Los errores del servidor también van en el formulario, con palabras de persona.

## Qué no enviar

La bandeja manda la decisión y el motivo. **No manda quién firma.** Eso lo pone el servidor desde la sesión. Si el navegador dijera «firmó Ana», cualquiera podría firmar como Ana. Pasa lo mismo con el precio, el descuento o el rol.

## Comprueba que lo dominas

- Encuentra en un formulario tuyo un dato que el servidor debería calcular por su cuenta.

# 7. Pruebas que protegen

## De cuatro cursos a una idea

Los cursos usan Jasmine con Karma (2022) y Jest con Spectator (2025). Un proyecto nuevo trae **Vitest**. Cambia la herramienta; la forma no: preparar, actuar, comprobar.

| Jasmine | Jest | Vitest |
|---|---|---|
| `jasmine.createSpy()` | `jest.fn()` | `vi.fn()` |
| `spyOn(o, 'm').and.returnValue(x)` | `jest.spyOn(o, 'm').mockReturnValue(x)` | `vi.spyOn(o, 'm').mockReturnValue(x)` |
| `fakeAsync` y `tick` | `fakeAsync` y `tick` | `vi.useFakeTimers()` y `await` |
| `HttpClientTestingModule` | `provideHttpClientTesting()` | `provideHttpClientTesting()` |
| `RouterTestingModule` | `RouterTestingModule` | `provideRouter` y `RouterTestingHarness` |

Dos avisos. `fakeAsync` **falla** en un proyecto nuevo, porque necesita Zone.js; lo comprobé en el ejemplo. Y para migrar pruebas antiguas hay un asistente, `ng g @schematics/angular:refactor-jasmine-vitest`, marcado como experimental.

## Qué probar

1. **Las reglas**, con una tabla de casos y los límites exactos: el día 30 pasa y el 31 no.
2. **Las pantallas**, con rutas, guardián, servicio y plantilla reales. Solo la red es falsa.
3. **Lo que sale por la red:** qué se envía y qué no.

Los cursos aíslan cada componente con dobles de todo. Es útil para aprender, pero esas pruebas pasan aunque las piezas no encajen. Con `RouterTestingHarness`, una sola prueba recorre la pantalla como una persona.

```ts
it('el texto del modelo se muestra, no se ejecuta', async () => {
  await abrir('/propuestas/P-1', [propuesta({ borrador: '<img src=x onerror="alert(1)"> Hola' })]);
  expect($('blockquote img')).toBeNull();
});
```

## Ver fallar la prueba

Una prueba que nunca viste en rojo no demuestra nada. En el ejemplo rompí el código a propósito:

| Cambio | ¿Lo detectaron? |
|---|---|
| El guardián deja pasar a todos | Sí |
| El borrador del modelo se pinta como HTML | Sí |
| El plazo de 30 días pasa a ser de 29 | Sí |
| La pantalla deja aprobar contra la política | Sí |
| No se recarga después de firmar | Sí |
| El servidor simulado no aplica la política | Sí |

La cobertura mide líneas ejecutadas, no errores que detectarías. Úsala para encontrar zonas sin tocar, no como meta.

## Comprueba que lo dominas

- Rompe una regla de tu proyecto. ¿Qué prueba se pone en rojo?

# 8. Interfaz: CDK, Aria y Tailwind

El curso de maquetación construye un tablero al estilo de Trello con el CDK: comportamiento sin apariencia. La idea sigue vigente: **no escribas a mano un diálogo ni un menú**. El foco, el teclado y el lector de pantalla llevan más trabajo que el dibujo.

## Qué pieza usar

| Necesitas | Usa |
|---|---|
| Diálogo, capa flotante, arrastrar, tabla, lista larga | `@angular/cdk` |
| Menú, pestañas, acordeón, selector, árbol accesibles | `@angular/aria` |
| Componentes ya vestidos | `@angular/material` |
| Un desplegable de una sola sección | `<details>`, sin librería |

`@angular/aria` no existía cuando se grabó el curso. Para acordeones y menús nuevos, míralo antes que el CDK.

## Listas y tablas

- **Lista virtual** solo cuando haya cientos de filas y lo notes. Rompe la búsqueda del navegador.
- El curso filtra en el navegador. Con miles de registros, filtra y pagina en el servidor.
- **Arrastrar necesita otra vía.** Añade un botón «Mover a…»: hay quien no puede arrastrar.

## Tailwind

La versión 4 se instala con `ng add tailwindcss` y se configura en CSS, no en `tailwind.config.js`. No construyas clases por partes: `'bg-' + color + '-700'` no aparece en el resultado, porque Tailwind busca nombres completos. El botón del curso lo resuelve bien, con un mapa de nombres enteros.

## Accesibilidad mínima antes de entregar

1. Recorre la pantalla solo con el tabulador.
2. Cada campo tiene su `<label>`.
3. Los errores usan `role="alert"` y no dependen solo del color.
4. Al cambiar de ruta, el foco va al título. Angular no lo hace solo, y **el ejemplo todavía no lo hace**: es un buen primer ejercicio.

## Comprueba que lo dominas

- Usa tu pantalla cinco minutos sin ratón.

# 9. Rendimiento y servidor

## Mide, cambia, vuelve a medir

El laboratorio de Lighthouse tiene el orden correcto. Mide con la compilación de producción y en un teléfono simulado. `ng serve` no sirve para medir.

| Síntoma | Primera causa que mirar | Solución |
|---|---|---|
| Tarda en verse lo principal | Imagen grande | `NgOptimizedImage` con `priority` |
| Mucho JavaScript inicial | Todo en un archivo | `loadComponent`, `@defer` |
| La página salta al cargar | Imágenes sin medidas | `width` y `height` |
| Se traba al escribir | Lista enorme o cálculo en la plantilla | `computed`, paginar |

## ¿Necesitas servidor?

| Pantalla | Modo |
|---|---|
| Herramienta interna con sesión, como la bandeja | Cliente. No añadas servidor |
| Página pública que cambia poco | Prerenderizado |
| Producto o artículo que cambia y debe aparecer en buscadores | Servidor |

Angular permite elegir por ruta con `RenderMode`. El curso Avanzado lo usa así: tiendas en cliente, «conócenos» prerenderizado y el resto en servidor.

Con servidor aparecen dos obligaciones. `window` y `localStorage` no existen al generar la página: usa `afterNextRender`. Y no guardes datos de una persona en variables globales del servidor, porque las compartirían todas.

## Hidratación

Es dar vida al HTML que ya llegó. La repetición de eventos guarda los clics hechos antes de que la página esté lista, y la hidratación incremental, con `@defer (hydrate on …)`, retrasa el JavaScript de cada zona.

## Lo que ya no compila

El código del curso Avanzado es de Angular 19 y usa nombres que desaparecieron. Lo comprobé contra la 22.3:

| En el curso | En Angular 22 |
|---|---|
| `provideExperimentalZonelessChangeDetection()` | No hace falta |
| `provideServerRouting(rutas)` | `provideServerRendering(withRoutes(rutas))` de `@angular/ssr` |
| `resource({ request, loader })` | `resource({ params, loader })` |
| `rxResource({ request, loader })` | `rxResource({ params, stream })` |
| `withFetch()` | En desuso: `fetch` es el valor por defecto |

## Comprueba que lo dominas

- Di por qué una bandeja interna no necesita servidor.

# 10. Una interfaz para un agente

## La clave nunca va en el navegador

El curso de Firebase llama a Gemini desde Angular, con la clave en `environment.ts` y en la dirección de la petición. Sirve para una demostración local. **No lo publiques así.** `environment.ts` se compila dentro del JavaScript que descarga cada visitante. La documentación de Google lo dice expresamente: no expongas la clave en el cliente en producción; usa un servidor intermedio. Con Claude vale lo mismo.

```text
Navegador  →  tu API  →  Claude
 sesión       clave, límites, permisos,
              política y registro
```

La configuración web de Firebase es otra cosa: su `apiKey` identifica el proyecto y es pública por diseño. Lo que protege los datos son las **reglas de seguridad**. El repositorio del curso no incluye archivo de reglas, y filtrar por usuario en la consulta no impide pedir lo de otro. Escribe las reglas y pruébalas antes de guardar una conversación real.

## Lo que escribe un modelo es texto ajeno

- Píntalo con `{{ }}`. Nada de `innerHTML` ni `bypassSecurityTrustHtml`.
- Si necesitas formato, convierte Markdown con una librería y limpia el resultado.
- No abras ni cargues sola una dirección que venga del modelo: puede llevarse datos.

## Cinco decisiones de diseño

1. **Separa la propuesta del hecho.** «Borrador del agente» y «Aprobada por Ana» no se parecen en pantalla.
2. **Enseña con qué decidir.** Pedido, monto y motivo, al lado del borrador.
3. **La persona elige; nada viene marcado.** Con «Aprobar» ya seleccionado, firmar es un reflejo.
4. **Di por qué no.** «Pasaron más de 30 días desde la entrega» sirve; un botón gris no.
5. **Deja rechazar con motivo.** Esos motivos son tu próximo conjunto de evaluación.

## Respuestas largas

Si la respuesta llega por partes, la opción `stream` de `resource` acepta una fuente que sigue cambiando. Añade un botón para detenerla, no muevas la vista si la persona está leyendo arriba y anuncia el final al lector de pantalla, no cada palabra.

## Comprueba que lo dominas

- Compila tu aplicación y busca la clave en `dist/`. No debe estar.
- Explica quién vuelve a aplicar la política y por qué.

# 11. Monorepositorio, calidad y entrega

## Cuándo

Un monorepositorio compensa cuando **dos aplicaciones comparten código que cambia a la vez**. Para una sola aplicación, `ng new` y carpetas bastan. Nx añade caché, grafo de dependencias y fronteras; también una herramienta más que aprender y actualizar.

## Fronteras que se comprueban

Se etiqueta cada proyecto y se declara quién puede usar a quién. El analizador falla si alguien se salta la regla. En la guía de arquitectura lo llamamos función de aptitud.

> **Compruébalo rompiéndolo.** En el repositorio del curso, el `project.json` del servidor define `tags` dos veces: primero `scope:api` y al final una lista vacía. En JSON gana la última, así que el servidor queda sin etiqueta y sus restricciones no se aplican. Nada avisa. Importa algo prohibido y mira si falla.

## El flujo de integración

```text
instalar → formato y análisis → pruebas → compilar → publicar
```

- `npm ci`, no `npm install`.
- `nx affected` ejecuta solo lo que cambió. El comentario del curso dice «proyectos afectados», pero su orden es `run-many`, que los ejecuta todos.
- Evita `--legacy-peer-deps`: oculta versiones incompatibles.
- Pon presupuestos de tamaño en `angular.json`. El ejemplo avisa a los 500 kB y pesa 276.

## Publicar

Compilar deja archivos estáticos en `dist/`. Sirven Firebase Hosting, Vercel, Netlify, Azure Static Web Apps o el servidor del cliente. Todos necesitan lo mismo: **enviar las rutas desconocidas a `index.html`**. Sin eso, recargar en `/propuestas/P-1` da 404.

Los archivos de `environments` cambian la dirección de la API entre pruebas y producción. No guardan secretos.

## Comprueba que lo dominas

- Provoca un fallo en cada paso del flujo y mira si se detiene.

# 12. Programar Angular con Claude

Angular cambia más rápido que lo que un modelo recuerda. Sin contexto, es fácil recibir módulos, `*ngIf` y `@Input()`. Se arregla con tres cosas.

## 1. Las reglas oficiales

El equipo de Angular publica un archivo de buenas prácticas para modelos. Está en `recursos/angular-oficial/best-practices.md`. Cópialo en tu `CLAUDE.md` o enlázalo con `@`, y añade debajo lo propio de tu proyecto.

## 2. El servidor MCP de Angular

Da a Claude la documentación de tu versión y herramientas para compilar y probar. Se conecta desde la carpeta del proyecto:

```bash
claude mcp add angular-cli -- npx -y @angular/cli mcp
```

La documentación de Angular lo marca como experimental. Hay también habilidades oficiales en `github.com/angular/skills`. Revisa lo que instalas: son instrucciones que Claude seguirá.

## 3. Una petición que se pueda comprobar

```text
En src/app/reclamos añade el foco al título cuando se abre una revisión.

Contexto: Angular 22, sin Zone.js, signals. Sigue CLAUDE.md.
Límites: no añadas dependencias ni toques politica.ts.
Terminado cuando: hay una prueba que navega a /propuestas/P-1 y comprueba
que el foco está en el h1; la viste fallar antes; ng test y ng build pasan.
Dime qué no pudiste comprobar.
```

## Qué revisar en lo que te devuelve

| Mira | Porque |
|---|---|
| APIs que no conoces | Puede haberlas inventado o ser de otra versión |
| `effect` que escribe signals | Suele ser un `computed` |
| `any` y `as` | Tapan un error de tipos |
| `subscribe` sin fin | Fuga de memoria |
| `innerHTML`, `bypassSecurityTrust…` | Puerta a código ajeno |
| Pruebas que solo dicen «se crea» | No protegen nada |

# Proyecto integrador

La prueba técnica de Platzi es una lista de tareas con pruebas de extremo a extremo. Hazla para practicar velocidad. Para tu perfil de FDE, haz crecer la bandeja:

1. **Foco en el título** al cambiar de ruta, con su prueba.
2. **API real** con el ejemplo en C# de `../arquitectura/ejemplo`. Borra `api-simulada.ts`; las pantallas no deberían cambiar.
3. **Sesión real** con cookie `HttpOnly` y protección contra peticiones falsificadas.
4. **Motivos de rechazo** guardados y revisados cada semana.
5. **Una prueba con navegador** del camino completo.
6. **Cinco personas** usándola sin que les expliques nada. Apunta dónde dudan.

## Preguntas de entrevista

- ¿Qué cambia para quien programa al quitar Zone.js?
- ¿Cuándo un `effect` es correcto?
- Un guardián bloquea la ruta de administración. ¿Está protegida?
- ¿Por qué la bandeja no pinta «Aprobada» antes de que responda el servidor?
- El cliente quiere llamar al modelo desde el navegador para ahorrarse el servidor. ¿Qué le dices?
- Heredas un Angular 14 con módulos y Karma. ¿Qué haces la primera semana?

# Fuentes

Consultadas el 30 de diciembre de 2026, en la documentación de la versión 22.3.4.

- Versiones y soporte: https://angular.dev/reference/releases y https://angular.dev/reference/versions
- Sin Zone.js: https://angular.dev/guide/zoneless
- Signals, efectos y recursos: https://angular.dev/guide/signals
- Lectura con signals: https://angular.dev/guide/http/http-resource
- Signal Forms: https://angular.dev/guide/forms/signals/overview
- Comparación de formularios: https://angular.dev/guide/forms/signals/comparison
- Guardianes: https://angular.dev/guide/routing/route-guards
- Pruebas: https://angular.dev/guide/testing
- Migrar a Vitest: https://angular.dev/guide/testing/migrating-to-vitest
- Servidor y modos: https://angular.dev/guide/ssr
- Angular Aria: https://angular.dev/guide/aria/overview
- Tailwind: https://angular.dev/guide/tailwind
- Seguridad: https://angular.dev/best-practices/security
- Guía de estilo: https://angular.dev/style-guide
- Angular y modelos: https://angular.dev/ai/develop-with-ai y https://angular.dev/ai/mcp
- Claves de Gemini: https://ai.google.dev/gemini-api/docs/api-key
- Reglas de Firebase: https://firebase.google.com/docs/rules
- Fronteras en Nx: https://nx.dev/docs/features/enforce-module-boundaries
