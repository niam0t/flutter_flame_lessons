> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/meteor_shower/)**

# meteor_shower

## Project 1: “Meteor Shower” (Components & Randomness)

* **Objective:** Learn the component tree and lifecycle.
* **Tasks:**
  * [x] Create a `FlameGame` and add it to the widget tree.
  * [x] Create a `Meteor` class extending `PositionComponent` (or `SpriteComponent`).
  * [x] In `onLoad`, spawn meteors at random x-positions above the screen.
  * [x] In `update(dt)`, move them down. Remove them when off-screen.
* **Hint:** How does a component know it has been added to the game? What is `removeFromParent()`?
* **Resource:** Google Codelab: *Introduction to Flame with Flutter* (covers GameWidget, game loop, and components).

![Demo preview](assets/screen_record.gif)


## Mathematics readiness

The implementation above remains marked complete. These additional mathematics checks are a separate learning requirement. Read the [Project 1 checkpoints](../docs/MATHEMATICS.md#project-1--meteor-shower) and attempt them before consulting the [worked answer key](../docs/MATH_ANSWER_KEY.md).

- [ ] Solve checkpoint 1.1 and calculate the meteor's position from its starting position, speed, and elapsed time.
- [ ] Solve checkpoint 1.2 and explain why the first spawn occurs after one full interval.
- [ ] Solve checkpoint 1.3; distinguish the probability of one spawn landing in the interval from the expected count across repeated spawns.
- [ ] Run multiple spawn trials and compare the observed counts with the expected count. Explain why one run is not guaranteed to match the expectation.

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

[← Previous project](../hello_game_loop/README.md) · [Home: roadmap](../README.md) · [Next project →](../brick_breaker/README.md)
