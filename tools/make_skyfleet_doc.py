"""Generate docs/SKYFLEET.md from docs/skyfleet_info.json, lava_windows.json, mail_posts.json and the test logs in docs/skyfleet/tests/."""
import json, os, glob
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
fleet = json.load(open(os.path.join(D, "skyfleet_info.json"))); sites = fleet["sites"]
lava = json.load(open(os.path.join(D, "lava_windows.json")))
posts = json.load(open(os.path.join(D, "mail_posts.json")))
dam = json.load(open(os.path.join(D, "dam_info.json"))) if os.path.exists(os.path.join(D, "dam_info.json")) else None
H = 8192
o = []
w = o.append
w("# Sky Fleet, bubble elevators, cargo bus, BAT lava windows and mail posts, Full Dam, CLM chunk loaders")
w("")
w("Everything here was added **without touching furnished rooms**: each piece is an extra region that only writes into air, lawn, natural stone or wall material next to a window; "
  "`tools/audit_changes.py` diffs the new world files against the previous ones and fails on anything else (result below).")
w("")
w("## The 8 Airlander-10 sky docks")
w("The **supplied Airlander 10** (hull 55 x 32 x 92, all 8081 blocks, same shapes, cabin with beds, furnaces, shulker boxes, banners and the `WC` sign) in the **brand livery: purple upper hull, black belly, light-blue bands every 16 blocks, light-blue gondola, the original black lettering**. 4 are cargo ships (black freight pods with barrels under the keel, light-blue marker glass, sea-lantern nav lights, light-blue beacon) and 4 warships (obsidian / crying-obsidian armour belts hugging the envelope, 38 TNT + fire-charge dispensers with a button on top of every one, purple beacons). The role equipment is **added in air around the hull**; the towers are purple / black / light blue too.")
w("")
w("| # | ship | side | tower (X, Z) | landings (stand Y) | ship box X / Y / Z | post code |")
w("|---|---|---|---|---|---|---|")
for i, s in enumerate(sites):
    b = s["ship_box_world"]
    w("| %d | **%s** (%s) | %s | `%d %d` | ground 77, bolt line 181, dock deck %d | %d..%d / %d..%d / %d..%d | `%s` |" % (
        i + 1, s["name"], s["role"], "east" if s["dir"] == 1 else "west", s["tx"] + H, s["tz"] + H, s["land_y"], b[0], b[3], b[1], b[4], b[2], b[5], s["post"]["code"]))
w("")
w("**Heights.** The Mega Building roof deck is at Y 237 (parapet 239), so the cargo ships hover with the hull bottom at **Y 250** (11 clear blocks over the parapet). "
  "The warships sit at hull bottom **Y 235** over the HQ, at least 60 blocks above anything built under them. The Y 180 bolt-line level has a glass balcony at every tower (landing Y 181).")
w("")
w("**Layout.** The 8 docks are symmetric about the HQ centre line (X 8575.5): 2 cargo + 2 warship docks on the east side, and the exact left/right mirror of each on the west side (audited block for block).")
w("")
w("### Riding the elevator (vanilla bubble columns)")
w("Every entrance is **two warped fence gates in a row and two high, then the water shaft, with a solid block over the whole opening** (`gate | gate | water`, stacked twice). Walk in through both gates: the **right shaft (soul sand) lifts you up, the left shaft (magma block) pulls you down**. "
  "The columns are saved as `bubble_column` blocks (a bubble column normally forms from a scheduled tick that a freshly pasted/exported chunk does not have). "
  "Magma burns you if you stand on it: sneak when you step out at the bottom.")
w("")
w("### Cargo chute and bus to Sorter A")
w("Put items in the **CARGO IN barrel** at the dock deck (in the glass wall of the deck apron, 4 blocks from the tower on the side the ship is on, Y deck+1, Z tower-2; e.g. CARGO-1 `%d %d %d`). A hopper column (%d hoppers) drops them to the ground, "
  "and a hopper line (%d hoppers in total for the 4 docks) runs through the 4-block stone band under the lawn, crossing the highway tunnels along their ceiling row, to the side of the existing **Sorter A intake column** "
  "(X %d, Z %d). The data-pack sorter then files the items into its category chests. Throughput about 2.5 items/s, latency about 5 minutes at 20 TPS. `/function riftbrek:admin/forceload` keeps the whole corridor loaded." % (
      sites[0]["foot"][0], sites[0]["land_y"], sites[0]["foot"][1] + 1, sites[0]["deck_y"] - 75, fleet["bus_hoppers"], fleet["sink"][0], fleet["sink"][1]))
w("")
w("## The flying fleet (the ships that actually move) and the KING BLIMP")
w("The docked ships are real blocks (you can walk aboard) and cannot move: vanilla redstone cannot push a structure of 8,000 blocks (a piston moves at most 12). The **flying fleet** is the same symmetric Airlander as display-entity models riding an invisible carrier at **Y 300** (above the spire and the docks): **8 patrol ships** (brand livery) on two counter-rotating rings (radius 260 clockwise, radius 340 anticlockwise, 4 per ring) and the **KING BLIMP** (2x size, purple + black) on an inner loop (radius 100). They fly **nose-first and bank round the curves**: the carrier follows 192 short segments per lap and every segment re-aims the whole model (entity yaw); live test: the model yaw followed the direction of travel on all three ships tried. Lap about 3-4 min. Operator commands: `/function riftbrek:admin/king_on`, `king_off`, `fleet_on` (2 patrol ships), `fleet_all_on` (EVERY blimp: 8 + king), `fleet_ship_1_on` .. `fleet_ship_8_on`, `fleet_off`, `fleet_forceload` (keeps the path chunks loaded so they fly with nobody near). Any command block / redstone circuit can start them by running one of those functions. Each ship is about 2,200 display entities; king + 2 patrol ships ran at about 15 TPS on my test machine, all 9 at about 7 TPS - start small. They are scenery: you cannot ride them.")
  "**8 patrol ships** (purple / light blue / black) on a ring of radius 250 round `8575 8575`, and the **KING BLIMP** (2x size, purple + black only) on a slow inner loop (radius 60). Pure translation, 96 straight segments per lap: patrol lap about 3 min, king lap about 10 min. "
  "Operator commands: `/function riftbrek:admin/king_on`, `king_off`, `fleet_on` (2 patrol ships), `fleet_all_on` (all 8), `fleet_ship_1_on` .. `fleet_ship_8_on`, `fleet_off`, `fleet_forceload` (keeps the path chunks loaded so they fly with nobody near). "
  "Each ship is about 2,200 display entities; the king + 2 patrol ships ran at about 15 TPS on my test machine, all 9 at about 7 TPS - start small. They are scenery: you cannot ride them.")
w("")
w("## BAT lava privacy windows (%d)" % len(lava))
w("The facade windows of the wings are one glass layer in front of a solid wall. Where the room side has **nothing flammable within 3 blocks** (carpet, wool, wood, bookshelves ...) the wall behind the glass was opened into "
  "*glass / lava channel / glass*. A **dispenser** (one lava bucket) sits above the channel and a **button** on the room-side wall next to it: **press = lava curtain, press again = the dispenser picks the lava up**. "
  "`/function riftbrek:admin/lockdown_on` drops every curtain at once, `lockdown_off` clears them.")
w("")
w("| building | window | button (X Y Z) | facing | dispenser |")
w("|---|---|---|---|---|")
for x in lava:
    w("| %s | %d | `%d %d %d` | %s | `%d %d %d` |" % (x["building"], x["n"], *x["button"], x["facing"], *x["disp"]))
w("")
w("The Security control room and the other wings had **no** window that passed the flammability test, so none was converted there (carpet and bookshelves everywhere).")
w("")
w("## BAT mail posts (%d)" % len(posts))
w("Each post is a **dispenser (mailbox) on a repeating command block**. Put a **written book whose title (or anvil name) is another post's code, in capitals, lower case or Capitalised (`VEIL`, `veil`, `Veil`)** into your post's dispenser: within a tick it is moved to that post's dispenser "
  "and people near it get an action-bar message and a chime. Unknown codes stay where they are. `/function riftbrek:mail/forceload` keeps every post chunk loaded.")
w("")
w("| code | dispenser (X Y Z) |")
w("|---|---|")
for p in posts:
    w("| `%s` | `%d %d %d` |" % (p["code"], *p["disp"]))
w("")
if dam:
    w("## Full Dam (perimeter pad)")
    w("The Wildezz Full Dam (419 x 145 x 294) does not fit inside the Mega Building, so it has its own plateau: pad X %d..%d, Z %d..%d, the dam at X %d, Z %d (ground Y 76)." % (
        dam["origin_world"][0], dam["origin_world"][0] + dam["pad"][0] - 1, dam["origin_world"][1], dam["origin_world"][1] + dam["pad"][1] - 1, *dam["dam_world"]))
    w("")
w("## CLM chunk loaders and the other imported builds")
w("CLM Small / Medium / Large are placed inside the Mega Building with the other Wildezz builds (see `docs/ANNEX_MAP.md`). Chronostasis Station, the Sipover tank and all the other builds from your list were already there. "
  "A CLM is a community chunk-loader design: whether it loads chunks depends on how it is operated in-game; I cannot tell you that it covers the whole X 7808..10111 span. "
  "What I can guarantee is `/function riftbrek:admin/forceload` (HQ machines, the cargo corridor) and `mail/forceload` (the posts).")
w("")
w("## What was checked (all on the REAL exported world files unless noted)")
w("| check | result |")
w("|---|---|")
w("| Nothing furnished touched (`audit_changes.py`: every changed block vs the previous export, whole HQ + Mega footprint) | **PASS** - only air, lawn, natural stone, tunnel-ceiling row and wall material behind the converted windows changed |")
w("| Bubble elevators, 8 towers (`audit_skyfleet.py` structure: soul sand / magma, bubble columns, 24 open gates + solid lintel per landing; live server: items dropped in each shaft) | **8 / 8 structure**, **16 / 16** items (every UP shaft lifts, every DOWN shaft sinks) |")
w("| Double-gate entrance, survival bot walks in from outside (east and west docks) | **4 / 4** reach the shaft |")
w("| Symmetry: each west dock vs its east twin, every block name, mirrored | **4 / 4 identical** |")
w("| Flying fleet on the real world: king + 2 patrol ships spawned | **all 3 moved** (181 / 184 / 15 blocks in 30 s), ~6,700 entities |")
w("| Cargo chute + bus (structure follow + live: 5 items of a different kind into each of the 4 CARGO IN barrels) | **4 / 4** arrived in Sorter A category chests; all 4 hopper lines reach the intake column |")
w("| **Airlander fidelity** (`audit_airlander.py`, every ship vs the supplied world save, name + state of every block, and its 20 block entities) | **PASS** - same shape: every original block is in place; the only changes are the brand colours (white concrete to purple / light blue / black, quartz to light blue / purpur) and the 33-cell boarding door; all banners, the WC sign, furnaces, shulker boxes and command blocks are present |")
w("| Ship clearance | cargo hull bottom Y 250 (11 over the parapet), warships Y 235 with 60+ blocks of free air under them; **PASS** |")
w("| Boarding (survival bot, deck landing to gondola, 35 cells each) | **8 / 8** |")
w("| Lava windows (bot presses the real button; 5 windows tried on the final world: press 1 fills, press 2 empties) | **10 / 10** steps |")
w("| Master override `/function riftbrek:admin/lockdown_on` / `lockdown_off` | **12 / 12** windows on, then **0 / 12** |")
w("| Mail posts (written book titled with another post's code) | **9 / 9** (8 routes between the 17 posts incl. west docks + unknown code stays) |")
w("| Warship broadside button (survival bot) | pressing fires the dispenser (fire charge or primed TNT, random slot); stock goes down 1 per press |")
w("| Full Dam export (`export_sparse.py --verify`) + 6 random dam blocks checked on a live server | block-for-block identical, 6 / 6 |")
w("| Block states against the 1.21.11 registry (`registry_check.py`) | 16408 palette entries, **0 problems** |")
w("")
w("**Not tested / limits.** The elevator was tested with item entities (the bot library has no bubble-column physics for players). "
  "I did not fire the TNT broadsides at the HQ. Whether a CLM keeps chunks loaded is the CLM's own business. The Y-180 bolt line balconies were checked structurally, not walked to the rails. "
  "Each warship has 38 dispensers, every one with its button.")
w("")
w("## Where this differs from your master prompt (and why)")
w("* **Heights:** the Mega roof is at **Y 237** here (not 224), so cargo ships sit with the hull bottom at Y 250 instead of 235; warships are at Y 235. Your numbers (`Y=-4`, ground 64) are the old frame - ground is Y 76, Sorter A tray Y 39.")
w("* **Cargo to Wildez Main Storage:** the cargo bus feeds **Sorter A** (a real, existing intake). The Wildez Main Storage is an imported build I did not wire into.")
w("* **Return restock elevators** for the cargo ships were **not built**.")
w("* **BAT book-routing:** a hopper + copper-bulb bus needs the *destination* signalled across the whole HQ; with vanilla redstone that would take a separate wire (or hopper lane) per destination over hundreds of blocks "
  "- thousands of hoppers - so I did **not** build it. I tested the lock logic on a live server (a locked hopper still accepts items, and a hopper below pulls from it), but delivered the mail as **mail posts that use the same data-pack router the Member Quarters already use** (a book titled with the destination code), which works over any distance and which I tested live.")
w("* **Mail terminals** are free-standing posts on the lawn by each wing / at each dock tower, not inside wall cavities: the interior walls are 1 block thick and there is no 3-block-thick solid wall facing a free corridor anywhere on the furnished floors (the auto-detection finds none).")
w("* **Lava windows:** only 12 windows qualify (nothing flammable within 3 blocks). I opened the *wall behind* each such window because the wings' windows are single-layer glass in front of solid wall. The Security control room has none.")
w("* **Your litemapy generator scripts** (`generate_bubble_towers.py`, `generate_bat_systems.py`) were not used: they write standalone .litematic files that would have to be pasted by hand. The same designs are built by `tools/riftbrek/build_skyfleet.py` and `build_bat.py` straight into the world files with auto-detected sites. "
  "(Your pasted bubble tower also put `water` in the shafts; a freshly pasted/exported chunk has no scheduled tick, so the columns must be saved as `bubble_column` blocks - they are.)")
w("* **CLM coverage of X 7808..10111:** not claimable (see above).")
w("")
w("## Install (house box untouched)")
w("1. Back up the world. Run `MergeBase.java` with `RIFTBREK_ALL_WORLD_FILES.zip` (it refuses to touch your house box `X -1718..-1668, Y 77..186, Z 394..490` and `r.-4.0.mca`). The Full Dam pad is in the two files `r.20.18.mca` and `r.21.18.mca`.")
w("2. Put `RIFTBREK_Vanguard_Datapack.zip` in `world/datapacks` (new mail posts, lava lockdown hooks, `admin/forceload` now also covers the cargo bus).")
w("3. As an operator: `/function riftbrek:mail/forceload` (mail posts keep running) and `/function riftbrek:admin/forceload` (cargo chute keeps flowing).")
w("")
tests = sorted(glob.glob(os.path.join(D, "skyfleet", "tests", "*.log")))
if tests:
    w("## Test results (real exported world files, vanilla 1.21.11 server)")
    for t in tests:
        w("### " + os.path.basename(t))
        w("```")
        w(open(t).read().strip()[-6000:])
        w("```")
open(os.path.join(D, "SKYFLEET.md"), "w").write("\n".join(o) + "\n")
print("docs/SKYFLEET.md written")
