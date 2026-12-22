# Project 6: Bomb and Melee

* **Objective:** Add a timed bomb with area damage and a short-range attack.

* **Tasks:**
  * [ ] Create a bomb with an initial position, velocity, and configurable fuse time.
  * [ ] Move the bomb over time to create a simple arc.
    * **Math concepts**
      * [ ] Velocity and acceleration — [Vectors](https://www.khanacademy.org/math/physics/vectors) and [AP Physics 1: Kinematics](https://www.khanacademy.org/science/ap-college-physics-1).
        * **Problem**
          * [ ] **6.1 — Bomb trajectory:** A bomb starts with vertical velocity -240 pixels per second and downward acceleration +480 pixels per second squared. Calculate its vertical displacement after 0.5 seconds. Assume positive Y points down the screen.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            Displacement = v₀t + ½at² = (-240 × 0.5) + (½ × 480 × 0.5²) = **-60 pixels**.
            </details>
  * [ ] Use a timer for the fuse and trigger an explosion when it expires.
  * [ ] Create an explosion area with a circular hitbox. Damage each target only once.
    * **Math concepts**
      * [ ] Circle radius and distance — [Geometry: circles](https://www.khanacademy.org/math/geometry-home/circles) and [Pythagorean theorem](https://www.khanacademy.org/math/geometry-home/geometry-pythagorean-theorem).
        * **Problem**
          * [ ] **6.2 — Explosion radius:** A target is offset by (48, 64) from the explosion center. The radius is 80. Is the target on, inside, or outside the boundary?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            Distance = √(48² + 64²) = **80 pixels**. The target is on the boundary.
            </details>
  * [ ] Add a melee hitbox that is active only during the attack.
  * [ ] Track bomb and melee charges and add cooldowns.

* **Hint:** Keep the fuse timer separate from the bomb's movement. Use a circle hitbox and collision callbacks to detect targets in the explosion or melee range.

* **Resource:** Flame docs: [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html) and [effects](https://docs.flame-engine.org/latest/flame/other/effects.html).

---

**Project navigation**

[← Previous](project-5.md) · [Home](../README.md) · [Next →](project-7.md)
