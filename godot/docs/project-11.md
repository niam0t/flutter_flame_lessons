<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/11-mini-shooter, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 11 — Mini Shooter (Assembly)

**Objective:** Integrate movement, combat, arenas, and networking into a small playable LAN multiplayer shooter.

### Learn first

- Revisit [high-level multiplayer](https://docs.godotengine.org/en/4.8/tutorials/networking/high_level_multiplayer.html), [ENetMultiplayerPeer](https://docs.godotengine.org/en/4.8/classes/class_enetmultiplayerpeer.html), [2D physics](https://docs.godotengine.org/en/4.8/tutorials/physics/physics_introduction.html), and [Resources](https://docs.godotengine.org/en/4.8/tutorials/scripting/resources.html).

### Capstone scope

- One player character with movement and independent aiming.
- Two weapon slots, ammo, pickups, bombs, and melee.
- Three small arenas.
- A host-authoritative LAN match for two or more players.
- A lobby, basic HUD, win/loss state, and match restart.

**Math lessons to revisit**

- Revisit the relevant units in [Precalculus: Vectors](https://www.khanacademy.org/math/precalculus), [Trigonometry](https://www.khanacademy.org/math/trigonometry), [High School Geometry](https://www.khanacademy.org/math/geometry), and [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
- For balancing and performance analysis, use [High School Statistics](https://www.khanacademy.org/math/probability), especially mean/median and interpreting distributions.

### Math checkpoints

- [ ] **[P11-1] Weapon balance:** Weapon A deals `18 damage` at `3 shots/s`; Weapon B deals `10 damage` at `8 shots/s`. Calculate both sustained damage-per-second values and identify which has the higher sustained output. Explain why this alone does not prove it is the better weapon.
- [ ] **[P11-2] Network payload budget:** The host sends a `160-byte` snapshot to each of three clients at `20 snapshots/s`. Calculate the total outbound payload bytes per second, excluding transport overhead. Convert the answer to KiB/s using `1 KiB = 1024 bytes`.

### Tasks

- [ ] Create a clean game root with separate lobby, match, arena, player, and HUD scenes.
- [ ] Reuse the player, weapon, projectile, bomb, explosion, pickup, and arena scenes from earlier projects; refactor only where integration requires it.
- [ ] Use `MultiplayerSpawner` for authority-controlled networked scene spawning where appropriate.
- [ ] Use `MultiplayerSynchronizer` or explicit RPCs to replicate a documented set of properties and events.
- [ ] Keep combat decisions on the host: validate fire rate, ammo, range, damage, cooldown, pickup collection, and match results.
- [ ] Send player intent to the host and replicate the resulting authoritative state. Do not synchronize every node property at every rendered frame.
- [ ] Add a lobby that shows connected players and match readiness.
- [ ] Add a health/ammo/weapon HUD using signals or replicated state.
- [ ] Handle player disconnects during a match and return to a valid lobby/game state.
- [ ] Test two local instances and at least two real devices on the same LAN.

### Exit criteria

- [ ] A complete match can be hosted, joined, played, won/lost, and restarted.
- [ ] All three arenas are playable in offline testing and online matches.
- [ ] The host remains the source of truth for damage, inventory, and match outcome.
- [ ] Client disconnects do not leave permanent orphaned players or pickups.
- [ ] Network errors and incompatible protocol versions produce understandable feedback.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P11-1:** Weapon A: `18 × 3 = 54 damage/s`. Weapon B: `10 × 8 = 80 damage/s`. B has greater sustained output under these assumptions. This does not establish it as better overall: range, accuracy, reload time, ammo limits, damage falloff, burst behavior and risk also matter.
- **P11-2:** `160 bytes × 3 clients × 20/s = 9600 bytes/s`. In KiB/s, `9600 / 1024 = 9.375 KiB/s`. This is payload only; actual network traffic is higher because of protocol and packet overhead.

### Phase 5 — Polish and Release

- **PH5-1:** At 60 FPS, frame budget is `1000 / 60 ≈ 16.67 ms`. At 30 FPS it is `1000 / 30 ≈ 33.33 ms`. Work that exceeds the available frame budget delays completion of the frame and can lower the achieved frame rate or cause stutter.
- **PH5-2:** Mean is `(15 + 16 + 16 + 17 + 36) / 5 = 100 / 5 = 20 ms`. Median is `16 ms`. The median better represents a typical frame in this small sample because the 36 ms outlier pulls the mean upward. The outlier should still be investigated.

---

</details>

---

**Project navigation**

[← Previous](project-10.md) · [Home](../README.md) · [Next →](release-checklist.md)
