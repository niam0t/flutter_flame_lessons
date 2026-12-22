# Project 10: Hotspot Discovery

* **Objective:** Discover a game host on the same local network without requiring the player to type an IP address.

* **Tasks:**
  * [ ] Have the host periodically send a UDP beacon with a game name, protocol version, and listening port.
    * **Math concepts**
      * [ ] Frequency and elapsed time — [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problem**
          * [ ] **10.1 — Beacon interval:** A host sends one beacon per second. How many beacon opportunities occur in a 10-second window?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            10 seconds × 1 beacon/second = **10 beacon opportunities**.
            </details>
  * [ ] Listen for beacons and show available hosts in a lobby.
  * [ ] Remove a host from the list after several expected beacons are missed.
  * [ ] Connect to a selected host. Keep manual IP entry as a fallback.
  * [ ] Test on a home router and a phone hotspot. Some networks block broadcast or device-to-device traffic.

* **Hint:** Discovery and game communication are separate. A host can be discovered over UDP and then joined using the multiplayer transport.

* **Resource:** Dart docs: [RawDatagramSocket](https://api.dart.dev/dart-io/RawDatagramSocket-class.html).

---

**Project navigation**

[← Previous](project-9.md) · [Home](../README.md) · [Next →](project-11.md)
