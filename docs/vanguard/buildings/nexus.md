# The Nexus (spec section 11) - N.E.X.U.S.

Code `tools/riftbrek/vg_nexus.py` (`PYTHONPATH=tools python3 -m riftbrek.vg_nexus <outdir>`), framework `vg_common.py`. Outputs in `$SP/vg/nexus/`: `RIFTBREK_VG_NEXUS.litematic`, `.sites.json`, `nexus_coords.json` (machine coordinates), `walk.log`, `audit.log`, `live_tests.txt`, `live_server.log`, `live_bot.log`.

World: canvas origin X 7808, Z 14944 (320 x 320); footprint 256 x 256 = X 7840..8095, Z 14976..15231; entrance south (x 7968). Local y = world y + 64. Floor schedule (stand y world): F1 77, F2 90, F3 103, F4 116, F5 129, F6 142, F7 155, F8 168, F9 181, F10 194, roof deck 207 (top slab 206). B1 67, B2 57, B3 47, B4 37, B5 27, B6 17, B7 7, B8 -3, B9 -13, B10 -23. Stairwells A (NW... x 38, z 268) and B (x 279) above ground, C (x 38, z 38) from B10 to F1 (framework).

Verification: `camp_walk.py` **PASS** (every F/B floor, key room, stair exit, roof, gantry, elytra pad, 4 service tunnels, 4 stub ends); `audit_mechanics.py` **0 findings**; live tests below on a real Fabric 1.21.11 server (port 25578).

## Departments (all eight have a labelled area)
01 Nexus: F2 central command + B5 monitoring + B6 datapack admin. 02 Celestials: F8 observatory, End vault, floating decks. 03 Eclipse: F7 coordination (8 liaison offices incl. Veil and Castle). 04 Wayfarers: F5. 05 Syndicate: F4. 06 Sentinels: F3. 07 Aether: roof terminal (hangar, gantry, elytra pads, landing pad) + air-traffic desk F1. 08 Architects: F6. F1 has a directory kiosk per department; F9 has the Council chamber and the 8 director offices.

## Floors
| level | content | status |
|---|---|---|
| F1 | reception desk, 8 department kiosks, Aether desk, two local tram platforms (rails), two ice-boat docks (blue ice lanes), 6-wide grand stair to B1, kit pad | built; walk-checked; kit pad + grand stair **runtime passed**; tram rails and ice docks static (boats/carts not placed) |
| F2 | command: 6 rooms, 8-channel monitoring wall (probe chest -> comparator -> 15-lamp meter) | built; wall logic is the same tested as B5, **channels are probe chests, not real machines** |
| F3 | Sentinels: visitor mgmt, credential verification, armory, emergency response, holding cell, security zone with two command-controlled credential doors, emergency console (lockdown/alarm buttons), lockdown lamp | doors + lamp **runtime passed**; console buttons built, not pressed |
| F4 | Syndicate: bank hall (tellers), vault behind a `door/leader_w6` door, treasury, 12 market stalls | built; vault door not live-tested (same function family as the tested tiers) |
| F5 | Wayfarers: cartography, expedition prep, navigation (lodestones), map wall (decorative pixel map) | built, static |
| F6 | Architects: 2 studios, schematic library, city planning, megabuild room, capital scale model (decorative) | built, static |
| F7 | Eclipse: 8 liaison offices, 12-seat coordination table, project boards | built, static |
| F8 | Celestials: tinted-glass observatory dome with telescope model, star floor, 6 rooms, 4 floating decks (end-stone cones) on bridges through the wall with elytra markers | built, walk-checked (decks reachable); decks are structures, not mechanisms |
| F9 | Council chamber (8 seats), 8 director offices, lamp cove with lever | lighting circuit **runtime passed** |
| F10 | director suite, office, private suite (beds), lounge, hidden piston-door study, elytra balcony, roof stair | hidden door **runtime passed** |
| roof | Aether terminal: hangar 110x60 (open face), Airlander-10 docking gantry (stair + 41-long arm + clamp ring), elytra platform, hay landing pad | built, **static model**; the working blimp is the lead's |
| B1 | central railway terminal: main line x156 (z93..210), 2 platforms, 6 rooms | built; line used by the cart test |
| B2 | ice-boat terminal: blue-ice lane x163..165, 2 docks, 6 rooms | built, static |
| B3 | freight: 10 loading bays (hopper+chest), siding, racks | built, **model - untested** |
| B4 | network level y101: stubs, powered-rail ramp + stair to B1, sorter, bulk storage + shulker bank (model) | ramp/stair/sorter **runtime passed**; storage hall model |
| B5 | monitoring: 8-channel status board (ch 8 fed by the sorter riser) | **runtime passed** |
| B6 | datapack admin: 4 command-block buttons on existing functions (`admin/board_refresh`, `admin/lockdown_on/off`, `alarm/reset`), lecterns + signs documenting function families | built; buttons not pressed |
| B7 | backup controls: isolation line with lock lever, emergency lamp bank with lever, 4 model levers (labelled "not wired") | isolation + lamps **runtime passed** |
| B8 | service-tunnel hub + tunnels to the canvas edges N/W/E/S at y61 | built; stubs only (lead connects) |
| B9 | reserve infrastructure stock (rails, hoppers, redstone, pistons) | built, static |
| B10 | emergency shelter: bunks, food/water chests, sealed cisterns, exit sign to stair C | built, static |

## Machines and tests (live, Fabric 1.21.11, bot clicks levers / steps on plates)
| system | status | evidence |
|---|---|---|
| Hidden piston door F10 (2x2 flush, sticky pistons x4, torch inverter, lever behind 2-thick bookshelf wall; shipped closed) | **runtime passed** | lever -> 4 door cells air, pistons retracted, bot walked in; lever again -> closed. Tech: generic piston door, inspired by public designs, not a copy |
| Redstone lighting circuit F9 (84 lamps, dust on lamps, repeater every 12) | **runtime passed** | lever on: 5 sampled lamps incl. past 3 repeaters lit; off: all dark. Fixed during test: repeater/comparator `facing` is the INPUT side |
| Credential doors F3 (existing `door/public_w6`, `door/member_w6`) | **runtime passed** | no credential -> bars; cred 1 + clear 1 opens public only; clear 2 opens member; removing cred closes |
| Lockdown lamp (`monitor/lockdown_lamp`) | **runtime passed** | rb_lock 1 -> redstone block + 5 lamps; 0 -> off |
| Kit pad F1 (plate on block, 4 dispensers) | **runtime passed** | bot got bread, pickaxe, boat, torch. Demo items only |
| B4 sorter (8 hopper bins with 4 non-stackable fillers + target, main line, overflow riser to B5) | **runtime passed** | 192 mixed items: every target went to its bin (bins +63/+20/+20/+10/+10/+10/+10/+5), overflow = 9 cobble (bin full) + 30 dirt + 5 emerald; input empty. Own layout of the generic hopper-filter idea; capacity 64 per bin; throughput not measured; needs a player within simulation distance |
| B5 status board ch 8 | **runtime passed** | 3/16/27 stacks in overflow chest -> 2/9/14 lamps; empty -> 0 |
| B7 isolation lock + emergency lamps | **runtime passed** | locked: nothing moves; unlocked: items flow |
| Transit lift B4(101) -> B1(131) | **runtime passed** | minecart rode 30-block 1:1 powered ramp (every 2nd rail powered) and coasted to local z176; bot walked the 30-step stair and the F1->B1 grand stair |
| F2 monitoring wall | built; probes only | |
| B3 freight, B2/F1 ice docks, F1 tram, B9/B10, models | not tested | |

## Transit gap (documented)
Only the **north** rail stub is connected to the lift (rail lane x156 -> ramp -> B1). East/west/south stubs end at the inner wall of B4. **Ice boats cannot be lifted**: the network ice lane is y101; B2 (y121) and F1 docks are separate lanes, no boat lift built; pedestrians change level by stairs. Third-party tunnel end signs mark the stubs.

## Datapack / command requests for the lead
- `riftbrek:door/nexus[_w6|_w12]` tier and `riftbrek:kit/nexus` + `kit/pad_nexus` (no Nexus kit function exists; the pad uses demo items). The pad should power the block under the plate cell (setblock redstone block for 2 ticks).
- Nothing else; command blocks call only existing functions (`door/public_w6`, `door/member_w6`, `door/leader_w6`, `monitor/lockdown_lamp`, `lockdown/console_on/off`, `alarm/all`, `alarm/reset`, `admin/board_refresh`, `admin/lockdown_on/off`). Command blocks need `enable-command-block=true` and the riftbrek datapack.

## Limitations / honesty
Decorative or labelled models: map wall, scale model, dome telescope, server racks, freight bays, shulker bank, gantry/hangar, model levers. Stair A live climb stopped at 151/154 (40 s timeout) - static walk audit passes. Hangar is not sized by an Airlander measurement. F2 channels need real feeds wired by the lead. Restricted: B7 shutdown for the B4 sorter is local (lever at the sorter), no cross-level wire. Test servers got killed by other workers' pkill several times; every result above was re-run on the final export. Elytra platforms (F10 balcony, F8 decks, roof NW, gantry) and hay landing pad are static; no flight test.
