<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/08-udp-echo-lab, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 8 — UDP Echo Lab (Packets and Serialization)

**Objective:** Send and receive small packets between two Godot instances.

### Learn first

- [PacketPeerUDP](https://docs.godotengine.org/en/4.8/classes/class_packetpeerudp.html), [JSON](https://docs.godotengine.org/en/4.8/classes/class_json.html), and [high-level multiplayer](https://docs.godotengine.org/en/4.8/tutorials/networking/high_level_multiplayer.html).


### Math lessons

- [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): unit rates and converting between an interval and a frequency.
- [Algebra Basics](https://www.khanacademy.org/math/algebra-basics), Unit 1 Foundations: arithmetic with counts and sizes.

### Math checkpoints

- [ ] **[P8-1] Packet frequency:** A beacon is sent every `50 ms`. Convert this interval to seconds and calculate the number of beacons sent per second.
- [ ] **[P8-2] Payload throughput:** Each beacon contains `80 bytes` of payload and is sent `20` times per second. Calculate payload bytes per second, excluding network headers and retransmissions.

### Tasks

- [ ] Create a small non-game Godot project with a host mode and a client mode.
- [ ] Bind a `PacketPeerUDP` to a local port for receiving.
- [ ] Send a UTF-8 message to `127.0.0.1`; then test between two devices on the same LAN.
- [ ] Poll `get_available_packet_count()` and read packets without blocking the main thread.
- [ ] Serialize a small dictionary as JSON bytes and validate received fields before using them.
- [ ] Display the sender IP and port; handle malformed packets and socket errors.
- [ ] Document the difference between connectionless UDP and the higher-level multiplayer APIs.

### Exit criteria

- [ ] Two local instances can exchange messages in both directions.
- [ ] A packet can be parsed and validated safely.
- [ ] The receiver remains responsive when no packet arrives.

**Key concepts:** `PacketPeerUDP`, bind, destination address, datagrams, UTF-8, JSON, polling, packet validation.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P8-1:** `50 ms = 0.05 s`; frequency is `1 / 0.05 = 20 beacons/s`.
- **P8-2:** `80 bytes × 20/s = 1600 bytes/s` of payload. This excludes IP/UDP/ENet headers and any other transport overhead.

</details>

---

**Project navigation**

[← Previous](project-7.md) · [Home](../README.md) · [Next →](project-9.md)
