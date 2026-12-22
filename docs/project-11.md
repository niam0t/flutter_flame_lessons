# Project 11: Mini Shooter

* **Objective:** Combine movement, combat, inventory, maps, and multiplayer into a small LAN arena shooter.

* **Tasks:**
  * [ ] Combine player movement, aiming, weapons, ammunition, bombs, and melee from the earlier projects.
  * [ ] Add the three maps and a lobby where players can host or join a game.
  * [ ] Keep match-critical state on the host, including movement, damage, ammunition, cooldowns, and pickups.
  * [ ] Send the state needed by clients and interpolate remote player movement.
    * **Math concepts**
      * [ ] Snapshot and simulation rates — [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problem**
          * [ ] **11.1 — Snapshot cadence:** If the host sends 20 snapshots per second and the game updates 60 times per second, how many game updates fit into one snapshot interval?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            60 / 20 = **3 game updates per snapshot interval**.
            </details>
  * [ ] Add an in-game HUD for player status, health, ammunition, and selected weapon.
  * [ ] Handle player disconnects and return to a valid lobby state.
  * [ ] Test a complete match with two local instances, then with two devices on a LAN.

* **Hint:** Reuse the mechanics built in the earlier projects. Keep the host responsible for match-critical decisions.

* **Resource:** Flame docs: [Camera and world](https://pub.dev/documentation/flame/latest/camera/CameraComponent-class.html), [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), and [Effects](https://docs.flame-engine.org/latest/flame/other/effects.html).

---

**Project navigation**

[← Previous](project-10.md) · [Home](../README.md)
