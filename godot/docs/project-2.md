<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/02-brick-breaker, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 2 — Brick Breaker (2D Physics and Collision)

**Objective:** Build a paddle-and-ball game using Godot's physics system rather than manually checking every overlap.

### Learn first

- [2D physics](https://docs.godotengine.org/en/4.8/tutorials/physics/physics_introduction.html), [RigidBody2D](https://docs.godotengine.org/en/4.8/classes/class_rigidbody2d.html), and [collision layers](https://docs.godotengine.org/en/4.8/tutorials/physics/physics_introduction.html#collision-layers-and-masks).


### Math lessons

- [High School Geometry](https://www.khanacademy.org/math/geometry), Unit 6 Analytic geometry and Unit 9 Pythagorean theorem: distance between points and right-triangle distance.
- [Precalculus](https://www.khanacademy.org/math/precalculus), Unit 6 Vectors: components and magnitude.
- [High School Physics](https://www.khanacademy.org/science/highschool-physics), Unit 1 Motion and forces: position, velocity and speed.

### Math checkpoints

- [ ] **[P2-1] Speed and displacement:** A ball has velocity `(180, -240) px/s`. Calculate its speed (vector magnitude) and its displacement over `0.02 s`.
- [ ] **[P2-2] Bounce and geometry:** A ball moving toward a vertical wall has velocity `(180, -240) px/s`. What should its velocity be immediately after an ideal reflection from that wall? Explain which component changes sign.

### Suggested nodes

- Ball: `RigidBody2D` with a `PhysicsMaterial` and `CollisionShape2D`.
- Paddle: `AnimatableBody2D` (or another deliberately selected physics body) with a collision shape.
- Bricks and walls: `StaticBody2D` with collision shapes.
- HUD: `CanvasLayer` with labels and buttons.

### Tasks

- [ ] Create the ball, paddle, wall, and brick scenes.
- [ ] Give the ball a suitable physics material; experiment with bounce and friction.
- [ ] Move the paddle using an Input Map action and clamp it to the play area.
- [ ] Make the ball bounce using physics, not direct position teleportation.
- [ ] Detect a brick hit and remove the brick safely. If using `RigidBody2D.body_entered`, enable contact monitoring and configure the reported contact count.
- [ ] Add lives, score, a win state, and a restart action.
- [ ] Tune the collision layers/masks so the ball collides with the intended objects only.

### Exit criteria

- [ ] The ball does not pass through ordinary walls or bricks at the tested game speed.
- [ ] Paddle movement is responsive and stays within the arena.
- [ ] Bricks are removed once per hit and the game can reach both win and loss states.
- [ ] You can explain the difference between `RigidBody2D`, `StaticBody2D`, `AnimatableBody2D`, and `Area2D`.

**Key concepts:** 2D physics bodies, `PhysicsMaterial`, collision shapes, body signals, physics layers/masks, game state.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P2-1:** Speed is `sqrt(180² + (-240)²) = sqrt(90000) = 300 px/s`. Displacement over 0.02 s is `(180 × 0.02, -240 × 0.02) = (3, -4) px`.
- **P2-2:** Reflection from a vertical wall reverses the X component and preserves Y: `(-180, -240) px/s`. The wall's normal points horizontally, so the horizontal component is reflected.

</details>

---

**Project navigation**

[← Previous](project-1.md) · [Home](../README.md) · [Next →](project-3.md)
