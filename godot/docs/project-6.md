<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/06-bomb-and-melee, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 6 — Bomb and Melee (Attack Types and Timers)

**Objective:** Implement a timed area attack and a short-range attack.

### Learn first

- [Timer](https://docs.godotengine.org/en/4.8/classes/class_timer.html), [Area2D](https://docs.godotengine.org/en/4.8/classes/class_area2d.html), and [2D physics](https://docs.godotengine.org/en/4.8/tutorials/physics/physics_introduction.html).


### Math lessons

- [High School Geometry](https://www.khanacademy.org/math/geometry), Unit 6 Analytic geometry, Unit 9 Pythagorean theorem and Unit 14 Circles: distance and radius.
- [High School Physics](https://www.khanacademy.org/science/highschool-physics), Unit 1 Motion and forces: velocity and acceleration. The constant-acceleration equations in [AP Physics 1](https://www.khanacademy.org/science/ap-college-physics-1), Unit 1, are an optional extension for a scripted bomb arc.

### Math checkpoints

- [ ] **[P6-1] Explosion radius:** An explosion has radius `80 px`. A target is offset from its center by `(48, 64) px`. Calculate the distance and decide whether the target is on, inside, or outside the boundary.
- [ ] **[P6-2] Bomb arc (extension):** In screen coordinates, a bomb starts with vertical velocity `-200 px/s` and constant downward acceleration `400 px/s²`. How long until it reaches the top of its arc, and how far above its starting Y position is it then?

### Tasks

- [ ] Create a bomb scene. Use `RigidBody2D` if the bomb should follow simulated physics, or implement a deliberately simple scripted arc if that is the learning objective.
- [ ] Use a `Timer` or `SceneTree.create_timer()` for the fuse.
- [ ] Create an explosion scene with an `Area2D` and collision shape; apply damage once to each valid target in range.
- [ ] Create a melee hitbox using an `Area2D` that is enabled only during the attack window.
- [ ] Prevent one swing or explosion from damaging the same target repeatedly unless that behavior is intentional.
- [ ] Track separate bomb and melee charges in runtime inventory state.
- [ ] Add cooldowns and clear feedback when an attack is unavailable.

### Exit criteria

- [ ] Bombs detonate at the expected time and affect only targets in range.
- [ ] Melee hitboxes are active only for the intended window and direction.
- [ ] Charges and cooldowns cannot become negative or be bypassed by repeated input.

**Key concepts:** `Timer`, one-shot timers, `Area2D`, overlap queries, attack windows, cooldowns, damage interfaces/signals.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P6-1:** Distance is `sqrt(48² + 64²) = sqrt(6400) = 80 px`. The target is exactly on the explosion boundary. Decide whether equality counts as a hit and implement that rule consistently (for example, `distance <= radius`).
- **P6-2:** At the top of the arc vertical velocity is zero: `0 = -200 + 400t`, so `t = 0.5 s`. Vertical displacement is `(-200 × 0.5) + (0.5 × 400 × 0.5²) = -100 + 50 = -50 px`. Negative Y means 50 px above the starting point in Godot screen coordinates.

</details>

---

**Project navigation**

[← Previous](project-5.md) · [Home](../README.md) · [Next →](project-7.md)
