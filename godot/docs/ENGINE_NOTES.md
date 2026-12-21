<!-- Keep API links aligned with the Godot version pinned in godot/README.md. -->

# Godot engine notes

| Learning topic | Start with these Godot systems |
|---|---|
| Main loop and frame timing | `SceneTree`, `_process(delta)`, `_physics_process(delta)` |
| Scene composition and lifecycle | `Node`, `Node2D`, `PackedScene`, `_ready()`, `queue_free()` |
| Reusable game objects | Scenes, exported properties, `Resource` |
| Movement | `CharacterBody2D`, `Input.get_vector()`, `move_and_slide()` |
| Simulated physics | `RigidBody2D`, `StaticBody2D`, `AnimatableBody2D`, `PhysicsMaterial` |
| Overlap and hit detection | `Area2D`, `CollisionShape2D`, signals, collision layers/masks |
| Camera and HUD | `Camera2D`, `CanvasLayer`, `Control` |
| Touch controls | `InputEventScreenTouch`, `InputEventScreenDrag`, custom `Control` |
| Timed actions | `Timer`, `SceneTree.create_timer()` |
| Tile-based levels | `TileSet`, `TileMapLayer`, `Marker2D`, `.tscn` scenes |
| LAN packet lab | `PacketPeerUDP` |
| Native multiplayer | `MultiplayerAPI`, `ENetMultiplayerPeer`, RPCs |
| Network spawn/replication | `MultiplayerSpawner`, `MultiplayerSynchronizer` |

## Mapping from the Flutter/Flame curriculum

1. **Pure Flutter loop → Godot loop study.** Preserve the learning objective (delta time and frame timing), but do not build a competing loop outside `SceneTree`.
2. **Flame collision callbacks → native 2D physics.** Learn physics bodies, areas, collision layers/masks, and signals first. Custom movement/collision math is an optional advanced exercise.
3. **`flame_tiled`/TMX → native TileSet and TileMapLayer.** Use a Tiled importer only if a real content-pipeline need appears. `TileMap` is deprecated in Godot 4; prefer `TileMapLayer`.
4. **External ENet package → Godot ENet.** Godot already includes `ENetMultiplayerPeer` and a high-level multiplayer API. Raw UDP remains useful for discovery and transport learning.
5. **FixedTimeStep hint → Godot physics ticks.** Use `_physics_process()` for authoritative simulation. Do not manually implement another fixed timestep for ordinary gameplay.
6. **Fixed 20 snapshots/second → measure and tune.** Begin with a working authoritative replication model, then set update rates based on gameplay, bandwidth, and observed smoothness.
7. **Web demos → platform-aware scope.** Keep web exports for offline exercises if desired, but do not assume the LAN/UDP capstone will run in a browser.

## Official references

Use the stable documentation matching the project's pinned engine version. Check the version again when upgrading the project.

- [Godot 4.8 Stable download](https://godotengine.org/download/archive/4.8-stable/)
- [Godot release policy](https://docs.godotengine.org/en/4.8/about/release_policy.html)
- [SceneTree](https://docs.godotengine.org/en/4.8/classes/class_scenetree.html)
- [Node and process callbacks](https://docs.godotengine.org/en/4.8/classes/class_node.html)
- [2D physics introduction](https://docs.godotengine.org/en/4.8/tutorials/physics/physics_introduction.html)
- [Using CharacterBody2D](https://docs.godotengine.org/en/4.8/tutorials/physics/using_character_body_2d.html)
- [Input examples](https://docs.godotengine.org/en/4.8/tutorials/inputs/input_examples.html)
- [Camera2D](https://docs.godotengine.org/en/4.8/classes/class_camera2d.html)
- [Using TileSets](https://docs.godotengine.org/en/4.8/tutorials/2d/using_tilesets.html)
- [Using TileMaps / TileMapLayer](https://docs.godotengine.org/en/4.8/tutorials/2d/using_tilemaps.html)
- [High-level multiplayer](https://docs.godotengine.org/en/4.8/tutorials/networking/high_level_multiplayer.html)
- [ENetMultiplayerPeer](https://docs.godotengine.org/en/4.8/classes/class_enetmultiplayerpeer.html)
- [MultiplayerSpawner](https://docs.godotengine.org/en/4.8/classes/class_multiplayerspawner.html)
- [MultiplayerSynchronizer](https://docs.godotengine.org/en/4.8/classes/class_multiplayersynchronizer.html)
- [PacketPeerUDP](https://docs.godotengine.org/en/4.8/classes/class_packetpeerudp.html)
- [Physics interpolation](https://docs.godotengine.org/en/4.8/tutorials/physics/interpolation/physics_interpolation_introduction.html)
- [Android export](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_android.html)
- [Web export networking limitations](https://docs.godotengine.org/en/4.8/tutorials/export/exporting_for_web.html)

---
