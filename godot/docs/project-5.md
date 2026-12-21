<!-- Status: planned. Keep this starter in godot/docs/ until work begins. Create a dedicated branch, scaffold godot/projects/05-weapon-inventory-manager, move this file there as README.md, update the index and navigation, then open one completion PR after verification. -->

# Project 5 — Weapon and Inventory Manager (Resources and State)

**Objective:** Manage two weapon slots, weapon definitions, ammo, cooldowns, and pickups.

### Learn first

- [Resources](https://docs.godotengine.org/en/4.8/tutorials/scripting/resources.html), [typed GDScript](https://docs.godotengine.org/en/4.8/tutorials/scripting/gdscript/static_typing.html), and [signals](https://docs.godotengine.org/en/4.8/getting_started/step_by_step/signals.html).


### Math lessons

- [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates): unit rates and rate problems.
- [Algebra: Functions](https://en.khanacademy.org/math/algebra-home/alg-functions): evaluate simple input/output relationships.

### Math checkpoints

- [ ] **[P5-1] Fire interval:** A weapon fires at `5 shots/s`. Calculate the time between shots in seconds and milliseconds.
- [ ] **[P5-2] Damage rate:** A weapon deals `12 damage` per shot and fires at `4 shots/s`. Calculate its sustained damage per second. How long does a `24`-round magazine last when continuously fired at that rate?

### Tasks

- [ ] Create a `WeaponDefinition` resource with exported configuration such as damage, fire rate, magazine capacity, projectile scene, and reload duration.
- [ ] Keep runtime state—current ammo, cooldown, and reload state—in a separate runtime object or player/inventory node. Do not mutate a shared `.tres` definition to represent one player's current ammo.
- [ ] Give the player two weapon slots and implement switching.
- [ ] Make firing consume ammo and respect cooldown/reload rules.
- [ ] Add pickups that refill ammo or change the equipped weapon.
- [ ] Emit state-change signals so the HUD can update without polling every frame.
- [ ] Add a minimal weapon/ammo HUD.

### Exit criteria

- [ ] Two weapons can have different configurations.
- [ ] Switching preserves each weapon's runtime state.
- [ ] Empty magazines cannot fire; reload and pickup behavior are testable.
- [ ] The HUD always reflects the authoritative local inventory state.

**Key concepts:** custom `Resource` classes, `.tres` assets, runtime state, signals, composition, data-driven design.

<details>
<summary>Worked solutions — expand after attempting the checkpoints</summary>

- **P5-1:** Time between shots is `1 / 5 = 0.2 s`, or `200 ms`.
- **P5-2:** Sustained damage is `12 × 4 = 48 damage/s`. A 24-round magazine at 4 shots/s lasts `24 / 4 = 6 s` of sustained firing by the usual rate calculation. In a frame-based implementation the exact first-to-last shot timestamp may be one firing interval shorter; define the game's firing convention consistently.

</details>

---

**Project navigation**

[← Previous](project-4.md) · [Home](../README.md) · [Next →](project-6.md)
