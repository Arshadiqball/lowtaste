"""An output is kept only when it is one you already accepted."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['tasteset']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import tasteset

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, output):
    store = {}
    tasteset.accept(store, "lease", "March")
    if tasteset.score(store, "lease", output) < 1:
        return _refuse("unaccepted")
    return _keep(directory, output)
