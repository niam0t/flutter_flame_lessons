<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 9 — Two-Player Tag (host-authoritative synchronization)

**Objective:** Synchronize one simple game between two instances using a host that owns the authoritative match state.

### Learn first

- Revisit the Dart datagram APIs from Project 8.
- Read about [snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation/) as a conceptual reference; treat it as an explanation, not a ready-made implementation.

### Tasks

- [ ] Define host and client roles. The host creates the session and is authoritative for match state.
- [ ] Give each player a stable session/player identifier. Do not trust a client-provided player identity without validating it against the connection.
- [ ] Have clients send input intent (for example, movement axes and action buttons) rather than authoritative positions, damage results, or ammo values.
- [ ] Let the host validate inputs and simulate both players. The host decides movement limits, collision results, damage, ammo consumption, cooldowns, and match outcomes.
- [ ] Send timestamped or tick-numbered snapshots from the host. Start with a modest snapshot rate such as 20 per second as an experiment, not a universal best rate.
- [ ] Include sequence numbers and session identifiers so stale, duplicate, or out-of-session packets can be rejected.
- [ ] Render remote players by interpolating between buffered snapshots. Do not snap directly to every arriving position.
- [ ] Keep the local player responsive. Begin with local input feedback; only add client-side prediction and reconciliation after basic authoritative synchronization and interpolation are correct.
- [ ] Handle disconnects, stale input, timeouts, and host shutdown. A disconnected client must not remain as an active player indefinitely.
- [ ] Test with artificial latency, jitter, loss, duplication, and reordering. Explain how each affects the result.

### Timing model

Keep three clocks separate:

1. **Simulation clock:** the cadence at which game rules are advanced.
2. **Network clock:** the cadence at which inputs and state snapshots are sent or received.
3. **Render clock:** the display refresh cadence.

Flame's update callback receives elapsed delta time; it is not a fixed-step API named FixedTimeStep. If a deterministic fixed simulation interval is needed for this learning project, implement an explicit accumulator with a chosen step size, cap the number of catch-up steps per rendered frame, and document how excess accumulated time is handled. Do not let network sends or rendering determine the simulation step.

A 60 Hz simulation and 20 Hz snapshot stream is a useful initial experiment: it gives three simulation steps per snapshot interval. Measure the effect on bandwidth, responsiveness, and jitter instead of treating these rates as mandatory production settings.

### Project mathematics

#### Learn these topics

- [Vectors and spaces](https://www.khanacademy.org/math/physics/vectors): subtracting positions and interpolating vector coordinates.
- [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): converting snapshot frequency into an interval.
- [Algebra basics — graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope): understanding a weighted average between two values.
- Use the shared [mathematics foundations](MATHEMATICS.md) for units and interpolation conventions.

#### Checkpoint exercises

- [ ] **9.1 — Snapshot interpolation:** Interpolate at alpha = 0.25 between A = (100, 40) and B = (140, 60), using A + (B - A) × alpha.
- [ ] **9.2 — Snapshot cadence:** A host sends 20 snapshots per second and the client renders at 60 frames per second. Approximately how many rendered frames occur per snapshot interval?
- [ ] **9.3 — Packet timing:** Calculate the interval between snapshots at 20 snapshots per second. Explain why a client should not assume every interval will arrive exactly on time.
- [ ] Demonstrate that an old or out-of-order snapshot cannot move a remote player backward to an earlier state.
- [ ] Explain the difference between authoritative simulation and smooth remote rendering.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **9.1:** A + (B - A) × 0.25 = (100, 40) + (40, 20) × 0.25 = (100, 40) + (10, 5) = **(110, 45)**.
- **9.2:** Snapshot interval = 1/20 second. At 60 FPS, 60/20 = **3 rendered frames per snapshot interval**.
- **9.3:** Interval = 1/20 second = **0.05 seconds (50 ms)**. Network scheduling, queueing, packet loss, and jitter make arrival times variable even when the sender uses a regular interval.

</details>

### Exit criteria

Two instances can play a simple tag game with host-authoritative movement and timestamped snapshots. Remote movement is interpolated, stale packets are rejected, and disconnects are handled. The learner can explain the three timing clocks.

---


---

**Project navigation**

[← Previous project](project-8-lan-echo.md) · [Home: roadmap](../README.md) · [Next project →](project-10-hotspot-discovery.md)
