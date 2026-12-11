from __future__ import annotations

import importlib.util
import unittest
from pathlib import Path

SCRIPT = (
    Path(__file__).resolve().parents[3]
    / "tool"
    / "ci"
    / "pre_commit"
    / "check_analysis_options.py"
)
SPEC = importlib.util.spec_from_file_location("check_analysis_options", SCRIPT)
assert SPEC and SPEC.loader
CHECKER = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CHECKER)


class ParseLinterRulesTests(unittest.TestCase):
    def test_reads_rules_under_linter_section(self) -> None:
        contents = """
include: package:flutter_lints/flutter.yaml

analyzer:
  exclude:
    - build/**

linter:
  rules:
    - prefer_relative_imports
    - prefer_const_constructors
"""
        self.assertEqual(
            CHECKER.parse_linter_rules(contents),
            {"prefer_relative_imports", "prefer_const_constructors"},
        )

    def test_ignores_commented_out_rules(self) -> None:
        contents = """
linter:
  rules:
    # - prefer_relative_imports
    - prefer_const_constructors
"""
        self.assertEqual(
            CHECKER.parse_linter_rules(contents),
            {"prefer_const_constructors"},
        )

    def test_does_not_accept_rules_outside_linter_section(self) -> None:
        contents = """
rules:
  - prefer_relative_imports
analyzer:
  exclude: []
"""
        self.assertEqual(CHECKER.parse_linter_rules(contents), set())


if __name__ == "__main__":
    unittest.main()
