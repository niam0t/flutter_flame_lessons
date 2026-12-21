"""Reconcile downloaded web builds into the gh-pages publishing directory."""

import json
import os
import shutil
from pathlib import Path

try:
    from . import manifest as deployment_manifest
except ImportError:  # Direct execution: python tool/ci/web_demos/reconcile.py
    import manifest as deployment_manifest


def run() -> None:
    publish_dir = Path(os.environ["PUBLISH_DIR"])
    artifacts_dir = Path(os.environ["ARTIFACTS_DIR"])
    source_sha = os.environ["SOURCE_SHA"]
    current_demos = deployment_manifest.validate_demo_names(
        json.loads(os.environ["CURRENT_DEMOS_JSON"])
    )
    builds = json.loads(os.environ["MATRIX_JSON"])["include"]

    previous_manifest = deployment_manifest.load(publish_dir / deployment_manifest.FILENAME)
    if previous_manifest:
        for obsolete_name in sorted(set(previous_manifest["demos"]) - set(current_demos)):
            shutil.rmtree(publish_dir / obsolete_name, ignore_errors=True)
            print(f"Removed obsolete demo: {obsolete_name}")
    else:
        print("No previous manifest; preserving existing paths during bootstrap.")

    build_names = deployment_manifest.validate_demo_names(
        [item["name"] for item in builds]
    )
    if not set(build_names).issubset(current_demos):
        raise ValueError("Build matrix includes a demo not present in the current workspace inventory")

    for item in builds:
        name = item["name"]
        source = artifacts_dir / f"site-{name}"
        if not source.is_dir():
            raise FileNotFoundError(f"Missing build artifact for {name}: {source}")
        destination = publish_dir / name
        if destination.exists():
            shutil.rmtree(destination)
        shutil.copytree(source, destination, copy_function=shutil.copy2)
        print(f"Staged demo: {name}")

    (publish_dir / ".nojekyll").touch()
    deployment_manifest.write(
        publish_dir / deployment_manifest.FILENAME,
        source_sha=source_sha,
        demos=current_demos,
    )


if __name__ == "__main__":
    run()
