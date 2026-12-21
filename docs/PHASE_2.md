# Phase 2 — Core game mechanics

This phase extends the completed movement, collision, and camera exercises into the mechanics needed by the planned top-down shooter. Complete the projects in order. The mathematics checkpoints are part of the project exit criteria, not optional enrichment.

**Math companion:** [Game mathematics track](MATHEMATICS.md). Complete the Project 4–7 questions before checking the [worked answer key](MATH_ANSWER_KEY.md).

## Project 4 — Twin-Stick Target Practice

**Objective:** Implement independent movement, aiming, and firing with mouse/touch and a virtual joystick.

### Learn first

- Mathematics: vectors, subtraction of positions, vector magnitude, normalization, angles, and radians.
- Read the Project 4 section in [MATHEMATICS.md](MATHEMATICS.md), including the coordinate-transform note.
- Flame: [Inputs](https://docs.flame-engine.org/latest/flame/inputs/inputs.html), [Camera and viewport](https://docs.flame-engine.org/latest/flame/camera.html), and [PositionComponent](https://docs.flame-engine.org/latest/flame/components/position_component.html).

### Tasks

- [ ] Add a Flame JoystickComponent for movement. It is part of the Flame engine; do not add a separate flame_joystick package for this component.
- [ ] Configure the joystick with a clear background/knob and a defined screen region. Keep the control usable at different aspect ratios.
- [ ] Capture aiming input on the opposite side of the screen. For desktop, provide a mouse equivalent.
- [ ] Convert the pointer's screen/global position to the game-world coordinate system using the camera conversion API before calculating the aim direction. Do not subtract a world position from a screen position.
- [ ] Calculate aim_direction = target_world_position - player_world_position.
- [ ] Handle the zero-length aim vector (pointer exactly on the player) before normalization.
- [ ] Normalize the aim direction, then derive the player/projectile angle. Flame component angles use radians; account for the sprite's native facing direction with an angle offset if needed.
- [ ] Spawn a bullet component at a muzzle offset and move it using velocity in game units per second multiplied by dt.
- [ ] Remove bullets when they leave the playable world or hit a valid target.
- [ ] Add targets with hit points or one-hit behavior. Ensure one bullet cannot repeatedly damage a target while an overlap persists.
- [ ] Add a fire button/held-fire control with a clear input state; avoid spawning bullets directly on every render callback without rate limiting.

### Math and understanding checklist

- [ ] Solve checkpoint 4.1: calculate the aim vector and magnitude from player to pointer.
- [ ] Solve checkpoint 4.2: calculate the angle with atan2(y, x) and explain radians versus degrees and the screen-coordinate convention.
- [ ] Solve checkpoint 4.3: normalize the aim vector and calculate the velocity at the requested speed.
- [ ] Explain why a normalized direction is multiplied by speed only after normalization.
- [ ] Demonstrate that aiming remains correct after the camera moves and zooms.
- [ ] Explain the difference between local, world, and screen coordinates.

### Exit criteria

A player can move and aim independently; the bullet travels in the intended world direction at a stable speed; targets are hit once per projectile; and the math checks above can be explained without the answer key.

---

## Project 5 — Weapon and Inventory Manager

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

## Project 6 — Bomb and Melee

**Objective:** Implement a timed arcing projectile with an area effect and a short-range attack.

### Learn first

- Mathematics: circle radius and distance, vectors, and the constant-acceleration equations.
- Read the Project 6 section in [MATHEMATICS.md](MATHEMATICS.md).
- Flame: [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), [Effects and timers](https://docs.flame-engine.org/latest/flame/other/effects.html), and [Components](https://docs.flame-engine.org/latest/flame/components.html).

### Tasks

- [ ] Create a bomb with an initial position, initial velocity, and a configurable fuse duration.
- [ ] Implement the teaching trajectory using constant acceleration: update position from velocity and elapsed time, and update velocity from acceleration and elapsed time. Keep the coordinate sign convention explicit.
- [ ] Use a timer for the fuse. The timer determines when the bomb explodes; it does not calculate the bomb's trajectory.
- [ ] On detonation, create a temporary area-effect component with a circular hitbox or explicit distance check.
- [ ] Apply damage once per eligible target and keep the explosion active only for its configured lifetime.
- [ ] Add a melee action with a short-lived hitbox positioned relative to the player's facing direction.
- [ ] Separate bomb inventory and melee charges from the weapon magazine.
- [ ] Add tests for fuse timing, trajectory calculations, radius boundary behavior, and preventing repeated damage during one explosion.
- [ ] Do not confuse Flame's overlap callbacks with physical collision resolution. Flame reports intersections; your code must implement the response. Fast objects or large frame deltas can tunnel through thin hitboxes. For this introductory project, use bounded speeds and suitable hitbox thickness; evaluate a physics solver only if the game actually needs rigid-body simulation.

### Math and understanding checklist

- [ ] Solve checkpoint 6.1 using displacement = initial velocity × time + one-half × acceleration × time squared.
- [ ] Solve checkpoint 6.2 and explain what zero vertical velocity means at the apex.
- [ ] Solve checkpoint 6.3 using the Pythagorean theorem and explain the radius boundary.
- [ ] Explain why the timer controls detonation time while the equations control position and velocity.
- [ ] Compare calculated and observed bomb positions at known elapsed times.

### Exit criteria

The bomb follows the intended arc and detonates once; area damage is bounded by the configured radius and duration; melee hits only targets in range; and tests verify timer and hit behavior.

---

## Project 7 — Three Maps

**Objective:** Build three arenas, load them, and move between them while keeping world, camera, collision, and spawn data consistent.

### Learn first

- Mathematics: coordinate systems, tile-to-world conversion, dimensions, and bounds.
- Read the Project 7 section in [MATHEMATICS.md](MATHEMATICS.md).
- Flame: [Camera and viewport](https://docs.flame-engine.org/latest/flame/camera.html), [Collision detection](https://docs.flame-engine.org/latest/flame/collision_detection.html), and [flame_tiled package documentation](https://pub.dev/packages/flame_tiled).

### Tasks

- [ ] Create three small arena maps in Tiled with a consistent tile size and documented map origin.
- [ ] Use the stable flame_tiled release compatible with the project's Flutter and Flame constraints. Do not copy prerelease version numbers into the project without checking their compatibility.
- [ ] Load a map with the documented TiledComponent.load(...) API and the correct tile size.
- [ ] Use tile/object layers for spawn markers, pickup locations, and named map metadata. Validate that expected layers and marker names exist.
- [ ] Convert tile/object positions into Flame world coordinates consistently. Document whether positions refer to tile corners or centers.
- [ ] Add collision geometry for walls/obstacles and place it on the correct collision layers.
- [ ] Configure camera bounds using the current CameraComponent bounds API so the camera cannot reveal unintended space outside the arena.
- [ ] Implement a map-selection or arena-transition flow that cleans up the previous map and its spawned objects.
- [ ] Keep persistent match/player state separate from map-specific nodes.
- [ ] Test each map's dimensions, valid spawn positions, obstacle collision, and transition cleanup.

### Math and understanding checklist

- [ ] Solve checkpoint 7.1: convert a world position to a tile coordinate.
- [ ] Solve checkpoint 7.2: calculate the world dimensions from tile count and tile size.
- [ ] Solve checkpoint 7.3: state the valid world-coordinate bounds and distinguish world edges from pixel indices.
- [ ] Explain the difference between tile coordinates, world coordinates, and camera/screen coordinates.
- [ ] Verify that spawn markers remain correct after changing maps and camera position.

### Exit criteria

All three maps load and unload cleanly; spawns and collision geometry are in the expected positions; camera bounds are respected; and coordinate conversions are explained and tested.

---

## Phase 2 completion checklist

### Entry checklist

- [ ] Projects 0–3 implementation exercises are complete.
- [ ] The relevant Project 0–3 mathematics checkpoints have been attempted.
- [ ] The learner can explain delta time, position differences, vector magnitude, normalization, and camera/world coordinates.

### Exit checklist

- [ ] Project 4: independent movement, aiming, bullet spawning, and target hits work.
- [ ] Project 5: weapon slots, ammo, cooldown, reload, and pickups work with tests.
- [ ] Project 6: bomb trajectory, fuse, area damage, and melee work with tests.
- [ ] Project 7: three maps load, transition, and enforce their bounds.
- [ ] All mathematics checkpoints 4.1–7.3 are solved and explained.
- [ ] The learner can connect each mathematical model to the implementation and describe its assumptions.
