#!/usr/bin/env python3
"""Validate basic metadata and workspace resolution declarations."""

from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    root_manifest = yaml.safe_load((ROOT / "pubspec.yaml").read_text(encoding="utf-8")) or {}
    errors: list[str] = []

    for entry in root_manifest.get("workspace", []):
        directory = ROOT / entry
        manifest_path = directory / "pubspec.yaml"
        if not manifest_path.is_file():
            errors.append(f"{entry}: missing pubspec.yaml")
            continue

        manifest = yaml.safe_load(manifest_path.read_text(encoding="utf-8")) or {}
        if not manifest.get("name"):
            errors.append(f"{entry}/pubspec.yaml: missing package name")
        if manifest.get("resolution") != "workspace":
            errors.append(f"{entry}/pubspec.yaml: add 'resolution: workspace'")

    if errors:
        print("Workspace pubspec checks failed:")
        for error in errors:
            print(f"  - {error}")
        return 1

    print("Workspace pubspec metadata is valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
