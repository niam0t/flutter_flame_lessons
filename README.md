# The Gradual Roadmap

Learn 2D game development by building small Flutter + Flame projects in order. The path starts with a manual game loop, introduces Flame, then builds toward a LAN multiplayer shooter.

- [Game mathematics track](docs/MATHEMATICS.md) — Khan Academy topics and project checkpoints.
- [Math answer key](docs/MATH_ANSWER_KEY.md) — worked solutions; attempt the problems first.
- [Technical baseline](docs/TECHNICAL_BASELINE.md) — dated package, API, and platform notes.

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

- [ ] [Project 4: Twin-Stick Target Practice](docs/project-4-twin-stick-target-practice.md) — Move and aim independently; fire projectiles and hit targets.
- [ ] [Project 5: Weapon and Inventory Manager](docs/project-5-weapon-and-inventory-manager.md) — Manage weapon slots, ammunition, cooldowns, reloads, and pickups.
- [ ] [Project 6: Bomb and Melee](docs/project-6-bomb-and-melee.md) — Implement an arcing timed bomb, area damage, and short-range attacks.
- [ ] [Project 7: Three Maps](docs/project-7-three-maps.md) — Load and switch between three Tiled arenas with spawn points and camera bounds.

## Phase 3 — Multiplayer foundations

**Goal:** Understand UDP, host-authoritative state, synchronization, and LAN host discovery before combining networking with the game.

- [ ] [Project 8: LAN Echo](docs/project-8-lan-echo.md) — Exchange versioned UDP datagrams between two native instances.
- [ ] [Project 9: Two-Player Tag](docs/project-9-two-player-tag.md) — Synchronize a small game using host-authoritative simulation and snapshot interpolation.
- [ ] [Project 10: Hotspot Discovery](docs/project-10-hotspot-discovery.md) — Discover available hosts on a local network and handle unavailable or restricted networks.

## Phase 4 — Capstone

**Goal:** Combine the previous projects into one playable LAN multiplayer shooter.

- [ ] [Project 11: Mini Shooter Prototype](docs/project-11-mini-shooter-prototype.md) — Assemble movement, combat, inventory, maps, lobby, and host-authoritative multiplayer.

## Mathematics

Mathematics is part of each project, not a separate prerequisite course. Use the [Khan Academy topic map and project checkpoints](docs/MATHEMATICS.md) before or alongside each project. Solve the checkpoint problems, explain the reasoning, then verify the result in the game. The [answer key](docs/MATH_ANSWER_KEY.md) is separate so exercises can be attempted first.

## Project README lifecycle

An unfinished project's detailed roadmap lives in its individual `docs/project-N-...` file and is linked above. When the project is implemented and verified:

1. Move the complete project-specific roadmap into that project's folder as `README.md`.
2. Update this roadmap's project link to point to the project-folder README and mark the implementation complete.
3. Remove the old `docs/project-N-...` roadmap so there is only one canonical project guide.

Completed projects keep their detailed README beside their source code. Their implementation status and mathematics readiness are tracked separately.
