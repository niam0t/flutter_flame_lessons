<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 4 — Twin-Stick Target Practice

**Objective:** Implement independent movement, aiming, and firing with mouse/touch and a virtual joystick.

### Learn first

- Mathematics: vectors, subtraction of positions, vector magnitude, normalization, angles, and radians.
- Read the Project 4 section in [MATHEMATICS.md](MATHEMATICS.md), including the coordinate-transform note.
- Flame: [Inputs](https://docs.flame-engine.org/latest/flame/inputs/inputs.html), [Camera and viewport](https://docs.flame-engine.org/latest/flame/camera.html), and [PositionComponent](https://docs.flame-engine.org/latest/flame/components/position_component.html).

### Tasks

- [ ] Add a Flame JoystickComponent for movement. It is part of the Flame engine; do not add a separate flame_joystick package for this component.
- [ ] Configure the joystick with a clear background/knob and a defined screen region. Keep the control usable at different aspect ratios.
- [ ] Capture aiming input on the opposite side of the screen. For desktop, provide a mouse equivalent.
- [ ] Convert the pointer's screen/global position to the game-world coordinate system using the camera conversion API before calculating the aim direction. Do not subtract a world position from a screen position.
- [ ] Calculate aim_direction = target_world_position - player_world_position.
- [ ] Handle the zero-length aim vector (pointer exactly on the player) before normalization.
- [ ] Normalize the aim direction, then derive the player/projectile angle. Flame component angles use radians; account for the sprite's native facing direction with an angle offset if needed.
- [ ] Spawn a bullet component at a muzzle offset and move it using velocity in game units per second multiplied by dt.
- [ ] Remove bullets when they leave the playable world or hit a valid target.
- [ ] Add targets with hit points or one-hit behavior. Ensure one bullet cannot repeatedly damage a target while an overlap persists.
- [ ] Add a fire button/held-fire control with a clear input state; avoid spawning bullets directly on every render callback without rate limiting.

### Project mathematics

#### Learn these topics

- [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors): subtracting positions, vector components, magnitude, and unit vectors.
- [Trigonometry — right triangles](https://www.khanacademy.org/math/trigonometry/trigonometry-right-triangles) and [trigonometric functions](https://www.khanacademy.org/math/trigonometry/unit-circle-trig-func): radians, sine/cosine, and angles.
- Use the shared [mathematics foundations](MATHEMATICS.md) for common units and coordinate conventions.

#### Checkpoint exercises

- [ ] **4.1 — Aim vector:** The player is at (200, 200), and the pointer's world position is (260, 280). Find the aim vector and its magnitude.
- [ ] **4.2 — Angle:** Find the angle of that vector using atan2(y, x). Give the result in radians and approximately in degrees. State the X-right/Y-down screen-coordinate convention.
- [ ] **4.3 — Projectile velocity:** Normalize the aim vector and multiply it by 250 pixels per second. Calculate the projectile's X and Y velocity components.
- [ ] Explain why the aim direction must be normalized before multiplying it by the desired speed.
- [ ] Demonstrate that aiming remains correct after the camera moves and zooms. Explain the difference between screen, world, and local coordinates.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **4.1:** Aim vector = (260 - 200, 280 - 200) = **(60, 80)**. Its magnitude is √(60² + 80²) = **100 units**.
- **4.2:** atan2(80, 60) ≈ **0.9273 radians**, or **53.13°**. The result describes the vector in the X-right/Y-down coordinate system. A sprite may need a rotation offset to account for its native facing direction.
- **4.3:** Unit vector = (60/100, 80/100) = **(0.6, 0.8)**. Multiplying by 250 gives velocity **(150, 200) pixels per second**.

</details>

### Exit criteria

A player can move and aim independently; the bullet travels in the intended world direction at a stable speed; targets are hit once per projectile; and the exercises above can be solved and their assumptions explained.

---


---

**Project navigation**

[← Previous project](../top_down_walker/README.md) · [Home: roadmap](../README.md) · [Next project →](project-5-weapon-and-inventory-manager.md)
