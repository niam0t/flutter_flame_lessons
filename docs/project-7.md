<!-- Status: planned. Keep this starter roadmap in docs/ on main until work begins. At project start, create a dedicated branch, scaffold the new Flutter project in its own directory, move this file there as README.md, and fix all relative references including root roadmap and Previous / Home / Next links. Continue implementation and commits on that same branch; open one PR into main only after the project and its README exit criteria are complete and verified. -->

# Project 7 — Three Maps

**Objective:** Build three arenas, load them, and move between them while keeping world, camera, collision, and spawn data consistent.

### Learn first

- Flame: [Camera and viewport](https://docs.flame-engine.org/latest/flame/camera.html), [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), and [flame_tiled package documentation](https://pub.dev/packages/flame_tiled).

### Tasks

- [ ] Create three small arena maps in Tiled with a consistent tile size and documented map origin.
  - **Math concepts**
    - [ ] Scale, tile size, and map dimensions — [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates) and [coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane)
      - **Problems**
        - [ ] **7.2 — Map dimensions:** A map is 40 tiles wide and each tile is 32 pixels wide. Calculate its world width.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          World width = 40 × 32 = **1,280 pixels**.
          </details>
- [ ] Use the stable flame_tiled release compatible with the project's Flutter and Flame constraints. Do not copy prerelease version numbers into the project without checking their compatibility.
- [ ] Load a map with the documented TiledComponent.load(...) API and the correct tile size.
  - **Math concepts**
    - [ ] Tile-to-world coordinate conversion — [Basic geometry — coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane)
      - **Problems**
        - [ ] **7.1 — Tile coordinates:** Each tile is 32 pixels square. Convert pixel position (160, 96) to tile coordinates, assuming the map origin is (0, 0) and the position refers to a tile corner.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Tile coordinate = (160/32, 96/32) = **(5, 3)**.
          </details>
- [ ] Use tile/object layers for spawn markers, pickup locations, and named map metadata. Validate that expected layers and marker names exist.
- [ ] Convert tile/object positions into Flame world coordinates consistently. Document whether positions refer to tile corners or centers.
  - **Math concepts**
    - [ ] Coordinate origins, tile bounds, and map-world boundaries — [Basic geometry — coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane)
      - **Problems**
        - [ ] **7.3 — Spawn bounds:** A rectangular map is 1,280 by 640 pixels. State the valid X and Y world-coordinate ranges when the origin is at the top-left and map edges are inclusive.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Inclusive world-coordinate bounds are X = **0 to 1,280** and Y = **0 to 640**. Pixel indices are different: the last pixel index is one less than the dimension.
          </details>
- [ ] Add collision geometry for walls/obstacles and place it on the correct collision layers.
- [ ] Configure camera bounds using the current CameraComponent bounds API so the camera cannot reveal unintended space outside the arena.
- [ ] Implement a map-selection or arena-transition flow that cleans up the previous map and its spawned objects.
- [ ] Keep persistent match/player state separate from map-specific nodes.
- [ ] Test each map's dimensions, valid spawn positions, obstacle collision, and transition cleanup.


### Exit criteria

All three maps load and unload cleanly; spawns and collision geometry are in the expected positions; camera bounds are respected; and coordinate conversions are explained and tested.

---


---

**Project navigation**

[← Previous project](project-6.md) · [Home: roadmap](../README.md) · [Next project →](project-8.md)
