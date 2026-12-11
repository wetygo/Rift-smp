# The Unstables (U.N.S.T.A.B.L.E.S.) - building report

Script: `tools/riftbrek/vg_unstables.py` (`PYTHONPATH=tools python3 -m riftbrek.vg_unstables <outdir>`). Outputs: `$SP/vg/unstables/` (litematic, sites.json, info.json with machine coordinates, camp_walk.log, audit_mechanics.log, live_bot.log, bot.js, t.sh).

## Coordinates
Canvas 288 x 384 x 288, footprint 224 x 224 (spec size kept), canvas origin world (8336, 13936); world = canvas + origin in x/z, local y - 64 in y. Footprint interior canvas x/z 35..252. Entrance: south, centre (canvas x 137..150). Stair wells A (SW) and B (SE) go F1-F10; well C (NW corner, canvas x 36..42, z 38..49, entry z 37) goes F1-B5.
No airship dock (per spec). Transit stubs at y 101 on the west and south sides only (the sides that face Birds and Abstracters; north/east face the perimeter).

## Floor schedule (stand y local / world)
| Floor | stand | content |
|---|---|---|
| F1 | 141 / 77 | reception desks + lounge, 89x58 meeting hall (table, chairs, lectern), hidden piston door + closet, lamp lighting circuit |
| F2 | 154 / 90 | three puzzle/escape suites (puzzle room, iron door, reward room with chest) |
| F3 | 167 / 103 | experimental redstone lab: 3 mechanisms |
| F4 | 180 / 116 | mechanics lab: signal-decay, piston push-limit, quasi-connectivity demos, hopper bench |
| F5 | 193 / 129 | creator kit vault (40 chests with items) + dispenser kit pad |
| F6 | 206 / 142 | Unstable SMP museum, 6 exhibit halls (generic exhibits, no real history claimed) |
| F7 | 219 / 155 | 28 creator rooms (4 rows x 7; corridors z65 / z126; east connector strip) |
| F8 | 232 / 168 | Wemmbu, FlameFrags (100x90 rooms, 3 themes each) |
| F9 | 245 / 181 | ParrotX2, SpokeIsHere (same) |
| F10 | 258 / 194 | leader suite + observation deck (south glass facade) |
| B1 | 131 | machine testing: 4 test bays (static benches) |
| B2 | 121 | automatic storage: 8-type hopper-filter sorter + unsorted tail chest + bulk barrel vault (static) |
| B3 | 111 | equipment distribution: dispenser kit bank with supply chests/hoppers |
| B4 | 101 | rail + ice terminal (transit level) |
| B5 | 91 | research archive (bookshelf stacks, chests) |

All 32 creator rooms are real furnished rooms (walls, ceiling, lamps, doorway + sign "inspired by public work; not canon", themed redstone/tech decor, bed, desk, chest). Themes are generic (circuit board, piston garden, farm, note blocks, lamp board with levers, chest wall, rail loop, brewing, smithing, library, dispenser range). Rooms are "inspired by <name>'s public work, not canonical gear or builds". Creator credits: ParrotX2, SpokeIsHere, Wemmbu, FlameFrags, Wifies, TheobaldTheBird, ManePear, JumperWho, Kenadian, Horace Altman, ClownPierce, Boosfer, Ashswagg, Eggchan, Jaden_MAN, RainaDrop, MinuteTech, PrinceZam, FerreMC, LettuceK, JamatoP, Mapicc, Lomedy, Derapchu, Deputy Ace, Marlowww, Fantst, Dol9hin, Rekrap2, Reddoons, 4CVIT, Leow0ok. Room decor circuits (lamp board, circuit board) are placed but their function was NOT tested.

## Machines and status
Status vocabulary: not started / built / static checked / runtime passed / failed. Live tests: Fabric 1.21.11 server, port 25572, mineflayer bot clicks for levers/buttons (real interaction); items set with `/item replace`; console `data get` / `execute if block` for results. The server was heavily lagged (shared machine), so timings are approximate.

| System | Status | Evidence / notes |
|---|---|---|
| Hidden 2x2 sticky-piston door (F1 meeting hall, canvas x120 z139) | **runtime passed** | lever click: door cells became air (concrete pulled into head cells), second click closed it. Generic flush-door technique (as in vg_wildcards). Lever sits in a bookshelf hole (hidden in plain sight; pistons are not texture-hidden). Gap: no inner exit lever in the closet. |
| Redstone-lamp lighting circuit (F1 hall south wall) | **runtime passed** | lever on -> lamps at both ends lit (repeater at mid), off -> out. The hall is also lit by floor lanterns, so the circuit is extra light, not the only light |
| Puzzle A: 3 levers all on -> iron door | **runtime passed** | opens only with all 3, from a fresh world |
| Puzzle B: 2 pressure plates (2 players) | **runtime passed** | two bots on the plates: open; one: closed |
| Puzzle C: 4-lever code (L1 on, L2 off, L3 on, L4 off) | **runtime passed** | solution opens, an extra lever closes it, fresh world |
| Lab 1 chest monitor (barrel>hopper>chest>comparator>lamp) | runtime passed | lamp on with items, off when emptied |
| Lab 2 observer toggle counter (lever>observer>dropper) | runtime passed | 3 flips = 3 items |
| Lab 3 observer pulse extender (observer>repeater delay 4) | runtime passed | lamp via observer ~0.3 s vs via repeater ~0.6 s (about 2x; wall-clock under lag, not tick-exact) |
| F4 signal decay (15 dust / 16 dust / 16 + repeater) | runtime passed | lamps ON / OFF / ON as expected |
| F4 piston push limit (12 vs 13 blocks) | runtime passed | 12-block row moved, 13-block piston did not extend |
| F4 quasi-connectivity (lever > dust diagonal above piston) | runtime passed | piston extended |
| F4 hopper rate bench | built | not measured, no throughput claimed |
| F5 kit pad (dispensers > hopper row > tray chest) | partly passed | button fires all 8 dispensers. 1st press: all 8 items dropped on the floor; 2nd press: 7 of 8 reached the tray chest, 1 dropped. Cause not found (hopper acceptance under lag). Not reliable. |
| B3 kit bank with supply hoppers | partly passed | dispenser fired, items reached tray; supply hopper refill was only seen starting (63/64), not confirmed complete |
| Datapack trigger cell for kit banks | built / untested | place a `redstone_block` at the kit bank's trigger cell (see info.json `kit pad F5.trigger`, `kit B3.trigger`) for 2 ticks. No function written by this worker |
| B2 hopper-filter sorter (reused vg_archivist sorter bank, 8 types) | **built; runtime weak** | 20 cobblestone + 20 dirt + 10 sand + 5 diamond + 10 gravel fed at 2.5 items/s: only 1 cobblestone reached its filter chest, the rest passed to the unsorted tail chest (nothing lost, but not sorted). Slow feed to the cobblestone lane then sorted nothing more (filter hopper drifted to 62 tokens and locked its output). NOT claimed working. Overflow guard / shutdown lever built, untested |
| B2 bulk vault (60 barrels) | built | static model |
| B4 rail: minecart on the west line | **runtime passed** | cart pushed east along 66 blocks of powered rail to the buffer stop |
| B4 ice lane + boat dispenser | built | dispenser drops a boat ITEM (vanilla dispensers only place boats on water); ice lane not boat-tested |
| B4 stubs to canvas edge (west, south) | static checked | built by `transit_stubs`; lead's connectors must meet them; native terminal is at the shared level 101 |
| B1 test bays, B5 archive, F6 museum, F7-F10 | built | furnishing only |

Not built / not done: a second hidden door; a tested piston flip-flop or item elevator; airship dock (not required); automatic reset or throughput measurements; creator-room redstone decor tests.

## Static checks
- `camp_walk.py`: **PASS**, 127 sites OK (all floors, 32 creator rooms, stair wells A/B/C, puzzle/reward rooms, kit banks, transit platforms). Log: `camp_walk.log`.
- `audit_mechanics.py`: 0 findings. Log: `audit_mechanics.log`.
- Lighting: sea lanterns in the floor on a 7 x 7 grid plus a flood-fill check that adds lanterns anywhere more than 8 steps from a light; the script reports 0 dark cells per level. Ceiling lamps in rooms. Not verified in-game by light-level probes.

## How to test
Export: `python3 -I tools/export_sparse.py <litematic> <dir> 8336 13936`, copy `region/*.mca` into a flat world, `forceload add 8352 13952 8575 14175`. Coordinates of every machine are in `unstables.info.json` (canvas coordinates; add origin, y - 64).

## Limitations / requests for the lead
- Datapack: optional function to place/remove a redstone block at the kit trigger cells (none exists yet).
- Building transit stubs end at the canvas edge; B4 lines are separate west and south stubs with buffers (no crossing).
- Closet of the hidden door has no inner exit lever.
- The sorter should be reworked or documented as a model before the master test report calls storage "working".
- Server was OOM-killed once and restarted; results above are from the final build of the script.
