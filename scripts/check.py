"""Genera, comprueba estilo y tipos, prueba, empaqueta y carga el paquete. Uso: python scripts/check.py"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PY = sys.executable
STEPS = [
    [PY, "scripts/generate.py"],
    [PY, "-m", "ruff", "check", "src", "scripts", "tests"],
    [PY, "-m", "ruff", "format", "--check", "src", "scripts", "tests"],
    [PY, "-m", "mypy"],
    [PY, "-m", "pytest", "-q"],
    [PY, "-m", "build", "--outdir", "dist"],
    [PY, "scripts/smoke.py"],
]

for step in STEPS:
    print("$", " ".join(step[1:]), flush=True)
    if subprocess.run(step, cwd=ROOT).returncode != 0:
        sys.exit(f"Falló: {' '.join(step[1:])}")
print("check ok")
