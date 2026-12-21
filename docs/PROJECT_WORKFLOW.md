# Starting and completing a project

Use this workflow when taking one of the unfinished project roadmaps from `docs/` into active development.

The examples below use the branch and Flutter directory name `project_a`, and Project 4's starter file `docs/project-4.md`. Replace those names and paths with the project you are starting. Run the commands from the repository root with a clean working tree.

## 1. Create a branch and scaffold the Flutter project

Start from the latest `main`, create a dedicated branch, then generate the Flutter app in its own directory.

```sh
git switch main
git pull --ff-only
git switch -c project_a
flutter create --project-name project_a project_a
```

**Branch map — before**

```text
main (HEAD)
  |
  ●  latest main commit
```

**Branch map — after**

```text
       ┌── main
●──────┤
       └── project_a (HEAD)
```

Both branches initially point to the same commit. New project commits will move only `project_a`.

**Repository tree — before scaffolding**

```text
.
├── docs/
│   ├── PROJECT_WORKFLOW.md
│   ├── project-4.md
│   └── ... (other starter roadmaps)
├── hello_game_loop/
├── meteor_shower/
└── README.md
```

**Repository tree — after scaffolding**

```text
.
├── docs/
│   ├── PROJECT_WORKFLOW.md
│   ├── project-4.md
│   └── ... (other starter roadmaps)
├── hello_game_loop/
├── meteor_shower/
├── project_a/
│   ├── lib/
│   ├── test/
│   ├── pubspec.yaml
│   └── ... (generated platform files)
└── README.md
```

The starter roadmap remains in `docs/` for now. Do not create a roadmap-only PR.

## 2. Move the roadmap and update its links

Move the starter roadmap into the new project directory and make it that project's `README.md`.

```sh
git mv docs/project-4.md project_a/README.md
```

**Repository tree — before**

```text
.
├── docs/
│   ├── PROJECT_WORKFLOW.md
│   ├── project-4.md
│   └── ... (other starter roadmaps)
├── project_a/
│   ├── lib/
│   ├── test/
│   └── pubspec.yaml
└── README.md
```

**Repository tree — after**

```text
.
├── docs/
│   ├── PROJECT_WORKFLOW.md
│   └── ... (remaining starter roadmaps)
├── project_a/
│   ├── README.md
│   ├── lib/
│   ├── test/
│   └── pubspec.yaml
└── README.md
```

Then update the root README's project link from `docs/project-4.md` to `project_a/README.md`. Fix links in the moved README that changed because of its new location, including asset/source references and Previous / Home / Next navigation. Keep project-specific implementation guidance in that project's README.

Check the changes before continuing:

```sh
git status --short
git diff HEAD -- README.md docs/project-4.md project_a/README.md
```

The roadmap now lives with the app on this branch. The change to the root README is also part of this branch; `main` remains unchanged until the completion PR is merged.

## 3. Implement, verify, and open the completion PR

Continue building the project on the same branch. Commit related changes incrementally, and run the checks relevant to the project. For a Flutter project, a basic example is:

```sh
(cd project_a && flutter pub get && flutter test)
git diff --check
```

Stage and commit the completed project and roadmap move. For example:

```sh
git add -A README.md docs/project-4.md project_a/
git commit -m "feat: implement project_a"
git push -u origin project_a
gh pr create --base main --head project_a --title "feat: add project_a"
```

**Branch map — before pushing**

```text
main / origin/main
       |
       ●──●──●  project_a (local HEAD)
```

**Branch map — after pushing and opening the PR**

```text
main / origin/main
       |
       ●──●──●  project_a = origin/project_a
                 └── PR → main (open; not merged)
```

Open one PR into `main` only after the implementation, tests, documentation, and project README exit criteria are complete and verified. Do not merge an unfinished project.

When the completion PR is merged, it makes the project directory permanent on `main`, updates the root roadmap to link to the project README, and removes the old `docs/project-4.md` starter copy in the same change. Until then, `main` keeps the starter roadmap.
