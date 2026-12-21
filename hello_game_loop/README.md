> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/hello_game_loop/)**
# **Project 0: “Hello, Game Loop” (Pure Flutter)**

* **Objective:** Understand how a game loop works *without* an engine.
* **Tasks:**
  * [x] Create a Flutter app with a `CustomPaint` widget.
  * [x] Use a `Ticker` (from `SingleTickerProviderStateMixin`) to call a `update()` method every frame.
  * [x] Maintain a list of circles with `x`, `y`, `velocity`. In `update(dt)`, move them. In `paint()`, draw them.
  * [x] Add a button to spawn a new circle at a random position.
* **Hint:** How do you ensure movement is smooth regardless of frame rate? (Think: `dt`).
* **Resource:** Flutter `Ticker` docs.

<!-- <video src="assets/screen_record.mp4" controls></video> -->

![Demo preview](assets/screen_record.gif)


## Mathematics readiness

The implementation above remains marked complete. These additional mathematics checks are a separate learning requirement. Read the matching [game mathematics checkpoints](../docs/MATHEMATICS.md#project-0--hello-game-loop) and attempt them before consulting the [worked answer key](../docs/MATH_ANSWER_KEY.md).

- [ ] Solve checkpoint 0.1 and show how the 1/60-second frame duration is used.
- [ ] Solve checkpoint 0.2 for both 30 FPS and 60 FPS; explain why total distance is equal.
- [ ] Solve checkpoint 0.3 and explain the unit cancellation: (pixels/second) × seconds = pixels.
- [ ] Measure motion over a known elapsed time at two frame rates and compare it with the calculation.

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

← Previous project: none · [Home: roadmap](../README.md) · [Next project →](../meteor_shower/README.md)
