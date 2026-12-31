# Arquitectura de software con Claude

| Archivo | Para qué |
|---|---|
| `guia-arquitectura-claude.pdf` | Leer y estudiar |
| `guia-arquitectura-claude.md` | Dar de contexto a Claude; mismo contenido |
| `vigencia.md` | Qué clases se leyeron, qué cambió y qué falla en el código del curso |
| `instrucciones-proyecto-claude.md` | Instrucciones para un proyecto de Claude |
| `ejemplo/` | El agente de reclamos en C#, por capas, con 47 pruebas |
| `recursos/` | Material original del curso. Es de terceros: queda en disco y no se publica en el repositorio |
| `enlaces.md` | Origen y licencia de cada recurso |

## Ejecutar el ejemplo

Necesita .NET 10 o posterior con el entorno de ejecución de .NET 10. No llama a Claude ni tiene costo.

```bash
cd ejemplo && dotnet run --project Pruebas
```

## Estado

- **Ejecutado:** 47 pruebas en verde. Las reglas de arquitectura se vieron fallar en una copia alterada.
- **Simulado:** las respuestas de Claude, a través del paquete oficial `Anthropic` 13.25.0, y el pago.
- **Sin ejecutar:** Claude real, bases de datos y Kubernetes.
- **Leído:** el resumen escrito de las 96 clases. Los videos no se vieron.
