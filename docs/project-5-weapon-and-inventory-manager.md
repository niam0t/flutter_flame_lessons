<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 5 — Weapon and Inventory Manager

**Objective:** Model weapon configuration, ammunition, cooldowns, switching, and pickups as game state rather than UI state.

### Learn first

- Flame: [Effects and timers](https://docs.flame-engine.org/latest/flame/other/effects.html), [Game loop](https://docs.flame-engine.org/latest/flame/game.html), and Flutter overlays through [GameWidget](https://docs.flame-engine.org/latest/flame/game_widget.html).

### Tasks

- [ ] Define a weapon data model containing at least an identifier, damage, shots per second, magazine capacity, and optional reload duration.
- [ ] Keep weapon configuration separate from mutable player inventory state. A weapon definition describes a weapon; inventory tracks owned slots, current magazine/reserve ammo, and selected slot.
- [ ] Add two weapon slots and a slot-switch action.
- [ ] Convert fire rate to a cooldown interval using interval = 1 / shots_per_second. Define behavior for invalid or zero rates.
- [ ] Consume ammunition only when a shot is actually accepted by the firing rules.
- [ ] Prevent firing when the magazine is empty or the weapon is reloading.
- [ ] Add a reload action and make reload completion state explicit.
- [ ] Add pickups that refill reserve ammo or replace a weapon. Prevent collecting the same pickup multiple times.
- [ ] Notify the HUD when inventory state changes. The HUD reads and presents state; it should not own ammunition or weapon rules.
- [ ] Add tests for ammo boundaries, slot switching, reload completion, fire cooldown, and pickup behavior.

### Project mathematics

#### Learn these topics

- [Pre-algebra — ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): unit rates and converting between shots per second and seconds per shot.
- [Algebra basics — graphing lines and slope](https://www.khanacademy.org/math/algebra-basics/core-algebra-graphing-lines-slope): variables and simple formulas.
- Use the shared [mathematics foundations](MATHEMATICS.md) for dimensional analysis and common units.

#### Checkpoint exercises

- [ ] **5.1 — Fire interval:** A weapon fires at 5 shots per second. Calculate the minimum interval between accepted shots.
- [ ] **5.2 — Magazine duration:** At a sustained rate of 5 shots per second, how long does a 30-round magazine represent? State the assumption about the firing rate and whether the first shot is immediate.
- [ ] **5.3 — Damage total:** Three successful hits each deal 12 damage. How much health is removed before armor, resistance, or other modifiers?
- [ ] Explain why a rate measured in shots per second must be inverted to obtain seconds per shot.
- [ ] Verify that switching weapons does not reset or duplicate the other weapon's ammunition.

<details>
<summary>Worked solutions — expand after attempting the exercises</summary>

- **5.1:** Cooldown = 1 / fire rate = 1/5 = **0.2 seconds** between shots.
- **5.2:** Rate-based magazine duration = 30/5 = **6 seconds** of sustained firing capacity. If the first shot fires immediately, the time from the first to the thirtieth shot is 29 × 0.2 = **5.8 seconds**; the 6-second value is capacity divided by the sustained rate.
- **5.3:** Total damage = 3 × 12 = **36 health**.

</details>

### Exit criteria

Weapons can be switched, fired, depleted, reloaded, and replenished without inconsistent state. Tests cover boundary conditions, and the learner can explain the rate/cooldown conversion.

---


---

**Project navigation**

[← Previous project](project-4-twin-stick-target-practice.md) · [Home: roadmap](../README.md) · [Next project →](project-6-bomb-and-melee.md)
