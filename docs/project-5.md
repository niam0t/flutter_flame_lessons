<!-- Status: planned. Keep this starter roadmap in docs/ on main until work begins. At project start, create a dedicated branch, scaffold the new Flutter project in its own directory, move this file there as README.md, and fix all relative references including root roadmap and Previous / Home / Next links. Continue implementation and commits on that same branch; open one PR into main only after the project and its README exit criteria are complete and verified. -->

# Project 5 — Weapon and Inventory Manager

**Objective:** Model weapon configuration, ammunition, cooldowns, switching, and pickups as game state rather than UI state.

### Learn first

- Flame: [Effects and timers](https://docs.flame-engine.org/latest/flame/other/effects.html), [Game loop](https://docs.flame-engine.org/latest/flame/game.html), and Flutter overlays through [GameWidget](https://docs.flame-engine.org/latest/flame/game_widget.html).

### Tasks

- [ ] Define a weapon data model containing at least an identifier, damage, shots per second, magazine capacity, and optional reload duration.
  - **Math concepts**
    - [ ] Rates, units, and damage arithmetic — [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates) and [algebra basics](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope)
      - **Problems**
        - [ ] **5.3 — Damage total:** Three successful hits each deal 12 damage. How much health is removed before armor, resistance, or other modifiers?
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Total damage = 3 × 12 = **36 health**.
          </details>
- [ ] Keep weapon configuration separate from mutable player inventory state. A weapon definition describes a weapon; inventory tracks owned slots, current magazine/reserve ammo, and selected slot.
- [ ] Add two weapon slots and a slot-switch action.
- [ ] Convert fire rate to a cooldown interval using interval = 1 / shots_per_second. Define behavior for invalid or zero rates.
  - **Math concepts**
    - [ ] Reciprocal rates: shots per second versus seconds per shot — [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates)
      - **Problems**
        - [ ] **5.1 — Fire interval:** A weapon fires at 5 shots per second. Calculate the minimum interval between accepted shots.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Cooldown = 1 / fire rate = 1/5 = **0.2 seconds** between shots.
          </details>
- [ ] Consume ammunition only when a shot is actually accepted by the firing rules.
  - **Math concepts**
    - [ ] Unit rates and sustained capacity — [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates)
      - **Problems**
        - [ ] **5.2 — Magazine duration:** At a sustained rate of 5 shots per second, how long does a 30-round magazine represent? State the assumption about the firing rate and whether the first shot is immediate.
        - <details>
          <summary>Worked solution — expand after attempting</summary>

          Rate-based capacity duration = 30/5 = **6 seconds**. If the first shot fires immediately, the time from the first to the thirtieth shot is 29 × 0.2 = **5.8 seconds**.
          </details>
- [ ] Prevent firing when the magazine is empty or the weapon is reloading.
- [ ] Add a reload action and make reload completion state explicit.
- [ ] Add pickups that refill reserve ammo or replace a weapon. Prevent collecting the same pickup multiple times.
- [ ] Notify the HUD when inventory state changes. The HUD reads and presents state; it should not own ammunition or weapon rules.
- [ ] Add tests for ammo boundaries, slot switching, reload completion, fire cooldown, and pickup behavior.


### Exit criteria

Weapons can be switched, fired, depleted, reloaded, and replenished without inconsistent state. Tests cover boundary conditions, and the learner can explain the rate/cooldown conversion.

---


---

**Project navigation**

[← Previous project](project-4.md) · [Home: roadmap](../README.md) · [Next project →](project-6.md)
