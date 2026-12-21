<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 8 — LAN Echo (UDP fundamentals)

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


---

**Project navigation**

[← Previous project](project-7-three-maps.md) · [Home: roadmap](../README.md) · [Next project →](project-9-two-player-tag.md)
