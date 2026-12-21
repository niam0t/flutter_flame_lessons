#!/usr/bin/env bash
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"

workspaces="$(python - <<'PY'
from tool.ci.web_demos.manifest import discover

for workspace in discover():
    print(workspace["path"])
PY
)"

if [[ -z "$workspaces" ]]; then
  echo "::error::No web workspaces were discovered from the root pubspec.yaml."
  exit 1
fi

tests_found=0
while IFS= read -r workspace; do
  [[ -n "$workspace" ]] || continue
  test_dir="$workspace/test"
  first_test=""

  if [[ -d "$test_dir" ]]; then
    first_test="$(find "$test_dir" -type f -name '*_test.dart' -print -quit)"
  fi

  if [[ -n "$first_test" ]]; then
    tests_found=$((tests_found + 1))
    echo "Running Flutter tests: $workspace"
    (cd "$workspace" && flutter test)
  else
    echo "::notice::$workspace has no Dart test files yet; skipping its test command."
  fi
done <<< "$workspaces"

if [[ "$tests_found" -eq 0 ]]; then
  echo "::notice::No Dart tests exist in the current Pub workspace packages yet."
fi
