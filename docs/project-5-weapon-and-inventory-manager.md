<!-- Status: planned. When completed, move this roadmap into the project's README.md and update the root README link. -->

# Project 5 — Weapon and Inventory Manager

**Objective:** Model weapon configuration, ammunition, cooldowns, switching, and pickups as game state rather than UI state.

### Learn first

- Mathematics: ratios, rates, reciprocal relationships, and simple arithmetic.
- Read the Project 5 section in [MATHEMATICS.md](MATHEMATICS.md).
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

### Math and understanding checklist

- [ ] Solve checkpoint 5.1: derive the interval for a weapon firing five shots per second.
- [ ] Solve checkpoint 5.2: estimate a magazine's sustained firing duration and explain the immediate-first-shot timing distinction.
- [ ] Solve checkpoint 5.3: calculate total damage from multiple hits.
- [ ] Explain why a rate measured in shots per second must be inverted to get seconds per shot.
- [ ] Verify that changing active slots does not reset or duplicate the other slot's ammunition.

### Exit criteria

Weapons can be switched, fired, depleted, reloaded, and replenished without inconsistent state. Tests cover boundary conditions, and the learner can explain the rate/cooldown conversion.

---


---

**Project navigation**

[← Previous project](project-4-twin-stick-target-practice.md) · [Home: roadmap](../README.md) · [Next project →](project-6-bomb-and-melee.md)
