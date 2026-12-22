# Project 4: Twin-Stick Target Practice

* **Objective:** Move and aim independently, then fire projectiles at targets.

* **Tasks:**
  * [ ] Add a `JoystickComponent` for player movement.
  * [ ] Capture aiming input on the opposite side of the screen. Support mouse input while developing on desktop.
  * [ ] Convert the pointer's screen position to world coordinates before calculating the aim direction.
    * **Math concepts**
      * [ ] Coordinate differences and vector magnitude — [Coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane) and [vectors](https://www.khanacademy.org/math/physics/vectors).
        * **Problem**
          * [ ] **4.1 — Aim vector:** The player is at (200, 200), and the pointer's world position is (260, 280). Find the aim vector and its magnitude.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            Aim vector = (260 - 200, 280 - 200) = **(60, 80)**. Magnitude = √(60² + 80²) = **100 units**.
            </details>
  * [ ] Normalize the aim direction, check for a zero-length vector, and rotate the player or weapon toward the pointer.
    * **Math concepts**
      * [ ] Vector normalization and angles — [Vectors](https://www.khanacademy.org/math/physics/vectors) and [trigonometry](https://www.khanacademy.org/math/trigonometry/unit-circle-trig-func).
        * **Problem**
          * [ ] **4.2 — Aim angle:** Find the angle of vector (60, 80) using atan2(y, x). Give the result in radians and approximately in degrees.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            atan2(80, 60) ≈ **0.9273 radians**, or **53.13°**.
            </details>
  * [ ] Spawn bullets at the player's muzzle and move them in the aim direction using speed multiplied by `dt`.
  * [ ] Remove bullets when they leave the play area or hit a target.
  * [ ] Add targets that can be hit once per projectile.
  * [ ] Add a fire button or held-fire control with a firing cooldown.

* **Hint:** Convert screen coordinates before subtracting positions. Flame uses radians for component rotation.

* **Resource:** Flame docs: [Drag and pointer input](https://docs.flame-engine.org/latest/flame/inputs/drag_events.html), [Camera](https://pub.dev/documentation/flame/latest/camera/CameraComponent-class.html), and [JoystickComponent](https://docs.flame-engine.org/latest/flame/inputs/other_inputs.html#joystick).

---

**Project navigation**

[← Previous](../top_down_walker/README.md) · [Home](../README.md) · [Next →](project-5.md)
