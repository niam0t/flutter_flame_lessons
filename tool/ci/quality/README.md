# Pull request quality checks

The Pull Request Quality workflow validates changes before they can be merged
into main. It is separate from the gh-pages publishing workflow: pull requests
are tested and built, but never deployed.

## Jobs

- **Static quality** runs every hook from .pre-commit-config.yaml, Python tests,
  Ruby syntax/tests, and shell syntax checks.
- **Workspace tests** runs flutter test in each Pub workspace that contains
  Dart test files. Packages without tests are reported and skipped until tests
  are added.
- **Web builds** builds every workspace with a web/index.html scaffold using
  the same WebAssembly build command as production deployment.
- **PR checks** is the aggregate job. Make this the required status check in
  GitHub branch protection or a repository ruleset.

## Add another required check

Add a job to pull-request-quality.yml and include its job ID in the needs list
and its result in the pr-checks result loop. The branch protection requirement
remains the single PR checks status.

Do not add path filters to this required workflow: even a PR that changes only
documentation or workflow configuration must report the required check.

The workflow listens to pull_request and merge_group, so it also supports
GitHub merge queues.
