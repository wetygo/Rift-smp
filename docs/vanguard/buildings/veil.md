# Veil (V.E.I.L.) - worker report

Build: `PYTHONPATH=tools python3 -m riftbrek.vg_veil <outdir>` (also writes `<outdir>/door_open/` with the hidden door retracted). Outputs: `$SP/vg/veil/RIFTBREK_VG_VEIL.litematic`, `.sites.json`, `veil_coords.json`, `camp_walk.log`, `audit_mechanics.log`, `live_tests.txt`, `live_server.log`.
Canvas 256 x 384 x 256 (footprint 192 x 192, x 32..223 / z 32..223 local). World origin of the canvas: X 8352, Z 14976. World y = local y - 64.
Anonymous by design: no real identities anywhere; every book is a sample signed "Anonymous"; doors never read books (the datapack checks tags and scores).

## Floor schedule (stand y local / world)
| Level | stand | world y | content |
|---|---|---|---|
| F1 | 141 | 77 | surface pavilion, NW restricted wing with veil-tier command door, HIDDEN piston entrance (x 46, z 37), SE emergency closet |
| B1 | 132 | 68 | identity verification: 6 anonymous-book lecterns, 6 booths, book issue desk (button -> `book/issue`) |
| B2 | 123 | 59 | invisibility stations (6 pads), locker bay (16 chests), no armor stands |
| B3 | 114 | 50 | anonymous meeting chamber (round table, 16 seats), redstone lighting strips, robing room |
| B4 | 105 | 41 | anonymous quarters: 24 cells (2 cell blocks of 2 rows x 6), bed + chest each |
| B5 | 96 | 32 | additional accommodation: 16 cells + dormitory |
| B6 | 87 | 23 | director's private office behind a leader-tier command door |
| B7 | 78 | 14 | potion brewery |
| B8 | 69 | 5 | automatic kit distribution (4 pads) |
| B9 | 60 | -4 | automatic storage (4-item hopper sorter) + barrel wall |
| B10 | 51 | -13 | classified archive (shelf aisles) |
| B11 | 42 | -22 | restricted credential records, leader-tier door |
| B12 | 33 | -31 | private railway terminal + 1:1 rail ramp up to the shared network (y 101) |
| B13 | 24 | -40 | ice-boat terminal, blue-ice lane, royal-tier door + tunnel to the north canvas edge, pedestrian stair to y 101 |
| B14 | 15 | -49 | backup facilities, emergency lighting, emergency corridor + ladder to F1 |
Every level: stair C (framework stairwell, NW corner, x 36..42 / z 38..47) lobby -> corridor -> antechamber -> GATE (veil-tier `security_door`, 6 wide, wall plane z = 41, x 58..63) -> inner hall H (z 42..47) -> rooms south (openings in wall z = 48). Levels fit: B14 stand 15 with the framework floor slab at 14 and the new solid base below; ceiling slab at stand+8; nothing leaves y 0..383.
The gate has an inside button (57, y+1, 42) that opens door leaf 1 without any permission (exit). Note: it overrides lockdown by design (emergency exit).

## Systems and status
| System | status |
|---|---|
| Hidden piston door F1 (flush 1x2, sticky pistons, torch inverter, outer camouflaged lever in the bookshelf row at (47,141,41), inner lever (45,141,41)) | runtime passed (opened/closed with bot clicks, bot walked through) |
| Command-controlled security doors (`riftbrek:door/veil_w6`, `leader_w6`, `royal_w6`) | veil_w6 runtime passed (8 cases incl. revoked, clearance, lockdown); leader_w6 (B6, B11), royal_w6 (B13) and the F1 wing door: static checked, same function family, not live tested |
| Redstone lighting B3 (floor lamps + dust + repeaters, 2 levers) | runtime passed |
| Invisibility pads B2 (inline command block, effect 60 s; armor/held-item warning command blocks) | effect runtime passed; armor/held warnings built, not tested. Vanilla invisibility does not hide armor or held items (signs say so) |
| Kit pads B8 (`riftbrek:kit/pad_veil`) | runtime passed |
| Book issue desk B1 (`riftbrek:book/issue`) | built, not tested (needs a registered player) |
| Automatic storage sorter B9 | runtime passed with 4 item types + overflow (see below) |
| Potion brewery B7 (8 brewing stands, chest->hopper feed, 4 sealed water cauldrons) | hopper feed runtime passed; brewing itself untested; fuel chests empty (no blaze powder placed) |
| Rail ramp B12 -> y 101 | runtime passed (minecart rode the full ramp into the shared stub) |
| Pedestrian stair B13 (y 24) -> y 101 | static checked only (walk audit) |
| Ice-boat B13 | blue ice lane built, no boat lift: GAP, boats cannot reach y 101 (a bubble-column lift is not built) |
| Royal connection | tunnel from the B13 royal door to the canvas north edge at y 24; lead must link it |
| Emergency exit ladder B14 -> F1 closet (iron door, button inside only) | static checked (audit counts the door passable); not climbed live |
| Archive, records, quarters, accommodation, meeting chamber furniture | built, static checked (decorative / furnishing, no machines) |

### Sorter (own standard design, generic comparator + torch technique, not a copy of any creator's build)
Per module: line hopper above filter hopper F (primed 18 target + 4 unstackable fillers, faces an empty cell so it never outputs), comparator (compare mode, side reference 13) reads F, torch inverter and dust lock the output hopper O below F; a 19th target unlocks O which pulls it into the chest. Test: input 35 oak, 30 cobble, 25 iron, 25 redstone, 10 sand -> chests 34/29/26/26, sand in the overflow chest, fillers never moved. Observed drift: filter hoppers ended at 18/18/16/16 (surplus accounting off by 1-2 per module, one item in transit); not measured long-term, no throughput claimed. Shutdown: lever at (99, 62, 60) locks the input hopper.

## How to test
Server: copy the exported `region/` into a flat world at origin (8352, 14976), forceload, keep a player online (the server pauses when empty). Toggle the F1 lever by right-click (setblock does not update the torch). Door tags: `tag <p> add rb_veil`, `scoreboard players set <p> rb_cred 1`, `rb_clear 2`.

## Verification
* `camp_walk` PASS for both litematics (door closed: underground reached through the emergency closet iron door, which the audit counts as open; door-open variant: through the hidden entrance). Sites include `hidden entrance`, `vestibule`, every level, key rooms, `transit stub south`. Logs: camp_walk.log.
* `audit_mechanics`: 0 findings.

## Transit
Stubs at y 101 on all four sides (`transit_stubs`). South stubs connect: rail lane x 124 gets the 68-step 1:1 ascending powered-rail ramp (z 152..219) from B12; ice lane x 132 gets a 77-step pedestrian stair (x 131..133, z 143..219) from B13. North/east/west stubs are dead ends for the lead to link.

## Limitations / requests for the lead
* No dedicated invisibility function exists (the effect is applied in `tick.mcfunction`); request `riftbrek:veil/pad_invis`. The pads currently use an inline vanilla command.
* Leader/royal door functions only width 6 used. The inside exit button defeats lockdown on the gate (intended for emergencies).
* Sorter drift and unmeasured throughput; ice-boat vertical gap; stair/ladder climbs not live-walked (only statically); F1 pavilion is sparsely furnished; the unused interior is solid fill.
* Server world used: flat with the exported region only; the startup of other workers' servers caused one OOM kill during testing (no effect on results).
