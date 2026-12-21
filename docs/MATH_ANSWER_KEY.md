# Mathematics checkpoint answer key

Try the corresponding problems in [MATHEMATICS.md](MATHEMATICS.md) before using this file. The answers below show the reasoning, not just the final values.

## Project 0 — Hello, Game Loop

**0.1** Distance = speed × time = 150 × (1/60) = **2.5 pixels**.

**0.2** At 30 FPS, each frame lasts 1/30 second and movement is 5 pixels per frame. Thirty frames move 150 pixels. At 60 FPS, each frame moves 2.5 pixels; sixty frames also move 150 pixels. The elapsed-time formula makes total movement independent of frame count.

**0.3** Pixels/second × seconds = pixels. Multiplying by a frame count would leave an invalid unit unless the speed were explicitly measured in pixels per frame.

## Project 1 — Meteor Shower

**1.1** y = -40 + 180 × 0.5 = **50 pixels**.

**1.2** 12 / 1.5 = **8 spawn events**, because the first event occurs after the first 1.5-second interval.

**1.3** The interval width is 80 and the full range is 400, so probability = 80/400 = **0.2 (20%)**. Expected count = 20 × 0.2 = **4 meteors**. A particular run may produce a different count.

## Project 2 — Brick Breaker

**2.1** Magnitude = √(3² + 4²) = √25 = **5 pixels per frame**.

**2.2** An ideal reflection from a horizontal surface reverses the vertical component: (3, 4) becomes **(3, -4)** in the stated screen-coordinate convention. The horizontal component stays the same and speed remains 5. A vertical wall instead reverses X.

**2.3** The circles can touch when center distance equals the sum of their radii: 8 + 12 = **20 units**.

## Project 3 — Top-Down Walker

**3.1** Direction = (160 - 100, 180 - 100) = **(60, 80)**. Magnitude = √(60² + 80²) = **100 units**.

**3.2** Unit direction = (60/100, 80/100) = **(0.6, 0.8)**. At speed 200, velocity = **(120, 160) pixels per second**. Its magnitude is 200.

**3.3** At zoom 2, the relative offset is doubled: **(100, 50) screen pixels** from the camera center, under the stated assumptions.

## Project 4 — Twin-Stick Target Practice

**4.1** Aim vector = (260 - 200, 280 - 200) = **(60, 80)**; magnitude = **100 units**.

**4.2** atan2(80, 60) = approximately **0.9273 radians**, or **53.13 degrees**. This describes the vector in the stated X-right/Y-down coordinate system; the rendered sprite may need a native-angle offset.

**4.3** Unit direction = (0.6, 0.8). Velocity = 250 × (0.6, 0.8) = **(150, 200) pixels per second**.

## Project 5 — Weapon and Inventory Manager

**5.1** Cooldown = 1 / fire rate = 1/5 = **0.2 seconds**.

**5.2** Nominal magazine duration = 30 / 5 = **6 seconds** at a sustained average of five shots per second. If the first shot fires immediately, the timestamp of the thirtieth shot is earlier than six seconds; the six-second value is the rate-based capacity duration.

**5.3** 3 × 12 = **36 health**.

## Project 6 — Bomb and Melee

**6.1** Vertical displacement = v₀t + ½at² = (-240 × 0.5) + (0.5 × 480 × 0.5²) = -120 + 60 = **-60 pixels**.

**6.2** v = v₀ + at = -240 + 480 × 0.5 = **0 pixels per second**. Under this idealized model the bomb is at its vertical apex at that instant.

**6.3** Distance = √(48² + 64²) = √6400 = **80 units**. The enemy is exactly on the radius boundary and should count as touching if the game uses an inclusive distance comparison.

## Project 7 — Three Maps

**7.1** Tile coordinate = (160/32, 96/32) = **(5, 3)**.

**7.2** Width = 40 × 32 = **1,280 pixels**.

**7.3** With a top-left origin and inclusive edges, X is **0 to 1,280** and Y is **0 to 640**. In an actual pixel-indexed texture, the last pixel index is one less than the dimension; world-boundary geometry and pixel indices are not the same thing.

## Project 8 — LAN Echo

**8.1** 48 × 20 = **960 payload bytes per second**, before headers and link-layer overhead.

**8.2** Interval = 1/20 second = **0.05 seconds (50 ms)**.

**8.3** ASCII characters each use one UTF-8 byte, so **40 bytes**. This does not generalize to all Unicode characters.

## Project 9 — Two-Player Tag

**9.1** A + (B - A) × 0.25 = (100, 40) + (40, 20) × 0.25 = (100, 40) + (10, 5) = **(110, 45)**.

**9.2** Snapshot interval is 1/20 second. At 60 FPS, 60/20 = **3 rendered frames per snapshot interval**.

**9.3** Interval = **0.05 seconds (50 ms)**. Network scheduling, queueing, packet loss, and jitter make arrival times variable.

## Project 10 — Hotspot Discovery

**10.1** 10 seconds × 1 beacon/second = **10 beacon opportunities**.

**10.2** Independent loss probability = 0.1⁴ = **0.0001 (0.01%)**.

**10.3** Four one-second intervals are approximately **4 seconds**. A production timeout should allow for jitter and device scheduling; the exercise deliberately ignores them.

## Project 11 — Mini Shooter Prototype

**11.1** Step duration = 1/60 second = **0.01667 seconds**, or approximately **16.67 ms**.

**11.2** 60/20 = **3 simulation steps per snapshot interval**.

**11.3** alpha = (10.02 - 10.00) / (10.05 - 10.00) = 0.02/0.05 = **0.4**.

**11.4** (10, 20) + ((30, 40) - (10, 20)) × 0.4 = (10, 20) + (8, 8) = **(18, 28)**.
