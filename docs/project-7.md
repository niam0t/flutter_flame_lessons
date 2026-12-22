# Project 7: Three Maps

* **Objective:** Create and switch between three tile-based arenas.

* **Tasks:**
  * [ ] Create three small maps in Tiled with a consistent tile size.
  * [ ] Add the `flame_tiled` package and load each map with `TiledComponent.load(...)`.
    * **Math concepts**
      * [ ] Tile size and map dimensions — [Ratios and rates](https://www.khanacademy.org/math/pre-algebra/pre-algebra-ratios-rates) and [coordinate plane](https://www.khanacademy.org/math/basic-geo/basic-geo-coord-plane).
        * **Problem**
          * [ ] **7.1 — Map dimensions:** A map is 40 tiles wide and each tile is 32 pixels wide. Calculate its world width.
          * <details>
            <summary>Worked solution — expand after attempting</summary>

            40 × 32 = **1,280 pixels**.
            </details>
  * [ ] Add spawn markers for players, enemies, and pickups.
  * [ ] Add collision geometry for walls and obstacles.
  * [ ] Set camera bounds so the camera stays within the map.
  * [ ] Add a way to select and switch between the three maps. Remove the previous map when switching.

* **Hint:** Use Tiled object layers for spawn locations and map metadata. Keep the map origin and tile size consistent.

* **Resource:** [flame_tiled documentation](https://docs.flame-engine.org/latest/bridge_packages/flame_tiled/flame_tiled.html) and [Tiled](https://www.mapeditor.org/).

---

**Project navigation**

[← Previous](project-6.md) · [Home](../README.md) · [Next →](project-8.md)
