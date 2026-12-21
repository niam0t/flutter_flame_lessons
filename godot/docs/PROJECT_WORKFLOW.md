# Starting and completing a Godot project

Use this workflow when taking an unfinished Godot roadmap item from `godot/docs/` into active development. Each exercise is a standalone Godot project; **do not add it to the root Flutter Pub workspace**.

## 1. Create a branch and scaffold

```sh
git switch main
git pull --ff-only
git switch -c godot/hello-godot
```

Create the project with the Godot Project Manager under:

```text
godot/projects/00-hello-godot/
├── project.godot
├── README.md
├── assets/
├── scenes/
├── scripts/
└── tests/
```

Use Godot Standard with GDScript and the version pinned in `godot/README.md`.

## 2. Move the starter README

```sh
git mv godot/docs/project-0.md godot/projects/00-hello-godot/README.md
```

Update the Godot index to link to the project's new README and actual status. Fix Previous / Home / Next links. Keep project-specific guidance in the project README and shared learning references under `godot/docs/`.

Review:

```sh
git status --short
git diff --check
```

Keep the starter move and implementation on the same feature branch. Do not open a roadmap-only implementation PR.

## 3. Implement and verify

Keep commits small and focused. Add or update tests when adding or changing non-trivial gameplay rules. Prefer pure rule/state logic that can run without rendering; use scene-level tests for input, physics, and lifecycle behavior.

Run import/parse and headless smoke checks:

```sh
godot --headless --path godot/projects/00-hello-godot --import
godot --headless --path godot/projects/00-hello-godot --quit-after 1
```

GDScript has no built-in unit-test framework. Select one framework (GUT or GdUnit4) when the first project needs it; document its version and command. Also verify visually in the editor and on the target device: headless checks do not replace visual, input, physics, touch, or real-device testing.

## 4. Open one completion PR

After implementation, tests, documentation, and exit criteria are complete:

```sh
git add godot/README.md godot/docs godot/projects/00-hello-godot
git commit -m "feat: add hello godot project"
git push -u origin godot/hello-godot
gh pr create --base main --head godot/hello-godot --title "feat: add hello godot project"
```

Open one PR into `main` only when the project is complete and verified. When the first project is implemented, add Godot import, headless smoke, and project-test checks to the PR quality workflow. Keep the `gh-pages` workflow dedicated to Flutter web demos.
