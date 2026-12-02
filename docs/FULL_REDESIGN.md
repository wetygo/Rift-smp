# RIFTBREK Vanguard - full redesign (HQ, undergrounds, ice boat highways, ID books, lockdown)

## The new vertical frame (everything moved UP by 45 blocks)
Ground level is now **world y 76** (you stand at y 77) instead of y 32, so the underground has room for **18 floors of 7 blocks**.
**Every y value in the older docs (COORDINATES.md, ITHACA_CITY.md ...) is 45 too low.** x and z did not change. Ithaca City was lifted by exactly 45 as well.

## RIFTBREK Vanguard HQ (origin 8192 8192)
* **The locks are gone.** Every gate is an open archway. Nothing is tier-gated any more.
* **Castle: 7 surface floors (12 blocks each), floor 3 is the ROYAL FLOOR** (throne hall + royal chambers, y 101). Real stairwells (x 8520 and 8625, z 8373) go through all 7 floors, with a ladder at the south-west corner. A third stairwell (8533 8421) leads from the 7th floor up through the keep (3 floors) to its roof; the central tower is entered from there.
* The 6 faction wings (Archivist, Unstables, Veil, Abstracters, Wildcards, Storage Nexus), the transit terminal, all 48 ward buildings are separate district buildings; every storey has a stairwell + furnished rooms (the room pass types each room: bedroom, kitchen, library, lab, armoury ...).
* **Wall + towers:** the 16-thick perimeter wall has a ground patrol tunnel, a gallery (y 106) and a top deck (y 105 standing 106+... = tower storey 7); every wall tower has doors, stairs, rooms and openings to the tunnels / deck.
* **Lockdown (Elder Guardian):** console in the security room at the main gate (`8641 77 8864`), buttons: LOCKDOWN, LIFT LOCK, ID CHECKER, ALL ALARMS, RESET. While locked down an **iron-bar portcullis** drops in the south gate openings and everyone inside the HQ box without a staff ID gets **Mining Fatigue III** with the elder guardian apparition + curse sound every 5 s.
* **ID books:** `/function riftbrek:id/make {mc:"Name",discord:"handle",rank:"leader"}` (operators; rank = visitor | member | leader | royal) gives a written book with a random RIFT ID that is **permanently tied to the Minecraft name** (running it again for the same name returns the same ID). **ID checker:** the console button, or `/trigger rb_verify` style `function riftbrek:id/verify_self` while holding the book. The console only accepts a leader / royal book.

## Underground: 18 floors x 7 blocks (floor slab y, you stand 1 above)
| floor | y (slab) | what |
|---|---|---|
| U1 | 70 | **ICE BOAT HIGHWAY DISTRIBUTION CENTRE** (hall 8488..8664, blue-ice roundabout, boarding piers, boat chests) + the highway tunnels |
| U2..U13 | 63 .. -14 | the old B1..B12: security, offices, Grand Archive, auto-storage sorters (U6 / U7), industry, transport, Veil HQ, royal vaults, reserve |
| **U14 Unstables, U15 Abstracters, U16 Veil, U17 Archivist, U18 Wildcards** | -21, -28, -35, -42, -49 | **living quarters**: 12 x 12 apartments (bedrooms, lounges, kitchens, dining, libraries), avenues with carpet runners in the section colour, a core with banners |
The **central stair shaft** (x 8572..8576, z 8550..) has real stairs from U18 up to U1; four more stairwells go from the Distribution Centre to the surface (inside the castle ground hall and the plaza). The service-ring ladders also reach every floor. (The Royals live on castle floor 3.)

## Ice boat highways (U1 of every city, y 70, blue ice, 5 high)
Trunks (7 wide, 3-wide blue-ice lane + walkways, lanterns, destination signs every 256 blocks):
* north row z 7040: Skyreach - Gearhold - Mycelia - Endreach - Jade Dynasty (x 6528..10624)
* north spoke x 8576: HQ <-> Mycelia row (z 7040..8576)
* east trunk z 8576: HQ - Mega Building - Pandora - Redstone City - Ithaca (x 8576..12672)
* south spoke x 8576 + south row z 10112: HQ - Frostholm - Sandspire - Emberforge
**Boat docks** (chests with boats + stairs up to a kiosk on the surface): Skyreach `6573 71 7035`, Gearhold `7501 71 7035`, Mycelia `8525 71 7035`, Endreach `9549 71 7035`, Jade `10565 71 7035`, Pandora `10789 71 8571`, Redstone City `11589 71 8571`, Ithaca `12621 71 8571`, Frostholm `8629 71 10107`, Sandspire `9645 71 10107`, Emberforge `10565 71 10107` (dock sign position). Put a boat on the blue ice and ride. Tested: a boat glides along the lane.

## Walkability
Every building has door arches and stairs or ladders to every floor; raised plinths have steps; hatches are wooden trapdoors (iron ones cannot be opened by hand). A reachability audit (`tools/walk_audit.py`) flood-fills from the street: HQ 98.9 % of interior cells reachable, Redstone City 98.3 %, the themed cities about 96-97 % (the remainder are sealed decorative roof tiers / domes / mushroom caps). Not walk-audited: Pandora's village huts and the ward strips.

## Tests run on a real 1.21.11 server
All 137 lamp-line circuits, 4 wind launchers, sorter A, farm + furnace rows (audit_live.py): 0 failures. Ithaca Redstone Haven: gates, clock, meters, piston curtain pass. ID maker (permanent ID), lockdown on/off + portcullis bars, boat on blue ice: pass.

## Install (one zip)
`RIFTBREK_ALL_WORLD_FILES.zip` holds `region/` and `entities/` for EVERYTHING (HQ, ward, Mega Building, 11 cities, highway strips, the Pipeline wall). Copy both folders into a world (or `MergeBase.java` into an existing world: it never touches your house box X -1718..-1668 Y 77..186 Z 394..490 or `r.-4.0.mca`). Add the datapack (RIFTBREK_Vanguard_Datapack.zip) to `world/datapacks`.
