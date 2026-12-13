# SPDX-License-Identifier: LGPL-2.1-or-later
"""Tests that run without FreeCAD. Run: python -m unittest discover tests"""

from __future__ import annotations

import json
import sys
import tempfile
import types
import unittest
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "tools"))

import validate  # noqa: E402


def _install_fake_registry():
    """Install a small copy of the freecad.content_provider API from PR #33933."""

    class OnConflict(Enum):
        Ignore = 0
        Override = 1
        Raise = -1

    @dataclass(kw_only=True, frozen=True)
    class ContentProvider:
        schema: str
        name: str
        label: str
        data: dict
        tags: tuple = field(default_factory=tuple)

    class ContentProviderRegistry:
        providers: dict = {}

        @classmethod
        def register(cls, provider, on_conflict=OnConflict.Raise):
            cls.providers.setdefault((provider.schema, provider.name), provider)

    mod = types.ModuleType("freecad.content_provider")
    mod.ContentProvider = ContentProvider
    mod.ContentProviderRegistry = ContentProviderRegistry
    mod.OnConflict = OnConflict
    sys.modules["freecad.content_provider"] = mod
    return ContentProviderRegistry


GOOD = {
    "schema": "freecad:cam:workholding:library",
    "name": "Example-Vises",
    "label": "Example vises",
    "tags": ["cam", "vise"],
    "maintainer": {"name": "Someone", "contact": "https://github.com/someone"},
    "data": {
        "repository": "https://github.com/someone/vises",
        "branch": "main",
        "license": "CC-BY-SA-4.0",
    },
}


class ValidateTests(unittest.TestCase):
    def setUp(self):
        self.policy = validate.load_policy()

    def check(self, record, name="Example-Vises"):
        return validate.validate_record(Path(f"{name}.json"), record, self.policy)

    def test_good_record(self):
        self.assertEqual(self.check(GOOD), [])

    def test_repo_providers_are_valid(self):
        self.assertEqual(validate.validate(ROOT), [])

    def test_bad_license(self):
        rec = json.loads(json.dumps(GOOD))
        rec["data"]["license"] = "Proprietary"
        self.assertTrue(self.check(rec))

    def test_post_needs_code_license(self):
        rec = json.loads(json.dumps(GOOD))
        rec["schema"] = "freecad:cam:postprocessor:library"
        self.assertTrue(self.check(rec))
        rec["data"]["license"] = "LGPL-2.1-or-later"
        self.assertEqual(self.check(rec), [])

    def test_license_list_needs_index(self):
        rec = json.loads(json.dumps(GOOD))
        rec["data"]["license"] = ["CC-BY-SA-4.0", "CC-BY-3.0"]
        self.assertTrue(self.check(rec))
        rec["data"]["index"] = "index.json"
        self.assertEqual(self.check(rec), [])

    def test_branches(self):
        rec = json.loads(json.dumps(GOOD))
        rec["data"]["branches"] = ["Stable", "Latest"]
        self.assertTrue(self.check(rec))  # branch "main" is not in the list
        rec["data"]["branch"] = "Stable"
        self.assertEqual(self.check(rec), [])

    def test_unknown_schema(self):
        rec = dict(GOOD, schema="freecad:unknown")
        self.assertTrue(self.check(rec))

    def test_file_name_must_match(self):
        self.assertTrue(self.check(GOOD, name="Other"))


class LoaderTests(unittest.TestCase):
    def test_register_all(self):
        registry = _install_fake_registry()
        from freecad.commons import loader

        with tempfile.TemporaryDirectory() as tmp:
            d = Path(tmp)
            (d / "Example-Vises.json").write_text(json.dumps(GOOD))
            (d / "broken.json").write_text("{not json")
            count = loader.register_all(d)
        self.assertEqual(count, 1)
        provider = registry.providers[("freecad:cam:workholding:library", "Example-Vises")]
        self.assertEqual(provider.tags, ("cam", "vise"))
        self.assertNotIn("maintainer", provider.data)


if __name__ == "__main__":
    unittest.main()
