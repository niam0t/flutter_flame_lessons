# Project 5: Weapon and Inventory Manager

* **Objective:** Manage weapon slots, ammunition, cooldowns, reloads, and pickups.

* **Tasks:**
  * [ ] Create a weapon data model with damage, fire rate, magazine size, and reload time.
    * **Math concepts**
      * [ ] Rates and damage — [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates).
        * **Problem**
          * [ ] **5.1 — Fire interval:** A weapon fires at 5 shots per second. What is the minimum interval between shots?
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            Cooldown = 1/5 = **0.2 seconds** between shots.
            </details>
  * [ ] Add two weapon slots and a way to switch between them.
  * [ ] Make firing consume ammunition and respect the weapon's cooldown.
  * [ ] Prevent firing when the magazine is empty or the weapon is reloading.
  * [ ] Add a reload action and restore ammunition when it completes.
  * [ ] Add pickups that refill ammunition or change the equipped weapon.
  * [ ] Update the HUD when the player's inventory changes.

* **Hint:** Keep weapon configuration separate from changing player state such as current ammo. A `Resource` is useful for shared weapon definitions.

* **Resource:** Godot is not used here; see Flame [effects and timers](https://docs.flame-engine.org/latest/flame/other/effects.html) and Flutter [GameWidget overlays](https://docs.flame-engine.org/latest/flame/game_widget.html).

---

**Project navigation**

[← Previous](project-4.md) · [Home](../README.md) · [Next →](project-6.md)
