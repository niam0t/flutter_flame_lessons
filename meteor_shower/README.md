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


## Project mathematics

The game implementation is complete; these additional exercises check the movement, spawn timing, and randomness calculations used by this project.

### Learn these topics

- [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): distance, speed, elapsed time, and spawn frequency.
- [Statistics essentials — probability](https://www.khanacademy.org/math/probability): uniform random selection and independent trials.
- [Probability distributions and expected value](https://www.khanacademy.org/math/probability/probability-geometry/expected-value-geo): expected counts versus guaranteed outcomes.
- Use the shared [mathematics foundations](../docs/MATHEMATICS.md) for units and probability conventions.

### Checkpoint exercises

- [ ] **1.1 — Vertical motion:** A meteor starts at y = -40 and moves down at 180 pixels per second. Where is it after 0.5 seconds?
- [ ] **1.2 — Spawn interval:** The game creates one meteor every 1.5 seconds, with the first meteor created after the first interval. How many spawn events occur in 12 seconds?
- [ ] **1.3 — Random spawn region:** A uniform random X coordinate is selected from 0 to 400. What is the probability of landing in the interval from 100 to 180? Across 20 independent spawns, what is the expected number in that interval?
- [ ] Run multiple spawn trials and compare observed counts with the expected count. Explain why one run is not guaranteed to match it.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **1.1:** y = -40 + 180 × 0.5 = **50 pixels**.
- **1.2:** 12/1.5 = **8 spawn events**, because the first event occurs after the first 1.5-second interval.
- **1.3:** The target interval has width 80, while the full range has width 400. Probability = 80/400 = **0.2 (20%)**. Expected count = 20 × 0.2 = **4 meteors**. A particular run may produce a different count.

</details>

Do not mark these boxes complete merely because the original game implementation is complete.

---

**Project navigation**

[← Previous project](../hello_game_loop/README.md) · [Home: roadmap](../README.md) · [Next project →](../brick_breaker/README.md)
