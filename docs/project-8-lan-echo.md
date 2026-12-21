<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 8 — LAN Echo (UDP fundamentals)

**Objective:** Understand datagram transport, addressing, serialization, and the limits of delivery guarantees before adding networking to a game.

### Learn first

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

### Project mathematics

#### Learn these topics

- [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): unit rates, data per second, and converting rates to intervals.
- [Algebra basics — graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope): variables and simple rate calculations.
- Review UTF-8 byte length as a data-representation concept; a character is not always one byte.
- Use the shared [mathematics foundations](MATHEMATICS.md) for dimensional analysis and units.

#### Checkpoint exercises

- [ ] **8.1 — Packet rate:** A 48-byte payload is sent 20 times per second. Calculate the payload bytes generated per second, excluding packet and transport overhead.
- [ ] **8.2 — Send interval:** Calculate the time interval corresponding to 20 sends per second. Give the answer in seconds and milliseconds.
- [ ] **8.3 — UTF-8 data size:** A UTF-8 message contains 40 ASCII characters. How many bytes does its text payload occupy before adding a protocol header?
- [ ] Explain why payload throughput is different from total network traffic and why UTF-8 character count is not generally equal to byte count.
- [ ] Explain why a successful local send call is not an acknowledgement from the remote peer.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **8.1:** Payload throughput = 48 bytes × 20 sends/second = **960 payload bytes per second**, excluding headers and other overhead.
- **8.2:** Interval = 1/20 second = **0.05 seconds**, or **50 milliseconds**.
- **8.3:** Each ASCII character occupies one byte in UTF-8, so 40 ASCII characters use **40 bytes**. This does not generalize to all Unicode characters.

</details>

### Exit criteria

Two native instances can exchange and decode versioned UDP messages on loopback and then on a LAN. The learner can explain UDP's delivery limitations, socket addressing, and the difference between a datagram and a stream.

---


---

**Project navigation**

[← Previous project](project-7-three-maps.md) · [Home: roadmap](../README.md) · [Next project →](project-9-two-player-tag.md)
