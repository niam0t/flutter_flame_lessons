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


class ParseAnalysisOptionsTests(unittest.TestCase):
    def test_reads_linter_rules_and_formatter_setting(self) -> None:
        contents = """
include: package:flutter_lints/flutter.yaml

analyzer:
  exclude:
    - build/**

linter:
  rules:
    - prefer_relative_imports
    - prefer_const_constructors

formatter:
  trailing_commas: automate
"""
        rules, trailing_commas = CHECKER.parse_analysis_options(contents)
        self.assertEqual(
            rules,
            {"prefer_relative_imports", "prefer_const_constructors"},
        )
        self.assertEqual(trailing_commas, "automate")

    def test_ignores_commented_out_rules_and_formatter(self) -> None:
        contents = """
linter:
  rules:
    # - prefer_relative_imports
    - prefer_const_constructors

# formatter:
#   trailing_commas: preserve
"""
        rules, trailing_commas = CHECKER.parse_analysis_options(contents)
        self.assertEqual(rules, {"prefer_const_constructors"})
        self.assertIsNone(trailing_commas)

    def test_does_not_accept_rules_or_formatter_outside_sections(self) -> None:
        contents = """
rules:
  - prefer_relative_imports
trailing_commas: automate
analyzer:
  exclude: []
"""
        rules, trailing_commas = CHECKER.parse_analysis_options(contents)
        self.assertEqual(rules, set())
        self.assertIsNone(trailing_commas)

    def test_reads_quoted_formatter_setting(self) -> None:
        rules, trailing_commas = CHECKER.parse_analysis_options(
            'formatter:\n  trailing_commas: "automate"\n'
        )
        self.assertEqual(rules, set())
        self.assertEqual(trailing_commas, "automate")

    def test_detects_wrong_formatter_setting(self) -> None:
        _, trailing_commas = CHECKER.parse_analysis_options(
            "formatter:\n  trailing_commas: preserve\n"
        )
        self.assertEqual(trailing_commas, "preserve")


if __name__ == "__main__":
    unittest.main()
