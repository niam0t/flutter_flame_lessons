> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/top_down_walker/)**

# Project 3: Top-Down Walker

* **Objective:** Implement a camera that follows a player and zooms.
* **Tasks:**
  * [x] Create a large world (e.g., a big rectangle) and a small player square.
  * [x] Add a `CameraComponent` and a `World`. Make the camera follow the player smoothly (use `camera.follow(player)`).
  * [ ] Move the player at a constant speed using a normalized direction vector in world coordinates.
    * **Math concepts**
      * [ ] Coordinate differences, vector magnitude, and normalization — [Coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane) and [vectors](https://www.khanacademy.org/math/physics/vectors)
        * **Problems**
          * [ ] **3.1 — Direction and distance:** The player is at (100, 100) and the pointer is at (160, 180). Find the direction vector and its magnitude.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            **3.1:** Direction = (160 - 100, 180 - 100) = **(60, 80)**. Magnitude = √(60² + 80²) = **100 units**.
            </details>
          * [ ] **3.2 — Normalize movement:** Normalize the vector from 3.1. If movement speed is 200 pixels per second, what are the X and Y velocity components?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            **3.2:** Unit vector = (0.6, 0.8). Velocity = 200 × (0.6, 0.8) = **(120, 160) pixels per second**.
            </details>
  * [x] Add two UI buttons (Flutter `Overlay` widgets) to change `camera.viewfinder.zoom` for zoom in/out.
    * **Math concepts**
      * [ ] Scale and coordinate offsets under camera zoom — [Coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane)
        * **Problems**
          * [ ] **3.3 — Zoom:** A world point is 50 pixels right and 25 pixels down from the camera center. Ignoring viewport offsets and rotation, where does that offset appear at zoom 2?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            At zoom 2 the relative offset doubles: **(100, 50) screen pixels** from the camera center.
            </details>
* **Hint:** What is the relationship between the `World` and the `CameraComponent`? Why doesn't the UI zoom with the world?
* **Resource:** Flame docs: [CameraComponent](https://pub.dev/documentation/flame/latest/camera/CameraComponent-class.html) and [Viewfinder](https://pub.dev/documentation/flame/latest/camera/Viewfinder-class.html).

![Demo preview](assets/screen_record.gif)



---

**Project navigation**

[← Previous](../brick_breaker/README.md) · [Home](../README.md) · [Next →](../docs/project-4.md)
