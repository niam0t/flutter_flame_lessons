# Phases 3–4 — Networking and the complete game

This guide covers Projects 8–11. Networking should be learned in small steps: first understand datagrams, then synchronize one small game state, then discover hosts, and only then assemble the multiplayer shooter.

**Math companion:** [Game mathematics track](MATHEMATICS.md). Complete the Project 8–11 checkpoints before checking the [worked answer key](MATH_ANSWER_KEY.md).

> These networking projects target native desktop and mobile builds. Flutter Web does not expose raw UDP sockets through dart:io. A future browser multiplayer version needs a different transport such as WebSocket or WebRTC, usually through a relay/server.

## Project 8 — LAN Echo (UDP fundamentals)

**Objective:** Understand datagram transport, addressing, serialization, and the limits of delivery guarantees before adding networking to a game.

### Learn first

- Mathematics: rates, intervals, data sizes, and unit conversions.
- Read the Project 8 section in [MATHEMATICS.md](MATHEMATICS.md).
- Dart: [RawDatagramSocket](https://api.dart.dev/dart-io/RawDatagramSocket-class.html), [RawDatagramSocket.bind](https://api.dart.dev/dart-io/RawDatagramSocket/bind.html), [RawDatagramSocket.send](https://api.dart.dev/dart-io/RawDatagramSocket/send.html), and [RawDatagramSocket.receive](https://api.dart.dev/dart-io/RawDatagramSocket/receive.html).

### Tasks

- [ ] Create a small native Dart/Flutter networking exercise that does not depend on Flame.
- [ ] Bind a UDP socket to a port. For the first local-only test, use the loopback address; do not expose the exercise to the LAN until the basic send/receive path works.
- [ ] Listen for RawSocketEvent.read and call receive() to dequeue each available datagram. Handle the possibility that receive() returns null.
- [ ] Send a UTF-8 or JSON-encoded message to the receiver's address and port. Use dart:convert for JSON and UTF-8 conversion.
- [ ] Include a message type and protocol version in the serialized payload. Reject malformed or unsupported messages instead of assuming every datagram is valid.
- [ ] Test two separate processes on the same machine, then test two devices on the same trusted LAN.
- [ ] Record source address, source port, packet length, and decoded message for debugging. Do not log private or unnecessary user data.
- [ ] Handle socket closure and errors cleanly.

### Important API correction

RawDatagramSocket has bind, send, receive, and broadcast-related APIs; it does not have a connect method. Do not confuse it with RawSocket or Socket, which are stream-oriented TCP APIs and do expose connection operations. A UDP send returning a byte count only means the local socket accepted the datagram for sending; it does not prove that the remote peer received or processed it.

UDP datagrams may be lost, duplicated, delayed, or arrive out of order. Your protocol must not assume reliable delivery or ordered delivery.

### Math and understanding checklist

- [ ] Solve checkpoint 8.1 and distinguish payload throughput from total network traffic.
- [ ] Solve checkpoint 8.2 and convert messages per second into an interval in milliseconds.
- [ ] Solve checkpoint 8.3 and explain why UTF-8 character count is not generally equal to byte count; the exercise uses ASCII characters so the count is equal.
- [ ] Explain why a successful local send call is not an acknowledgement from the remote peer.
- [ ] Demonstrate how the receiver handles multiple readable datagrams without assuming one event always means one packet.

### Exit criteria

Two native instances can exchange and decode versioned UDP messages on loopback and then on a LAN. The learner can explain UDP's delivery limitations, socket addressing, and the difference between a datagram and a stream.

---

## Project 9 — Two-Player Tag (host-authoritative synchronization)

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

## Project 10 — Hotspot Discovery (LAN host discovery)

**Objective:** Discover a game host on the same local network without requiring users to type an IP address.

### Learn first

- Mathematics: rates, repeated independent events, and probability of consecutive packet loss.
- Read the Project 10 section in [MATHEMATICS.md](MATHEMATICS.md).
- Review [Dart UDP sockets](https://api.dart.dev/dart-io/RawDatagramSocket-class.html).
- Before testing on real devices, read the current platform requirements:
  - [Android local network permission](https://developer.android.com/privacy-and-security/local-network-permission)
  - [Apple local network privacy](https://developer.apple.com/documentation/bundleresources/information-property-list/nslocalnetworkusagedescription)
  - [Apple multicast networking entitlement](https://developer.apple.com/documentation/bundleresources/entitlements/com.apple.developer.networking.multicast)

### Tasks

- [ ] Implement a host beacon containing a protocol version, session identifier, display name, listening port, and expiry/heartbeat information. Avoid including private information.
- [ ] For IPv4 broadcast experiments, enable the socket's broadcast setting before sending. Test subnet-directed broadcast and network-specific behavior; do not assume 255.255.255.255 works on every router, access point, or operating system.
- [ ] Listen for beacons and validate their version, address, port, and freshness before showing a host as available.
- [ ] Expire hosts after a configurable number of missed beacon intervals. One missing beacon must not immediately mark a host offline.
- [ ] Show discovered hosts in a lobby and connect to the selected host. Keep manual IP entry as a diagnostic/fallback option.
- [ ] Test guest Wi-Fi, client isolation, different subnets, VPNs, firewalls, sleep/wake, and changing network interfaces. Some networks intentionally block peer-to-peer traffic and broadcast discovery.
- [ ] Evaluate Bonjour/mDNS as an alternative discovery mechanism for supported platforms. Discovery and game transport are separate concerns.
- [ ] Document platform requirements and test on real hardware. Do not claim that the app can enable or configure the user's Wi-Fi hotspot programmatically.

### Platform notes — re-check before shipping

- **Android:** Android 17 / API level 37 introduces the runtime ACCESS_LOCAL_NETWORK permission for apps targeting API 37 or higher. Apps targeting API 36 or lower currently retain implicit access through INTERNET. Android 16 had an opt-in compatibility path for testing local-network restrictions, but the current Android 17 enforcement guidance marks the earlier opt-in configuration as deprecated. Test the target-SDK 37 permission flow directly and re-check platform behavior at release time.
- **Apple platforms:** Apps using the local network need NSLocalNetworkUsageDescription. IP multicast and broadcast additionally require Apple's multicast networking entitlement; request approval where required. Bonjour service discovery also requires correct service declarations.
- **nearby_connections:** The commonly referenced nearby_connections Flutter plugin is Android-focused; do not present it as a cross-platform fallback for iOS. Evaluate platform support and maintenance before selecting any discovery plugin.

### Math and understanding checklist

- [ ] Solve checkpoint 10.1 and calculate beacon opportunities in the stated time window.
- [ ] Solve checkpoint 10.2 and explain the independence assumption behind multiplying probabilities.
- [ ] Solve checkpoint 10.3 and describe why a real expiry timer should include tolerance for jitter and scheduling.
- [ ] Demonstrate that a single lost beacon does not immediately remove a host from the lobby.
- [ ] Explain the difference between broadcast discovery, mDNS/Bonjour discovery, and connecting to a known address.

### Exit criteria

Two devices on a supported LAN can discover and connect to a host. The implementation handles stale beacons and unavailable networks, and platform permissions/entitlements are documented and tested on actual devices.

---

## Project 11 — Mini Shooter Prototype (capstone)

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
