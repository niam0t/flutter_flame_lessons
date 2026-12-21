> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/hello_game_loop/)**
# **Project 0: “Hello, Game Loop” (Pure Flutter)**

* **Objective:** Understand how a game loop works *without* an engine.
* **Tasks:**
  * [x] Create a Flutter app with a `CustomPaint` widget.
  * [x] Use a `Ticker` (from `SingleTickerProviderStateMixin`) to call a `update()` method every frame.
    * **Math concepts**
      * [ ] Elapsed time, rates, and frame-rate independence — [Pre-algebra: ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates)
        * **Problems**
          * [ ] **0.1 — Frame movement:** A circle moves at 150 game units per second. How far should it move during a frame with delta time 1/60 second?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            **0.1:** Distance = speed × elapsed time = 150 × (1/60) = **2.5 pixels**.
            </details>
          * [ ] **0.2 — Frame-rate independence:** How far should it move in one second at 30 FPS and at 60 FPS? Explain why the total distance should be the same.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            **0.2:** At 30 FPS each frame moves 5 pixels, so 30 frames move **150 pixels**. At 60 FPS each frame moves 2.5 pixels, so 60 frames also move **150 pixels**.
            </details>
  * [x] Maintain a list of circles with `x`, `y`, `velocity`. In `update(dt)`, move them. In `paint()`, draw them.
    * **Math concepts**
      * [ ] Units and dimensional analysis — [Algebra basics: linear relationships](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope)
        * **Problems**
          * [ ] **0.3 — Unit check:** A speed variable is documented as pixels per second. What unit must speed multiplied by dt have, and why would multiplying speed by the frame count be wrong?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            (pixels/second) × seconds = **pixels**. Multiplying by a frame count is dimensionally incorrect unless speed is expressed in pixels per frame.
            </details>
          * [ ] Measure displacement over a known elapsed time at two frame rates and compare it with the calculation.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            undefined
            </details>
  * [x] Add a button to spawn a new circle at a random position.
* **Hint:** How do you ensure movement is smooth regardless of frame rate? (Think: `dt`).
* **Resource:** Flutter `Ticker` docs.

<!-- <video src="assets/screen_record.mp4" controls></video> -->

![Demo preview](assets/screen_record.gif)



---

**Project navigation**

← Previous project: none · [Home: roadmap](../README.md) · [Next project →](../meteor_shower/README.md)
