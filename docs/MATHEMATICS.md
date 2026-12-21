# Game mathematics track

This track teaches the mathematics that appears in the lessons in this repository. It is deliberately practical: learn a small set of ideas, solve the checkpoint problems, then explain how those ideas appear in the game.

The goal is not to turn this into a mathematics degree. No calculus is required for the planned 2D shooter. The essential toolkit is arithmetic with units, ratios and rates, coordinates, geometry, vectors, trigonometry, basic probability, and introductory kinematics.

## How to use this track

For each project:

1. Read the listed Khan Academy material before or alongside the project.
2. Solve the project's checkpoint problems on paper, showing the units and intermediate steps.
3. Explain the reasoning without reading the answer key.
4. Implement the mechanic in the game.
5. Compare the calculation with measured in-game behavior. Explain any difference caused by frame timing, rounding, coordinate transforms, random sampling, or collision approximation.
6. Mark a problem complete only when you can solve it again and explain why the formula applies.

A project is mathematically ready when all of its checkpoint problems are correct, units are included, and you can connect each result to the corresponding code. The answer key is in [MATH_ANSWER_KEY.md](MATH_ANSWER_KEY.md); attempt the problems first.

## Khan Academy reference lessons

These links point to course or unit pages rather than a required full-course sequence. Khan Academy may reorganize its navigation; use the named unit and skills if a page redirects.

| Track | Learn these topics | Khan Academy |
|---|---|---|
| A. Ratios, rates, and units | Ratios, unit rates, rate problems, converting units, speed as distance per time | [Pre-algebra — Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates) |
| B. Algebra and linear relationships | Variables, solving simple equations, graphing lines, slope, interpreting a rate from a graph | [Algebra basics — Graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope) |
| C. Coordinates and distance | Plotting points in four quadrants, horizontal/vertical distance, distance between points, coordinate-plane word problems | [Basic geometry — Coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane) |
| D. Geometry and circles | Radius, diameter, circumference, area, Pythagorean theorem, distance and shape overlap | [Geometry — Circles](https://www.khanacademy.org/math/geometry-home/geometry-circles) and [Pythagorean theorem](https://www.khanacademy.org/math/geometry-home/geometry-pythagorean-theorem) |
| E. Vectors | Vector components, addition, scalar multiplication, magnitude, direction, and unit vectors | [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) |
| F. Trigonometry | Radians, right-triangle ratios, sine, cosine, tangent, and solving for an angle | [Trigonometry — Right triangles](https://www.khanacademy.org/math/trigonometry/trigonometry-right-triangles) and [Trigonometric functions](https://www.khanacademy.org/math/trigonometry/trigonometric-functions) |
| G. Probability and expected value | Independent trials, theoretical vs empirical probability, interpreting simulations, expected value | [Statistics essentials — Probability](https://www.khanacademy.org/math/probability) and [Probability distributions and expected value](https://www.khanacademy.org/math/probability/probability-geometry/expected-value-geo) |
| H. Motion and projectile motion | Position, displacement, velocity, acceleration, constant-acceleration equations, two-dimensional projectile motion | [AP/College Physics 1 — Kinematics](https://www.khanacademy.org/science/ap-college-physics-1) |

### Suggested order

- **Before Project 0:** A — ratios, rates, and units; revise basic arithmetic and rearranging simple equations.
- **Before Projects 1–2:** B and C — linear relationships, coordinates, distance, and interpreting axes.
- **Before Projects 3–4:** C, E, and F — coordinate transforms, vectors, magnitude, normalization, angles, and radians.
- **Before Projects 5–7:** A, D, E, F, and H — rates, circles, vectors, trigonometry, and projectile motion.
- **Before Projects 8–11:** A, B, E, and G — rates, interpolation as a weighted average, probability, and simple data-size calculations. Project 11 revisits H.

Do not delay a project because you have not completed an entire Khan Academy course. Complete only the relevant skills and checkpoint problems.

## Mathematical conventions used by the lessons

- **Time:** seconds. Frame delta is elapsed time in seconds, not a count of frames.
- **Distance and speed:** game-world units (usually pixels) and units per second. Be consistent; do not mix pixels per frame with pixels per second.
- **Coordinates:** Flame's 2D canvas convention has positive X to the right and positive Y downward. A positive Y velocity therefore moves an object down the screen.
- **Vectors:** a vector stores both direction and magnitude. Normalize a direction vector before multiplying it by the desired movement speed.
- **Angles:** Flame component angles are expressed in radians. Convert degrees only for display or human explanation; use the correct trigonometric functions and coordinate orientation.
- **Probability:** a random generator produces samples, not guaranteed quotas. Expected counts describe long-run averages, not what must happen in one short run.
- **Physics:** the simple projectile exercises assume constant acceleration and use a consistent unit scale. They are deliberately kinematic approximations, not a claim that Flame collision detection is a full rigid-body solver.

## Project checkpoints

### Project 0 — Hello, Game Loop

**Learn:** Track A (unit rates and units); Track B (linear relationships).

- [ ] **0.1 — Frame movement:** A circle moves at 150 game units per second. How far should it move during a frame with delta time 1/60 second?
- [ ] **0.2 — Frame-rate independence:** How far should it move in one second at 30 FPS and at 60 FPS? Explain why the total distance should be the same.
- [ ] **0.3 — Unit check:** A speed variable is documented as pixels per second. What unit must speed multiplied by dt have, and why would multiplying speed by the frame count be wrong?

**Apply:** Use distance = speed × elapsed time. Measure displacement over a known elapsed time at more than one frame rate.

### Project 1 — Meteor Shower

**Learn:** Track A (rates); Track G (probability and simulations).

- [ ] **1.1 — Vertical motion:** A meteor starts at y = -40 and moves down at 180 pixels per second. Where is it after 0.5 seconds?
- [ ] **1.2 — Spawn interval:** The game creates one meteor every 1.5 seconds, with the first meteor created after the first interval. How many spawn events occur in 12 seconds?
- [ ] **1.3 — Random spawn region:** A uniform random X coordinate is selected from 0 to 400. What is the probability of landing in the interval from 100 to 180? Across 20 independent spawns, what is the expected number in that interval?

**Apply:** Keep spawn timing independent of frame rate. Run multiple trials and compare observed spawn counts with the expected value; do not expect every run to match it exactly.

### Project 2 — Brick Breaker

**Learn:** Track C (coordinates and distance); Track D (geometry); Track E (vectors).

- [ ] **2.1 — Vector magnitude:** A ball has velocity (3, 4) pixels per frame. What is its speed (the vector magnitude)?
- [ ] **2.2 — Reflection:** In screen coordinates, a ball moving down-right has velocity (3, 4). What should its velocity become after an ideal bounce from a horizontal surface? What component changes?
- [ ] **2.3 — Collision distance:** Two circular hitboxes have radii 8 and 12. What is the maximum center-to-center distance at which they can touch?

**Apply:** Distinguish detecting an overlap from resolving a collision. Flame's collision system reports intersections; your game code must decide how to bounce the ball or remove a brick.

### Project 3 — Top-Down Walker

**Learn:** Track C (coordinates and distance); Track E (vectors and unit vectors).

- [ ] **3.1 — Direction and distance:** The player is at (100, 100) and the pointer is at (160, 180). Find the direction vector and its magnitude.
- [ ] **3.2 — Normalize movement:** Normalize the vector from 3.1. If the player's movement speed is 200 pixels per second, what are the X and Y velocity components?
- [ ] **3.3 — Zoom:** A world point is 50 pixels right and 25 pixels down from the camera center. Ignoring viewport offsets and rotation, where does that offset appear at zoom 2?

**Apply:** Explain why normalizing diagonal input prevents diagonal movement from being faster than horizontal movement. Experiment with world-to-screen conversion and camera zoom.

### Project 4 — Twin-Stick Target Practice

**Learn:** Track E (vectors); Track F (trigonometry and radians).

- [ ] **4.1 — Aim vector:** The player is at (200, 200), and the pointer's world position is (260, 280). Find the aim vector and its length.
- [ ] **4.2 — Angle:** Find the angle of the vector from 4.1 using atan2(y, x). Give the result in radians and approximately in degrees. State the coordinate convention you used.
- [ ] **4.3 — Direction at fixed speed:** Normalize the aim vector and multiply it by 250 pixels per second. What velocity should the projectile receive?

**Apply:** Convert pointer coordinates to world coordinates before subtracting the player position. Check the sprite's native facing direction before applying a rotation offset.

### Project 5 — Weapon and Inventory Manager

**Learn:** Track A (rates); Track B (simple formulas and rearranging equations).

- [ ] **5.1 — Fire interval:** A weapon fires at 5 shots per second. What is the minimum interval between shots?
- [ ] **5.2 — Ammo duration:** At a sustained rate of 5 shots per second, how long does a 30-round magazine represent? State the assumption about a sustained firing rate.
- [ ] **5.3 — Damage total:** Three successful hits each deal 12 damage. How much health is removed before armor, resistance, or other modifiers?

**Apply:** Store fire rate in shots per second and derive cooldown in seconds. Keep ammo and weapon rules in game state; the HUD should display that state rather than become its owner.

### Project 6 — Bomb and Melee

**Learn:** Track D (circles and distance); Track E (vectors); Track H (constant acceleration and projectile motion).

- [ ] **6.1 — Bomb trajectory:** A bomb starts with vertical velocity -240 pixels per second and downward acceleration 480 pixels per second squared. What is its vertical displacement after 0.5 seconds?
- [ ] **6.2 — Apex:** Using the same values, what is its vertical velocity after 0.5 seconds? What does that tell you about the trajectory?
- [ ] **6.3 — Melee radius:** A melee attack has radius 80. An enemy is offset by (48, 64) from the attack center. Is the enemy on, inside, or outside the radius?

**Apply:** Update projectile position using elapsed time and acceleration. Use a temporary circular hitbox or an explicit distance check for melee. A timer controls the fuse; it does not calculate the trajectory.

### Project 7 — Three Maps

**Learn:** Track C (coordinates); Track D (geometry and measurement); Track A (units and scale).

- [ ] **7.1 — Tile coordinates:** A map uses 32-pixel tiles. What tile coordinate corresponds to pixel position (160, 96), assuming the map origin is (0, 0) and the position is at the tile corner?
- [ ] **7.2 — Map dimensions:** A map is 40 tiles wide with a tile width of 32 pixels. What is its world width?
- [ ] **7.3 — Spawn bounds:** A rectangular map is 1,280 by 640 pixels. What are the valid coordinate ranges for a point inside the map if the origin is at the top-left and edges are inclusive?

**Apply:** Keep tile coordinates, world coordinates, and screen coordinates distinct. Test spawn points against map bounds and collision layers.

### Project 8 — LAN Echo

**Learn:** Track A (rates and units); Track B (simple arithmetic).

- [ ] **8.1 — Packet rate:** A 48-byte payload is sent 20 times per second. How many payload bytes are generated per second, excluding packet and transport overhead?
- [ ] **8.2 — Interval:** What time interval corresponds to 20 sends per second?
- [ ] **8.3 — Data size:** A UTF-8 message contains 40 ASCII characters. How many bytes does its text payload occupy before adding a protocol header?

**Apply:** Measure payload size separately from total network traffic. UDP datagrams are messages, not a continuous byte stream.

### Project 9 — Two-Player Tag

**Learn:** Track E (vectors); Track A (rates); Track B (linear interpolation as a weighted average).

- [ ] **9.1 — Snapshot interpolation:** Interpolate at alpha = 0.25 between A = (100, 40) and B = (140, 60), using A + (B - A) × alpha.
- [ ] **9.2 — Snapshot cadence:** A host sends 20 snapshots per second and the client renders at 60 FPS. Approximately how many rendered frames occur per snapshot interval?
- [ ] **9.3 — Packet timing:** What is the interval between snapshots at 20 snapshots per second? Why should a client not assume every interval will arrive exactly on time?

**Apply:** Interpolate remote presentation between timestamped snapshots. Keep authoritative simulation separate from rendering; UDP packets can be lost, duplicated, or arrive out of order.

### Project 10 — Hotspot Discovery

**Learn:** Track A (rates); Track G (probability and repeated independent trials).

- [ ] **10.1 — Beacon interval:** A host sends one beacon per second. How many beacon opportunities occur in a 10-second window?
- [ ] **10.2 — Loss probability:** If each beacon has a 10% independent chance of being lost, what is the probability that four consecutive beacons are all lost?
- [ ] **10.3 — Expiry rule:** A client marks a host stale after missing four expected one-second beacons. Approximately how long without a beacon triggers that rule, ignoring scheduling and network jitter?

**Apply:** Use a timeout and expiry policy rather than assuming one missed broadcast means a host is offline. Test on multiple real devices and networks.

### Project 11 — Mini Shooter Prototype

**Learn:** Revisit Tracks A, B, E, G, and H.

- [ ] **11.1 — Simulation interval:** What is the duration of one simulation step at 60 updates per second?
- [ ] **11.2 — Snapshot cadence:** If the simulation runs at 60 steps per second and snapshots are sent at 20 per second, how many simulation steps occur per snapshot interval?
- [ ] **11.3 — Interpolation in time:** A previous snapshot is timestamped 10.00 seconds and the next is 10.05 seconds. What interpolation alpha corresponds to render time 10.02 seconds?
- [ ] **11.4 — Position interpolation:** Using alpha from 11.3, interpolate between positions (10, 20) and (30, 40).

**Apply:** Explain the difference between a fixed simulation step, a network-send interval, and a rendered frame. They are separate clocks.

## Progress record

Use the checkboxes in each project README for the practical lesson. Use the checkpoint boxes above for mathematical readiness. Completing an existing project does not automatically complete its new mathematics review.

- [ ] I can use units consistently and explain delta time.
- [ ] I can calculate coordinate differences, distances, and vector magnitudes.
- [ ] I can normalize a vector and explain why it is needed for constant-speed movement.
- [ ] I can calculate angles in radians and account for screen-coordinate orientation.
- [ ] I can use simple constant-acceleration equations for the bomb exercise.
- [ ] I can reason about probabilities and expected values without treating them as guaranteed outcomes.
- [ ] I can calculate snapshot intervals and interpolate between two states.
