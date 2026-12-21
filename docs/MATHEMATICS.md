# Shared game mathematics foundations

This page is a common reference for the mathematics used throughout the Flutter + Flame lessons. It is intentionally not a project checklist: each project's own README contains that project's learning topics, Khan Academy references, exercises, worked solutions, and practical verification.

The aim is a practical toolkit rather than a separate mathematics course. The material here is arithmetic with units, ratios and rates, coordinates, geometry, vectors, trigonometry, basic probability, and introductory kinematics. No calculus is required for this learning path.

## Khan Academy reference lessons

These links point to course or unit pages rather than a required full-course sequence. Khan Academy may reorganize its navigation; use the named unit and skills if a page redirects.

| Topic | Learn these skills | Khan Academy |
|---|---|---|
| Ratios, rates, and units | Ratios, unit rates, rate problems, converting units, speed as distance per time | [Pre-algebra — Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates) |
| Algebra and linear relationships | Variables, solving simple equations, graphing lines, slope, interpreting a rate from a graph | [Algebra basics — Graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope) |
| Coordinates and distance | Plotting points in four quadrants, horizontal/vertical distance, distance between points, coordinate-plane word problems | [Basic geometry — Coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane) |
| Geometry and circles | Radius, diameter, circumference, area, Pythagorean theorem, distance and shape overlap | [Geometry — Circles](https://www.khanacademy.org/math/geometry-home/circles) and [Pythagorean theorem](https://www.khanacademy.org/math/geometry-home/geometry-pythagorean-theorem) |
| Vectors | Vector components, addition, scalar multiplication, magnitude, direction, and unit vectors | [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) |
| Trigonometry | Radians, right-triangle ratios, sine, cosine, tangent, and solving for an angle | [Trigonometry — Right triangles](https://www.khanacademy.org/math/trigonometry/trigonometry-right-triangles) and [Trigonometric functions](https://www.khanacademy.org/math/trigonometry/unit-circle-trig-func) |
| Probability and expected value | Independent trials, theoretical vs empirical probability, interpreting simulations, expected value | [Statistics essentials — Probability](https://www.khanacademy.org/math/probability) and [Probability distributions and expected value](https://www.khanacademy.org/math/probability/probability-geometry/expected-value-geo) |
| Motion and projectile motion | Position, displacement, velocity, acceleration, constant-acceleration equations, two-dimensional projectile motion | [AP/College Physics 1 — Kinematics](https://www.khanacademy.org/science/ap-college-physics-1) |

Do not delay a project to complete an entire Khan Academy course. Study only the skills linked from that project's own README.

## Shared mathematical conventions

- **Time:** Use seconds. Frame delta is elapsed time in seconds, not a count of frames.
- **Distance and speed:** Use game-world units (usually pixels) and units per second. Be consistent; do not mix pixels per frame with pixels per second.
- **Coordinates:** Flame's 2D canvas convention has positive X to the right and positive Y downward. A positive Y velocity therefore moves an object down the screen.
- **Vectors:** A vector stores both direction and magnitude. Normalize a direction vector before multiplying it by a desired movement speed. Handle a zero-length vector before normalization.
- **Angles:** Flame component angles are expressed in radians. Convert degrees only for display or human explanation; use the correct trigonometric functions and coordinate orientation.
- **Probability:** A random generator produces samples, not guaranteed quotas. Expected counts describe long-run averages, not what must happen in one short run. Multiply event probabilities only when the independence assumption is appropriate.
- **Physics:** Introductory projectile exercises assume constant acceleration and a consistent unit scale. They are kinematic approximations, not a claim that Flame collision detection is a full rigid-body solver.
- **Dimensional analysis:** Write units beside values and check that they cancel or combine into the unit required by the result. For example, (pixels/second) × seconds = pixels.

## How to study

Read the mathematics section in the current project's README alongside its implementation tasks. Attempt the checkpoint exercises before expanding that same README's worked solutions. Then compare the calculation with measured in-game behavior and explain differences caused by frame timing, rounding, coordinate transforms, random sampling, network jitter, or collision approximation.
