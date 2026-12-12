# The Biggest Birds (B.I.R.D.S.) - Vanguard HQ, spec section 03

Leader: Queen wetygo.wav. Generator `tools/riftbrek/vg_birds.py` (`PYTHONPATH=tools python3 -m riftbrek.vg_birds <outdir>`), outputs in `$SP/vg/birds/` (`RIFTBREK_VG_BIRDS.litematic`, `.sites.json`, `camp_walk.log`, `audit_mechanics.log`, `*_live*.log`).

## Coordinates
* Canvas 288 x 384 x 288, origin world (X 7824, Z 13936), footprint 224 x 224 (canvas 32..255), cell centre (7968, 14080). Local y = world y + 64.
* Entrance: south side, x 7968, z about 14192. Stand y: Fk = 141 + 13(k-1) local (world 77 + 13(k-1)); Bk = 141 - 10k local (B4 = 101 local = 37 world = transit level).
* **Skybridge end (F11):** flat glass gallery 7 wide (world x 7965..7971), floor y 270 local, **stand y 271 local = world 207**, reaches the canvas south edge at **world (7968, 207, 14223)**; the lead's connector (`vg_connect.skybridge`) continues from z 14224 and does the 13-step descent to Castle F10 (stand 258 local = world 194). Built exactly to that contract.
* Rooftop airship dock: roof stand y 284 local (world 220), platform canvas x 60..228, z 60..150, mast + sign at (132, 125). Roof stair: well at canvas (190, 118) from F11.

## Floors (all walk-checked from the causeway)
| Floor | Function built | Notes |
|---|---|---|
| F1 | reception hall, great-bird monument, reception desks, entrance checkpoint (security_door tier birds, w6, command block), office wings | |
| F2 | ceremonial hall: bench blocks, aisle, dais, lectern, columns | |
| F3 | member accommodation: bedroom pods (bed, chest, lectern), common dining hall | ~130 bedrooms |
| F4 | royal guard quarters: bunk pods, mess (furnaces/smokers), target drill wall | |
| F5 | equipment vault (locker pods, racks) + kit tray (see systems) | |
| F6 | administration: office pods, records hall (bookshelf stacks) | |
| F7 | seven embassies (unstables, abstracters, veil, archivist, wildcards, half-bloods, nexus) with lectern, seating, banner, sign; consular offices | |
| F8 | diplomatic hall (conference table, lecterns), treaty room with five vault chests | |
| F9 | government chamber: tiered semicircular seating, podium, concealed redstone lighting | |
| F10 | executive offices, boardroom | |
| F11 | Queen's floor: royal lounge, office, bedroom suite, vault behind hidden bookcase door, iron-door gates on both stair lobbies, royal security door (tier royal) before the skybridge, roof stair | |
| B1 | credential verification hall, desks, security door (tier birds), maintenance locker bays | |
| B2 | automatic sorter core + archive pods | |
| B3 | bulk storage aisles (barrels, chests), shulker bench | MODEL only |
| B4 | rail + ice-boat station at y 101: N-S rail lane (powered rail every 3rd) through the concourse, blue-ice lane, platform island, E/W lane stubs | |
| B5 | royal tunnel junction hall + four 5x5 tunnels to the canvas edges (south one = to the Castle), locker pods | |

Spec dimensions kept (224 x 224, 11 + 5). Stairs: framework wells A/B (above ground), C (below), reached from the F1 lobby.

## Systems status
| System | Status | Evidence |
|---|---|---|
| Automatic storage / sorter core (B2) | **runtime passed** | see below |
| Kit distribution (F5 tray) | **runtime passed** (tray); datapack pad `kit/pad_birds` | button click -> tray chest holds 1 of each of 9 items |
| Hidden piston door (F11 vault) | **runtime passed** | |
| Redstone lighting (F9) | **runtime passed** | |
| Railway + ice-boat station (B4) | built, static checked (camp_walk, audit); no minecart/boat ride run | |
| Airship docking | built (static dock platform, sign, mast); the working blimp is the lead's | |
| Private royal skybridge | built, walk-checked to the canvas edge; join with lead's connector not runtime tested | |
| Royal tunnels B5 | built, static checked | |
| B3 bulk/shulker storage | model - untested, not automated | |
| Security doors (F1, B1, F11) | built; need the datapack (functions `door/birds_w6`, `door/royal_w6` exist); not runtime tested | |

### Sorter (B2) - own standard design, not a copy
Canvas x 114..164, z 136..140, y 121..124 (world x 7938..7988, z 14072..14076, y 57..60). Intake chest above the first hopper at world (7939, 60, 14074); an 8-lane hopper row flows east; overflow chest at (7988, 59, 14074). Lane i (cobblestone, dirt, sand, iron ingot, redstone, coal, oak log, wheat seeds) has a filter hopper F (filter item + 4 wooden hoes as blockers, facing a wall), a hopper D beneath it that pulls surplus into the lane chest, and a lock built from comparators + repeaters + dust so D only runs while F holds 19 or more. Consequence: **each lane keeps 18 items as its filter buffer**. A lever at the west end (world (7939, 59, 14076)) shuts the line (locks the intake hopper). Overflow protection: unmatched items go to the overflow chest; if that is full the row backs up and stops, nothing is destroyed.
Live test (Fabric 1.21.11, port 25571): 104 cobblestone, 30 dirt, 5 sand, 25 redstone, 64 coal, 40 iron ingot, 3 diamond put in the intake. Result: cobblestone lane chest 86 (104 - 18 buffer), dirt 12, redstone 7, coal 46, iron 22 (still draining, 21 left in intake at that moment), sand 5 stayed buffered (below 19), diamonds in overflow; every lane filter hopper kept 18 of its item and its blockers. An earlier version used a torch inverter; it burnt out at high item rates and drained the filter, so it was replaced by comparators (found by test). No throughput is claimed (hopper limit 2.5 items/s). Not tested: arbitrary component items, shulkers, power loss/restart, full lane chests (a full lane chest makes D jam, surplus then clogs that lane's buffer and items pass to overflow - not tested). Note: after loading from exported region files the first hopper needed a block update to start ("setblock" re-place of the first hopper); litematic placement updates blocks normally.

### Kit tray (F5)
World (7948..7957, 129..131, 14052..14054): nine **droppers** (one item type each: purple shield, iron armor x4, sword, bow, arrows, steak) feed a hopper row into a tray chest; stone button at world (7948, 130, 14053) drives a dust bus over the droppers. (Dispensers do not insert into hoppers - first test dropped items on the floor, fixed.) Live: a bot clicked the button, tray chest held exactly 1 of each of the 9 items. Droppers hold 9 kits each. Faction-banner shield uses base_color purple only (no banner patterns). The permission-checked path is the repeating command block under the gold plate (world ~ (7961, 128, 14056)) calling existing `riftbrek:kit/pad_birds`; not runtime tested here.

### Hidden piston door (F11 vault)
World: bookcase doors (8022, 207..208, 14040); sticky pistons (8020, 207..208, 14040); torch (8019, 207, 14040); outside lever (8018, 207, 14041) behind an open spruce trapdoor flap at (8018, 207, 14042); inside lever (8018, 207, 14039). Closed = pistons extended (powered by torch). Live (bot clicks, real interaction): flap + lever opened the 1x2 door (bookshelves pulled to x-1, torch out), lever again closed it, inside lever opened it. Limits: the opening is a 3-layer wall with a visible 1-cell bookcase alcove; decorative pistons are camouflage only; lever is concealed by a flap, not secure; no entity-in-doorway test.

### Redstone lighting (F9)
Two walls (hall x 112 and 176): lamps at y+2 in the inner wall layer, dust at y+3 in the outer layer, repeater every 13th cell, levers at world (7937, 184, 14110) and (7999, 184, 14110). Live: west lever on -> lamps at near, mid and far (60 blocks) lit; off -> far lamp unlit; east lever on -> east far lamp lit.

## Verification
* `camp_walk.py`: **PASS** (all F1-F11, B1-B5, embassies, kit, lighting levers, dock, roof stair, skybridge end, royal tunnel end). The hidden vault interior is intentionally not in the sites (closed door).
* `audit_mechanics.py`: 0 findings.
* Not done: lighting/spawn audit by game; stairs on the real server by a walking bot (statically checked only); rail/boat ride; performance (TPS) measurement beyond the test server.

## Requests to the lead
* No new datapack functions needed (uses `door/birds_w6`, `door/royal_w6`, `kit/pad_birds`). Faction banner shield patterns would need a datapack/loot function.
* Join check: Birds F11 end (world 7968, 207, 14223) vs `vg_connect.skybridge` start at z 14224 (same 7-wide section, glass wall x +-4).
* B4 E/W lane stubs end at the building wall inside the arms; the N-S lane runs through the concourse; the lead's network joins at the canvas edges at y 101.

## Credits
Generic techniques only (hopper-filter sorting, sticky-piston door, dust-line lighting); inspired by public redstone knowledge, not a copy of Wildezz or Storage Tech designs. No creator-themed rooms in this building.
