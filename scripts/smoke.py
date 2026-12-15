"""Instala la wheel recién construida en un entorno aislado y la importa."""

from __future__ import annotations

import re
import subprocess
import sys
import tempfile
import venv
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
version = re.search(r'^version = "([^"]+)"', (ROOT / "pyproject.toml").read_text(encoding="utf-8"), re.M).group(1)  # type: ignore[union-attr]
wheel = ROOT / "dist" / f"nexional-{version}-py3-none-any.whl"
if not wheel.exists():
    sys.exit(f"No existe {wheel}")

with tempfile.TemporaryDirectory() as tmp:
    venv.create(tmp, with_pip=True)
    py = Path(tmp) / ("Scripts/python.exe" if sys.platform == "win32" else "bin/python")
    subprocess.run([str(py), "-m", "pip", "install", "-q", str(wheel)], check=True)
    code = (
        "import nexional, nexional.types as t; from nexional import webhooks; "
        f"assert nexional.__version__ == {version!r}, 'src/nexional/_version.py no coincide con pyproject.toml'; "
        "c = nexional.Nexional(api_key='nxk_test_x'); assert callable(c.list_contacts); "
        "assert 'reservation.created' in t.WEBHOOK_EVENT_TYPES; print('smoke ok', nexional.__version__)"
    )
    subprocess.run([str(py), "-I", "-c", code], check=True, cwd=tmp)
