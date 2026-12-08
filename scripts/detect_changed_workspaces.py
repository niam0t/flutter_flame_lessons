#!/usr/bin/env python3
"""Emit a GitHub Actions matrix for changed workspace apps with web scaffolds."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

import yaml


ROOT = Path(__file__).resolve().parents[1]


def git_changed_files() -> set[str]:
    before = os.environ.get("BEFORE_SHA", "")
    after = os.environ.get("AFTER_SHA", "HEAD")
    event = os.environ.get("EVENT_NAME", "push")

    if event == "workflow_dispatch" or not before or set(before) == {"0"}:
        result = subprocess.run(
            ["git", "ls-files"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    else:
        result = subprocess.run(
            ["git", "diff", "--name-only", "--diff-filter=ACMRT", before, after],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
    return {line.strip().replace("\\", "/") for line in result.stdout.splitlines() if line.strip()}


def workspace_directories() -> list[Path]:
    manifest = yaml.safe_load((ROOT / "pubspec.yaml").read_text(encoding="utf-8")) or {}
    entries = manifest.get("workspace", [])
    if not isinstance(entries, list):
        raise SystemExit("Root pubspec.yaml: 'workspace' must be a YAML list")

    directories: set[Path] = set()
    for entry in entries:
        if not isinstance(entry, str):
            raise SystemExit(f"Invalid workspace entry: {entry!r}")
        # Dart workspace entries may contain glob patterns.
        matches = ROOT.glob(entry)
        for match in matches:
            if (match / "pubspec.yaml").is_file():
                directories.add(match.resolve())

    return sorted(directories)


def main() -> None:
    changed = git_changed_files()
    root_manifest_changed = "pubspec.yaml" in changed or "pubspec.lock" in changed
    selected: list[dict[str, str]] = []

    for directory in workspace_directories():
        relative = directory.relative_to(ROOT).as_posix()
        is_changed = root_manifest_changed or any(
            path == relative or path.startswith(relative + "/") for path in changed
        )
        if not is_changed:
            continue

        if not (directory / "web" / "index.html").is_file():
            print(f"Skipping {relative}: no web/index.html scaffold", file=sys.stderr)
            continue

        manifest = yaml.safe_load((directory / "pubspec.yaml").read_text(encoding="utf-8")) or {}
        name = manifest.get("name")
        if not isinstance(name, str) or not name:
            print(f"Skipping {relative}: pubspec.yaml has no valid package name", file=sys.stderr)
            continue

        selected.append({"name": name, "path": relative})

    matrix = json.dumps(selected, separators=(",", ":"))
    print(f"matrix={matrix}")
    print(f"has_workspaces={'true' if selected else 'false'}")
    print(f"Selected {len(selected)} changed workspace(s) with web scaffolds", file=sys.stderr)


if __name__ == "__main__":
    main()
