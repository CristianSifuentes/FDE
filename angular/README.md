# Angular con Claude

| Archivo | Para qué |
|---|---|
| `guia-angular-claude.pdf` | Leer y estudiar |
| `guia-angular-claude.md` | Dar de contexto a Claude; mismo contenido |
| `vigencia.md` | Qué se leyó, qué envejeció y qué falla en el código de los cursos |
| `instrucciones-proyecto-claude.md` | Instrucciones para un proyecto de Claude |
| `ejemplo/` | Bandeja donde una persona firma las propuestas del agente, con 26 pruebas |
| `recursos/` | Material de terceros con licencia MIT. No se publica |
| `enlaces.md` | Origen y licencia de cada recurso |

## Ejecutar el ejemplo

Necesita Node 22.22.3, 24.15 o 26. No llama a Claude ni tiene costo. Desde esta carpeta:

```bash
cd ejemplo && npm ci && npm start
```

Abre http://localhost:4200. Para las pruebas:

```bash
cd ejemplo && npm test -- --watch=false
```

## Estado

- **Ejecutado:** compilación, 26 pruebas y un recorrido en el navegador.
- **Simulado:** la API, la sesión y los borradores del agente.
- **Leído:** los 13 temarios, 17 de 335 resúmenes, parte del código de los cursos y documentación de Angular 22.
