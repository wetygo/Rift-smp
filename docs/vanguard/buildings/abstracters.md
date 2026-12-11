# Abstracters (A.B.S.T.R.A.C.T.E.R.S.) - spec section 05

Fortified Minecraft PvP academy. Builder: `tools/riftbrek/vg_abstracters.py` (`PYTHONPATH=tools python3 -m riftbrek.vg_abstracters <outdir>`).
Outputs: `$SP/vg/abstracters/RIFTBREK_VG_ABSTRACTERS.litematic` + `.sites.json`, `datapack_functions/`, `arenas.json`, `camp_walk.log`, `audit_mechanics.log`, `live_server.log`, bot/test scripts.

## Coordinates
Canvas 320 x 384 x 320, origin (world) X 8320, Z 14432; footprint 256 x 256 = canvas x/z 32..287 (world X 8352..8607, Z 14464..14719). world = (8320 + x, y_local - 64, 14432 + z).
Entrance south, centre x 160 (world 8480), z 287 (world 14719). Stairwells A (x37,z270) and B (x278,z270) above ground, C (x37,z38) below.
Transit stubs (rail x=156 / ice x=164, y 101) reach all four canvas edges.

## Floor schedule (stand y local / world)
| Floor | stand | content |
|---|---|---|
| F10 | 258 / 194 | commander suite (office, bedroom, lounge, war table), hidden-door reserve vault, briefing room, officers mess, roof stairs (252,120) |
| F9 | 245 / 181 | barracks: 114 four-bed rooms (456 beds), mess hall, gym, commons |
| F8 | 232 / 168 | armory: 6 bays of chests with real items, grindstones/smithing, repair bay, armorer office |
| F7 | 219 / 155 | archery range: 12 lanes, real `target` blocks (bank = reset region 6), 3 firing lines, range office, classroom |
| F6 | 206 / 142 | mace arena (reset region 5, 48x48, 8-high step towers, hay landing bales), armory, lecture hall |
| F5 | 193 / 129 | crystal arena (reset region 4, 48x48, obsidian pillars, 29 marked pedestals), briefing, supply |
| F4 | 180 / 116 | general PvP arenas A,B (regions 2,3, 32x32), 12 duel pods, match control |
| F3 | 167 / 103 | obstacle course: 3 lanes (hurdles, platform hops at +3, 7-high wall with ladder, balance beam) |
| F2 | 154 / 90 | spectator stands: three tier rows on 4 sides of the atrium, purple-glass front wall, commentary booth, lounges, snack bar |
| F1 | 141 / 77 | main tournament arena (region 1, 64x64, under an open atrium to F2), reception/lighting hall, locker rooms, medical, referees, trophy hall, weapons check |
| roof | 271 / 207 | parapet, airship dock berth east (x288..312), mooring mast |
| B1 | 131 / 67 | arena reset control room (6 stations + reset-all), reset annex |
| B2 | 121 / 57 | kit distribution: 4 kit bays, staging |
| B3 | 111 / 47 | equipment storage racks (~100 chests), return conveyor |
| B4 | 101 / 37 | rail + ice terminal |
| B5 | 91 / 27 | six sealed backup vaults, maintenance workshop, arena engineers |

All sites are in `.sites.json` (every floor, room, station, door, kit chest/button, lever).

## Systems and status
Status words: not started / built / static checked / runtime passed / failed.

| system | status | evidence |
|---|---|---|
| Walk-ability F1..F10, B1..B5, roof dock, 147 sites | static checked | `camp_walk.py` PASS (`camp_walk.log`) |
| Mechanics audit | static checked | `audit_mechanics.py`: 0 findings |
| Arena reset (clone from B5 replica, 6 arenas) via datapack functions | **runtime passed** | live server, details below |
| B1 button + command-block reset station (6 + reset-all) | runtime passed (stations 1-6; reset-all button not pressed live) | live, below |
| Hidden piston door (F10) | runtime passed | lever on: plug blocks gone, pistons retracted; lever off: closed again; repeated twice |
| Redstone lighting (F1 reception hall, 3 rows x 29 lamps, lever under ceiling) | runtime passed | lamps at both ends lit with lever on, off with lever off |
| Kit distribution (B2 STANDARD bay) | runtime passed | button pressed: chest received 1 each of 9 kit items. ARCHER/MACE/CRYSTAL bays: same construction, **not pressed** (built, static checked) |
| Equipment return conveyor (B3) | runtime passed (flow) | items put in intake chest reached the end chest through 13 hoppers (~1 item per 8 ticks per hop). Full-chest back-up behaviour not tested. **No item sorting is built**: storage racks are hand-sorted, not automatic. |
| Rail + ice terminal (B4) | built, static checked | rails/ice laid; no minecart/boat run |
| Airship dock | built (static structure only) | no airship exists; it is a berth, deck, pylons, mast |
| End-crystal arena | built; crystals NOT present | crystals are entities: needs `arena/crystals_4` function (29 pedestals) |
| Archery targets | built; arrows not fired live | target blocks are real; reset region 6 covers them |

## Arena reset (the real core)
Six bounded regions (canvas coords, 9 layers: stand-1 .. stand+7), each with an exact replica in B5 (y 90..98) directly beneath the same x/z columns, in a walled vault:

| n | arena | floor | x | z | stand y | clone size |
|---|---|---|---|---|---|---|
| 1 | main tournament | F1 | 128..191 | 90..153 | 141 | 2 clones of 18432 |
| 2 | general A | F4 | 56..87 | 100..131 | 180 | 9216 |
| 3 | general B | F4 | 232..263 | 100..131 | 180 | 9216 |
| 4 | crystal | F5 | 56..103 | 150..197 | 193 | 20736 |
| 5 | mace | F6 | 216..263 | 150..197 | 206 | 20736 |
| 6 | archery target field | F7 | 112..159 | 44..59 | 219 | 6912 |

Backup vault door sites: `B5 vault <n> door`. Only the 9 layers are restored: walls/glass above stand+7 and outside the region are not.
Stations: `B1 reset station <n>` (stand) and button at world (8382+16*(n-1), 68, 14534) i.e. canvas (62+16(n-1), 132, 102); reset-all at canvas (158,132,102). Command in each command block (impulse, not auto):

    execute as @p[tag=abs_ref,distance=..12] run function riftbrek:arena/reset_<n>

Function files (generated, for the lead to add under `data/riftbrek/function/arena/`): `reset_1..6`, `backup_1..6` (arena -> vault refresh, admin), `reset_all`, `forceload` (arena columns must be loaded for clone; clone fails on unloaded chunks), `crystals_4`. Example (`reset_2`):

    execute unless entity @s[tag=abs_ref] run return fail
    execute if entity @a[x=8375,y=114,z=14531,dx=33,dy=12,dz=33] run return run tellraw @s {"text":"Arena 2 reset refused: players are inside the arena region","color":"red"}
    clone 8376 26 14532 8407 34 14563 8376 115 14532 replace
    tellraw @s {"text":"Arena 2 (General arena A) restored from backup","color":"green"}

(`reset_1` has two clone lines because 64x64x9 > 32768.) Permission: executor needs tag `abs_ref` (lead should grant it from the governance rank); the station only acts if a tagged player is within 12 blocks. Refuses while any player is in the region.

### Live test (Fabric 1.21.11, port 25573, `/tmp/fs_abstracters`, test datapack = the generated functions)
1. `execute if blocks <arena> <vault> all` for the 6 arenas: all "Test passed" (replicas identical).
2. Damage in every arena (air-fill 6x6x4 in the middle, TNT block, hole in the floor): all arenas "Test failed" (differ).
3. Untagged player pressed station 2: arena 2 unchanged. Tagged player inside arena 2 ran reset_2: refused, unchanged.
4. Tagged bot pressed the stone button of stations 1..6 in turn: each printed "Arena n restored from backup" and `if blocks` passed again for every arena.
Not tested: reset_all button, backup_n functions, behaviour with entities/items in the arena, restart/unload, TPS.

## Hidden piston door (F10)
Wall z=206..208 (3 thick), door column x=160 (world 8480), y 258..259 (world 194..195). Plug = 2 bookshelves at z=207; front niche (z=208) looks like a shelf alcove; vault behind (z<=206). Mechanism along +x in the middle layer: 2 sticky pistons facing west at x=162 (heads at x=161), powered through a block + dust at x=163/164, a wall torch at x=165 inverting the bookshelf at x=166 that a lever powers. Lever front: canvas (166,259,208) (a recess in the bookshelf face; **hidden only in the sense of being a lever in a one-cell shelf recess**, it is not invisible), lever back inside the vault (166,259,206). Closed by default; lever on = open. Standard 1x2 sticky-piston door technique, not a copy of any named design.

## Redstone lighting (F1 reception hall)
Hall x100..219, z262..283. Suspended ceiling at y 147 with redstone lamps every 4 blocks on rows z=266,272,278 (87 lamps), dust + repeaters (every 14) in a sealed plenum above, lever under the ceiling at (102,146,272). The hall also has floor-embedded sea lanterns so it is never dark. (Fixed during testing: repeater facing is the input side.)

## Kit distribution (B2)
Per bay: stone button -> block -> dust above 9 droppers (side-inserting into a hopper line, droppers do not feed hoppers above) -> 9 hoppers east -> kit chest. One press gives one of each of 9 items. Bay z = 70/84/98/112, button at canvas (x=68, y=123, z+1). Stock: 9 slots per dropper. Kits use plain items (shield without banner component: banner/faction shield needs a datapack `give` with components - request below).

## Requests for the lead
* Add the generated `arena/*` functions (+ `arena/forceload` on load or `forceload` the six columns) and give referees tag `abs_ref`.
* `arena/crystals_4` summons crystals on the 29 pedestals (after every reset_4 if desired).
* Optional: kit function giving faction shield (banner components) and fill B2 droppers periodically.

## Deviations / limitations
* Lights: framework sea lanterns alone leave floors dark, so every floor gets floor-embedded sea lanterns every 8 blocks (not formally measured with a light-level scan).
* F2 spectator stands overlook only the F1 arena (cut-out in the F1/F2 slab); arenas on F4-F7 are viewed from their own glass rings.
* The three obstacle-course lanes are unplayed; platform hops/ladders are static checked only.
* Vault interiors are reachable on foot only through maintenance doors (3 wide, open gaps) - not walk-audited inside.
* B4 rail/ice lines inside the building are unridden; E-W rails end at bumpers (no crossing with the N-S line).
* No sorter, no airship, no entities (crystals, armor stands).
* Creator credits: none used.
