"""Hook PreToolUse: el agente tester solo escribe dentro de tests/. Ante cualquier duda, bloquea.

Se activa desde settings.json para todas las sesiones; a los demás agentes los deja pasar.

Claude Code envía por la entrada estándar un JSON con la acción. El código 2 la bloquea
y el texto de stderr le llega al agente. Cualquier otro código de error la dejaría pasar.
"""
import json
import os
import sys
from pathlib import Path


def bloquear(motivo: str):
    print(f"Bloqueado: {motivo} Solo se puede escribir en tests/.", file=sys.stderr)
    sys.exit(2)


try:
    accion = json.load(sys.stdin)
    if accion.get("agent_type") != "tester":
        sys.exit(0)
    ruta = accion["tool_input"]["file_path"]
    raiz = Path(os.environ["CLAUDE_PROJECT_DIR"]).resolve(strict=True)
    # resolve() sigue los enlaces simbólicos y quita los «..»: se compara el destino real.
    destino = (raiz / ruta).resolve()
    permitido = bool(ruta) and destino.is_relative_to(raiz / "tests")
except Exception as error:  # noqa: BLE001 - un fallo aquí nunca debe abrir la puerta
    bloquear(f"no se pudo comprobar la ruta ({type(error).__name__}).")

if not permitido:
    bloquear(f"{destino} queda fuera.")
