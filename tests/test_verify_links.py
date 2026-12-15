"""Offline unit tests for Proyecto Tarea Fina link validator."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT_DIR / "scripts"))

from verify_links import extract_urls, validate_repo  # noqa: E402


class TestVerifyLinks(unittest.TestCase):
    def test_extract_urls(self) -> None:
        text = "Direct Link: https://rhythmverse.co/songfile/abc123 and mirror https://rhythmverse.co/songfile/abc123."
        self.assertEqual(extract_urls(text), ["https://rhythmverse.co/songfile/abc123"])

    def test_validate_empty_catalog_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "catalog").mkdir()
            (root / "songs").mkdir()
            (root / "catalog" / "index.json").write_text(json.dumps({"songs": []}), encoding="utf-8")
            (root / "songs" / "README.md").write_text("# Template", encoding="utf-8")
            self.assertEqual(validate_repo(root), [])

    def test_validate_song_entry_detects_missing_fields(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "catalog").mkdir()
            (root / "songs").mkdir()
            (root / "catalog" / "index.json").write_text(json.dumps({"songs": []}), encoding="utf-8")
            (root / "songs" / "Patricio Rey - Ji Ji Ji.md").write_text("# Incomplete", encoding="utf-8")
            errors = validate_repo(root)
            self.assertTrue(any("missing required field" in e for e in errors))


if __name__ == "__main__":
    unittest.main()
