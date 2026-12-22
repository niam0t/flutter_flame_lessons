# Project 9: Two-Player Tag

* **Objective:** Synchronize a small two-player game using host-authoritative state.

* **Tasks:**
  * [ ] Add host and client modes. The host creates the session and the client joins it.
  * [ ] Send player input from the client to the host. The host decides the players' actual positions and game state.
  * [ ] Send the current player positions from the host to the client at a regular interval.
    * **Math concepts**
      * [ ] Snapshot frequency and time intervals — [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problem**
          * [ ] **9.1 — Snapshot interval:** A host sends 20 snapshots per second. Calculate the interval between snapshots in milliseconds.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            1/20 second = **0.05 seconds**, or **50 milliseconds**.
            </details>
  * [ ] Interpolate between received positions so remote players do not jump between snapshots.
    * **Math concepts**
      * [ ] Vector interpolation — [Vectors](https://www.khanacademy.org/math/physics/vectors).
        * **Problem**
          * [ ] **9.2 — Interpolation:** Interpolate at alpha = 0.25 between A = (100, 40) and B = (140, 60), using A + (B - A) × alpha.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            (100, 40) + ((40, 20) × 0.25) = **(110, 45)**.
            </details>
  * [ ] Handle players joining, leaving, and disconnecting.
  * [ ] Test with two instances on one computer, then test on two devices on a LAN.

* **Hint:** Keep the host responsible for movement and game rules. Clients should send input, not tell the host where they ended up.

* **Resource:** Godot networking is not used here; start with Dart [UDP sockets](https://api.dart.dev/dart-io/RawDatagramSocket-class.html) and Flame's [component system](https://docs.flame-engine.org/latest/flame/components.html).

---

**Project navigation**

[← Previous](project-8.md) · [Home](../README.md) · [Next →](project-10.md)
