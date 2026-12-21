<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 6 — Bomb and Melee

**Objective:** Implement a timed arcing projectile with an area effect and a short-range attack.

### Learn first

- Mathematics: circle radius and distance, vectors, and the constant-acceleration equations.
- Read the Project 6 section in [MATHEMATICS.md](MATHEMATICS.md).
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

### Math and understanding checklist

- [ ] Solve checkpoint 6.1 using displacement = initial velocity × time + one-half × acceleration × time squared.
- [ ] Solve checkpoint 6.2 and explain what zero vertical velocity means at the apex.
- [ ] Solve checkpoint 6.3 using the Pythagorean theorem and explain the radius boundary.
- [ ] Explain why the timer controls detonation time while the equations control position and velocity.
- [ ] Compare calculated and observed bomb positions at known elapsed times.

### Exit criteria

The bomb follows the intended arc and detonates once; area damage is bounded by the configured radius and duration; melee hits only targets in range; and tests verify timer and hit behavior.

---


---

**Project navigation**

[← Previous project](project-5-weapon-and-inventory-manager.md) · [Home: roadmap](../README.md) · [Next project →](project-7-three-maps.md)
