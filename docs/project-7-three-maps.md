<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 7 — Three Maps

**Objective:** Build three arenas, load them, and move between them while keeping world, camera, collision, and spawn data consistent.

### Learn first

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

### Project mathematics

#### Learn these topics

- [Basic geometry — coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane): points, axes, and coordinate pairs.
- [Geometry — circles and measurement](https://www.khanacademy.org/math/geometry-home/circles): measurement and dimensions.
- [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): consistent units and scale.
- Use the shared [mathematics foundations](MATHEMATICS.md) for the distinction between world and screen coordinates.

#### Checkpoint exercises

Assume the map origin is at the top-left and each square tile is 32 pixels wide and high.

- [ ] **7.1 — Tile coordinates:** Convert pixel position (160, 96) to tile coordinates, assuming the position refers to a tile corner.
- [ ] **7.2 — Map dimensions:** A map is 40 tiles wide. Calculate its world width.
- [ ] **7.3 — Spawn bounds:** A rectangular map is 1,280 by 640 pixels. State the valid X and Y world-coordinate ranges when map edges are inclusive.
- [ ] Explain the difference between tile coordinates, world coordinates, and camera/screen coordinates.
- [ ] Verify that spawn markers remain correct after changing maps and moving the camera.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **7.1:** Tile coordinate = (160/32, 96/32) = **(5, 3)**.
- **7.2:** World width = 40 × 32 = **1,280 pixels**.
- **7.3:** Inclusive world-coordinate bounds are X = **0 to 1,280** and Y = **0 to 640**. For a pixel-indexed texture, the final pixel index is one less than the dimension; world boundaries and pixel indices are different concepts.

</details>

### Exit criteria

All three maps load and unload cleanly; spawns and collision geometry are in the expected positions; camera bounds are respected; and coordinate conversions are explained and tested.

---

## Phase 2 completion checklist

### Entry checklist

- [ ] Projects 0–3 implementation exercises are complete.
- [ ] The learner can explain elapsed time, position differences, vector magnitude, normalization, and camera/world coordinates.

### Exit checklist

- [ ] Projects 4–7 implementation exit criteria are met.
- [ ] Each project's mathematics exercises have been completed and verified in that project's own README.
- [ ] The learner can connect the mathematical models to the implementations and describe their assumptions.


---

**Project navigation**

[← Previous project](project-6-bomb-and-melee.md) · [Home: roadmap](../README.md) · [Next project →](project-8-lan-echo.md)
