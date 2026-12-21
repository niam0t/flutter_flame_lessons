<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/00-hello-godot, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 0 — Hello, Godot (Engine Loop and Drawing)

**Objective:** Recreate the learning value of the original pure-Flutter loop exercise without writing a replacement game loop.

### Learn first

- [Godot editor](https://docs.godotengine.org/en/4.8/getting_started/introduction/index.html), [Node](https://docs.godotengine.org/en/4.8/classes/class_node.html), [Node2D](https://docs.godotengine.org/en/4.8/classes/class_node2d.html), and [input](https://docs.godotengine.org/en/4.8/tutorials/inputs/input_examples.html).


### Math lessons

- [Algebra Basics](https://www.khanacademy.org/math/algebra-basics), Unit 1 Foundations: signed numbers, absolute value, square roots and arithmetic.
- [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): unit rates and rate problems.
- [Graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope): coordinate plane and points.

### Math checkpoints

- [ ] **[P0-1] Position and velocity:** An object starts at `x = 240 px` and moves at `-90 px/s` for `1.5 s`. Calculate its final X position and show the units.
- [ ] **[P0-2] Delta time:** A character moves at `180 px/s`. How far should it move in one frame at 30 FPS and at 60 FPS? How far should it move in one second at either frame rate?

### Tasks

- [ ] Install Godot 4.8 Standard and create a 2D project.
- [ ] Create a main scene rooted at `Node2D`; set it as the project's main scene.
- [ ] Create a script and inspect `_ready()`, `_process(delta)`, and `_physics_process(delta)`.
- [ ] Draw several circles or simple shapes with a `Node2D` drawing method; use `queue_redraw()` when the drawing needs refreshing.
- [ ] Store position and velocity for several moving objects and update movement using elapsed time (`delta`).
- [ ] Add an Input Map action and spawn an object when the action is pressed.
- [ ] Add a simple on-screen counter using `Label` or a small `CanvasLayer` UI.
- [ ] Compare frame processing with fixed physics processing; observe the physics tick setting in Project Settings.

### Exit criteria

- [ ] Movement speed remains approximately consistent at different render frame rates.
- [ ] Physics work is not tied to the number of rendered frames.
- [ ] The spawn action works with at least a keyboard/mouse input and a controller or simulated touch input.
- [ ] You can explain what the engine's main loop does and when each callback is appropriate.

**Key concepts:** `SceneTree`, `Node`, `Node2D`, GDScript, signals, Input Map, delta time, drawing, process callbacks.

---

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P0-1:** `x = 240 + (-90 × 1.5) = 105 px`. Negative velocity reduces X.
- **P0-2:** At 30 FPS, `delta = 1/30 s`, so movement per frame is `180/30 = 6 px`. At 60 FPS it is `180/60 = 3 px`. Over one second the distance is `180 px` at either frame rate. Delta-time movement keeps the speed consistent.

</details>

---

**Project navigation**

[← Previous](../README.md) · [Home](../README.md) · [Next →](project-1.md)
