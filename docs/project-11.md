<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 11 — Mini Shooter Prototype (capstone)

**Objective:** Combine the movement, combat, inventory, maps, and multiplayer work into one small, playable networked arena shooter.

### Learn first

- Revisit the official Flame [GameWidget](https://docs.flame-engine.org/latest/flame/game_widget.html), [Camera](https://docs.flame-engine.org/latest/flame/camera.html), [Collision](https://docs.flame-engine.org/latest/flame/collision_detection.html), and [Effects](https://docs.flame-engine.org/latest/flame/other/effects.html) documentation.

### Tasks

- [ ] Integrate twin-stick movement/aiming, targets, weapon slots, ammunition, reloads, bombs, melee, and the three maps.
  - **Math concepts**
    - [ ] Vectors, projectile motion, and geometry from the earlier combat projects — [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) and [AP/College Physics 1 — kinematics](https://www.khanacademy.org/science/ap-college-physics-1)
      - **Problems**
        - [ ] As a capstone review, re-solve one vector-motion problem from [Project 4](project-4.md) and the constant-acceleration problem from [Project 6](project-6.md) using the actual game values.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Use your chosen values and units: subtract positions to obtain a direction, normalize before applying speed, and use displacement = initial velocity × time + ½ × acceleration × time² for the simplified trajectory. Compare the calculated values with the in-game result.
          </details>
- [ ] Add a lobby where a player can host or join a discovered session.
- [ ] Keep match-critical state authoritative on the host: player state, collision outcomes, damage, ammo, cooldowns, pickups, and match progression.
- [ ] Send input intent from clients to the host; send only the state needed by clients to render and present the match.
- [ ] Buffer and interpolate remote snapshots. Keep snapshot frequency configurable and measure packet size and bandwidth.
  - **Math concepts**
    - [ ] Time-based and vector interpolation — [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors) and [algebra basics — linear relationships](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope)
      - **Problems**
        - [ ] **11.3 — Interpolation in time:** A previous snapshot is timestamped 10.00 seconds and the next is timestamped 10.05 seconds. Calculate interpolation alpha for render time 10.02 seconds.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          **11.3:** Alpha = (10.02 - 10.00)/(10.05 - 10.00) = 0.02/0.05 = **0.4**.
          </details>
        - [ ] **11.4 — Position interpolation:** Using that alpha, interpolate between positions (10, 20) and (30, 40).
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          **11.4:** (10, 20) + ((30, 40) - (10, 20)) × 0.4 = (10, 20) + (8, 8) = **(18, 28)**.
          </details>
- [ ] Build health, ammunition, cooldown, and lobby UI using Flutter/Flame overlays. Keep UI presentation separate from game rules.
- [ ] Add disconnect handling, host shutdown, invalid-message handling, and a clear return-to-lobby path.
- [ ] Test in stages: two local processes, two devices on one LAN, then a less reliable network with latency/loss simulation.
- [ ] Add a short network protocol note describing message types, fields, versioning, sequence numbers, ownership, and validation.
- [ ] Profile on at least one lower-powered target device. Record frame pacing, memory, packet rate, average payload size, and observed problems.
- [ ] Document known limitations. This capstone is a small LAN game, not a secure public matchmaking or internet-scale service.


### Exit criteria

A host and at least one client can complete a match on a LAN. All combat-critical decisions are host-authoritative, remote movement remains readable under ordinary LAN jitter, disconnects are handled, and the project has a documented protocol and basic performance measurements.

---

## Integration readiness

### Entry checklist

- [ ] Projects 0–10 implementation exit criteria are complete.

### Exit checklist

- [ ] The host and at least one client can complete a match on a LAN.
- [ ] Match-critical state is host-authoritative and remote movement remains readable under ordinary LAN jitter.
- [ ] Disconnects are handled and the network protocol is documented.


---

**Project navigation**

[← Previous project](project-10.md) · [Home: roadmap](../README.md) · Next project: none →
