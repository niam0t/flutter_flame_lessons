> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/brick_breaker/)**
# **Project 2: “Brick Breaker” (Collision & Input)**

* **Objective:** Handle collisions and simple input.
* **Tasks:**
  * [x] Add `HasCollisionDetection` to your game class.
  * [x] Create a paddle component with `DragCallbacks` and move it with `onDragUpdate`.
  * [x] create a ball that bounces off walls (check position in `update`).
    * **Math concepts**
      * [ ] Vector components, magnitude, and reflection — [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors)
        * **Problems**
          * [ ] **2.1 — Vector magnitude:** A ball has velocity (3, 4) pixels per frame. What is its speed?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            **2.1:** Magnitude = √(3² + 4²) = **5 pixels per frame**.
            </details>
          * [ ] **2.2 — Reflection:** In screen coordinates, a ball moving down-right has velocity (3, 4). What should its velocity become after an ideal bounce from a horizontal surface? What component changes?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            **2.2:** Reverse the vertical component: (3, 4) becomes **(3, -4)**. The horizontal component stays the same. Positive Y points down the screen.
            </details>
  * [x] Create bricks with `CollisionCallbacks`. When the ball hits a brick, remove the brick.
    * **Math concepts**
      * [ ] Circle radius and contact distance — [Geometry: circles](https://www.khanacademy.org/math/geometry-home/circles)
        * **Problems**
          * [ ] **2.3 — Collision distance:** Two circular hitboxes have radii 8 and 12. What is the maximum center-to-center distance at which they can touch?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            The circles touch when center distance equals the sum of their radii: 8 + 12 = **20 units**.
            </details>
* **Hint:** What is the difference between `onCollisionStart` and `onCollision`? How do you stop the ball from passing through the paddle?
* **Resource:** Flame docs: [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html) and [Drag events](https://docs.flame-engine.org/latest/flame/inputs/drag_events.html).

![Demo preview](assets/screen_record.gif)



---

**Project navigation**

[← Previous](../meteor_shower/README.md) · [Home](../README.md) · [Next →](../top_down_walker/README.md)
