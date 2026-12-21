<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/01-meteor-shower, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 1 — Meteor Shower (Scenes, Lifecycle, Randomness)

**Objective:** Spawn reusable falling objects and manage their lifecycle.

### Learn first

- [Scenes and nodes](https://docs.godotengine.org/en/4.8/getting_started/step_by_step/nodes_and_scenes.html), [instancing](https://docs.godotengine.org/en/4.8/tutorials/scripting/nodes_and_scene_instances.html), [Timer](https://docs.godotengine.org/en/4.8/classes/class_timer.html), and [Area2D](https://docs.godotengine.org/en/4.8/classes/class_area2d.html).


### Math lessons

- [High School Statistics](https://www.khanacademy.org/math/probability), Unit 6 Probability: basic and experimental probability, interpreting simulations.
- Review intervals, coordinates and simple ratios from [Algebra Basics](https://www.khanacademy.org/math/algebra-basics).

### Math checkpoints

- [ ] **[P1-1] Spawn interval:** A timer spawns one meteor every `2.5 s`, with the first spawn after the first full interval. How many meteors spawn during the first `10 s`?
- [ ] **[P1-2] Uniform spawn range:** If X is uniformly distributed from `80 px` to `720 px`, what is the midpoint/expected X position? What fraction of the range lies between `240 px` and `400 px`?

### Suggested scene structure

```text
Main (Node2D)
├── World (Node2D)
├── SpawnTimer (Timer)
└── HUD (CanvasLayer)

Meteor (Area2D)
├── Sprite2D
└── CollisionShape2D
```

### Tasks

- [ ] Create a reusable `Meteor.tscn` scene with a script.
- [ ] Use `_ready()` for initialization and `_physics_process(delta)` or `_process(delta)` for appropriate movement.
- [ ] Use a `Timer` to spawn meteors at a configurable interval.
- [ ] Randomize spawn positions across the visible play area; keep random generation easy to reproduce while debugging.
- [ ] Move meteors through the play area and remove them when they leave it. Consider `VisibleOnScreenNotifier2D` for off-screen cleanup.
- [ ] Use an `Area2D` and collision shape for overlap detection; configure collision layers and masks deliberately.
- [ ] Add a score or survival-time counter using signals rather than hard-coding HUD paths into every meteor.

### Exit criteria

- [ ] Spawn timing and spawn positions can be changed from the Inspector.
- [ ] Multiple meteor instances can exist and be removed safely.
- [ ] The game does not accumulate off-screen meteor nodes.
- [ ] The HUD receives score/state updates without owning meteor movement logic.

**Key concepts:** scenes, `PackedScene.instantiate()`, node lifecycle, `Timer`, `Area2D`, signals, randomness, collision layers/masks, `queue_free()`.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P1-1:** `10 / 2.5 = 4` spawn intervals, so four meteors spawn at 2.5, 5, 7.5 and 10 seconds.
- **P1-2:** The midpoint is `(80 + 720) / 2 = 400 px`. The interval from 240 to 400 is 160 px; the full range is 640 px, so the fraction is `160 / 640 = 1/4 = 25%`.

</details>

---

**Project navigation**

[← Previous](project-0.md) · [Home](../README.md) · [Next →](project-2.md)
