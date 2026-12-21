#!/usr/bin/env bash
set -euo pipefail
repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"
publish="$RUNNER_TEMP/publish"
artifacts="$RUNNER_TEMP/workspace-sites"
mkdir -p "$publish"

remote_line="$(git ls-remote --heads origin refs/heads/gh-pages)"
previous_commit=""
previous_tree=""
if [[ -n "$remote_line" ]]; then
  remote_sha="$(printf '%s\n' "$remote_line" | cut -f1)"
  git fetch --no-tags --depth=1 --update-shallow origin \
    +refs/heads/gh-pages:refs/remotes/origin/gh-pages
  previous_commit="$(git rev-parse refs/remotes/origin/gh-pages)"
  if [[ "$previous_commit" != "$remote_sha" ]]; then
    echo "::error::gh-pages moved while being fetched. Refusing to publish an inconsistent snapshot."
    exit 1
  fi
  if [[ "$previous_commit" != "$EXPECTED_PREVIOUS_PAGES_COMMIT" ]]; then
    echo "::error::gh-pages changed after detection. Refusing to publish a stale workspace diff; rerun this workflow."
    exit 1
  fi
  previous_tree="$(git rev-parse "$previous_commit^{tree}")"
  git archive "$previous_commit" | tar -x -C "$publish"
else
  if [[ -n "$EXPECTED_PREVIOUS_PAGES_COMMIT" ]]; then
    echo "::error::gh-pages disappeared after detection. Refusing to publish."
    exit 1
  fi
fi

PUBLISH_DIR="$publish" \
ARTIFACTS_DIR="$artifacts" \
SOURCE_SHA="$SOURCE_SHA" \
CURRENT_DEMOS_JSON="$CURRENT_DEMOS_JSON" \
MATRIX_JSON="$MATRIX_JSON" \
python tool/ci/web_demos/reconcile.py

git checkout --orphan gh-pages-new
git rm -rf . >/dev/null 2>&1 || true
git clean -fdx
cp -a "$publish/." .
git add -A
new_tree="$(git write-tree)"
if [[ -n "$previous_tree" && "$new_tree" == "$previous_tree" ]]; then
  echo "Published tree is unchanged; skipping commit and push."
  exit 0
fi

git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
short_sha="$(printf '%.7s' "$SOURCE_SHA")"
git commit -m "deploy: reconcile workspace demos @ $short_sha"
if [[ -n "$previous_commit" ]]; then
  git push --force-with-lease="refs/heads/gh-pages:$previous_commit" origin HEAD:refs/heads/gh-pages
else
  git push --force-with-lease="refs/heads/gh-pages:" origin HEAD:refs/heads/gh-pages
fi
