# SPDX-License-Identifier: LGPL-2.1-or-later
# SPDX-FileNotice: Part of the FreeCAD Commons project.

"""Load provider records from JSON files and register them."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

PROVIDERS_DIR = Path(__file__).resolve().parents[2] / "providers"

# Keys in a provider file that map to ContentProvider fields.
_FIELDS = ("schema", "name", "label", "data", "tags")


def _log(message: str, level: str = "Log") -> None:
    try:
        import FreeCAD

        getattr(FreeCAD.Console, f"Print{level}")(f"FreeCAD Commons: {message}\n")
    except ImportError:
        print(f"FreeCAD Commons: {message}")


def iter_provider_files(directory: Path = PROVIDERS_DIR):
    """Return the provider JSON files, in a stable order."""
    if not directory.is_dir():
        return []
    return sorted(p for p in directory.rglob("*.json") if p.is_file())


def read_provider(path: Path) -> dict[str, Any]:
    """Read one provider file and return the ContentProvider keyword arguments."""
    with path.open(encoding="utf-8") as f:
        record = json.load(f)
    kwargs = {key: record[key] for key in _FIELDS if key in record}
    kwargs["tags"] = tuple(kwargs.get("tags", ()))
    return kwargs


def register_all(directory: Path = PROVIDERS_DIR) -> int:
    """Register all providers in ``directory``. Return the number registered."""
    try:
        from freecad.content_provider import (
            ContentProvider,
            ContentProviderRegistry,
            OnConflict,
        )
    except ImportError:
        _log("this FreeCAD version has no content provider registry. Skipped.", "Warning")
        return 0

    count = 0
    for path in iter_provider_files(directory):
        try:
            provider = ContentProvider(**read_provider(path))
            # The Commons does not replace a provider that another addon registered.
            ContentProviderRegistry.register(provider, on_conflict=OnConflict.Ignore)
            count += 1
        except Exception as exc:  # one bad record must not stop the others
            _log(f"cannot register {path.name}: {exc}", "Error")
    _log(f"registered {count} provider(s).")
    return count
