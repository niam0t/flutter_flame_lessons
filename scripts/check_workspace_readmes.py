#!/usr/bin/env python3
"""Ensure every declared workspace documents its browser demo URL."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
REPOSITORY = "niam0t/flutter_flame_lessons"
PAGES_BASE = f"https://{REPOSITORY.split('/')[0]}.github.io/{REPOSITORY.split('/')[1]}"


def main() -> int:
    manifest = yaml.safe_load((ROOT / "pubspec.yaml").read_text(encoding="utf-8")) or {}
    errors: list[str] = []

    for entry in manifest.get("workspace", []):
        # Workspace declarations in this repository are concrete directory paths.
        directory = ROOT / entry
        if not (directory / "pubspec.yaml").is_file():
            errors.append(f"{entry}: workspace pubspec.yaml is missing")
            continue

        readme = directory / "README.md"
        if not readme.is_file():
            errors.append(f"{entry}: README.md is missing")
            continue

        text = readme.read_text(encoding="utf-8")
        expected = f"{PAGES_BASE}/{directory.name}/"
        if expected not in text:
            errors.append(f"{entry}/README.md: add the browser demo link {expected}")

        root_readme = (ROOT / "README.md").read_text(encoding="utf-8")
        if f"{entry}/README.md" not in root_readme:
            errors.append(f"README.md: add a link to {entry}/README.md")

    if errors:
        print("Workspace documentation checks failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Workspace README links are consistent.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
