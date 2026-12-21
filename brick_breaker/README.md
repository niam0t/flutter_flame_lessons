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


## Mathematics readiness

The implementation above remains marked complete. These additional mathematics checks are a separate learning requirement. Read the [Project 2 checkpoints](../docs/MATHEMATICS.md#project-2--brick-breaker) and attempt them before consulting the [worked answer key](../docs/MATH_ANSWER_KEY.md).

- [ ] Solve checkpoint 2.1 and calculate the magnitude of the ball's velocity vector.
- [ ] Solve checkpoint 2.2; identify which velocity component reverses after a horizontal-surface bounce in screen coordinates.
- [ ] Solve checkpoint 2.3 and explain why two circular hitboxes touch when their center distance equals the sum of their radii.
- [ ] Explain the difference between detecting an overlap and implementing a collision response. Flame reports collision events; game code decides how the ball changes velocity or how a brick is removed.

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

[← Previous project](../meteor_shower/README.md) · [Home: roadmap](../README.md) · [Next project →](../top_down_walker/README.md)
