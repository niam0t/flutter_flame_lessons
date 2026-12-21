"""Read and write the gh-pages workspace deployment manifest."""

import json
import re
from pathlib import Path

import yaml

FILENAME = ".workspace-demos.json"
SCHEMA_VERSION = 1
NAME_PATTERN = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._-]*\\Z")
SHA_PATTERN = re.compile(r"(?:[0-9a-f]{40}|[0-9a-f]{64})\\Z")


def validate_demo_names(names: list[str]) -> list[str]:
    if not isinstance(names, list) or any(
        not isinstance(name, str) or not NAME_PATTERN.fullmatch(name)
        for name in names
    ):
        raise ValueError("Demo names must be simple directory names")
    if len(set(names)) != len(names):
        raise ValueError("Duplicate demo names are not allowed")
    return names


def load(path: str | Path) -> dict | None:
    path = Path(path)
    if not path.is_file():
        return None
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise ValueError(f"Invalid deployment manifest JSON: {error}") from error
    if not isinstance(manifest, dict):
        raise ValueError("Deployment manifest must be a JSON object")
    if manifest.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Unsupported deployment manifest schema")
    source_sha = manifest.get("source_sha")
    if not isinstance(source_sha, str) or not SHA_PATTERN.fullmatch(source_sha):
        raise ValueError("Deployment manifest has an invalid source_sha")
    return {
        "schema_version": SCHEMA_VERSION,
        "source_sha": source_sha,
        "demos": sorted(validate_demo_names(manifest.get("demos"))),
    }


def write(path: str | Path, *, source_sha: str, demos: list[str]) -> None:
    if not isinstance(source_sha, str) or not SHA_PATTERN.fullmatch(source_sha):
        raise ValueError("Invalid source SHA")
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "source_sha": source_sha,
        "demos": sorted(validate_demo_names(demos)),
    }
    Path(path).write_text(json.dumps(manifest, indent=2) + "\\n", encoding="utf-8")


def workspace_paths(root: str | Path = ".") -> list[str]:
    root = Path(root).resolve()
    config = yaml.safe_load((root / "pubspec.yaml").read_text(encoding="utf-8")) or {}
    patterns = config.get("workspace", [])
    if not isinstance(patterns, list) or any(not isinstance(item, str) for item in patterns):
        raise ValueError("Root pubspec.yaml workspace must be an array of path patterns")

    return sorted({
        path.relative_to(root).as_posix()
        for pattern in patterns
        for path in root.glob(pattern)
        if path.is_dir() and (path / "pubspec.yaml").is_file()
    })


def discover(root: str | Path = ".") -> list[dict[str, str]]:
    root = Path(root).resolve()
    eligible = [
        path for path in workspace_paths(root)
        if (root / path / "web" / "index.html").is_file()
    ]
    by_name: dict[str, list[str]] = {}
    for path in eligible:
        by_name.setdefault(Path(path).name, []).append(path)
    collisions = {name: paths for name, paths in by_name.items() if len(paths) > 1}
    if collisions:
        details = "; ".join(f"{name}: {', '.join(paths)}" for name, paths in collisions.items())
        raise ValueError(f"Workspace basename collision(s): {details}")
    validate_demo_names([Path(path).name for path in eligible])
    return [{"name": Path(path).name, "path": path} for path in eligible]
