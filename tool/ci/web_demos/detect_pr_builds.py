"""Detect web demos affected by a pull request's base-to-head changes."""

import json
import os
import subprocess

if __package__:
    from .build_inputs import affected_workspaces
    from .manifest import discover
else:
    from build_inputs import affected_workspaces
    from manifest import discover


def git_changed_paths(base_sha: str, head_sha: str) -> list[str]:
    result = subprocess.run(
        ["git", "diff", "--no-renames", "--name-only", "-z", base_sha, head_sha],
        check=True,
        capture_output=True,
        text=True,
    )
    return [path for path in result.stdout.split("\0") if path]


def write_output(values: dict[str, str]) -> None:
    output_path = os.environ.get("GITHUB_OUTPUT")
    if not output_path:
        raise RuntimeError("GITHUB_OUTPUT is required")
    with open(output_path, "a", encoding="utf-8") as output:
        for key, value in values.items():
            output.write(f"{key}={value}\n")


def run() -> None:
    event_name = os.environ["EVENT_NAME"]
    workspaces = discover()
    workspace_paths = {item["path"]: item for item in workspaces}

    if event_name in ("workflow_dispatch", "merge_group"):
        selected = workspaces
        changed_paths = []
    else:
        base_sha = os.environ["BASE_SHA"]
        head_sha = os.environ["HEAD_SHA"]
        changed_paths = git_changed_paths(base_sha, head_sha)
        selected_paths = affected_workspaces(changed_paths, list(workspace_paths))
        selected = [workspace_paths[path] for path in selected_paths]

    matrix = {"include": selected}
    write_output({
        "matrix": json.dumps(matrix, separators=(",", ":")),
        "has_builds": str(bool(selected)).lower(),
    })
    print(f"Changed paths: {', '.join(changed_paths) if changed_paths else '(none / full validation)'}")
    print(f"Selected web demos: {', '.join(item['name'] for item in selected) or '(none)'}")


if __name__ == "__main__":
    run()
