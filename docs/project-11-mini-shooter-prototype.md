<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 11 — Mini Shooter Prototype (capstone)

**Objective:** Combine the movement, combat, inventory, maps, and multiplayer work into one small, playable networked arena shooter.

### Learn first

- Mathematics: revisit rates, vectors, probability, projectile motion, and interpolation.
- Complete the Project 11 section in [MATHEMATICS.md](MATHEMATICS.md).
- Revisit the official Flame [GameWidget](https://docs.flame-engine.org/latest/flame/game_widget.html), [Camera](https://docs.flame-engine.org/latest/flame/camera.html), [Collision](https://docs.flame-engine.org/latest/flame/collision_detection.html), and [Effects](https://docs.flame-engine.org/latest/flame/other/effects.html) documentation.

### Tasks

- [ ] Integrate twin-stick movement/aiming, targets, weapon slots, ammunition, reloads, bombs, melee, and the three maps.
- [ ] Add a lobby where a player can host or join a discovered session.
- [ ] Keep match-critical state authoritative on the host: player state, collision outcomes, damage, ammo, cooldowns, pickups, and match progression.
- [ ] Send input intent from clients to the host; send only the state needed by clients to render and present the match.
- [ ] Buffer and interpolate remote snapshots. Keep snapshot frequency configurable and measure packet size and bandwidth.
- [ ] Build health, ammunition, cooldown, and lobby UI using Flutter/Flame overlays. Keep UI presentation separate from game rules.
- [ ] Add disconnect handling, host shutdown, invalid-message handling, and a clear return-to-lobby path.
- [ ] Test in stages: two local processes, two devices on one LAN, then a less reliable network with latency/loss simulation.
- [ ] Add a short network protocol note describing message types, fields, versioning, sequence numbers, ownership, and validation.
- [ ] Profile on at least one lower-powered target device. Record frame pacing, memory, packet rate, average payload size, and observed problems.
- [ ] Document known limitations. This capstone is a small LAN game, not a secure public matchmaking or internet-scale service.

### Project mathematics

#### Learn these topics

- Revisit [pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates) for simulation and network intervals.
- Revisit [vectors and spaces](https://www.khanacademy.org/math/physics/vectors) for movement and projectile directions.
- Revisit [probability](https://www.khanacademy.org/math/probability) for unreliable network events and random outcomes.
- Revisit [AP/College Physics 1 — kinematics](https://www.khanacademy.org/science/ap-college-physics-1) for the simplified projectile model.
- Revisit [algebra basics — graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope) for interpolation as a weighted average.
- Use the shared [mathematics foundations](MATHEMATICS.md) for consistent units and common conventions.

#### Checkpoint exercises

- [ ] **11.1 — Simulation interval:** Calculate the duration of one simulation step at 60 updates per second. Give the answer in seconds and milliseconds.
- [ ] **11.2 — Snapshot cadence:** If the simulation runs at 60 steps per second and snapshots are sent at 20 per second, calculate how many simulation steps occur per snapshot interval.
- [ ] **11.3 — Interpolation in time:** A previous snapshot is timestamped 10.00 seconds and the next is timestamped 10.05 seconds. Calculate interpolation alpha for render time 10.02 seconds.
- [ ] **11.4 — Position interpolation:** Using the alpha from 11.3, interpolate between positions (10, 20) and (30, 40).
- [ ] Explain why simulation rate, network-send rate, and render rate are independent clocks.
- [ ] Use measurements to justify update and snapshot rates instead of copying example values without evaluation.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **11.1:** Step duration = 1/60 second = 0.016666… seconds ≈ **0.01667 seconds**, or **16.67 milliseconds**.
- **11.2:** 60 simulation steps/second ÷ 20 snapshots/second = **3 simulation steps per snapshot interval**.
- **11.3:** Alpha = (render time - previous time)/(next time - previous time) = (10.02 - 10.00)/(10.05 - 10.00) = 0.02/0.05 = **0.4**.
- **11.4:** (10, 20) + ((30, 40) - (10, 20)) × 0.4 = (10, 20) + (8, 8) = **(18, 28)**.

</details>

### Exit criteria

A host and at least one client can complete a match on a LAN. All combat-critical decisions are host-authoritative, remote movement remains readable under ordinary LAN jitter, disconnects are handled, and the project has a documented protocol and basic performance measurements.

---

## Integration readiness

### Entry checklist

- [ ] Projects 0–10 implementation exit criteria are complete.
- [ ] The learner can explain how the movement, combat, map, and networking systems fit together.

### Exit checklist

- [ ] The host and at least one client can complete a match on a LAN.
- [ ] Match-critical state is host-authoritative and remote movement remains readable under ordinary LAN jitter.
- [ ] Disconnects are handled and the network protocol is documented.
- [ ] The mathematics exercises in this Project 11 README have been completed and verified.


---

**Project navigation**

[← Previous project](project-10-hotspot-discovery.md) · [Home: roadmap](../README.md) · Next project: none →
