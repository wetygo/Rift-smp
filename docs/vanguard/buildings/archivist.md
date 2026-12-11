# The Archivist (A.R.C.H.I.V.I.S.T.) - central records, credentials, storage and equipment

Generator: `tools/riftbrek/vg_archivist.py` (`PYTHONPATH=tools python3 -m riftbrek.vg_archivist <outdir>`).
Outputs in `$SP/vg/archivist/`: `RIFTBREK_VG_ARCHIVIST.litematic`, `.sites.json` (63 sites), `machines.json` (world coordinates of every tested machine), `nudge.txt`, `camp_walk.log`,
`audit_mechanics.log`, `run_full.log` (full live run), `live_test_F.log` (kit pad on the final build). Test drivers: `$SP/vg/live_test.py`, `live_test_F.py`, `click.js`, `keep.js`.
Credit: standard, well-known vanilla mechanics (hopper-filter sorter with the comparator signal-strength token method, hopper-fed furnace line, crafter block, sticky-piston door, lamp wall).
Inspired by the public Wildezz / Storage Tech lineage, **not a copy**: no schematic of either was available and none was used.

## Position
* Canvas 384 x 384(h) x 320, footprint 320 x 256, canvas origin world **X 7264, Z 14432**; world = canvas + (7264, -64, 14432). Footprint world X 7296..7615, Z 14464..14719.
* Entrance south, 14 wide (world X 7449..7462). Stairwells A (canvas 37,270), B (342,270) above ground, C (37,38) below (framework). Transit stubs at y 101 (= B4) on all four sides.

## Floor schedule (stand y local / world)
| floor | y | as built |
|---|---|---|
| F10 | 258 / 194 | Grand Archivist suite 120x70: office desk+lectern, bedroom, private library, leadership archive chests |
| F9 | 245 / 181 | credential administration: counters with 12 lecterns, 6 interview rooms, filing barrels |
| F8 | 232 / 168 | historical museum: 24 tinted-glass display cases on plinths, timeline carpets |
| F7 | 219 / 155 | 8 faction archive rooms (shelves, lectern, sign) |
| F6 | 206 / 142 | upper galleries: 160x120 atrium opening with iron-bar railing, bookshelf aisles, reading tables |
| F5 | 193 / 129 | reading halls: 5-wide bookshelf aisles, reading tables under the F6 opening (double-height feel) |
| F4 | 180 / 116 | valuables vault 60x40 with hidden 2x2 sticky-piston door, 4 rows of safe-deposit chests |
| F3 | 167 / 103 | kit distribution: dropper kit pad + 8 faction kit alcoves (empty display chests) |
| F2 | 154 / 90 | deposit terminals (3 barrels -> chute) + 12 manual retrieval lockers |
| F1 | 141 / 77 | grand reception: desks, benches, pillars, intake-tube casing, redstone-lamp wall |
| B1 | 131 / 67 | item sorter bank (canvas room x 56..112, z 95..108) |
| B2 | 121 / 57 | bulk storage (192 static chests) + shulker racks (static) |
| B3 | 111 / 47 | smelter bank (6 furnaces + 2 blast furnaces) + crafter cell |
| B4 | 101 / 37 | freight: E-W rail lane + ice lane, N-S spurs, platform, stubs |
| B5 | 91 / 27 | backup rows, overflow vault, maintenance signage |
All 63 sites (every floor, every key room, machine inputs/outputs) are reachable on foot.

## STORAGE OPERATIONS (measured results only)
Test setup: Fabric 1.21.11 server (own port 25575), region files exported from the litematic (`export_sparse.py ... 7264 14432`), `forceload add 7312 14512 7487 14703`, a bot player online,
items put in with `/item replace`, levers/button clicked by a real bot player (mineflayer `activateBlock`). Times are **game time** (`time query gametime`), polled about every 12 s.

**Inputs**
* Deposit barrels F2: world (7326|7328|7330, 90, 14532) over hoppers (y 89) flowing west into the chute head.
* Chute: 19 hoppers facing down at X 7324 Z 14532 from y 89 to y 71 (through the F1 intake-tube casing and the B1 roof) onto the bus head (7324, 70, 14532).
* Bus: hoppers facing east along Z 14532, y 70, X 7324..7369, then tail hoppers into the tail chest. Smelter input barrel (7324, 52, 14583). Crafter input barrel (7368, 50, 14583).

**Filters (B1, 10 cells, pitch 4)**: cobblestone, dirt, sand, oak_log, coal, iron_ingot, gold_ingot, diamond, redstone (token 63), ender_pearl (16-stack, token 15).
Cell = bus hopper -> filter hopper F (slot 0 token stack, slots 1-4 four wooden hoes as non-stackable fillers = comparator strength 14; one more target item = full = 15) -> output hopper O -> chest
(world y 67, X 7330 + 4i, Z 14532, opened from Z 14531). Comparator D1 reads F, 3 dust blocks (loss 3) into the side of D2 (subtract; rear = reference hopper R of 4 hoes = 12); D2 -> repeater (4 ticks) -> O:
14 = locked, 15 = unlocked, O takes one item then locks again (the repeater delay is needed so O can eject before it is locked again). Each F keeps its ~62 token items as stock (not in the counts below).
Only 16/64-stack item ids are filtered (no NBT/component matching); anything else goes to the tail chest.

**Outputs**: per-type chests above; tail ("unsorted/bulk") chest (7370, 68, 14532) = everything no filter took.

**Overflow protection / shutdown**: (1) automatic: comparator D3 reads the tail chest, side = comparator Cr reading reference hopper R2 (12): output when chest strength >= 13, repeater + dust line
(repeaters every 8) to a repeater facing the bus head = intake locked. (2) manual lever at (7324, 70, 14531) next to the bus head. No switch exists for the smelter, crafter, kit pad (not built).

**Restart recovery**: all state is in hopper/chest contents; no clocks. **Measured quirk**: a world written directly into region files gets no block updates - redstone state was stale and
hoppers did not run until re-placed. The generator writes `nudge.txt` (re-places every dust, torch, comparator, repeater and token-free hopper); a Litematica/`setblock` paste does not need it.
A restart of an already-running world was not tested.

### Results
| test | result (game time) |
|---|---|
| Sorter, mixed input of 167 items (cobblestone 70, iron 10, diamond 5, ender pearl 8, dirt 6, sand 20, coal 9, redstone 7, gold 4, oak log 11, stick 12, apple 5) | **PASS**: every filter chest holds exactly its own type and count (cobblestone 70, dirt 6, sand 20, oak_log 11, coal 9, iron 10, gold 4, diamond 5, redstone 7, ender_pearl 8); tail chest = stick 12 + apple 5 (the unlisted items); nothing misplaced, nothing lost |
| Sorter throughput | arrivals in chests: 22 (12 s), 53 (25 s), 79 (37 s), 92 (50 s), 135 (62 s), 161 (75 s), 167 (87 s) after feeding the barrel: all 167 in about 87 s, i.e. about 1.9 items/s end to end (12 s polling resolution, includes the chute latency); one hopper line, nothing faster claimed |
| Manual shutdown lever (clicked by a bot) | head hopper locked with lever on, unlocked after the second click: **PASS** |
| Overflow guard: tail chest filled with 27 stacks | D3 output 3, head hopper locked automatically; 10 sticks fed afterwards stayed at the head hopper for 40 s with the tail unchanged; after emptying the tail chest the intake unlocked and the 10 sticks arrived in the tail chest: **PASS** |
| Smelter, 12 cobblestone into the intake barrel | **PASS**: first stone after 25 s, 12 stone in the unit-1 output chest at 125 s (10 s per item = vanilla smelting time); first-fit: all 12 went through unit 1, units 2-8 idle, overflow chest empty |
| Blast furnace unit 7, 2 raw iron inserted directly | **PASS**: 2 iron ingots in its output chest after 14 s (fuel hopper path + output hopper path work) |
| Crafter, stone -> stone bricks (2x2, slots 2/5/6/7/8 disabled), hopper-fed, lever pulses | **PASS**: 4 bricks after pulse 1, 8 after pulse 2 into the output chest |
| Hidden 2x2 piston door (lever clicked by a bot) | **PASS**: starts closed (4 pistons extended, doorway blocked, torch lit); click -> all 4 retract, doorway open, torch off; second click -> closed again. (A first design had the lever's strong power reach the left pistons by quasi-connectivity and only half opened; fixed by moving the torch block two cells away and re-tested.) |
| Redstone lamp wall F1 (14 lamps, lever clicked) | **PASS**: first/middle/last lamp all lit on, all off after the second click (a 24-lamp first version did not light the far end: dust decay; shortened) |
| Kit pad (final build, button clicked) | **PASS**: one press = exactly 8 items, one of each (shield, iron sword/pickaxe/axe/shovel, cooked beef, torch, oak boat) in the tray chest; second press doubled it. First version used dispensers over hoppers: the hoppers sucked the dispensers empty and dispensers drop entities instead of inserting - replaced by droppers feeding a hopper line |
Note: all rows except the kit pad were run on the build immediately before the dropper change (identical otherwise); `camp_walk` and `audit_mechanics` were re-run on the final build.
Verification: `camp_walk` PASS (63/63 sites), `audit_mechanics` 0 findings.

## Systems status
| system | status |
|---|---|
| B1 hopper sorter bank, 10 types, tail chest, manual + automatic intake shutdown | runtime passed (counts above) |
| F2 deposit terminals + 19-hopper chute | runtime passed (part of the sorter run) |
| F2 retrieval | built (manual lockers only), not automatic |
| B3 smelter bank (6 furnace + 2 blast), fuel barrels | runtime passed (furnace unit 1 line, blast unit 7 furnace+output); units 2-6,8 static checked only |
| B3 crafter | runtime passed (one recipe) |
| F4 hidden 2x2 piston door | runtime passed (lever hidden in a niche, concealed not invisible) |
| F1 redstone-lamp wall | runtime passed |
| F3 kit pad | runtime passed (button); function-call trigger not built |
| B2 bulk chests, shulker racks | built / static checked; no shulker unloader (not built) |
| B4 rail/ice lanes | built / static checked, nothing driven |
| B5 backup/overflow chests | built / static checked |
| F5-F10 halls and rooms | built / static checked (walk test only) |

## Known gaps
* No automatic retrieval; no shulker unloader; smelter is first-fit and only smeltables may be fed (any item fits a furnace input slot and would block a unit); no whole-installation shutdown.
* Throughput measured only for the sorter (about 1.9 items/s, one input line); no multi-user, chunk-unload or restart tests; MSPT not measured.
* Piston door shows piston bodies in the wall plane (not seamless); B4 N-S lanes stop 40 blocks short of the E-W lane; no trains/boats tested.
* F5/F6/F7/F8/F9/F10 furnishing is functional placeholders (shelves, lecterns, desks, display cases), not decorated to the detail of the machine rooms.

## Requests for the lead
* Optional datapack function `riftbrek:vanguard/archivist/kit_pulse` (setblock a redstone block at world (7363, 106, 14553) side and remove it 2 ticks later) to drive the kit pad by command; not built, not tested.
* Faction kit contents come from the datapack; the pad holds generic sample items.
* Keep the sorter/smelter chunks loaded (hoppers do not run in unloaded chunks).

## How to test
`camp_walk.py` / `audit_mechanics.py` on the litematic; `export_sparse.py <lit> <out> 7264 14432`; start a server on the regions; `forceload add 7312 14512 7487 14703`; run `nudge.txt`; keep a player online; run `$SP/vg/live_test.py`.
