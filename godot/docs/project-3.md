<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/03-top-down-walker, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 3 — Top-Down Walker (Character Movement and Camera)

**Objective:** Move a character through a larger world while a camera follows it.

### Learn first

- [CharacterBody2D](https://docs.godotengine.org/en/4.8/tutorials/physics/using_character_body_2d.html), [Camera2D](https://docs.godotengine.org/en/4.8/classes/class_camera2d.html), and [first 2D game](https://docs.godotengine.org/en/4.8/getting_started/first_2d_game/index.html).


### Math lessons

- [Graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope): coordinates and quadrants.
- [High School Geometry](https://www.khanacademy.org/math/geometry), Unit 6 Analytic geometry and Unit 9 Pythagorean theorem: distance and vector magnitude.
- [Precalculus](https://www.khanacademy.org/math/precalculus), Unit 6 Vectors: magnitude and scalar multiplication.

### Math checkpoints

- [ ] **[P3-1] Normalize movement:** A movement input is `(3, 4)`. Find its magnitude and normalized direction. Explain why using the unnormalized vector would make diagonal movement faster.
- [ ] **[P3-2] Distance:** Calculate the distance between world points `(10, 20)` and `(16, 28)`. State which geometric theorem/formula you used.

### Suggested scene structure

```text
World (Node2D)
├── Environment (Node2D)
├── Player (CharacterBody2D)
│   ├── Sprite2D or AnimatedSprite2D
│   ├── CollisionShape2D
│   └── Camera2D
└── HUD (CanvasLayer)
```

### Tasks

- [ ] Create a world larger than the viewport.
- [ ] Create a `CharacterBody2D` player and implement directional movement with `Input.get_vector()`.
- [ ] Move the player in `_physics_process(delta)` using `move_and_slide()`; do not move a character body by assigning its position every frame.
- [ ] Add a `Camera2D` and enable position smoothing.
- [ ] Experiment with camera zoom and limits so the camera does not reveal space outside the intended map.
- [ ] Add a HUD under `CanvasLayer`; confirm that it stays in screen space while the world camera moves.
- [ ] Add a basic idle/walk animation if sprites are available.

### Exit criteria

- [ ] Movement is consistent and diagonal movement is normalized.
- [ ] The player collides with the world boundaries or obstacles.
- [ ] The camera follows smoothly and respects the world limits.
- [ ] The HUD remains fixed on screen.

**Key concepts:** `CharacterBody2D`, velocity, `move_and_slide()`, `Camera2D`, canvas transforms, `CanvasLayer`, animation.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P3-1:** Magnitude is `sqrt(3² + 4²) = 5`. Normalized direction is `(3/5, 4/5) = (0.6, 0.8)`. Without normalization, diagonal input has magnitude 5 instead of 1 and would move faster than a unit-length cardinal input.
- **P3-2:** Difference is `(6, 8)`. Distance is `sqrt(6² + 8²) = sqrt(100) = 10` world units, using the Pythagorean theorem/distance formula.

</details>

---

**Project navigation**

[← Previous](project-2.md) · [Home](../README.md) · [Next →](project-4.md)
