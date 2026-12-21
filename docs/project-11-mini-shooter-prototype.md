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

### Math and understanding checklist

- [ ] Solve checkpoint 11.1 and explain why a 60 Hz step is approximately 16.67 milliseconds.
- [ ] Solve checkpoint 11.2 and distinguish simulation steps from snapshot sends.
- [ ] Solve checkpoint 11.3 and calculate interpolation alpha from timestamps.
- [ ] Solve checkpoint 11.4 and calculate the interpolated player position.
- [ ] Explain why simulation rate, network rate, and render rate are independent.
- [ ] Use measurements to justify the selected update and snapshot rates rather than copying them without evaluation.

### Exit criteria

A host and at least one client can complete a match on a LAN. All combat-critical decisions are host-authoritative, remote movement remains readable under ordinary LAN jitter, disconnects are handled, and the project has a documented protocol and basic performance measurements.

---

## Phases 3–4 completion checklist

### Entry checklist

- [ ] Phase 2 exit criteria are complete.
- [ ] The learner can explain vector movement, weapon rates, hit radii, map coordinates, and the bomb's simplified kinematics.
- [ ] Two local game instances can run independently.

### Exit checklist

- [ ] Project 8: versioned UDP datagrams are sent and received on loopback and LAN.
- [ ] Project 9: host-authoritative simulation and snapshot interpolation work.
- [ ] Project 10: LAN discovery works on documented supported platforms, with stale-host expiry and fallback connection.
- [ ] Project 11: the full LAN shooter can complete a match.
- [ ] Checkpoints 8.1–11.4 are solved and explained.
- [ ] The learner can explain packet loss, jitter, interpolation, platform permissions, and the three timing clocks.
- [ ] Real-device test notes and known limitations are recorded.


---

**Project navigation**

[← Previous project](project-10-hotspot-discovery.md) · [Home: roadmap](../README.md) · Next project: none →
