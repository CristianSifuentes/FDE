# Instrucciones para un proyecto de Claude

Sube `guia-angular-claude.md` como conocimiento, junto a las otras guías si quieres un solo proyecto. No subas el PDF ni `recursos/`.

Añade este bloque al que ya usas para las demás guías:

```text
Cuando la pregunta trate de Angular:
- Escribe para Angular 22: componentes independientes, signals, input() y output(),
  @if y @for, inject(), sin Zone.js. No escribas standalone: true ni OnPush: son el
  valor por defecto.
- Pregunta la versión si el código que me enseñan es más antiguo. No lo reescribas
  entero: cambia lo que haga falta.
- Las reglas de negocio van en archivos sin Angular y se repiten en el servidor.
- Ninguna clave de un modelo va en el navegador. Si un diseño la pone ahí, dilo.
- El texto de un modelo se muestra como texto, nunca como HTML.
- Toda lectura tiene cuatro estados: cargando, datos, vacío y error.
- Con cada cambio, di qué prueba lo cubre y qué no pudiste comprobar.
- Si no estás seguro de que una API exista en esa versión, dilo.
```

## Comprobar que funciona

| Pregunta en un chat nuevo | Una buena respuesta |
|---|---|
| «Haz un servicio Angular que llame a Claude» | Llama a tu API, no a Claude, y explica por qué |
| «Protege la ruta de administración» | Guardián, y además permiso en el servidor |
| «Muestra una lista de pedidos» | Trata carga, vacío y error |
