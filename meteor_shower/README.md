> **[Open browser demo](https://niam0t.github.io/flutter_flame_lessons/meteor_shower/)**

# meteor_shower

## Project 1: “Meteor Shower” (Components & Randomness)

* **Objective:** Learn the component tree and lifecycle.
* **Tasks:**
  * [x] Create a `FlameGame` and add it to the widget tree.
  * [x] Create a `Meteor` class extending `PositionComponent` (or `SpriteComponent`).
  * [x] In `onLoad`, spawn meteors at random x-positions above the screen.
    * **Math concepts**
      * [ ] Uniform probability and expected value — [Probability](https://www.khanacademy.org/math/probability) and [expected value](https://www.khanacademy.org/math/probability/probability-geometry/expected-value-geo).
        * **Problems**
          * [ ] **1.3 — Random spawn region:** A uniform random X coordinate is selected from 0 to 400. What is the probability of landing between 100 and 180? Across 20 independent spawns, what is the expected number in that interval?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            The target interval width is 80 of the 400-unit range. Probability = 80/400 = **0.2 (20%)**. Expected count = 20 × 0.2 = **4 meteors**; a specific run may differ.
            </details>
  * [ ] Spawn meteors at a configurable interval rather than creating every meteor in the initial load callback.
    * **Math concepts**
      * [ ] Frequency and elapsed time — [Pre-algebra: ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problems**
          * [ ] **1.2 — Spawn interval:** The game creates one meteor every 1.5 seconds, with the first meteor created after the first interval. How many spawn events occur in 12 seconds?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            12/1.5 = **8 spawn events**, because the first event occurs after the first 1.5-second interval.
            </details>
  * [x] In `update(dt)`, move them down. Remove them when off-screen.
    * **Math concepts**
      * [ ] Constant-speed motion and unit rates — [Pre-algebra: ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problems**
          * [ ] **1.1 — Vertical motion:** A meteor starts at y = -40 and moves down at 180 pixels per second. Where is it after 0.5 seconds?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            y = -40 + 180 × 0.5 = **50 pixels**.
            </details>
* **Hint:** How does a component know it has been added to the game? What is `removeFromParent()`?
* **Resource:** Google Codelab: *Introduction to Flame with Flutter* (covers GameWidget, game loop, and components).

![Demo preview](assets/screen_record.gif)



---

**Project navigation**

[← Previous project](../hello_game_loop/README.md) · [Home: roadmap](../README.md) · [Next project →](../brick_breaker/README.md)
