"""Prueba el hook como lo llama Claude Code: un proceso aparte, JSON por la entrada y código de salida."""
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
HOOK = RAIZ / ".claude/hooks/solo_pruebas.py"
AGENTES = RAIZ / ".claude/agents"


class Hook(unittest.TestCase):
    def setUp(self):
        carpeta = tempfile.TemporaryDirectory()
        self.addCleanup(carpeta.cleanup)
        self.raiz = Path(carpeta.name)
        (self.raiz / "tests").mkdir()
        (self.raiz / "reclamos").mkdir()

    def codigo(self, entrada, raiz=None):
        texto = entrada if isinstance(entrada, str) else json.dumps(entrada)
        entorno = {**os.environ, "CLAUDE_PROJECT_DIR": str(raiz or self.raiz)}
        return subprocess.run([sys.executable, HOOK], input=texto, text=True, env=entorno, capture_output=True).returncode

    def escribir(self, ruta):
        return self.codigo({"agent_type": "tester", "tool_name": "Write", "tool_input": {"file_path": str(ruta)}})

    def test_deja_escribir_en_tests(self):
        self.assertEqual(self.escribir(self.raiz / "tests/test_nuevo.py"), 0)
        self.assertEqual(self.escribir("tests/sub/test_nuevo.py"), 0)

    def test_bloquea_fuera(self):
        (self.raiz / "tests/atajo").symlink_to(self.raiz / "reclamos")
        for ruta in ("reclamos/politica.py", "tests/../reclamos/politica.py", "tests/atajo/politica.py",
                     "tests_falsos/x.py", "/etc/hosts", ".claude/settings.json", ""):
            with self.subTest(ruta):
                self.assertEqual(self.escribir(ruta), 2)

    def test_no_estorba_a_los_demas(self):
        otro = {"tool_name": "Write", "tool_input": {"file_path": "reclamos/politica.py"}}
        self.assertEqual(self.codigo(otro), 0)
        self.assertEqual(self.codigo({**otro, "agent_type": "Explore"}), 0)

    def test_si_algo_falla_bloquea(self):
        self.assertEqual(self.codigo("esto no es json"), 2)
        self.assertEqual(self.codigo({"agent_type": "tester", "tool_input": {}}), 2)
        self.assertEqual(self.codigo({"agent_type": "tester", "tool_input": {"file_path": "tests/a.py"}}, raiz="/no/existe"), 2)


class Permisos(unittest.TestCase):
    """Si alguien añade Bash a estos agentes, la garantía desaparece. Que falle una prueba."""

    def herramientas(self, agente):
        linea = next(l for l in (AGENTES / f"{agente}.md").read_text(encoding="utf-8").splitlines() if l.startswith("tools:"))
        return {t.strip() for t in linea.removeprefix("tools:").split(",")}

    def test_minimos(self):
        self.assertEqual(self.herramientas("revisor-reclamos"), {"Read", "Grep", "Glob"})
        self.assertEqual(self.herramientas("tester"), {"Read", "Grep", "Glob", "Edit", "Write"})

    def test_el_hook_esta_activado_y_bloquea_si_falla(self):
        ajustes = json.loads((RAIZ / ".claude/settings.json").read_text(encoding="utf-8"))
        [grupo] = ajustes["hooks"]["PreToolUse"]
        self.assertEqual(grupo["matcher"], "Edit|Write")
        self.assertIn("solo_pruebas.py", grupo["hooks"][0]["command"])
        self.assertEqual(grupo["hooks"][0]["onFailure"], "block")
