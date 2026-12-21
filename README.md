# 🗺️ The Gradual Roadmap (Project by Project)

This repository teaches 2D game development through small, focused Flutter + Flame projects. Each project introduces a limited set of concepts, then later projects combine them into a LAN multiplayer shooter.

## How to use this roadmap

- Complete projects in order. The original implementations for Projects 0–3 are already complete.
- The new mathematics work is tracked separately from implementation status. Completing an old project does not automatically complete its mathematics readiness checks.
- Before each project, study the linked Khan Academy topics, solve the project checkpoints, implement the mechanic, and compare the calculation with the game.
- Attempt the exercises before opening the separate worked answer key.

**Required companion:** [Game mathematics track](docs/MATHEMATICS.md) · [Worked answer key](docs/MATH_ANSWER_KEY.md)

**Current technical assumptions:** [Technical baseline and current references](docs/TECHNICAL_BASELINE.md). Version and platform information is dated and should be re-checked before upgrades or release.

---

## Phase 0 — Foundation (No Flame yet)

- [x] [Project 0: Hello, Game Loop (Pure Flutter)](hello_game_loop/README.md)

Learn how frame callbacks, elapsed time, drawing, and frame-rate-independent movement work before using a game engine.

---

## Phase 1 — Flame Fundamentals

One concept per project. The implementation work is complete; the new math readiness checks are in each project README.

- [x] [Project 1: Meteor Shower (Components and Randomness)](meteor_shower/README.md)
- [x] [Project 2: Brick Breaker (Collision and Input)](brick_breaker/README.md)
- [x] [Project 3: Top-Down Walker (Camera and Zoom)](top_down_walker/README.md)

---

## Phase 2 — Core Game Mechanics

Build the primitives for the top-down shooter:

- [ ] [Project 4: Twin-Stick Target Practice](docs/PHASE_2.md#project-4--twin-stick-target-practice) — independent movement, aiming, projectiles, target hits.
- [ ] [Project 5: Weapon and Inventory Manager](docs/PHASE_2.md#project-5--weapon-and-inventory-manager) — weapon data, ammunition, cooldowns, reloads, pickups.
- [ ] [Project 6: Bomb and Melee](docs/PHASE_2.md#project-6--bomb-and-melee) — timed projectile arc, explosion radius, temporary melee hitbox.
- [ ] [Project 7: Three Maps](docs/PHASE_2.md#project-7--three-maps) — Tiled maps, spawn points, collision layers, camera bounds.

See [Phase 2 detailed tasks, math checks, and entry/exit criteria](docs/PHASE_2.md).

---

## Phase 3 — Multiplayer

Learn networking independently before combining it with the game:

- [ ] [Project 8: LAN Echo](docs/PHASE_3_4.md#project-8--lan-echo-udp-fundamentals) — UDP sockets, serialization, datagram behavior.
- [ ] [Project 9: Two-Player Tag](docs/PHASE_3_4.md#project-9--two-player-tag-host-authoritative-synchronization) — host-authoritative simulation and snapshot interpolation.
- [ ] [Project 10: Hotspot Discovery](docs/PHASE_3_4.md#project-10--hotspot-discovery-lan-host-discovery) — LAN beacons, expiry, platform permissions, discovery alternatives.

These networking lessons target native desktop and mobile builds. Raw UDP through dart:io is not available to Flutter Web.

---

## Phase 4 — The Full Game

- [ ] [Project 11: Mini Shooter Prototype](docs/PHASE_3_4.md#project-11--mini-shooter-prototype-capstone) — assemble combat, inventory, maps, lobby, and LAN multiplayer.

See [Phase 3–4 detailed tasks, math checks, technical guidance, and entry/exit criteria](docs/PHASE_3_4.md).

---

## Master resource list

### Mathematics

- [Khan Academy lesson map and project checkpoints](docs/MATHEMATICS.md)
- [Worked mathematics answer key](docs/MATH_ANSWER_KEY.md)

### Flutter and Flame

- [Flutter documentation](https://docs.flutter.dev/)
- [Google Codelab: Introduction to Flame with Flutter](https://codelabs.developers.google.com/codelabs/flutter-flame-brick-breaker)
- [Official Flame documentation](https://docs.flame-engine.org/latest/)
- [Flame package and stable versions](https://pub.dev/packages/flame)
- [flame_tiled package and stable versions](https://pub.dev/packages/flame_tiled)
- [Tiled map editor](https://www.mapeditor.org/)

### Networking and platform behavior

- [Dart RawDatagramSocket API](https://api.dart.dev/dart-io/RawDatagramSocket-class.html)
- [Android local-network permission](https://developer.android.com/privacy-and-security/local-network-permission)
- [Apple local-network privacy](https://developer.apple.com/documentation/bundleresources/information-property-list/nslocalnetworkusagedescription)
- [Apple multicast networking entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.networking.multicast)

### Keeping this roadmap current

Use [Technical baseline and current references](docs/TECHNICAL_BASELINE.md) for the dated package, API, networking, and platform notes. The CI workflow currently follows Flutter's stable channel; check the current stable release before changing SDK constraints.

**Learning principle:** When stuck, isolate the concept and inspect the official documentation for the version resolved by this repository. Avoid copying old snippets without checking whether the API or platform requirements have changed.
