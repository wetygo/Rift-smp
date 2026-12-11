# Wildcards (W.I.L.D.C.A.R.D.S.) - building report

Generator: `tools/riftbrek/vg_wildcards.py` (`PYTHONPATH=tools python3 -m riftbrek.vg_wildcards <outdir>`). Outputs: `$SP/vg/wildcards/RIFTBREK_VG_WILDCARDS.litematic`, `.sites.json`, `wildcards_coords.json`, `walk.log`, `audit.log`, `live_test.log`, `live_test_driver.py`.
Footprint 256 x 256 (as proposed, unchanged), canvas 320 x 384 x 320, canvas origin world (7296, 14944). World = canvas + origin; world y = local y - 64.
Chief Coordinator: TBD (signs say so). Techniques are generic vanilla ones (hopper filter, observer/piston harvest, water flush, torch logic); not a copy of any creator's design.

## Floors (stand y local / world)
F1 141/77 hangar + reception, F2 154/90 farms, F3 167/103 warehouse, F4 180/116, F5 193/129 flying-machine testing, F6 206/142 redstone lab, F7 219/155 workshops, F8 232/168 accommodation (72 cells), F9 245/181 administration, F10 258/194 coordinator suite + roof stair to dock deck (deck y 271/207).
B1 131/67 controls, B2 121/57 storage + sorter, B3 111/47 production, B4 101/37 rail depot (transit level), B5 91/27 backup. Stairs A (SW), B (SE) above ground, C (NW) from F1 down to B5.

## Status of every system
| System | Status | Evidence / notes |
|---|---|---|
| All floors reachable on foot | static checked | `camp_walk.py` PASS (120 sites OK, incl. every farm bay, roof stair foot + dock deck, B1-B5, transit stub) |
| Mechanics audit | static checked | `audit_mechanics.py`: 0 findings |
| Hidden 2x2 piston door (F1, x200 z222, closet = tool crib) | **runtime passed** | real lever click by a bot: opens (door cells air, pistons retracted), second click closes. Disguised as one of 3 alcoves; lever in a 1-block hole at floor level in a bookshelf wall (discoverable, honest: not fully invisible). Ships closed. |
| Redstone lighting circuit (F1 reception cove, 25 lamps, repeater, lever) | **runtime passed** | lever click lights lamps at both ends (past the repeater) |
| Kit pad (8 dispensers, ceiling buttons, F1 x216-230) | runtime passed (partial) | button press emptied the dispenser; item pickup by the test player not separately logged |
| Wheat farm (F2, water-flush, 6 rows) | **runtime passed** | random_tick_speed 400: crops grew; mature crops + lever -> dispenser water -> crops uprooted -> pickup hoppers -> collector -> chest got wheat + seeds. Replanting and re-collecting the water bucket are manual. |
| Carrots / potatoes / beetroot | built, static checked | same generator, different crop; not separately grown/harvested |
| Pumpkins, melons (observer + piston, destroys fruit) | **runtime passed** (harvest action) | stem change fired the observer, piston destroyed the fruit. Real growth not waited for. Items stay on the planter: **no hopper collection** (fruit needs soil under it) |
| Sugar cane (observer + piston) | **runtime passed** (harvest action) | third block appears -> piston breaks block 2, base stays. Items collected by hand (no hopper possible under the soil). |
| Bamboo, cactus planters | built, static checked | bamboo uses same harvester (untested); cactus planter is manual (solid neighbours break cactus) |
| Cobblestone bay | **runtime passed** | vertical generator (lava source above the gap, water beside): lava falling on water forms **stone**; mined by hand gives cobblestone; hopper -> chest verified; sources intact. Mined from the south face. |
| Stone bay | **runtime passed** | gap -> hopper -> furnace (coal hopper) -> output hopper -> chest: stone arrived |
| Basalt bay | **runtime passed** (regeneration) | lava above, soul soil below, blue ice beside: basalt regenerated after mining; no hopper (soul soil needed below) |
| Wood (10 oak plots), moss, kelp tank, honey hives, wool/leather pens, paper bay | built, static checked | growth by random tick / manual harvest; pens and hives contain **no mobs/bees** (entities are not placed by a litematic) |
| Iron golem, gold, experience, gunpowder, slime | **remote site / not built here / not functional here** | bay holds a plaque + delivery chest only. Iron: village/Overworld golem farm; gold: Nether (zombified piglins); XP + gunpowder: dark-room mob grinder / creeper site in the Overworld (light, mob cap, spawn distance); slime: swamp or slime chunk. |
| B1 master shutdown + 8 isolation switches + status lamps | **runtime passed** | master off -> all 8 RUN lamps dark + shutdown lamp lit; on -> restored; isolating machine 3 darkens only its lamp; isolated + master off all dark. **Limit:** the enable lines end at status lamps; they are not wired to the other floors' machines. |
| B2 hopper sorter core (3 filter channels: cobblestone, oak_log, iron_ingot + overflow chest) | **runtime passed** | filter hopper + comparator threshold + torch-locked collector. Mixed 40-item input: cobble 26, oak 9, iron 7 (one of each stays as the filter item), dirt 8 -> overflow, input empty. No throughput measured. Rest of B2 (bulk barrels/chests rows) is empty storage, static. |
| B3 furnace bank (8 furnaces, ore line, fuel line, output line) | **runtime passed** | 16 raw iron + coal -> 16 iron ingots in the output chest (tick rate 150). Isolation lever locks the ore hopper: items stayed while locked, flowed after unlock. |
| B3 crafter (3 sugar cane -> 3 paper) | **runtime passed** | 6 cane, button on the crafter x2 -> 6 paper in the output chest |
| B3 blast furnace row | not wired, static model | |
| B4 rail depot (transit y=101, rail lane + ice lane, shops) | built, static checked | rail/boat/ice lanes not run; E-W lanes dead-end inside the hall, the lead connects outside |
| B5 backup machinery/supplies (chests with spare parts) | built, static checked | |
| Flying-machine test bay (F5) | built (bay, obsidian end stops, gallery); sample machine is a **labelled MODEL, untested** | 6 blocks (limit 12 respected) |
| Airship docking | **static model only** (roof mast + gangway, F1 cradle model); no vehicle exists | |
| F3, F4, F6-F10 furnishing | built, static checked | F6 benches are small real circuits but not tested |

## Test method
Fabric 1.21.11 server (`/tmp/fs_wildcards`, port 25576), litematic exported with `export_sparse.py`, forceloaded chunks, a mineflayer bot clicking levers/buttons (levers set by `setblock` do not propagate to attached-block torches, so real clicks were used). Driver: `live_test_driver.py`; results `live_test.log`. Several checks were re-run by hand against a fresh server after fixes.
Bugs found by the live test and fixed: `minecraft:chain` renamed `iron_chain` in 1.21.11; horizontal lava/water generator turned the lava source to obsidian (redesigned vertical); hoppers without a block entity in the region file never start ticking (all hoppers now ship a block entity); furnace-line lock block was not adjacent to the hopper.

## Limitations / requests for the lead
* Region-file load performs no block updates: everything ships in a consistent powered/unpowered state; if a machine is pasted by Litematica instead, flip each lever once.
* Pumpkin/melon/cane/bamboo harvest is automatic, collection is manual. Wheat flush needs manual replanting.
* B1 enable lines are not connected to B2/B3 (those have their own local isolation: furnace-line lever; sorter has none).
* No datapack functions were needed. Nothing was claimed for mob farms.
* Not tested: carrots/potatoes/beetroot, bamboo, F6 benches, rail/ice lanes, doors/beds, throughput, restart/unload, multiplayer.
