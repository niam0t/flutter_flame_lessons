#!/usr/bin/env bash
set -euo pipefail
workspace="${1:?Usage: build.sh WORKSPACE_PATH DEMO_NAME REPOSITORY_NAME}"
demo_name="${2:?Missing demo name}"
repository_name="${3:?Missing repository name}"
if [[ ! -f "$workspace/web/index.html" ]]; then
  echo "::error::Workspace $workspace has no web/index.html scaffold."
  exit 1
fi
cd "$workspace"
flutter build web --release --wasm --base-href "/$repository_name/$demo_name/"
