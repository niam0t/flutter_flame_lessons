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


## Project mathematics

The game implementation is complete; these exercises check the vector movement and camera-coordinate calculations used by this project.

### Learn these topics

- [Basic geometry — coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane): coordinate differences and points.
- [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors): vector subtraction, magnitude, and unit vectors.
- Review camera and viewport conversion in [Flame's camera documentation](https://docs.flame-engine.org/latest/flame/camera.html).
- Use the shared [mathematics foundations](../docs/MATHEMATICS.md) for coordinate conventions.

### Checkpoint exercises

- [ ] **3.1 — Direction and distance:** The player is at (100, 100) and the pointer is at (160, 180). Find the direction vector and its magnitude.
- [ ] **3.2 — Normalize movement:** Normalize the vector from 3.1. If the player's movement speed is 200 pixels per second, what are the X and Y velocity components?
- [ ] **3.3 — Zoom:** A world point is 50 pixels right and 25 pixels down from the camera center. Ignoring viewport offsets and rotation, where does that offset appear at zoom 2?
- [ ] Explain why diagonal input must be normalized to prevent faster diagonal movement. Verify pointer/world coordinate conversion when the camera moves or zooms.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **3.1:** Direction = (160 - 100, 180 - 100) = **(60, 80)**. Magnitude = √(60² + 80²) = **100 units**.
- **3.2:** Unit direction = (60/100, 80/100) = **(0.6, 0.8)**. At speed 200, velocity = **(120, 160) pixels per second**; its magnitude is 200 pixels per second.
- **3.3:** At zoom 2, the relative offset is doubled: **(100, 50) screen pixels** from the camera center, under the stated assumptions.

</details>

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

[← Previous project](../brick_breaker/README.md) · [Home: roadmap](../README.md) · [Next project →](../docs/project-4-twin-stick-target-practice.md)
