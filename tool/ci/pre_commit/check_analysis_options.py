#!/usr/bin/env python3
"""Verify that every tracked analysis_options.yaml enables required lints."""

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


def parse_linter_rules(contents: str) -> set[str]:
    """Read the linter.rules YAML sequence without external Python packages."""
    in_linter = False
    in_rules = False
    enabled: set[str] = set()

    for line in contents.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        indent = len(line) - len(line.lstrip(" "))

        if indent == 0:
            in_linter = bool(re.fullmatch(r"linter:\s*(?:#.*)?", stripped))
            in_rules = False
            continue

        if not in_linter:
            continue

        if indent <= 2:
            in_rules = indent == 2 and bool(
                re.fullmatch(r"rules:\s*(?:#.*)?", stripped)
            )
            continue

        if in_rules and indent == 4:
            match = re.fullmatch(
                r"-\s*([a-z][a-z0-9_]*)\s*(?:#.*)?", stripped
            )
            if match:
                enabled.add(match.group(1))

    return enabled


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
        enabled = parse_linter_rules(config.read_text(encoding="utf-8"))
        missing = sorted(REQUIRED_RULES - enabled)
        if missing:
            failures += 1
            relative = config.relative_to(root)
            print(f"ERROR: {relative} is missing required linter rules:")
            for rule in missing:
                print(f"  - {rule}")
        else:
            print(f"OK: {config.relative_to(root)}")

    if failures:
        print(
            f"\n{failures} analysis_options.yaml file(s) need updating. "
            "Add the required entries under linter.rules."
        )
        return 1

    print(f"\nAll {len(configs)} analysis_options.yaml file(s) contain the required rules.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
