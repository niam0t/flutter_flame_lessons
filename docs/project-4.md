<!-- Status: planned. Keep this starter roadmap in docs/ on main until work begins. At project start, create a dedicated branch, scaffold the new Flutter project in its own directory, move this file there as README.md, and fix all relative references including root roadmap and Previous / Home / Next links. Continue implementation and commits on that same branch; open one PR into main only after the project and its README exit criteria are complete and verified. -->

# Project 4 — Twin-Stick Target Practice

**Objective:** Implement independent movement, aiming, and firing with mouse/touch and a virtual joystick.

### Learn first

- Flame: [Inputs](https://docs.flame-engine.org/latest/flame/inputs/inputs.html), [Camera and viewport](https://docs.flame-engine.org/latest/flame/camera.html), and [PositionComponent](https://docs.flame-engine.org/latest/flame/components/position_component.html).

### Tasks

- [ ] Add a Flame JoystickComponent for movement. It is part of the Flame engine; do not add a separate flame_joystick package for this component.
- [ ] Configure the joystick with a clear background/knob and a defined screen region. Keep the control usable at different aspect ratios.
- [ ] Capture aiming input on the opposite side of the screen. For desktop, provide a mouse equivalent.
- [ ] Convert the pointer's screen/global position to the game-world coordinate system using the camera conversion API before calculating the aim direction. Do not subtract a world position from a screen position.
  - **Math concepts**
    - [ ] Coordinate planes and screen-to-world conversion — [Basic geometry — coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane) and [vectors](https://www.khanacademy.org/math/physics/vectors)
      - **Problems**
        - [ ] **4.1 — Aim vector:** The player is at (200, 200), and the pointer's world position is (260, 280). Find the aim vector and its magnitude.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Aim vector = (260 - 200, 280 - 200) = **(60, 80)**. Magnitude = √(60² + 80²) = **100 units**.
          </details>
- [ ] Calculate aim_direction = target_world_position - player_world_position.
- [ ] Handle the zero-length aim vector (pointer exactly on the player) before normalization.
- [ ] Normalize the aim direction, then derive the player/projectile angle. Flame component angles use radians; account for the sprite's native facing direction with an angle offset if needed.
  - **Math concepts**
    - [ ] Vector normalization, angles, and radians — [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) and [trigonometry](https://www.khanacademy.org/math/trigonometry/unit-circle-trig-func)
      - **Problems**
        - [ ] **4.2 — Angle:** Find the angle of the vector (60, 80) using atan2(y, x). Give the result in radians and approximately in degrees. State the X-right/Y-down screen-coordinate convention.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          atan2(80, 60) ≈ **0.9273 radians**, or **53.13°**. The rendered sprite may need a rotation offset for its native facing direction.
          </details>
- [ ] Spawn a bullet component at a muzzle offset and move it using velocity in game units per second multiplied by dt.
  - **Math concepts**
    - [ ] Unit vectors, speed, and dimensional analysis — [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) and [ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates)
      - **Problems**
        - [ ] **4.3 — Projectile velocity:** Normalize the aim vector (60, 80) and multiply it by 250 pixels per second. Calculate the projectile's X and Y velocity components.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Unit vector = (0.6, 0.8). Multiplying by 250 gives velocity **(150, 200) pixels per second**.
          </details>
- [ ] Remove bullets when they leave the playable world or hit a valid target.
- [ ] Add targets with hit points or one-hit behavior. Ensure one bullet cannot repeatedly damage a target while an overlap persists.
- [ ] Add a fire button/held-fire control with a clear input state; avoid spawning bullets directly on every render callback without rate limiting.


### Exit criteria

A player can move and aim independently; the bullet travels in the intended world direction at a stable speed; targets are hit once per projectile; and the exercises above can be solved and their assumptions explained.

---


---

**Project navigation**

[← Previous project](../top_down_walker/README.md) · [Home: roadmap](../README.md) · [Next project →](project-5.md)
