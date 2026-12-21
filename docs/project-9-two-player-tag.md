<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 9 — Two-Player Tag (host-authoritative synchronization)

**Objective:** Synchronize one simple game between two instances using a host that owns the authoritative match state.

### Learn first

- Mathematics: rates, vectors, weighted averages, and timestamp-based interpolation.
- Read the Project 9 section in [MATHEMATICS.md](MATHEMATICS.md).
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

### Math and understanding checklist

- [ ] Solve checkpoint 9.1 and explain interpolation as a weighted average between two snapshots.
- [ ] Solve checkpoint 9.2 and calculate how many rendered frames occur per snapshot interval under the stated rates.
- [ ] Solve checkpoint 9.3 and explain why arrival times vary even when the sender uses a regular interval.
- [ ] Demonstrate that an old or out-of-order snapshot cannot move a remote player backward to an earlier state.
- [ ] Explain the difference between authoritative simulation and smooth remote rendering.

### Exit criteria

Two instances can play a simple tag game with host-authoritative movement and timestamped snapshots. Remote movement is interpolated, stale packets are rejected, and disconnects are handled. The learner can explain the three timing clocks.

---


---

**Project navigation**

[← Previous project](project-8-lan-echo.md) · [Home: roadmap](../README.md) · [Next project →](project-10-hotspot-discovery.md)
