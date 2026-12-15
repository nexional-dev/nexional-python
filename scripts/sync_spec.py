"""Actualiza openapi/openapi-v1.json desde la API publicada (o un fichero local) y regenera.

Uso: python scripts/sync_spec.py [url-o-ruta]
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

import httpx

ROOT = Path(__file__).resolve().parent.parent
source = sys.argv[1] if len(sys.argv) > 1 else "https://api.nexional.com/v1/openapi.json"
text = httpx.get(source, timeout=30).raise_for_status().text if source.startswith("http") else Path(source).read_text(encoding="utf-8")
spec = json.loads(text)
if "openapi" not in spec or "paths" not in spec:
    sys.exit(f"{source} no parece un OpenAPI")
(ROOT / "openapi" / "openapi-v1.json").write_text(json.dumps(spec, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
subprocess.run([sys.executable, str(ROOT / "scripts" / "generate.py")], check=True)
