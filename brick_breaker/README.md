> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/brick_breaker/)**
# **Project 2: “Brick Breaker” (Collision & Input)**

* **Objective:** Handle collisions and simple input.
* **Tasks:**
  * [x] Add `HasCollisionDetection` to your game class.
  * [x] Create a paddle that moves horizontally via `onDragUpdate` or `onPanUpdate`.
  * [x] create a ball that bounces off walls (check position in `update`).
  * [x] Create bricks with `CollisionCallbacks`. When the ball hits a brick, remove the brick.
* **Hint:** What is the difference between `onCollisionStart` and `onCollision`? How do you stop the ball from passing through the paddle?
* **Resource:** Flame docs: *Collision Detection*.

![Demo preview](assets/screen_record.gif)


## Project mathematics

The game implementation is complete; these exercises check the geometry and vector calculations behind ball movement and collision handling.

### Learn these topics

- [Basic geometry — coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane): coordinate pairs and component changes.
- [Geometry — circles](https://www.khanacademy.org/math/geometry-home/circles): radius and contact between circular hitboxes.
- [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors): vector components and magnitude.
- Use the shared [mathematics foundations](../docs/MATHEMATICS.md) for screen-coordinate conventions.

### Checkpoint exercises

- [ ] **2.1 — Vector magnitude:** A ball has velocity (3, 4) pixels per frame. What is its speed (the vector magnitude)?
- [ ] **2.2 — Reflection:** In screen coordinates, a ball moving down-right has velocity (3, 4). What should its velocity become after an ideal bounce from a horizontal surface? What component changes?
- [ ] **2.3 — Collision distance:** Two circular hitboxes have radii 8 and 12. What is the maximum center-to-center distance at which they can touch?
- [ ] Explain the difference between detecting an overlap and implementing a collision response. Flame reports collision events; game code decides how the ball changes velocity or how a brick is removed.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **2.1:** Magnitude = √(3² + 4²) = √25 = **5 pixels per frame**.
- **2.2:** A horizontal-surface reflection reverses the vertical component: (3, 4) becomes **(3, -4)**. The horizontal component stays the same and speed remains 5. A vertical wall instead reverses X. This assumes positive Y points down the screen.
- **2.3:** The circles touch when center distance equals the sum of their radii: 8 + 12 = **20 units**.

</details>

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

[← Previous project](../meteor_shower/README.md) · [Home: roadmap](../README.md) · [Next project →](../top_down_walker/README.md)
