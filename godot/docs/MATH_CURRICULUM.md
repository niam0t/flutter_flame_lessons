<!-- Shared learning reference. Project-specific checkpoints remain in each project README. -->

# Godot game-development mathematics

**Mathematics is a required learning track throughout this roadmap.** Do not treat it as a separate school subject to finish before game development, and do not wait until a difficult implementation to discover a missing prerequisite. Learn each mathematical idea just before the first project that needs it, solve the project checkpoint without looking at the answer key, and then verify the result in Godot.

The aim is practical mathematical fluency for 2D game development—not completing every Khan Academy course or studying calculus. The lesson references below identify the relevant course units and skills. Khan Academy can reorganize its course pages, so use the named unit/topic if a page layout changes.

### How to study each math topic

1. **Learn:** Watch/read the named Khan Academy lessons. Work through their practice exercises; do not only watch videos.
2. **Explain:** Write a short explanation of the idea, what each variable means, and which units are involved.
3. **Solve:** Complete the project-specific questions below on paper or in a scratch notebook before opening the answer key.
4. **Apply:** Implement the related mechanic in Godot and compare the predicted result with the running game.
5. **Verify:** Record the result and explain any difference. Check whether it came from rounding, coordinate conventions, frame timing, physics settings, or a faulty assumption.

**Math checkpoint rule:** Each project includes focused math checkpoints in its starter README. Solve both correctly, show the working, and explain why the method applies. If a checkpoint is missed, revisit the linked lesson and retry with changed values before progressing. For a multi-step or extended exercise, aim for at least 80% correct on the Khan Academy practice set or quiz.

### Khan Academy lesson map

| Track | Required Khan Academy references | Skills to learn | First used |
|---|---|---|---|
| **A. Number sense and algebra** | [Algebra Basics](https://www.khanacademy.org/math/algebra-basics): Unit 1 Foundations; Unit 2 Algebraic expressions; Unit 3 Linear equations and inequalities | Positive/negative numbers, absolute value, arithmetic, square roots, substituting values, rearranging simple equations | Project 0 onward |
| **B. Ratios, rates and units** | [Pre-algebra: Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): ratios, unit rates and rate problems | Distance/time, shots/second, seconds/shot, pixels/second, bytes/second, equivalent ratios and consistent units | Projects 0, 5, 8–11 |
| **C. Coordinates and linear relationships** | [Algebra Basics: Graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope); [Algebra: Functions](https://en.khanacademy.org/math/algebra-home/alg-functions) | Coordinate plane, quadrants, points, slope as rate of change, evaluating a function, input/output relationships | Projects 0, 3, 7, 9 |
| **D. Geometry and distance** | [High School Geometry](https://www.khanacademy.org/math/geometry): Unit 6 Analytic geometry, Unit 7 Area and perimeter, Unit 9 Pythagorean theorem, Unit 13 Trigonometry, Unit 14 Circles | Distance formula, midpoint, right triangles, Pythagorean theorem, area, perimeter, circle radius and circumference | Projects 2, 3, 6, 7, 11 |
| **E. Vectors** | [Precalculus](https://www.khanacademy.org/math/precalculus): Unit 6 Vectors | Components, magnitude, direction, scalar multiplication, vector addition/subtraction, conversion between components and magnitude/direction | Projects 3, 4, 6, 9, 11 |
| **F. Trigonometry and angles** | [Trigonometry](https://www.khanacademy.org/math/trigonometry): Unit 1 Right triangles and trigonometry; Unit 2 Trigonometric functions | Sine, cosine, tangent, inverse tangent, radians/degrees, unit circle, converting an angle into vector components | Projects 4, 6, 11 |
| **G. Probability and statistics** | [High School Statistics](https://www.khanacademy.org/math/probability): Unit 1 Displaying a single quantitative variable; Unit 6 Probability; Unit 7 Probability distributions and expected value | Basic and experimental probability, independent events, interpreting simulations, mean/median, expected value | Projects 1, 10 and 11; Phase 5 |
| **H. Motion and acceleration (physics support)** | [High School Physics](https://www.khanacademy.org/science/highschool-physics): Unit 1 Motion and forces; for extra depth, [AP Physics 1: Kinematics](https://www.khanacademy.org/science/ap-college-physics-1) Unit 1 | Position, displacement, speed, velocity, acceleration, motion graphs, constant-acceleration equations and 2D motion | Projects 0, 2, 6, 9, 11 |

You do **not** need to complete each entire course. Study the named units and the prerequisite skills they rely on. For vectors and trigonometry, understand the concepts and solve the selected 2D problems; matrix algebra, advanced identities, calculus, and advanced mechanics are outside the required scope.

### Game-math conventions used in this curriculum

- **Units:** Use pixels (or explicitly chosen world units) for position, seconds for time, pixels/second for velocity, and pixels/second² for acceleration. State units when writing a calculation.
- **Godot 2D coordinates:** Positive X points right and positive Y points down. This differs from the usual school graph convention where positive Y points up. Translate signs deliberately when applying a mathematical diagram to the screen.
- **Vectors:** A vector has magnitude and direction. `Vector2(3, 4)` has magnitude 5. A normalized vector has length 1; multiply it by a speed to obtain a velocity. Never normalize a zero-length vector without checking it first.
- **Angles:** Godot rotation values and most trigonometric functions use radians. Convert degrees only when displaying or entering degree-based values. In Godot's screen coordinate system, positive Y is down, so visual rotation may look clockwise compared with a conventional Cartesian diagram.
- **Rates:** A rate is a quantity divided by time or another quantity. Multiply a per-second speed by elapsed seconds to get displacement. Do not confuse frames per second with game speed.
- **Approximation:** Round only when the game or question allows it. Keep enough precision during intermediate calculations.

### Formula toolbox to understand (not memorize blindly)

| Idea | Formula | Typical use |
|---|---|---|
| Constant-speed movement | `displacement = velocity × elapsed_time` | Frame-rate-independent movement |
| Average speed | `distance / elapsed_time` | Movement and projectile speed |
| 2D distance / magnitude | `sqrt(x² + y²)` | Target range, vector length and separation |
| Normalized direction | `vector / vector.length()` | Constant-speed movement and aiming |
| Vector from angle | `(cos(angle), sin(angle))` | Direction and projectile velocity; account for Godot's downward-positive Y axis |
| Constant acceleration | `position = start + velocity × t + 0.5 × acceleration × t²` | Optional bomb arc / ballistic motion |
| Frequency and period | `frequency = 1 / period` | Fire rate, timers and packet cadence |
| Linear interpolation | `A + (B - A) × alpha`, where `0 ≤ alpha ≤ 1` | Smoothing between received snapshots |
| Basic probability | `favorable outcomes / total equally likely outcomes` | Random selection and simple reliability exercises |
| Mean | `sum of measurements / number of measurements` | Performance measurements |

For the math checkpoints, calculate by hand first. You may then compare the result with Godot helpers such as `Vector2.length()`, `normalized()`, `distance_to()` or `lerp()`. The API is a useful verification tool, not a substitute for understanding what it calculates.

### Mathematics phase gates

- [ ] I can calculate with positive and negative numbers, fractions/decimals, and simple expressions.
- [ ] I can plot a point, read its coordinates, and explain the positive-Y direction difference between a school graph and Godot's screen.
- [ ] I can calculate distance, speed, and a unit rate, including the units in the answer.
- [ ] I can find the magnitude and normalize a 2D vector.
- [ ] Before Project 4, I can explain radians and use sine/cosine to split a direction into X/Y components.
- [ ] Before Project 6, I can calculate a distance to compare with an explosion radius.
- [ ] Before Projects 8–10, I can calculate a frequency, interval, percentage and simple probability.
- [ ] Before the capstone, I can use the math checkpoints and explain the calculations without relying on engine helper methods alone.

---
