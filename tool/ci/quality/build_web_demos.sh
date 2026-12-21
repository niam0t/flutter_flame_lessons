#!/usr/bin/env bash
set -euo pipefail

repository_name="${1:?Usage: build_web_demos.sh REPOSITORY_NAME}"

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"

workspace_rows="$(MATRIX_JSON="${MATRIX_JSON:-}" python - <<'PY'
import json
import os

from tool.ci.web_demos.manifest import discover

available = {item["path"]: item for item in discover()}
matrix_json = os.environ.get("MATRIX_JSON")
if matrix_json:
    selected = json.loads(matrix_json).get("include", [])
    rows = []
    for item in selected:
        path = item["path"]
        if path not in available or available[path]["name"] != item["name"]:
            raise ValueError(f"Invalid web demo selected for build: {item}")
        rows.append(available[path])
else:
    rows = list(available.values())

for workspace in rows:
    print(f'{workspace["path"]}\t{workspace["name"]}')
PY
)"

if [[ -z "$workspace_rows" ]]; then
  echo "No web demos selected for building."
  exit 0
fi

while IFS=$'\t' read -r workspace_path demo_name; do
  [[ -n "$workspace_path" ]] || continue
  echo "Building web demo: $demo_name ($workspace_path)"
  bash tool/ci/web_demos/build.sh "$workspace_path" "$demo_name" "$repository_name"
done <<< "$workspace_rows"
