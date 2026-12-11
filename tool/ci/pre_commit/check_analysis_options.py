#!/usr/bin/env python3
"""Verify required lint rules and formatter settings in all analysis options."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

REQUIRED_RULES = {
    "prefer_relative_imports",
    "prefer_const_constructors",
    "prefer_conditional_assignment",
    "prefer_const_constructors_in_immutables",
}
REQUIRED_TRAILING_COMMAS = "automate"


def parse_analysis_options(contents: str) -> tuple[set[str], str | None]:
    """Read the linter.rules list and formatter.trailing_commas YAML values."""
    section: str | None = None
    subsection: str | None = None
    enabled_rules: set[str] = set()
    trailing_commas: str | None = None

    for line in contents.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        indent = len(line) - len(line.lstrip(" "))

        if indent == 0:
            match = re.fullmatch(r"([a-z][a-z0-9_-]*):\s*(?:#.*)?", stripped)
            section = match.group(1) if match else None
            subsection = None
            continue

        if section == "linter":
            if indent == 2:
                match = re.fullmatch(r"rules:\s*(?:#.*)?", stripped)
                subsection = "rules" if match else None
            elif indent == 4 and subsection == "rules":
                match = re.fullmatch(
                    r"-\s*([a-z][a-z0-9_]*)\s*(?:#.*)?", stripped
                )
                if match:
                    enabled_rules.add(match.group(1))

        elif section == "formatter" and indent == 2:
            match = re.fullmatch(
                r"""trailing_commas:\s*(?:"([^"]+)"|'([^']+)'|([a-zA-Z_-]+))\s*(?:#.*)?""",
                stripped,
            )
            if match:
                trailing_commas = next(
                    value for value in match.groups() if value is not None
                )

    return enabled_rules, trailing_commas


def tracked_analysis_options(root: Path) -> list[Path]:
    result = subprocess.run(
        [
            "git",
            "-C",
            str(root),
            "ls-files",
            "-z",
            "--cached",
            "--others",
            "--exclude-standard",
        ],
        check=True,
        capture_output=True,
        text=True,
    )
    paths = [
        root / relative
        for relative in result.stdout.split("\0")
        if relative
        and PurePosixPath(relative).name == "analysis_options.yaml"
        and (root / relative).is_file()
    ]
    return sorted(paths)


def main() -> int:
    root_result = subprocess.run(
        ["git", "rev-parse", "--show-toplevel"],
        check=True,
        capture_output=True,
        text=True,
    )
    root = Path(root_result.stdout.strip())
    configs = tracked_analysis_options(root)

    if not configs:
        print("ERROR: No analysis_options.yaml files found in this repository.")
        return 1

    failures = 0
    for config in configs:
        enabled_rules, trailing_commas = parse_analysis_options(
            config.read_text(encoding="utf-8")
        )
        relative = config.relative_to(root)
        missing_rules = sorted(REQUIRED_RULES - enabled_rules)
        if missing_rules:
            failures += 1
            print(f"ERROR: {relative} is missing required linter rules:")
            for rule in missing_rules:
                print(f"  - {rule}")

        if trailing_commas != REQUIRED_TRAILING_COMMAS:
            failures += 1
            actual = trailing_commas if trailing_commas is not None else "(missing)"
            print(
                f"ERROR: {relative} must set formatter.trailing_commas to "
                f"{REQUIRED_TRAILING_COMMAS!r} (found {actual!r})."
            )

        if not missing_rules and trailing_commas == REQUIRED_TRAILING_COMMAS:
            print(f"OK: {relative}")

    if failures:
        print(
            f"\n{failures} configuration requirement(s) failed. "
            "Update analysis_options.yaml and try again."
        )
        return 1

    print(
        f"\nAll {len(configs)} analysis_options.yaml file(s) contain the required "
        "lint rules and formatter setting."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
