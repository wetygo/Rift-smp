"""Generates docs/HALF_BLOODS.md (architecture, coordinates, floor schedule, status) from the real layout numbers.  usage: hb_docs.py <hb build dir> [walk_live.log]"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(__file__))
from riftbrek import hb_lib as H
hb = sys.argv[1]
walk = open(sys.argv[2]).read() if len(sys.argv) > 2 and os.path.exists(sys.argv[2]) else "(not run)"
FAC = {"zeus": "Sky temple, lightning spire (lightning rods), council office, cloud garden", "hera": "Marble palace, diplomatic hall, ceremonial garden",
       "poseidon": "Ocean temple, aquarium (glass tank), canals, trident gallery", "demeter": "Terraced irrigated farms, greenhouse, orchard area, seed storage",
       "athena": "Library, cartography hall, strategy chamber", "apollo": "Note-block music hall, amphitheater, archery range", "artemis": "Forest sanctuary, moon garden, exploration lodge",
       "ares": "Minecraft PvP practice arena, equipment room, barracks/spectator", "hephaestus": "Forge (smithing, smelting), crafter workshop model, redstone workshop model",
       "aphrodite": "Art gallery, fountain/flower gardens, community pavilion", "hermes": "Trade hall, expedition supplies, transit interchange (rail loop)",
       "dionysus": "Theater, camp administration, event plaza, decorative vineyard"}
L = []
w = L.append
w("# Half-Bloods district, twelve Olympian isles and the Pipeline South Annex (spec 05_OLYMPIAN_ISLES)")
w("")
w("Source: `RIFTBREK_VANGUARD_MASTER_PACKAGE_NO_LEGACY_BUILDS.zip` (01_MASTER_SPEC, 03_MECHANICS_AND_ACCEPTANCE, 05_OLYMPIAN_ISLES). Scope chosen by the owner: **Pipeline expansion + twelve isles + the Half-Bloods district building**. "
  "The rest of the 8-faction capital / Queen's Castle of that spec was NOT rebuilt in this stage (the existing HQ stays as it is).")
w("")
w("**Status words (from the spec): not started / built / static checked / runtime passed / failed.** Everything below is *built + static checked* unless a row says *runtime passed*; "
  "no machine here is claimed to be functional beyond what the test report shows.")
w("")
w("## 1. Pipeline expansion")
w("The kingdom wall (X -2736..14079, Z -624..11519) is unchanged. A **second ring, the Pipeline South Annex**, was added directly south of it: outer faces **X -2736..14079, Z 11520..16943** (16,816 x 5,424), same 16 thick / 71 high wall, powered-rail walkway on top, 4 gatehouses, towers, lettering. "
  "Its north gate (x 5660..5671) lines up exactly with the old south gate, so you walk through both. 88 region files for the ring (107 in the whole zip); none overlaps your house file `r.-4.0`; existing worlds are merged with `MergeBase.java` (chunk-safe). "
  "This leaves ~5,400 x 16,800 blocks of free room for further giant projects.")
w("")
w("## 2. Coordinates and vertical plan (north = -Z, world y = local y - 64; build limits -64..319)")
w("| item | world X / Z | notes |")
w("|---|---|---|")
w("| Approach boulevard | X 5648..5695, Z 11536..14015 | 28 wide road, ground y 76, lanterns |")
w("| Half-Bloods district canvas | X 5296..6063, Z 14016..14783 (768 x 768), centre 5680 / 14400 | adjusted from the proposed 320 x 320 + 1536 site: larger and chunk-aligned |")
w("| Mount Olympus tower | X 5584..5775, Z 14304..14495 (192 x 192) | 15 floors of 13, top y 271 world (335 local); proposed 320 x 320 reduced to 192 x 192 - documented adjustment |")
w("| Underground B1-B5 | same footprint, floors at world y 77-10k+1 ... | 5 levels of 10; B1 floor y 67 ... B5 floor y 27 (world) |")
w("| Hub terrace (F9) | square ring half-width 156 around the tower, deck world y 180 | 12 gates, stand y 181 |")
w("| Isles | 320 x 320 canvases floating, surface world y 180 (stand 181), top of temples about y 255 | on a ring of radius 820 around the district centre, angles -75 + 30k |")
w("")
w("### Floor schedule (stand y world = 77 + 13 (F-1); level B_k stand y = 77 - 10 k)")
w("| level | stand y | content | status |")
w("|---|---|---|---|")
names = {1: "Camp entrance and training (dummies, targets)", 2: "Dining pavilion + campfire amphitheater", 3: "Big House (reception, library, infirmary)", 4: "Additional cabins + commons", 5: "Demigod cabins (12)",
         6: "Equipment vault and quest rewards", 7: "Celestial gardens", 8: "Hestia temple and hearth (honorary)", 9: "Hermes + Dionysus temples/suites, transit hub doors", 10: "Hephaestus + Aphrodite temples/suites",
         11: "Artemis + Ares temples/suites", 12: "Athena + Apollo temples/suites", 13: "Poseidon + Demeter temples/suites", 14: "Zeus + Hera temples/suites", 15: "Council of Olympus: 12 thrones + royal guest throne"}
for k in range(15, 0, -1):
    w("| F%d | %d | %s | built, static checked (walkable) |" % (k, 77 + 13 * (k - 1), names[k]))
bn = {1: "Labyrinth and puzzles (maze; puzzle rooms are decorative)", 2: "Automatic storage and kits (chest bank MODEL - not a tested sorter)", 3: "Hades temple and Underworld palace (honorary)",
      4: "Rail and ice transport (powered-rail loop + blue-ice lane, untested)", 5: "Underworld vaults and maintenance corridor"}
for k in range(1, 6):
    w("| B%d | %d | %s | built, static checked |" % (k, 77 - 10 * k, bn[k]))
w("")
w("14 temples: 12 Olympians + Hades (B3) + Hestia (F8). 12 private suites + offices (F9-F14). Council seats: **13 thrones on F15 - 12 Olympians + the royal guest throne**; the 56-block floor in front of them is empty.")
w("")
w("## 3. The twelve isles")
w("Each isle: giant temple with colossal seated god (nave 17 wide, clear for 8+ blocks in front of the god - checked by the builder), leader complex (office / storage / private suite floors with a real stairwell), arrival platform with arch and sign, "
  "maintenance hut -> 26 steps down -> service chamber, lighting everywhere, parapet round the rim, facilities below. All reachable on foot; no elytra needed.")
w("| god | isle | origin X/Z | arrival side | bridge length | facilities |")
w("|---|---|---|---|---|---|")
for g in H.ORDER:
    ox, oz = H.isle_origin(g); gx, gz = H.hub_gate(g); lx, lz = H.landing(g)
    w("| %s | %s | %d / %d | %s | %d | %s |" % (g.title(), H.NAME[g], ox, oz, H.arrival_side(g), round(math.hypot(lx - gx, lz - gz)), FAC[g]))
w("")
w("Hub gates: terrace edge points `hub_gate(god)`; signs at each gate name the isle. `/camp` lists every place with coordinates (operators: `/camp <id>` teleports; ordinary access is by foot).")
w("")
w("## 4. Adjustments to the proposed values (documented)")
w("* Isle footprint 64 x 64 -> 320 x 320 canvases (dry land radius ~145): the owner asked for gigantic isles.")
w("* District 320 x 320 / site 1536 -> 768 x 768 district canvas + ring of isles; tower 192 x 192; floors 13 high; terrain at world y 76 instead of the proposed 96 (existing frame of this server).")
w("* The Olympians' temple interiors in the tower are 10 blocks high; the colossal statues are on the isles.")
w("")
w("## 5. Known limits / not done")
w("* No Minecraft multiplayer or performance test: TPS/MSPT not measured. Unloading/reload, simultaneous users: not tested.")
w("* Storage (B2, isle storage rooms), autocrafting (Hephaestus crafters), rail/ice (B4, Hermes), puzzles (B1) and arena resets are **models or plain structures, not tested machines**. No Wildezz / Storage Tech design was copied or invented.")
w("* The datapack access registry for the 12 isles is not extended: access in the district is open (public) in this stage.")
w("* Farms (Demeter) are real irrigated farmland at full crop age; they need loaded chunks to grow.")
w("")
w("## 6. Live walk test (real Fabric 1.21.11 server, mineflayer pathfinder, survival mode)")
w("```")
w(walk.strip())
w("```")
open(os.path.join(os.path.dirname(__file__), "..", "docs", "HALF_BLOODS.md"), "w").write("\n".join(L) + "\n")
print("docs/HALF_BLOODS.md written")
