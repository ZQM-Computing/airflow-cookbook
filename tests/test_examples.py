"""Compile the example DAGs without importing Airflow."""

import py_compile
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


class ExampleSyntaxTest(unittest.TestCase):
    def test_examples_compile(self):
        files = sorted((ROOT / "examples").rglob("*.py"))
        self.assertTrue(files, "no example DAGs found")
        for path in files:
            with self.subTest(path=str(path.relative_to(ROOT))):
                py_compile.compile(str(path), doraise=True)

    def test_license_is_full_mit(self):
        text = (ROOT / "LICENSE").read_text(encoding="utf-8")
        self.assertIn("Permission is hereby granted, free of charge", text)
        self.assertIn("THE SOFTWARE IS PROVIDED", text)


if __name__ == "__main__":
    unittest.main()
