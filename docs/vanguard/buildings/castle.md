# Queen's Castle (spec section 02) — built by the lead

World: canvas X 7776..8159, Z 14400..14783 (cell centre 7968 / 14592); footprint 320×320 = X 7808..8127, Z 14432..14751. 10 floors above (stand y world = 77 + 13(F-1); F10 = 194, roof 207), 16 below (stand y world = 77 - 8k; B16 = -51). Main entrance south (z 14751). Code: `tools/riftbrek/vg_castle.py`, framework `vg_common.py`.

| level | content | status |
|---|---|---|
| F1 | reception desks, credential checkpoint wall with a command-controlled 12-wide security door (`door/member_w12`), one-way emergency exit button door | built; walk-checked; **door function not yet live-tested** |
| F2 | grand throne room: throne on a 3-step dais, nave 29 wide kept empty, columns only along the sides, balconies | built; walk-checked (throne front reachable, nave clear by construction) |
| F3 | armory lockers, display cases, kit pad (`kit/pad_birds`; the Queen's personal royal kit has no datapack function yet - requested) | built; pad function exists, not live-tested here |
| F4 | kitchen (smokers/furnaces/barrels), banquet tables, stage | built |
| F5 | 8 guest suites (bed, chest, lounge, dining) | built, 8/8 reachable |
| F6 | royal gardens: flower beds, four sealed fountains, cherry trees | built |
| F7 | council table, 6 leadership offices, 3 meeting rooms | built |
| F8 | library (shelf aisles, 9-wide nave), enchanting stations (2-high shelf ring with an air gap) | built |
| F9 | command: map wall, communications desks, **emergency controls** (buttons → `lockdown/console_on/off`, `alarm/all`, `alarm/reset`) | built; consoles are the proven map-room pattern; lockdown functions exist |
| F10 | penthouse: bedroom, lounge, dressing, displays, balcony; skybridge stub toward Birds F11; roof ladder | built, walk-checked |
| roof | open-front airship hangar 120×70, clear height 34, dock platform with sign | built (static). The *working* royal blimp = the display-entity queen ship of the sky fleet; a castle-specific flight is NOT wired |
| B1 | security & credentials: verification cells, royal security door (`door/royal_w6`) | built, not live-tested |
| B2–B5, B15 | personal storage intake / sorting / bulk / shulker / backup | **models** (chests, hoppers, barrels in rows). No sorter logic tested here; the generic sorter core is documented in the Archivist doc |
| B6 | royal vault | built |
| B7 | equipment reserves + enchanting + smithing | built |
| B8 | 8 furnace columns (chest→hopper→furnace←fuel hopper) + brewing stands | built, **untested** |
| B9 / B10 | private railway loop + platform / blue-ice lane + dock | built; native stand y 69 / 61 (world 5 / -3); the shared network is at y 101 → needs a ramp/lift (not built) |
| B11 | private Nether portal (obsidian frame + portal blocks) | built; **runtime passed**: stepping in moved the test player to the_nether |
| B12 | End portal chamber (12 frames, eyes, 3×3 end_portal) | built; **runtime passed**: entering moved the test player to the_end |
| B13 | royal tunnels (pedestrian) to the canvas edges N/S/E/W | built (stubs only) |
| B14 | emergency operations console | built |
| B16 | royal sanctuary + stair C to the surface (emergency exit, no permission) | built, walk-checked |

Static checks: `camp_walk.py` PASS (all floors, stairs, balcony, roof, portals, sanctuary), `audit_mechanics.py` 0 findings. Skybridge: Castle F10 (y 258) ↔ Birds F11 (y 271): glass corridor with a 13-step stair run, built in the connector strips (`vg_connect.py`); the Birds end must meet it at world (7968, 14223).
Datapack requests: royal personal-kit function; castle-specific airship entry (optional).
