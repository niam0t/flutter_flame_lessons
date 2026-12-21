<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/07-three-arenas, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 7 — Three Arenas (TileMaps and Level Scenes)

**Objective:** Build and switch between three playable arenas.

### Learn first

- [TileSets](https://docs.godotengine.org/en/4.8/tutorials/2d/using_tilesets.html), [TileMapLayer](https://docs.godotengine.org/en/4.8/tutorials/2d/using_tilemaps.html), and [PackedScene](https://docs.godotengine.org/en/4.8/classes/class_packedscene.html).


### Math lessons

- [High School Geometry](https://www.khanacademy.org/math/geometry), Unit 6 Analytic geometry and Unit 7 Area and perimeter: coordinates, dimensions and area.
- [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): scale and units.

### Math checkpoints

- [ ] **[P7-1] Tile coordinates:** A tile is `32 px` square. Using zero-based cell coordinates, calculate the center pixel position of cell `(13, 7)`.
- [ ] **[P7-2] Arena dimensions:** An arena is `40` tiles wide and `25` tiles high, with `32 px` tiles. Calculate its pixel width, height and total tile count.

### Tasks

- [ ] Create reusable `TileSet` resources and draw levels with one or more `TileMapLayer` nodes.
- [ ] Use separate tile layers for ground, walls/obstacles, and decoration where appropriate.
- [ ] Add tile collision shapes and configure their physics layers/masks.
- [ ] Create each arena as a reusable `.tscn` scene.
- [ ] Add `Marker2D` nodes or dedicated object layers for player, enemy, and pickup spawn points.
- [ ] Add arena boundaries and configure `Camera2D` limits.
- [ ] Switch between three maps using the scene tree or by instantiating arena scenes under a persistent game root.
- [ ] Use tile custom data or explicit marker nodes for gameplay metadata.

### Exit criteria

- [ ] Three different arenas load and unload cleanly.
- [ ] Spawn points are data/scene driven, not hard-coded coordinates scattered through scripts.
- [ ] Collision, camera limits, and navigation (if used) behave correctly in every arena.

**Key concepts:** `TileSet`, `TileMapLayer`, scenes, `Marker2D`, custom tile data, `PackedScene`, scene transitions.

**Tiled decision:** Use Godot's native `TileMapLayer`/`TileSet` workflow for this curriculum. Do not add a Tiled importer solely to reproduce the Flame exercise. A Tiled importer can be evaluated later if an existing art pipeline or shared TMX maps make it worthwhile. The older `TileMap` node is deprecated; use multiple `TileMapLayer` nodes instead.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P7-1:** Cell center is `(13 × 32 + 16, 7 × 32 + 16) = (432, 240) px`.
- **P7-2:** Width is `40 × 32 = 1280 px`; height is `25 × 32 = 800 px`; total cells are `40 × 25 = 1000`.

</details>

---

**Project navigation**

[← Previous](project-6.md) · [Home](../README.md) · [Next →](project-8.md)
