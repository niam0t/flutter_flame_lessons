#!/usr/bin/env bash
set -euo pipefail

repository_name="${1:?Usage: build_web_demos.sh REPOSITORY_NAME}"

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"

workspace_rows="$(python - <<'PY'
from tool.ci.web_demos.manifest import discover

for workspace in discover():
    print(f'{workspace["path"]}\t{workspace["name"]}')
PY
)"

if [[ -z "$workspace_rows" ]]; then
  echo "::error::No eligible web demos were discovered from the root pubspec.yaml."
  exit 1
fi

while IFS=$'\t' read -r workspace_path demo_name; do
  [[ -n "$workspace_path" ]] || continue
  echo "Building web demo: $demo_name ($workspace_path)"
  bash tool/ci/web_demos/build.sh "$workspace_path" "$demo_name" "$repository_name"
done <<< "$workspace_rows"
