<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 6 — Bomb and Melee

**Objective:** Implement a timed arcing projectile with an area effect and a short-range attack.

### Learn first

- Flame: [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), [Effects and timers](https://docs.flame-engine.org/latest/flame/other/effects.html), and [Components](https://docs.flame-engine.org/latest/flame/components.html).

### Tasks

- [ ] Create a bomb with an initial position, initial velocity, and a configurable fuse duration.
- [ ] Implement the teaching trajectory using constant acceleration: update position from velocity and elapsed time, and update velocity from acceleration and elapsed time. Keep the coordinate sign convention explicit.
- [ ] Use a timer for the fuse. The timer determines when the bomb explodes; it does not calculate the bomb's trajectory.
- [ ] On detonation, create a temporary area-effect component with a circular hitbox or explicit distance check.
- [ ] Apply damage once per eligible target and keep the explosion active only for its configured lifetime.
- [ ] Add a melee action with a short-lived hitbox positioned relative to the player's facing direction.
- [ ] Separate bomb inventory and melee charges from the weapon magazine.
- [ ] Add tests for fuse timing, trajectory calculations, radius boundary behavior, and preventing repeated damage during one explosion.
- [ ] Do not confuse Flame's overlap callbacks with physical collision resolution. Flame reports intersections; your code must implement the response. Fast objects or large frame deltas can tunnel through thin hitboxes. For this introductory project, use bounded speeds and suitable hitbox thickness; evaluate a physics solver only if the game actually needs rigid-body simulation.

### Project mathematics

#### Learn these topics

- [Geometry — circles](https://www.khanacademy.org/math/geometry-home/circles): radius, distance, and circle boundaries.
- [Pythagorean theorem](https://www.khanacademy.org/math/geometry-home/geometry-pythagorean-theorem): distance from horizontal and vertical offsets.
- [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors): velocity and acceleration as directed quantities.
- [AP/College Physics 1 — kinematics](https://www.khanacademy.org/science/ap-college-physics-1): constant-acceleration motion.
- Use the shared [mathematics foundations](MATHEMATICS.md) for units and the screen-coordinate convention.

#### Checkpoint exercises

Assume positive Y points down the screen. The bomb starts with vertical velocity -240 pixels per second and downward acceleration +480 pixels per second squared.

- [ ] **6.1 — Bomb trajectory:** Calculate the bomb's vertical displacement after 0.5 seconds using constant acceleration.
- [ ] **6.2 — Apex:** Calculate its vertical velocity after 0.5 seconds. What does the result tell you about the trajectory?
- [ ] **6.3 — Melee radius:** A melee attack has radius 80. An enemy is offset by (48, 64) from the attack center. Is the enemy on, inside, or outside the radius?
- [ ] Explain why the fuse timer controls detonation time while the motion equations control the bomb's position and velocity.
- [ ] Compare calculated and observed bomb positions at known elapsed times.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **6.1:** Vertical displacement = v₀t + ½at² = (-240 × 0.5) + (½ × 480 × 0.5²) = -120 + 60 = **-60 pixels**. The bomb is 60 pixels above its starting height.
- **6.2:** Vertical velocity = v₀ + at = -240 + 480 × 0.5 = **0 pixels per second**. In this simplified constant-acceleration model, the bomb is at its vertical apex.
- **6.3:** Distance = √(48² + 64²) = √6400 = **80 units**. The enemy is exactly on the radius boundary; an inclusive distance comparison should count it as touching.

</details>

### Exit criteria

The bomb follows the intended arc and detonates once; area damage is bounded by the configured radius and duration; melee hits only targets in range; and tests verify timer and hit behavior.

---


---

**Project navigation**

[← Previous project](project-5-weapon-and-inventory-manager.md) · [Home: roadmap](../README.md) · [Next project →](project-7-three-maps.md)
