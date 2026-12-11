# Dart pre-commit checks

This repository uses the pre-commit framework to run three local quality gates.

## Requirements

- pre-commit 4.4.0 or newer.
- Flutter SDK installed and available on PATH (so dart is available).
- Project dependencies resolved from the repository root with flutter pub get.

On Linux, one installation option is:

    pipx install pre-commit

Enable the Git hook once after cloning:

    pre-commit install

## Checks

1. **Dart analyzer configuration** — every tracked or staged analysis_options.yaml
   must declare these rules under linter.rules:
   - prefer_relative_imports
   - prefer_const_constructors
   - prefer_conditional_assignment
   - prefer_const_constructors_in_immutables

   It must also set formatter.trailing_commas to automate.

2. **Dart formatting** — checks staged .dart files with
   dart format --output=none --set-exit-if-changed. It reports files that need
   formatting without silently changing them. Format them with dart format <paths>.

3. **Dart analysis** — runs dart analyze --fatal-infos from the repository
   root, covering the Dart workspace and its package analysis contexts. Lint
   diagnostics are treated as failures as well as analyzer errors and warnings.

Run all hooks manually:

    pre-commit run --all-files

Run only one hook:

    pre-commit run dart-analyze --all-files

The hook configuration is repository-local; it does not require a shared action
or external project-specific package.
