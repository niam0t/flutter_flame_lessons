> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/top_down_walker/)**

# Project 3: Top-Down Walker

* **Objective:** Implement a camera that follows a player and zooms.
* **Tasks:**
  * [x] Create a large world (e.g., a big rectangle) and a small player square.
  * [x] Add a `CameraComponent` and a `World`. Make the camera follow the player smoothly (use `camera.follow(player)`).
  * [x] Add two UI buttons (Flutter `Overlay` widgets) to call `camera.viewfinder.zoomTo(...)` for zoom in/out.
* **Hint:** What is the relationship between the `World` and the `CameraComponent`? Why doesn't the UI zoom with the world?
* **Resource:** Flame docs: *Camera & Viewport*.

![Demo preview](assets/screen_record.gif)


## Mathematics readiness

The implementation above remains marked complete. These additional mathematics checks are a separate learning requirement. Read the [Project 3 checkpoints](../docs/MATHEMATICS.md#project-3--top-down-walker) and attempt them before consulting the [worked answer key](../docs/MATH_ANSWER_KEY.md).

- [ ] Solve checkpoint 3.1 and calculate the pointer direction vector and its magnitude.
- [ ] Solve checkpoint 3.2; normalize the direction and calculate velocity components at the requested speed.
- [ ] Solve checkpoint 3.3 and explain how camera zoom changes the displayed offset from the camera center.
- [ ] Explain why diagonal input must be normalized for constant-speed movement, and verify pointer/world coordinate conversion when the camera moves or zooms.

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

[← Previous project](../brick_breaker/README.md) · [Home: roadmap](../README.md) · [Next project →](../docs/project-4-twin-stick-target-practice.md)
