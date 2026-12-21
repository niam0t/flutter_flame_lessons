# Godot — The Gradual Roadmap

Learn 2D game development with Godot by building small, independent projects in order. This is the Godot counterpart to the [Flutter + Flame roadmap](../README.md): it keeps the gradual learning path while using Godot's native scene tree, physics, input, resources, and multiplayer systems.

**Engine baseline:** Godot 4.8 Standard (stable)  
**Language:** GDScript  
**Targets:** Desktop first; Android touch and LAN support as projects progress  
**Capstone:** A small host-authoritative LAN twin-stick arena shooter

Godot exercises are separate from Flutter applications. Each has its own `project.godot` and can run independently under `godot/projects/`. They are deliberately **not** part of the root Pub workspace or Flutter web-demo deployment inventory.

## Project rules

- **One main concept per project.** Build a small exercise, verify it, then move to the next; the capstone combines the concepts.
- **Teach Godot, not a Flame imitation.** Use `SceneTree`, nodes, scenes, resources, signals, native physics, Input Map, and the built-in multiplayer API.
- **Separate rules from presentation.** Keep gameplay state and decisions out of HUD scripts. Prefer small state/rule classes that can run without rendering.
- **Use engine-managed timing.** Use `_process(delta)` for frame presentation and `_physics_process(delta)` for fixed-tick gameplay physics. Do not create a second game loop or fixed-step system without a specific learning goal.
- **Make dependencies explicit.** Prefer signals and typed interfaces over hard-coded scene-tree paths.
- **Abstract input.** Reuse named actions for keyboard, controller, and touch.
- **Prefer native systems first.** Avoid addons until a real need is demonstrated. Pick one GDScript test framework only when needed.
- **Keep exercises self-contained.** Later projects may reuse concepts but must not depend on unfinished earlier projects.

## Project structure

```text
godot/
├── README.md
├── docs/
│   ├── PROJECT_WORKFLOW.md
│   ├── MATH_CURRICULUM.md
│   ├── ENGINE_NOTES.md
│   ├── project-0.md ... project-11.md
│   └── release-checklist.md
└── projects/
    ├── 00-hello-godot/
    ├── 01-meteor-shower/
    └── ...
```

When work begins, move its starter from `godot/docs/` into `godot/projects/<number>-<name>/README.md` on the same feature branch. See [Godot project workflow](docs/PROJECT_WORKFLOW.md).

## Phase 0 — Godot foundations

**Goal:** Understand the editor, scene model, GDScript, input, and engine-managed game loop.

- [ ] [Project 0: Hello, Godot](docs/project-0.md) — Nodes, scenes, GDScript, process callbacks, drawing, input, and delta time.

## Phase 1 — 2D game fundamentals

**Goal:** Learn scene instantiation, object lifecycle, physics, collision layers, movement, and cameras.

- [ ] [Project 1: Meteor Shower](docs/project-1.md) — Reusable scenes, timers, randomness, lifecycle, and signals.
- [ ] [Project 2: Brick Breaker](docs/project-2.md) — Physics bodies, collision shapes, layers, masks, and response.
- [ ] [Project 3: Top-Down Walker](docs/project-3.md) — Character movement, world coordinates, and a following camera.

**Exit gate**
- [ ] Projects 1–3 run independently.
- [ ] You can explain physics-body choices, collision layers/masks, and signal-driven state changes.
- [ ] Project 0–3 math checkpoints are solved and explained.

## Phase 2 — Core game mechanics

**Goal:** Turn the top-down walker into a combat sandbox while separating rules from presentation.

- [ ] [Project 4: Twin-Stick Target Practice](docs/project-4.md) — Independent movement/aim, multitouch, and projectiles.
- [ ] [Project 5: Weapon and Inventory Manager](docs/project-5.md) — Weapon definitions, runtime inventory, ammo, cooldowns, reloads, and pickups.
- [ ] [Project 6: Bomb and Melee](docs/project-6.md) — Timed area damage and short-range attacks.
- [ ] [Project 7: Three Arenas](docs/project-7.md) — Reusable arenas with `TileSet`, `TileMapLayer`, and spawn points.

**Exit gate**
- [ ] Combat mechanics and three arenas work in their separate exercises.
- [ ] Desktop/touch controls are tested or limitations documented.
- [ ] Health, ammo, cooldown, damage, and pickup rules have repeatable tests.
- [ ] Project 4–7 math checkpoints are solved and explained.

## Phase 3 — LAN networking

**Goal:** Learn packet basics, authoritative simulation, synchronization, and LAN discovery.

- [ ] [Project 8: UDP Echo Lab](docs/project-8.md) — Exchange and validate versioned UDP datagrams.
- [ ] [Project 9: Two-Player Tag](docs/project-9.md) — Host-authoritative state and smooth remote movement.
- [ ] [Project 10: LAN Discovery](docs/project-10.md) — Discover hosts, handle restricted networks, and provide manual-address fallback.

**Exit gate**
- [ ] UDP echo works locally and across a LAN.
- [ ] Two instances connect via ENet and match-critical state is host-authoritative.
- [ ] Remote state is rendered smoothly and disconnected peers are cleaned up.
- [ ] Discovery and manual-address fallback are tested on real devices.
- [ ] Project 8–10 math checkpoints are solved and explained.

## Phase 4 — Capstone

**Goal:** Combine previous concepts into a small playable LAN multiplayer shooter.

- [ ] [Project 11: Mini Shooter](docs/project-11.md) — Combine movement, combat, inventory, maps, lobby, and host-authoritative multiplayer.

**Exit gate**
- [ ] A host and at least one client can complete a LAN match.
- [ ] Combat-critical decisions remain authoritative on the host.
- [ ] Disconnects, incompatible protocol versions, and invalid inputs fail safely.
- [ ] The project has a documented protocol, controls, setup, and gameplay recording.

## Phase 5 — Polish, testing, and release

**Goal:** Validate the capstone as a product and learn desktop/Android release workflows.

- [ ] [Release checklist](docs/release-checklist.md) — Accessibility, input polish, audio, persistence, performance, automated tests, exports, and release notes.

## Testing expectations

- Add/update tests for non-trivial gameplay rules with each feature; do not defer testing to the end.
- Keep deterministic rules (damage, ammo, cooldown, hit validation, match progression) testable without a running scene where practical.
- Use scene/integration tests for engine behavior that cannot be tested as pure logic.
- Each project documents its local test and headless validation commands.

### CI boundary

The existing PR quality workflow currently validates Flutter workspaces and repository tooling. This docs-only change adds no Godot job because no Godot source projects exist yet. When the first project is implemented, add Godot import, headless smoke, and project-test checks to `pull-request-quality.yml`. Keep `workspace-web-demos.yml` dedicated to Flutter publishing; do not add Godot to the Pub workspace or `gh-pages` inventory.

## Links

- [Godot project workflow](docs/PROJECT_WORKFLOW.md) — Start, develop, verify, and submit a project.
- [Math curriculum](docs/MATH_CURRICULUM.md) — Algebra, geometry, vectors, trigonometry, probability, and motion.
- [Engine notes and API map](docs/ENGINE_NOTES.md) — Godot equivalents and adaptations from Flame.
- [Godot 4.8 stable download](https://godotengine.org/download/archive/4.8-stable/)
- [Godot 4.8 documentation](https://docs.godotengine.org/en/4.8/)
