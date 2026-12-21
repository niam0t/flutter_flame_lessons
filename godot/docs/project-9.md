<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/09-two-player-tag, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 9 — Two-Player Tag (Host-Authoritative Multiplayer)

**Objective:** Synchronize two players using Godot's built-in high-level multiplayer API.

### Learn first

- [ENetMultiplayerPeer](https://docs.godotengine.org/en/4.8/classes/class_enetmultiplayerpeer.html), [MultiplayerSpawner](https://docs.godotengine.org/en/4.8/classes/class_multiplayerspawner.html), and [MultiplayerSynchronizer](https://docs.godotengine.org/en/4.8/classes/class_multiplayersynchronizer.html).


### Math lessons

- [Algebra: Functions](https://en.khanacademy.org/math/algebra-home/alg-functions): linear relationships and evaluating an input/output function.
- [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): movement rates and snapshot frequencies.
- Review [Precalculus: Vectors](https://www.khanacademy.org/math/precalculus), Unit 6, for position differences and movement vectors.

### Math checkpoints

- [ ] **[P9-1] Linear interpolation:** A remote player has two received X positions, `100 px` and `180 px`. Find the interpolated position at `alpha = 0.25` using `A + (B - A) × alpha`.
- [ ] **[P9-2] Snapshot interval:** The host sends `20 snapshots/s`. Calculate the interval between snapshots in milliseconds. How many snapshot intervals fit into `100 ms`?

### Tasks

- [ ] Create a server using `ENetMultiplayerPeer.create_server()` and clients using `create_client()`.
- [ ] Assign the peer to `multiplayer.multiplayer_peer`; handle peer-connected, peer-disconnected, and connection-failed signals.
- [ ] Spawn player scenes through `MultiplayerSpawner` or a clearly defined authority-controlled spawn routine.
- [ ] Define multiplayer authority deliberately. The host/server owns gameplay-critical state.
- [ ] Send player input or movement intent from clients to the server. Do not accept a client's claimed final position, damage, ammo, or cooldown as truth.
- [ ] Simulate movement on the authority and replicate only the state required by clients.
- [ ] Use `MultiplayerSynchronizer` for a first property-replication exercise.
- [ ] Render remote movement smoothly. Begin with the built-in synchronizer; add a timestamped snapshot buffer and custom interpolation only when the exercise needs more control.
- [ ] Run two instances on one computer, then test on two devices on a LAN.

### Exit criteria

- [ ] Host and client see the same players and authoritative game state.
- [ ] Disconnects remove or clean up the disconnected player's state.
- [ ] Invalid or excessive client input is rejected or rate-limited.
- [ ] Remote movement is readable without simply teleporting every received update.

**Key concepts:** `MultiplayerAPI`, `ENetMultiplayerPeer`, RPCs, `@rpc`, authority, `MultiplayerSpawner`, `MultiplayerSynchronizer`, interpolation, validation.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P9-1:** `100 + (180 - 100) × 0.25 = 100 + 20 = 120 px`.
- **P9-2:** Interval is `1 / 20 s = 0.05 s = 50 ms`. `100 / 50 = 2` snapshot intervals.

</details>

---

**Project navigation**

[← Previous](project-8.md) · [Home](../README.md) · [Next →](project-10.md)
