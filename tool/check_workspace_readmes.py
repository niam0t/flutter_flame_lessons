#!/usr/bin/env python3
"""Validate that every declared Dart workspace has a README and demo link."""

from pathlib import Path
import sys

import yaml

ROOT = Path(__file__).resolve().parents[1]
PAGES_BASE = "https://niam0t.github.io/flutter_flame_lessons"


def main() -> int:
    manifest = yaml.safe_load((ROOT / "pubspec.yaml").read_text(encoding="utf-8")) or {}
    workspaces = manifest.get("workspace", [])
    errors: list[str] = []

    for workspace in workspaces:
        path = ROOT / workspace
        name = path.name
        readme = path / "README.md"
        expected_url = f"{PAGES_BASE}/{name}/"

        if not readme.is_file():
            errors.append(f"{workspace}: missing README.md")
            continue

        content = readme.read_text(encoding="utf-8")
        if expected_url not in content:
            errors.append(
                f"{workspace}/README.md: missing browser demo link {expected_url}"
            )

    root_readme = ROOT / "README.md"
    if not root_readme.is_file():
        errors.append("missing root README.md")
    else:
        content = root_readme.read_text(encoding="utf-8")
        for workspace in workspaces:
            name = Path(workspace).name
            expected_url = f"{PAGES_BASE}/{name}/"
            if expected_url not in content:
                errors.append(f"README.md: missing workspace demo link {expected_url}")

    if errors:
        print("Workspace README checks failed:", file=sys.stderr)
        for error in errors:
            print(f"  - {error}", file=sys.stderr)
        return 1

    print(f"Workspace README checks passed ({len(workspaces)} workspaces).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
