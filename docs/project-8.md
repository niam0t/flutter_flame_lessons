# Project 8: LAN Echo

* **Objective:** Exchange UDP messages between two instances before adding networking to a game.

* **Tasks:**
  * [ ] Create a small Dart networking exercise with a sender and a receiver.
  * [ ] Bind a UDP socket to a local port and test with the loopback address first.
  * [ ] Send and receive a short UTF-8 or JSON message.
  * [ ] Read incoming packets without blocking the app.
    * **Math concepts**
      * [ ] Data size and throughput — [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problem**
          * [ ] **8.1 — Packet rate:** A 48-byte payload is sent 20 times per second. Calculate the payload bytes generated per second, excluding packet overhead.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            48 × 20 = **960 bytes per second**.
            </details>
  * [ ] Send messages at a configurable rate and record their send time.
  * [ ] Handle malformed messages and socket errors, and close the socket cleanly.
  * [ ] Test two local instances, then test two devices on the same LAN.

* **Hint:** Use Dart's `RawDatagramSocket` and listen for readable packets. Do not wait synchronously for a packet.

* **Resource:** Dart docs: [RawDatagramSocket](https://api.dart.dev/dart-io/RawDatagramSocket-class.html).

---

**Project navigation**

[← Previous](project-7.md) · [Home](../README.md) · [Next →](project-9.md)
