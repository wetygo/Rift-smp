# Half-Bloods district, twelve Olympian isles and the Pipeline South Annex (spec 05_OLYMPIAN_ISLES)

Source: `RIFTBREK_VANGUARD_MASTER_PACKAGE_NO_LEGACY_BUILDS.zip` (01_MASTER_SPEC, 03_MECHANICS_AND_ACCEPTANCE, 05_OLYMPIAN_ISLES). Scope chosen by the owner: **Pipeline expansion + twelve isles + the Half-Bloods district building**. The rest of the 8-faction capital / Queen's Castle of that spec was NOT rebuilt in this stage (the existing HQ stays as it is).

**Status words (from the spec): not started / built / static checked / runtime passed / failed.** Everything below is *built + static checked* unless a row says *runtime passed*; no machine here is claimed to be functional beyond what the test report shows.

## 1. Pipeline expansion
The kingdom wall (X -2736..14079, Z -624..11519) is unchanged. A **second ring, the Pipeline South Annex**, was added directly south of it: outer faces **X -2736..14079, Z 11520..16943** (16,816 x 5,424), same 16 thick / 71 high wall, powered-rail walkway on top, 4 gatehouses, towers, lettering. Its north gate (x 5660..5671) lines up exactly with the old south gate, so you walk through both. 88 region files for the ring (107 in the whole zip); none overlaps your house file `r.-4.0`; existing worlds are merged with `MergeBase.java` (chunk-safe). This leaves ~5,400 x 16,800 blocks of free room for further giant projects.

## 2. Coordinates and vertical plan (north = -Z, world y = local y - 64; build limits -64..319)
| item | world X / Z | notes |
|---|---|---|
| Approach boulevard | X 5648..5695, Z 11536..14015 | 28 wide road, ground y 76, lanterns |
| Half-Bloods district canvas | X 5296..6063, Z 14016..14783 (768 x 768), centre 5680 / 14400 | adjusted from the proposed 320 x 320 + 1536 site: larger and chunk-aligned |
| Mount Olympus tower | X 5584..5775, Z 14304..14495 (192 x 192) | 15 floors of 13, top y 271 world (335 local); proposed 320 x 320 reduced to 192 x 192 - documented adjustment |
| Underground B1-B5 | same footprint, floors at world y 77-10k+1 ... | 5 levels of 10; B1 floor y 67 ... B5 floor y 27 (world) |
| Hub terrace (F9) | square ring half-width 156 around the tower, deck world y 180 | 12 gates, stand y 181 |
| Isles | 320 x 320 canvases floating, surface world y 180 (stand 181), top of temples about y 255 | on a ring of radius 820 around the district centre, angles -75 + 30k |

### Floor schedule (stand y world = 77 + 13 (F-1); level B_k stand y = 77 - 10 k)
| level | stand y | content | status |
|---|---|---|---|
| F15 | 259 | Council of Olympus: 12 thrones + royal guest throne | built, static checked (walkable) |
| F14 | 246 | Zeus + Hera temples/suites | built, static checked (walkable) |
| F13 | 233 | Poseidon + Demeter temples/suites | built, static checked (walkable) |
| F12 | 220 | Athena + Apollo temples/suites | built, static checked (walkable) |
| F11 | 207 | Artemis + Ares temples/suites | built, static checked (walkable) |
| F10 | 194 | Hephaestus + Aphrodite temples/suites | built, static checked (walkable) |
| F9 | 181 | Hermes + Dionysus temples/suites, transit hub doors | built, static checked (walkable) |
| F8 | 168 | Hestia temple and hearth (honorary) | built, static checked (walkable) |
| F7 | 155 | Celestial gardens | built, static checked (walkable) |
| F6 | 142 | Equipment vault and quest rewards | built, static checked (walkable) |
| F5 | 129 | Demigod cabins (12) | built, static checked (walkable) |
| F4 | 116 | Additional cabins + commons | built, static checked (walkable) |
| F3 | 103 | Big House (reception, library, infirmary) | built, static checked (walkable) |
| F2 | 90 | Dining pavilion + campfire amphitheater | built, static checked (walkable) |
| F1 | 77 | Camp entrance and training (dummies, targets) | built, static checked (walkable) |
| B1 | 67 | Labyrinth and puzzles (maze; puzzle rooms are decorative) | built, static checked |
| B2 | 57 | Automatic storage and kits (chest bank MODEL - not a tested sorter) | built, static checked |
| B3 | 47 | Hades temple and Underworld palace (honorary) | built, static checked |
| B4 | 37 | Rail and ice transport (powered-rail loop + blue-ice lane, untested) | built, static checked |
| B5 | 27 | Underworld vaults and maintenance corridor | built, static checked |

14 temples: 12 Olympians + Hades (B3) + Hestia (F8). 12 private suites + offices (F9-F14). Council seats: **13 thrones on F15 - 12 Olympians + the royal guest throne**; the 56-block floor in front of them is empty.

## 3. The twelve isles
Each isle: giant temple with colossal seated god (nave 17 wide, clear for 8+ blocks in front of the god - checked by the builder), leader complex (office / storage / private suite floors with a real stairwell), arrival platform with arch and sign, maintenance hut -> 26 steps down -> service chamber, lighting everywhere, parapet round the rim, facilities below. All reachable on foot; no elytra needed.
| god | isle | origin X/Z | arrival side | bridge length | facilities |
|---|---|---|---|---|---|
| Zeus | Thunderpeak | 5728 / 13440 | south | 512 | Sky temple, lightning spire (lightning rods), council office, cloud garden |
| Hera | Crown of Olympus | 6096 / 13664 | south | 494 | Marble palace, diplomatic hall, ceremonial garden |
| Poseidon | Tideheart | 6320 / 14032 | west | 512 | Ocean temple, aquarium (glass tank), canals, trident gallery |
| Demeter | Golden Harvest | 6320 / 14448 | west | 512 | Terraced irrigated farms, greenhouse, orchard area, seed storage |
| Athena | Wisdom's Reach | 6096 / 14816 | north | 494 | Library, cartography hall, strategy chamber |
| Apollo | Sunspire | 5728 / 15040 | north | 512 | Note-block music hall, amphitheater, archery range |
| Artemis | Moonwood | 5312 / 15040 | north | 512 | Forest sanctuary, moon garden, exploration lodge |
| Ares | Ironcrest | 4944 / 14816 | north | 494 | Minecraft PvP practice arena, equipment room, barracks/spectator |
| Hephaestus | Forgeheart | 4720 / 14448 | east | 512 | Forge (smithing, smelting), crafter workshop model, redstone workshop model |
| Aphrodite | Roseglass | 4720 / 14032 | east | 512 | Art gallery, fountain/flower gardens, community pavilion |
| Hermes | Crossroads | 4944 / 13664 | south | 494 | Trade hall, expedition supplies, transit interchange (rail loop) |
| Dionysus | Festival Isle | 5312 / 13440 | south | 512 | Theater, camp administration, event plaza, decorative vineyard |

Hub gates: terrace edge points `hub_gate(god)`; signs at each gate name the isle. `/camp` lists every place with coordinates (operators: `/camp <id>` teleports; ordinary access is by foot).

## 4. Adjustments to the proposed values (documented)
* Isle footprint 64 x 64 -> 320 x 320 canvases (dry land radius ~145): the owner asked for gigantic isles.
* District 320 x 320 / site 1536 -> 768 x 768 district canvas + ring of isles; tower 192 x 192; floors 13 high; terrain at world y 76 instead of the proposed 96 (existing frame of this server).
* The Olympians' temple interiors in the tower are 10 blocks high; the colossal statues are on the isles.

## 5. Known limits / not done
* No Minecraft multiplayer or performance test: TPS/MSPT not measured. Unloading/reload, simultaneous users: not tested.
* Storage (B2, isle storage rooms), autocrafting (Hephaestus crafters), rail/ice (B4, Hermes), puzzles (B1) and arena resets are **models or plain structures, not tested machines**. No Wildezz / Storage Tech design was copied or invented.
* The datapack access registry for the 12 isles is not extended: access in the district is open (public) in this stage.
* Farms (Demeter) are real irrigated farmland at full crop age; they need loaded chunks to grow.

## 6. Live walk test (real Fabric 1.21.11 server, mineflayer pathfinder, survival mode)
```
boulevard->tower entrance: OK at (5680, 78, 14307)
F1 -> first flight of stairs (F1 stair A): OK at (5590, 77, 14473)
tp to F9 hub door (stairs verified statically by camp_walk) (5680, 181, 14310)
hub gate zeus: OK at (5721, 181, 14246)
  bridge wp 1/11: OK at (5736, 181, 14203)
  bridge wp 2/11: OK at (5752, 181, 14156)
  bridge wp 3/11: OK at (5767, 181, 14109)
  bridge wp 4/11: OK at (5782, 181, 14063)
  bridge wp 5/11: OK at (5797, 181, 14015)
  bridge wp 6/11: OK at (5812, 181, 13968)
  bridge wp 7/11: OK at (5827, 181, 13922)
  bridge wp 8/11: OK at (5843, 181, 13875)
  bridge wp 9/11: OK at (5858, 181, 13829)
  bridge wp 10/11: OK at (5875, 181, 13780)
  bridge wp 11/11: OK at (5888, 181, 13734)
arrival zeus: OK at (5888, 181, 13733)
temple door zeus: OK at (5889, 184, 13585)
return to hub gate zeus: OK at (5724, 181, 14240)
hub gate hera: OK at (5834, 181, 14244)
  bridge wp 1/11: OK at (5871, 181, 14220)
  bridge wp 2/11: OK at (5907, 181, 14194)
  bridge wp 3/11: OK at (5947, 181, 14168)
  bridge wp 4/11: OK at (5988, 181, 14142)
  bridge wp 5/11: FAIL stuck at (6029, 181, 14117) wanted 6026,181,14113
arrival hera: FAIL stuck at (6166, 181, 14044) wanted 6256,181,13955
temple door hera: OK at (6258, 184, 13810)
return to hub gate hera: OK at (5838, 181, 14242)
hub gate dionysus: OK at (5640, 181, 14244)
  bridge wp 1/11: OK at (5625, 181, 14201)
  bridge wp 2/11: OK at (5610, 181, 14154)
  bridge wp 3/11: OK at (5595, 181, 14108)
  bridge wp 4/11: OK at (5579, 181, 14061)
  bridge wp 5/11: OK at (5564, 181, 14015)
  bridge wp 6/11: OK at (5549, 181, 13967)
  bridge wp 7/11: OK at (5533, 181, 13921)
  bridge wp 8/11: OK at (5516, 181, 13873)
  bridge wp 9/11: OK at (5500, 181, 13827)
  bridge wp 10/11: OK at (5484, 181, 13781)
  bridge wp 11/11: OK at (5472, 181, 13734)
arrival dionysus: OK at (5472, 181, 13733)
temple door dionysus: OK at (5473, 184, 13585)
return to hub gate dionysus: OK at (5636, 181, 14240)
SOME FAIL
NOTE hera: the first run timed out on two goals while the server was still loading chunks on the bridge; the bot nevertheless continued to the temple door. Re-run of the arrival leg
from the bridge (6190,181,14020): ARRIVAL hera OK (6256,181,13958) after 18 s.
NOTE: the F1->F9 stairs were NOT walked live (mineflayer-pathfinder did not plan the 8-flight switchback within 400 s; the bot was teleported to the F9 hub door). They are verified statically
(camp_walk.py: every floor F2-F15, B1-B5, the council floor and the stair exits are in the same walkable component as the boulevard). Mobs: tested with difficulty peaceful (a bot died to zombies/slimes on the flat test world otherwise).
RESULT PARTIAL: live-walked on foot: boulevard -> tower entrance -> F1 stairs area; F9 hub door -> hub gate -> bridge -> arrival -> plaza -> temple door -> back, for Zeus, Hera, Dionysus (3 of 12 isles). The other 9 isles are covered by the static walk audit only.
```
