<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 7 — Three Maps

**Objective:** Build three arenas, load them, and move between them while keeping world, camera, collision, and spawn data consistent.

### Learn first

- Mathematics: coordinate systems, tile-to-world conversion, dimensions, and bounds.
- Read the Project 7 section in [MATHEMATICS.md](MATHEMATICS.md).
- Flame: [Camera and viewport](https://docs.flame-engine.org/latest/flame/camera.html), [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), and [flame_tiled package documentation](https://pub.dev/packages/flame_tiled).

### Tasks

- [ ] Create three small arena maps in Tiled with a consistent tile size and documented map origin.
- [ ] Use the stable flame_tiled release compatible with the project's Flutter and Flame constraints. Do not copy prerelease version numbers into the project without checking their compatibility.
- [ ] Load a map with the documented TiledComponent.load(...) API and the correct tile size.
- [ ] Use tile/object layers for spawn markers, pickup locations, and named map metadata. Validate that expected layers and marker names exist.
- [ ] Convert tile/object positions into Flame world coordinates consistently. Document whether positions refer to tile corners or centers.
- [ ] Add collision geometry for walls/obstacles and place it on the correct collision layers.
- [ ] Configure camera bounds using the current CameraComponent bounds API so the camera cannot reveal unintended space outside the arena.
- [ ] Implement a map-selection or arena-transition flow that cleans up the previous map and its spawned objects.
- [ ] Keep persistent match/player state separate from map-specific nodes.
- [ ] Test each map's dimensions, valid spawn positions, obstacle collision, and transition cleanup.

### Math and understanding checklist

- [ ] Solve checkpoint 7.1: convert a world position to a tile coordinate.
- [ ] Solve checkpoint 7.2: calculate the world dimensions from tile count and tile size.
- [ ] Solve checkpoint 7.3: state the valid world-coordinate bounds and distinguish world edges from pixel indices.
- [ ] Explain the difference between tile coordinates, world coordinates, and camera/screen coordinates.
- [ ] Verify that spawn markers remain correct after changing maps and camera position.

### Exit criteria

All three maps load and unload cleanly; spawns and collision geometry are in the expected positions; camera bounds are respected; and coordinate conversions are explained and tested.

---

## Phase 2 completion checklist

### Entry checklist

- [ ] Projects 0–3 implementation exercises are complete.
- [ ] The relevant Project 0–3 mathematics checkpoints have been attempted.
- [ ] The learner can explain delta time, position differences, vector magnitude, normalization, and camera/world coordinates.

### Exit checklist

- [ ] Project 4: independent movement, aiming, bullet spawning, and target hits work.
- [ ] Project 5: weapon slots, ammo, cooldown, reload, and pickups work with tests.
- [ ] Project 6: bomb trajectory, fuse, area damage, and melee work with tests.
- [ ] Project 7: three maps load, transition, and enforce their bounds.
- [ ] All mathematics checkpoints 4.1–7.3 are solved and explained.
- [ ] The learner can connect each mathematical model to the implementation and describe its assumptions.


---

**Project navigation**

[← Previous project](project-6-bomb-and-melee.md) · [Home: roadmap](../README.md) · [Next project →](project-8-lan-echo.md)
