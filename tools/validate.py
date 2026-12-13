#!/usr/bin/env python3
# SPDX-License-Identifier: LGPL-2.1-or-later
"""
Validate the provider records in providers/.

Run: python tools/validate.py
The CI runs this check on each pull request. It uses only the standard library.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
NAME_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{1,63}$")
TAG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
ALLOWED_KEYS = {"schema", "name", "label", "data", "tags", "maintainer"}
REQUIRED_KEYS = {"schema", "name", "label", "data", "maintainer"}


def load_policy(root: Path = ROOT) -> dict:
    with (root / "schemas.json").open(encoding="utf-8") as f:
        return json.load(f)


def validate_record(path: Path, record: object, policy: dict) -> list[str]:
    errors: list[str] = []
    err = errors.append
    if not isinstance(record, dict):
        return [f"{path}: the top level must be an object"]

    missing = REQUIRED_KEYS - record.keys()
    if missing:
        err(f"{path}: missing keys {sorted(missing)}")
    unknown = record.keys() - ALLOWED_KEYS
    if unknown:
        err(f"{path}: unknown keys {sorted(unknown)}")

    schema = record.get("schema")
    if schema not in policy["schemas"]:
        err(f"{path}: schema {schema!r} is not in schemas.json")

    name = record.get("name", "")
    if not isinstance(name, str) or not NAME_RE.match(name):
        err(f"{path}: name {name!r} is not valid")
    elif path.stem != name:
        err(f"{path}: the file name must be {name}.json")

    if not isinstance(record.get("label"), str) or not record.get("label", "").strip():
        err(f"{path}: label must be a non-empty string")

    tags = record.get("tags", [])
    if not isinstance(tags, list) or not all(isinstance(t, str) and TAG_RE.match(t) for t in tags):
        err(f"{path}: tags must be a list of lowercase words")

    maint = record.get("maintainer")
    if not isinstance(maint, dict) or not maint.get("name") or not maint.get("contact"):
        err(f"{path}: maintainer must have 'name' and 'contact'")

    data = record.get("data")
    if not isinstance(data, dict):
        err(f"{path}: data must be an object")
        return errors

    repo = data.get("repository", "")
    if not isinstance(repo, str) or not repo.startswith("https://"):
        err(f"{path}: data.repository must be an https URL")
    if not isinstance(data.get("branch"), str) or not data.get("branch"):
        err(f"{path}: data.branch is required")
    branches = data.get("branches")
    if branches is not None:
        if not isinstance(branches, list) or not all(isinstance(b, str) and b for b in branches):
            err(f"{path}: data.branches must be a list of branch names")
        elif data.get("branch") not in branches:
            err(f"{path}: data.branch must be one of data.branches")
    if "path" in data and (not isinstance(data["path"], str) or data["path"].startswith(("/", ".."))):
        err(f"{path}: data.path must be a relative path in the repository")

    lic = data.get("license")
    kind = "code" if schema in policy.get("executable_schemas", []) else "data"
    allowed = policy["licenses"][kind]
    lics = lic if isinstance(lic, list) else [lic]
    if not lics or any(item not in allowed for item in lics):
        err(f"{path}: data.license {lic!r} is not allowed for {kind}; use one or a list of {allowed}")
    if isinstance(lic, list) and len(lic) > 1 and not data.get("index"):
        err(f"{path}: a source with more than one license needs data.index (per-item licenses)")
    return errors


def validate(root: Path = ROOT) -> list[str]:
    policy = load_policy(root)
    errors: list[str] = []
    seen: dict[tuple[str, str], Path] = {}
    for path in sorted((root / "providers").rglob("*.json")):
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f"{path}: invalid JSON: {exc}")
            continue
        errors += validate_record(path, record, policy)
        if isinstance(record, dict):
            key = (record.get("schema"), record.get("name"))
            if key in seen:
                errors.append(f"{path}: duplicates {seen[key]}")
            seen[key] = path
    return errors


def main() -> int:
    errors = validate()
    for e in errors:
        print(e, file=sys.stderr)
    print("OK" if not errors else f"{len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
