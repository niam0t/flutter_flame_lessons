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

### Math and understanding checklist

- [ ] Solve checkpoint 4.1: calculate the aim vector and magnitude from player to pointer.
- [ ] Solve checkpoint 4.2: calculate the angle with atan2(y, x) and explain radians versus degrees and the screen-coordinate convention.
- [ ] Solve checkpoint 4.3: normalize the aim vector and calculate the velocity at the requested speed.
- [ ] Explain why a normalized direction is multiplied by speed only after normalization.
- [ ] Demonstrate that aiming remains correct after the camera moves and zooms.
- [ ] Explain the difference between local, world, and screen coordinates.

### Exit criteria

A player can move and aim independently; the bullet travels in the intended world direction at a stable speed; targets are hit once per projectile; and the math checks above can be explained without the answer key.

---


---

**Project navigation**

[← Previous project](../top_down_walker/README.md) · [Home: roadmap](../README.md) · [Next project →](project-5-weapon-and-inventory-manager.md)
