# VANGUARD EXCHANGE — crew district (RIFTBREK HQ)

An original, fully furnished, walkable technological crew district inside the HQ. Vanilla 1.21.11 only: hoppers, barrels, furnaces / smokers / blast furnaces, farmland, water. No command blocks, no mods.

![exterior](exchange/renders/RIFTBREK_Vanguard_Exchange.png)
![ground floor cutaway](exchange/renders/RIFTBREK_Vanguard_Exchange_Cutaway_ground.png)
![upper floor cutaway](exchange/renders/RIFTBREK_Vanguard_Exchange_Cutaway_upper.png)
(Blender/Cycles renders made from the blocks of the real exported region files, not from a model.)

## Where it is
Origin (Exchange-local 0,0) = world **X 8400, Z 8640**, ground **Y 76** (you stand at Y 77). Footprint X 8400..8482, Z 8640..8723, inside the HQ (HQ-local x 208, z 448). **Gate / arrival: `8441 77 8638`** (the entrance walk on the spine promenade).
This is nowhere near your main base (house box X -1718..-1668, Y 77..186, Z 394..490 and `r.-4.0.mca` are never written).

| building | world box (X, Z) | what is in it |
|---|---|---|
| Commons | 8404..8438, 8644..8666 | dining hall, kitchen with the smoker line, **operations deck upstairs** (briefing lectern, maps, 5 stations: dispatch, logistics, quartermaster ...) |
| Crew Quarters | 8444..8479, 8644..8666 | **20 suites** on 2 decks (G01-G10 ground, U01-U10 upper): bed, chest/barrel, desk, lamp; two stairs, roof hatches |
| Foundry | 8446..8481, 8678..8706 | **4 hopper-fed smelting lines** (iron, copper, glass, brick), workshop islands (crafting, anvil, grindstone...), starter stock chest at `8447 77 8696` |
| Greenhouse | 8416..8436, 8678..8722 | glass barrel vault, 4 crop beds (wheat, carrots, potatoes, beetroots) with water channels, seed barrels + composters at the north end, cross lanes at Z 8693, 8700, 8707 |

Full list of the 135 named destinations (every bed, machine, door, hatch, lectern ...) and 43 signs: `docs/exchange/exchange_info.json`.

## How the machines work (all vanilla, hand operated)
Each line is a vertical stack: **feed barrel (top) -> hopper -> furnace -> hopper -> output barrel (bottom)**, with a **fuel barrel + hopper feeding the furnace side**. Stand on the marked cell, open the top barrel, put raw items in; put coal/charcoal in the side barrel; collect from the bottom barrel.

| line | furnace | feed barrel | fuel barrel | output barrel | stand |
|---|---|---|---|---|---|
| Kitchen smoker (raw food -> cooked) | 8437 79 8648 | 8437 81 8648 | 8437 80 8649 | 8437 77 8648 | 8436 77 8648 |
| Foundry 1 IRON (raw iron) | 8448 79 8681 | 8448 81 8681 | 8449 80 8681 | 8448 77 8681 | 8448 77 8682 |
| Foundry 2 COPPER | 8454 79 8681 | 8454 81 8681 | 8455 80 8681 | 8454 77 8681 | 8454 77 8682 |
| Foundry 3 GLASS (sand) | 8460 79 8681 | 8460 81 8681 | 8461 80 8681 | 8460 77 8681 | 8460 77 8682 |
| Foundry 4 BRICK (clay balls) | 8466 79 8681 | 8466 81 8681 | 8467 80 8681 | 8466 77 8681 | 8466 77 8682 |

* Reset: nothing to reset — empty the output barrel and feed again. If the output barrel is full the line stalls with the product held in the furnace/hopper and resumes when you make room (nothing is lost).
* If the fuel runs out the line stops with the feed kept in the barrel; add coal and it resumes.
* Greenhouse: crops start fully grown; break them by hand, replant seeds. Farmland is pre-moistened (water channels). Do not jump on the beds (vanilla trampling); use the lanes.

## Install (house box untouched)
The Exchange is part of the HQ region files, so it installs with the rest of the world files, exactly as before:
1. Stop the server / close the world. Back up your world.
2. Run `MergeBase.java` (the safe merger — it refuses to touch the house box and `r.-4.0.mca`) with `RIFTBREK_ALL_WORLD_FILES.zip` (`region/` and `entities/`).
   Only region files `r.16.16.mca` and `r.16.17.mca` carry the Exchange (also in `RIFTBREK_EXCHANGE_REGIONS.zip`).
3. Put `RIFTBREK_Vanguard_Datapack.zip` in `world/datapacks` (unchanged) and start. Teleport: `/tp @s 8441 77 8638`.

## What was checked, and how (honest scope)
All checks below ran on the **real exported/merged region files** (the HQ export out of `chain5.sh`), unless noted.

| check | method | result |
|---|---|---|
| Walkable geometry | flood fill with survival rules (1.8 high, jump 1, drop 3, ladders, doors openable) from the gate | **135 / 135** destinations reachable; 4 staircases walked foot->head and head->foot, all OK (`tests/geometry_audit_real_export.log`) |
| Lighting | block-light propagation, all reachable walkable cells under a roof inside the 4 buildings | **0 dark cells** of 6889 |
| Export fidelity | real export vs staging copy, all Exchange-placed cells (18165) | **0 differences** |
| Survival walk | vanilla 1.21.11 server booted on the real merged region files; scripted mineflayer survival bot walked the planned routes cell by cell, opening wooden doors by right-click | **139 / 139** route segments (1546 cells), 34 doors opened by hand, all 4 stairs up and down (`tests/survival_walk_real_export.log`) |
| Machines, normal | 5 lines, 8 items each, real container clicks, lit furnace seen, outputs collected by hand | **5/5 PASS**; cycle 2 (refill feed only, fuel already inside) **5/5 PASS** |
| Machines, edge | full output barrel (27 stacks) on smoker + glass line; fuel runs out and coal added | stall without loss, recovery on emptying, stop on no fuel, resume with coal: **all PASS** |
| Beds, storage | survival bot sleeps in G01 and U05 (night skipped); store+retrieve in a suite barrel | PASS |
| Greenhouse | farmland moisture 7 (56/56 sampled server-side), crops full age (67/67), mature wheat harvested by hand in survival, replanted crops of all 4 kinds grow under random ticks | PASS |

Limits: the bot is an automated stand-in for a player, not a human playthrough; the stair "walk" in the bot test uses the audited cell route (pathfinding through wooden doors is unreliable in the bot library); a few test steps (G01/U05 beds, greenhouse lane, harvest position) place the bot by teleport because the library's pathfinder cannot cross doors — the walkability of those places is covered by the route walk above. **Not walked by the bot:** the 3 roof-hatch ladders (geometry audit only). One harvest check needed a retry because of pickup timing in the first run (test-side; passes in the final run, logs kept).

## Bugs found and fixed by these tests
* Hoppers, furnaces and barrels were exported **without block entities**, so no machine ticked until poked. The builder now gives every one an (empty) block entity (`ensure_block_entities`); the machines run as soon as the chunk loads.
* The greenhouse side door opened into a crop bed; a cross lane (Z 8700) and a level sill were added.
* Earlier: stair headroom, dark corners, door transoms, routes through water, ops stations blocking stair headroom.

## Rebuild / re-test
`tools/riftbrek/build_exchange.py` (builder), `tools/package_exchange.py` (staging export), `tools/audit_exchange.py` + `tools/audit_exchange_real.py` (audits), `tools/render_exchange_blender.py` (renders), bot scripts in `docs/exchange/tests/`.
