"""Determine which workspace demos need building and publishing."""

import json
import os
import subprocess
import tempfile
from pathlib import Path

try:
    from . import manifest as deployment_manifest
    from .build_inputs import rebuild_required
except ImportError:  # Direct execution: python tool/ci/web_demos/detect.py
    import manifest as deployment_manifest
    from build_inputs import rebuild_required


def git(*args: str) -> str:
    result = subprocess.run(["git", *args], check=True, text=True, capture_output=True)
    return result.stdout


def git_success(*args: str) -> bool:
    return subprocess.run(
        ["git", *args], text=True, stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL, check=False,
    ).returncode == 0


def write_output(values: dict[str, str]) -> None:
    with Path(os.environ["GITHUB_OUTPUT"]).open("a", encoding="utf-8") as output:
        for key, value in values.items():
            output.write(f"{key}={value}\\n")


def run() -> None:
    event_name = os.environ["EVENT_NAME"]
    source_sha = os.environ["SOURCE_SHA"]
    git_ref = os.environ["GIT_REF"]
    if git_ref != "refs/heads/main":
        raise RuntimeError(f"This workflow must run from main (got {git_ref})")

    previous_pages_commit = ""
    previous_manifest = None
    with tempfile.TemporaryDirectory(prefix="workspace-deployment-") as temporary:
        manifest_path = Path(temporary) / "previous-manifest.json"
        remote_line = git("ls-remote", "--heads", "origin", "refs/heads/gh-pages")
        if remote_line:
            remote_sha = remote_line.split("\\t", 1)[0]
            git("fetch", "--no-tags", "--depth=1", "--update-shallow", "origin",
                "+refs/heads/gh-pages:refs/remotes/origin/gh-pages")
            fetched_sha = git("rev-parse", "refs/remotes/origin/gh-pages").strip()
            if fetched_sha != remote_sha:
                raise RuntimeError("gh-pages changed while deployment state was fetched; retry this run")
            previous_pages_commit = fetched_sha
            if git_success("cat-file", "-e", f"{fetched_sha}:{deployment_manifest.FILENAME}"):
                manifest_path.write_text(
                    git("show", f"{fetched_sha}:{deployment_manifest.FILENAME}"),
                    encoding="utf-8",
                )
                previous_manifest = deployment_manifest.load(manifest_path)

        if previous_manifest is None:
            print("No deployment manifest found; treating this as a bootstrap deployment.")
        workspaces = deployment_manifest.discover()
        current_demos = sorted(item["name"] for item in workspaces)
        old_demos = previous_manifest["demos"] if previous_manifest else []

        force_all = event_name == "workflow_dispatch" or previous_manifest is None
        base_sha = None
        if not force_all:
            last_source_sha = previous_manifest["source_sha"]
            commit_exists = git_success("cat-file", "-e", f"{last_source_sha}^{{commit}}")
            is_ancestor = commit_exists and git_success(
                "merge-base", "--is-ancestor", last_source_sha, source_sha
            )
            if is_ancestor:
                base_sha = last_source_sha
            else:
                force_all = True
                print("::notice::Previous deployment SHA is unavailable or not an ancestor; rebuilding all web demos.")

        changed = []
        if not force_all:
            changed = [
                path for path in git(
                    "diff", "--no-renames", "--name-only", "-z", base_sha, source_sha
                ).split("\\0") if path
            ]

        web_workspace_paths = [item["path"] for item in workspaces]
        needs_rebuild = force_all or rebuild_required(changed, web_workspace_paths)
        builds = workspaces if needs_rebuild else []
        has_builds = bool(builds)
        should_deploy = has_builds or (
            previous_manifest is not None and sorted(old_demos) != current_demos
        )

        write_output({
            "matrix": json.dumps({"include": builds}, separators=(",", ":")),
            "has_builds": str(has_builds).lower(),
            "should_deploy": str(should_deploy).lower(),
            "current_demos": json.dumps(current_demos, separators=(",", ":")),
            "source_sha": source_sha,
            "previous_pages_commit": previous_pages_commit,
        })
        print(f"Diff base: {base_sha or '(full rebuild)'}")
        print(f"Current demos: {', '.join(current_demos)}")
        print(f"Selected builds: {', '.join(item['name'] for item in builds)}")
        print(f"Deployment required: {should_deploy}")


if __name__ == "__main__":
    run()
