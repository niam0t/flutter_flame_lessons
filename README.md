# The Gradual Roadmap

Learn 2D game development by building small Flutter + Flame projects in order. The path starts with a manual game loop, introduces Flame, then builds toward a LAN multiplayer shooter.

## Phase 0 — Foundation

**Goal:** Understand how a game loop updates and draws objects before using a game engine.

- [x] [Project 0: Hello, Game Loop](hello_game_loop/README.md) — Move and draw objects using elapsed time; understand frame-rate-independent movement.

## Phase 1 — Flame fundamentals

**Goal:** Learn Flame components, lifecycle, collisions, input, cameras, and coordinate spaces through small standalone games.

- [x] [Project 1: Meteor Shower](meteor_shower/README.md) — Create and remove components, spawn objects randomly, and update movement.
- [x] [Project 2: Brick Breaker](brick_breaker/README.md) — Handle player input, detect collisions, and implement simple collision responses.
- [x] [Project 3: Top-Down Walker](top_down_walker/README.md) — Build a world, follow a player with a camera, and control zoom.

## Phase 2 — Core game mechanics

**Goal:** Build the movement, combat, inventory, and level systems needed by the top-down shooter.

- [ ] [Project 4: Twin-Stick Target Practice](docs/project-4.md) — Move and aim independently; fire projectiles and hit targets.
- [ ] [Project 5: Weapon and Inventory Manager](docs/project-5.md) — Manage weapon slots, ammunition, cooldowns, reloads, and pickups.
- [ ] [Project 6: Bomb and Melee](docs/project-6.md) — Implement an arcing timed bomb, area damage, and short-range attacks.
- [ ] [Project 7: Three Maps](docs/project-7.md) — Load and switch between three Tiled arenas with spawn points and camera bounds.

## Phase 3 — Multiplayer foundations

**Goal:** Understand UDP, host-authoritative state, synchronization, and LAN host discovery before combining networking with the game.

- [ ] [Project 8: LAN Echo](docs/project-8.md) — Exchange versioned UDP datagrams between two native instances.
- [ ] [Project 9: Two-Player Tag](docs/project-9.md) — Synchronize a small game using host-authoritative simulation and snapshot interpolation.
- [ ] [Project 10: Hotspot Discovery](docs/project-10.md) — Discover available hosts on a local network and handle unavailable or restricted networks.

## Phase 4 — Capstone

**Goal:** Combine the previous projects into one playable LAN multiplayer shooter.

- [ ] [Project 11: Mini Shooter Prototype](docs/project-11.md) — Assemble movement, combat, inventory, maps, lobby, and host-authoritative multiplayer.

---

## Starting and completing a project

Use this workflow when taking an unfinished project roadmap from `docs/` into active development.

The examples use the branch and Flutter directory name `project_a`, and Project 4's starter file `docs/project-4.md`. Replace these with the project you are starting. Run commands from the repository root with a clean working tree.

### 1. Create a branch and scaffold the Flutter project

Start from the latest `main`, create a dedicated branch, then generate the Flutter app in its own directory.

```sh
git switch main
git pull --ff-only
git switch -c project_a
flutter create --project-name project_a project_a
```

The new branch starts at the current `main` commit. Keep the starter roadmap in `docs/`; do not create a roadmap-only PR.

### 2. Move the roadmap and update its links

Move the starter roadmap into the new project directory as that project's `README.md`.

```sh
git mv docs/project-4.md project_a/README.md
```

Update the root README link from `docs/project-4.md` to `project_a/README.md`. Fix links in the moved README that changed because of its new location, including asset/source references and Previous / Home / Next navigation. Keep project-specific implementation guidance in that project's README.

Review the changes:

```sh
git status --short
git diff HEAD -- README.md docs/project-4.md project_a/README.md
```

These changes stay on the project branch. `main` remains unchanged until the completion PR is merged.

### 3. Implement, verify, and open the completion PR

Continue building on the same branch. Commit related changes incrementally and run the checks relevant to the project. For a Flutter project, a basic example is:

```sh
(cd project_a && flutter pub get && flutter test)
git diff --check
```

Stage and commit the project changes, then push the branch and open its completion PR:

```sh
git add -A README.md docs/project-4.md project_a/
git commit -m "feat: implement project_a"
git push -u origin project_a
gh pr create --base main --head project_a --title "feat: add project_a"
```

Open one PR into `main` only after the implementation, tests, documentation, and project README exit criteria are complete and verified. Do not merge an unfinished project.

When the completion PR is merged, it makes the project directory permanent on `main`, updates the root roadmap to link to the project README, and removes the old `docs/project-4.md` starter copy in the same change. Until then, `main` keeps the starter roadmap.
