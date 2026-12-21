<!-- Status: planned. Keep this starter roadmap in docs/ on main until work begins. At project start, create a dedicated branch, scaffold the new Flutter project in its own directory, move this file there as README.md, and fix all relative references including root roadmap and Previous / Home / Next links. Continue implementation and commits on that same branch; open one PR into main only after the project and its README exit criteria are complete and verified. -->

# Project 6 — Bomb and Melee

**Objective:** Implement a timed arcing projectile with an area effect and a short-range attack.

### Learn first

- Flame: [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), [Effects and timers](https://docs.flame-engine.org/latest/flame/other/effects.html), and [Components](https://docs.flame-engine.org/latest/flame/components.html).

### Tasks

- [ ] Create a bomb with an initial position, initial velocity, and a configurable fuse duration.
  - **Math concepts**
    - [ ] Velocity, acceleration, and constant-acceleration motion — [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) and [AP/College Physics 1 — kinematics](https://www.khanacademy.org/science/ap-college-physics-1)
      - **Problems**
        - [ ] **6.1 — Bomb trajectory:** The bomb starts with vertical velocity -240 pixels per second and downward acceleration +480 pixels per second squared. Calculate its vertical displacement after 0.5 seconds. Assume positive Y points down the screen.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Displacement = v₀t + ½at² = (-240 × 0.5) + (½ × 480 × 0.5²) = -120 + 60 = **-60 pixels**.
          </details>
- [ ] Implement the teaching trajectory using constant acceleration: update position from velocity and elapsed time, and update velocity from acceleration and elapsed time. Keep the coordinate sign convention explicit.
  - **Math concepts**
    - [ ] Velocity change and the apex of a projectile — [AP/College Physics 1 — kinematics](https://www.khanacademy.org/science/ap-college-physics-1)
      - **Problems**
        - [ ] **6.2 — Apex:** Using the same initial velocity and acceleration, calculate the bomb's vertical velocity after 0.5 seconds. What does the result tell you about the trajectory?
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          v = v₀ + at = -240 + 480 × 0.5 = **0 pixels per second**. The bomb is at its vertical apex in this simplified model.
          </details>
- [ ] Use a timer for the fuse. The timer determines when the bomb explodes; it does not calculate the bomb's trajectory.
- [ ] On detonation, create a temporary area-effect component with a circular hitbox or explicit distance check.
  - **Math concepts**
    - [ ] Circle radius, distance, and the Pythagorean theorem — [Geometry — circles](https://www.khanacademy.org/math/geometry-home/circles) and [Pythagorean theorem](https://www.khanacademy.org/math/geometry-home/geometry-pythagorean-theorem)
      - **Problems**
        - [ ] **6.3 — Melee/explosion radius:** An enemy is offset by (48, 64) from the attack center. The area-effect radius is 80. Is the enemy on, inside, or outside the radius?
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Distance = √(48² + 64²) = √6400 = **80 units**. The enemy is exactly on the boundary; an inclusive comparison counts it as touching.
          </details>
- [ ] Apply damage once per eligible target and keep the explosion active only for its configured lifetime.
- [ ] Add a melee action with a short-lived hitbox positioned relative to the player's facing direction.
- [ ] Separate bomb inventory and melee charges from the weapon magazine.
- [ ] Add tests for fuse timing, trajectory calculations, radius boundary behavior, and preventing repeated damage during one explosion.
- [ ] Do not confuse Flame's overlap callbacks with physical collision resolution. Flame reports intersections; your code must implement the response. Fast objects or large frame deltas can tunnel through thin hitboxes. For this introductory project, use bounded speeds and suitable hitbox thickness; evaluate a physics solver only if the game actually needs rigid-body simulation.


### Exit criteria

The bomb follows the intended arc and detonates once; area damage is bounded by the configured radius and duration; melee hits only targets in range; and tests verify timer and hit behavior.

---


---

**Project navigation**

[← Previous project](project-5.md) · [Home: roadmap](../README.md) · [Next project →](project-7.md)
