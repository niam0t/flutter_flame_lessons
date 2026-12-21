<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/04-twin-stick-target-practice, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 4 — Twin-Stick Target Practice (Movement, Aiming, Shooting)

**Objective:** Support independent movement and aiming, including multi-touch controls.

### Learn first

- [Input examples](https://docs.godotengine.org/en/4.8/tutorials/inputs/input_examples.html), [Camera2D](https://docs.godotengine.org/en/4.8/classes/class_camera2d.html), and [Area2D](https://docs.godotengine.org/en/4.8/classes/class_area2d.html).


### Math lessons

- [Precalculus](https://www.khanacademy.org/math/precalculus), Unit 6 Vectors: vector components, magnitude, direction and conversion between components and magnitude/direction.
- [Trigonometry](https://www.khanacademy.org/math/trigonometry), Unit 1 Right triangles and trigonometry and Unit 2 Trigonometric functions: sine, cosine, inverse tangent and radians/degrees.

### Math checkpoints

- [ ] **[P4-1] Aim vector:** The player is at `(100, 100)` and the target is at `(160, 180)`. Find the direction vector, its magnitude, and the normalized direction.
- [ ] **[P4-2] Bullet velocity:** Using the normalized direction from P4-1 and a bullet speed of `500 px/s`, calculate the bullet's X and Y velocity components.

### Tasks

- [ ] Keep keyboard/controller movement working through Input Map actions and `Input.get_vector()`.
- [ ] Build a reusable virtual joystick as a `Control` scene, or use a maintained addon only after understanding the input flow.
- [ ] Track touch indices so the left and right fingers can control movement and aiming independently.
- [ ] Use `InputEventScreenTouch` and `InputEventScreenDrag` for touch input; support mouse emulation during desktop development.
- [ ] Convert the right-side touch position from viewport/screen coordinates into world coordinates using the viewport canvas transform; do not assume screen coordinates equal world coordinates when a camera is active.
- [ ] Rotate the player or weapon toward the aim direction.
- [ ] Spawn a reusable bullet scene from a muzzle marker in the aim direction.
- [ ] Add targets using `Area2D` and remove or deactivate them when hit.
- [ ] Add fire-rate limiting and prevent firing when the aim vector is zero.

### Exit criteria

- [ ] Movement and aiming remain independent.
- [ ] Two simultaneous touches do not steal each other's control.
- [ ] Aim works when the camera is moved or zoomed.
- [ ] Bullets spawn at the muzzle and travel in the intended direction.

**Key concepts:** multi-touch, `Control`, `InputEventScreenTouch`, `InputEventScreenDrag`, touch indices, canvas/world transforms, `Area2D`, reusable projectile scenes.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P4-1:** Direction vector is `(160 - 100, 180 - 100) = (60, 80)`. Magnitude is `sqrt(60² + 80²) = 100`. Normalized direction is `(0.6, 0.8)`.
- **P4-2:** Multiply each normalized component by 500: velocity is `(300, 400) px/s`.

</details>

---

**Project navigation**

[← Previous](project-3.md) · [Home](../README.md) · [Next →](project-5.md)
