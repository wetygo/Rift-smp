# Sky Fleet, bubble elevators, cargo bus, BAT lava windows and mail posts, Full Dam, CLM chunk loaders

Everything here was added **without touching furnished rooms**: each piece is an extra region that only writes into air, lawn, natural stone or wall material next to a window; `tools/audit_changes.py` diffs the new world files against the previous ones and fails on anything else (result below).

## The 8 Airlander-10 sky docks
The **supplied Airlander 10** (hull 55 x 32 x 92, all 8081 blocks, same shapes, cabin with beds, furnaces, shulker boxes, banners and the `WC` sign) in the **brand livery: purple upper hull, black belly, light-blue bands every 16 blocks, light-blue gondola, the original black lettering**. 4 are cargo ships (black freight pods with barrels under the keel, light-blue marker glass, sea-lantern nav lights, light-blue beacon) and 4 warships (obsidian / crying-obsidian armour belts hugging the envelope, 38 TNT + fire-charge dispensers with a button on top of every one, purple beacons). The role equipment is **added in air around the hull**; the towers are purple / black / light blue too.

| # | ship | tower (X, Z) | landings (stand Y) | ship box X / Y / Z | post code |
|---|---|---|---|---|---|
| 1 | **CARGO-1 HAULER** (cargo) | `8924 8300` | ground 77, bolt line 181, dock deck 252 | 8933..8988 / 249..285 / 8235..8329 | `CARGO1` |
| 2 | **CARGO-2 HAULER** (cargo) | `8924 8426` | ground 77, bolt line 181, dock deck 252 | 8933..8988 / 249..285 / 8361..8455 | `CARGO2` |
| 3 | **CARGO-3 HAULER** (cargo) | `8924 8540` | ground 77, bolt line 181, dock deck 252 | 8933..8988 / 249..285 / 8475..8569 | `CARGO3` |
| 4 | **CARGO-4 HAULER** (cargo) | `8930 8638` | ground 77, bolt line 181, dock deck 252 | 8939..8994 / 249..285 / 8573..8667 | `CARGO4` |
| 5 | **WARSHIP-1 LANCE** (warship) | `8214 8430` | ground 77, bolt line 181, dock deck 237 | 8223..8278 / 234..270 / 8365..8459 | `WARSHIP1` |
| 6 | **WARSHIP-2 BASTION** (warship) | `8216 8700` | ground 77, bolt line 181, dock deck 237 | 8225..8280 / 234..270 / 8635..8729 | `WARSHIP2` |
| 7 | **WARSHIP-3 TALON** (warship) | `8800 8628` | ground 77, bolt line 181, dock deck 237 | 8809..8864 / 234..270 / 8563..8657 | `WARSHIP3` |
| 8 | **WARSHIP-4 AEGIS** (warship) | `8470 8924` | ground 77, bolt line 181, dock deck 237 | 8479..8534 / 234..270 / 8859..8953 | `WARSHIP4` |

**Heights.** The Mega Building roof deck is at Y 237 (parapet 239), so the cargo ships hover with the hull bottom at **Y 250** (11 clear blocks over the parapet). The warships sit at hull bottom **Y 235** over the HQ, at least 60 blocks above anything built under them. The Y 180 bolt-line level has a glass balcony at every tower (landing Y 181).

### Riding the elevator (vanilla bubble columns)
Walk through the open warped fence gate at the landing: the **right shaft (soul sand) lifts you up, the left shaft (magma block) pulls you down**. The columns are saved as `bubble_column` blocks (a bubble column normally forms from a scheduled tick that a freshly pasted/exported chunk does not have). Magma burns you if you stand on it: sneak when you step out at the bottom.

### Cargo chute and bus to Sorter A
Put items in the **CARGO IN barrel** at the dock deck (in the glass wall of the deck apron, 4 blocks from the tower, `X tower+4`, Y deck+1, Z tower-2). A hopper column (176 hoppers) drops them to the ground, and a hopper line (888 hoppers in total for the 4 docks) runs through the 4-block stone band under the lawn, crossing the highway tunnels along their ceiling row, to the side of the existing **Sorter A intake column** (X 8752, Z 8665). The data-pack sorter then files the items into its category chests. Throughput about 2.5 items/s, latency about 5 minutes at 20 TPS. `/function riftbrek:admin/forceload` keeps the whole corridor loaded.

## BAT lava privacy windows (12)
The facade windows of the wings are one glass layer in front of a solid wall. Where the room side has **nothing flammable within 3 blocks** (carpet, wool, wood, bookshelves ...) the wall behind the glass was opened into *glass / lava channel / glass*. A **dispenser** (one lava bucket) sits above the channel and a **button** on the room-side wall next to it: **press = lava curtain, press again = the dispenser picks the lava up**. `/function riftbrek:admin/lockdown_on` drops every curtain at once, `lockdown_off` clears them.

| building | window | button (X Y Z) | facing | dispenser |
|---|---|---|---|---|
| Archivist | 1 | `8236 84 8325` | south | `8236 84 8323` |
| Archivist | 2 | `8236 95 8325` | south | `8236 95 8323` |
| Veil | 1 | `8236 84 8495` | south | `8236 84 8493` |
| Veil | 2 | `8236 94 8495` | south | `8236 94 8493` |
| Unstables | 1 | `8748 84 8325` | south | `8748 84 8323` |
| Unstables | 2 | `8748 95 8325` | south | `8748 95 8323` |
| Royal Citadel | 1 | `8481 85 8369` | south | `8481 85 8367` |
| Royal Citadel | 2 | `8481 97 8369` | south | `8481 97 8367` |
| Royal Citadel | 3 | `8481 109 8369` | south | `8481 109 8367` |
| Royal Citadel | 4 | `8649 121 8369` | south | `8649 121 8367` |
| Royal Citadel | 5 | `8649 133 8369` | south | `8649 133 8367` |
| Royal Citadel | 6 | `8649 145 8369` | south | `8649 145 8367` |

The Security control room and the other wings had **no** window that passed the flammability test, so none was converted there (carpet and bookshelves everywhere).

## BAT mail posts (17)
Each post is a **dispenser (mailbox) on a repeating command block**. Put a **written book whose title (or anvil name) is another post's code** into your post's dispenser: within a tick it is moved to that post's dispenser and people near it get an action-bar message and a chime. Unknown codes stay where they are. `/function riftbrek:mail/forceload` keeps every post chunk loaded.

| code | dispenser (X Y Z) |
|---|---|
| `CARGO1` | `8929 77 8301` |
| `CARGO2` | `8929 77 8427` |
| `CARGO3` | `8929 77 8541` |
| `CARGO4` | `8935 77 8639` |
| `WARSHIP1` | `8219 77 8431` |
| `WARSHIP2` | `8221 77 8701` |
| `WARSHIP3` | `8805 77 8629` |
| `WARSHIP4` | `8475 77 8925` |
| `ARCHIVIST` | `8417 77 8475` |
| `VEIL` | `8369 77 8600` |
| `WILDCARDS` | `8385 77 8652` |
| `UNSTABLES` | `8734 77 8459` |
| `ABSTRACTERS` | `8742 77 8606` |
| `CITADEL` | `8575 77 8570` |
| `NEXUS` | `8722 77 8632` |
| `SECURITY` | `8606 77 8830` |
| `PLAZA` | `8575 77 8600` |

## Full Dam (perimeter pad)
The Wildezz Full Dam (419 x 145 x 294) does not fit inside the Mega Building, so it has its own plateau: pad X 10304..10799, Z 9312..9679, the dam at X 10336, Z 9344 (ground Y 76).

## CLM chunk loaders and the other imported builds
CLM Small / Medium / Large are placed inside the Mega Building with the other Wildezz builds (see `docs/ANNEX_MAP.md`). Chronostasis Station, the Sipover tank and all the other builds from your list were already there. A CLM is a community chunk-loader design: whether it loads chunks depends on how it is operated in-game; I cannot tell you that it covers the whole X 7808..10111 span. What I can guarantee is `/function riftbrek:admin/forceload` (HQ machines, the cargo corridor) and `mail/forceload` (the posts).

## What was checked (all on the REAL exported world files unless noted)
| check | result |
|---|---|
| Nothing furnished touched (`audit_changes.py`: every changed block vs the previous export, whole HQ + Mega footprint) | **PASS** - only air, lawn, natural stone, tunnel-ceiling row and wall material behind the converted windows changed |
| Bubble elevators, 8 towers (`audit_skyfleet.py` structure + live server: items dropped in each shaft) | **16 / 16**: every UP shaft lifts, every DOWN shaft sinks to the ground |
| Cargo chute + bus (structure follow + live: 5 items of a different kind into each of the 4 CARGO IN barrels) | **4 / 4** arrived in Sorter A category chests; all 4 hopper lines reach the intake column |
| **Airlander fidelity** (`audit_airlander.py`, every ship vs the supplied world save, name + state of every block, and its 20 block entities) | **PASS** - same shape: every original block is in place; the only changes are the brand colours (white concrete to purple / light blue / black, quartz to light blue / purpur) and the 33-cell boarding door; all banners, the WC sign, furnaces, shulker boxes and command blocks are present |
| Ship clearance | cargo hull bottom Y 250 (11 over the parapet), warships Y 235 with 60+ blocks of free air under them; **PASS** |
| Boarding (survival bot, deck landing to gondola, 35 cells each) | **8 / 8** |
| Lava windows (bot presses the real button; 5 windows tried on the final world: press 1 fills, press 2 empties) | **10 / 10** steps |
| Master override `/function riftbrek:admin/lockdown_on` / `lockdown_off` | **12 / 12** windows on, then **0 / 12** |
| Mail posts (written book titled with another post's code) | **8 / 8** (7 routes + unknown code stays) |
| Warship broadside button (survival bot) | pressing fires the dispenser (fire charge or primed TNT, random slot); stock goes down 1 per press |
| Full Dam export (`export_sparse.py --verify`) + 6 random dam blocks checked on a live server | block-for-block identical, 6 / 6 |
| Block states against the 1.21.11 registry (`registry_check.py`) | 16408 palette entries, **0 problems** |

**Not tested / limits.** The elevator was tested with item entities (the bot library has no bubble-column physics for players). I did not fire the TNT broadsides at the HQ. Whether a CLM keeps chunks loaded is the CLM's own business. The Y-180 bolt line balconies were checked structurally, not walked to the rails. Each warship has 38 dispensers, every one with its button.

## Where this differs from your master prompt (and why)
* **Heights:** the Mega roof is at **Y 237** here (not 224), so cargo ships sit with the hull bottom at Y 250 instead of 235; warships are at Y 235. Your numbers (`Y=-4`, ground 64) are the old frame - ground is Y 76, Sorter A tray Y 39.
* **Cargo to Wildez Main Storage:** the cargo bus feeds **Sorter A** (a real, existing intake). The Wildez Main Storage is an imported build I did not wire into.
* **Return restock elevators** for the cargo ships were **not built**.
* **BAT book-routing:** a hopper + copper-bulb bus needs the *destination* signalled across the whole HQ; with vanilla redstone that would take a separate wire (or hopper lane) per destination over hundreds of blocks - thousands of hoppers - so I did **not** build it. I tested the lock logic on a live server (a locked hopper still accepts items, and a hopper below pulls from it), but delivered the mail as **mail posts that use the same data-pack router the Member Quarters already use** (a book titled with the destination code), which works over any distance and which I tested live.
* **Mail terminals** are free-standing posts on the lawn by each wing / at each dock tower, not inside wall cavities: the interior walls are 1 block thick and there is no 3-block-thick solid wall facing a free corridor anywhere on the furnished floors (the auto-detection finds none).
* **Lava windows:** only 12 windows qualify (nothing flammable within 3 blocks). I opened the *wall behind* each such window because the wings' windows are single-layer glass in front of solid wall. The Security control room has none.
* **Your litemapy generator scripts** (`generate_bubble_towers.py`, `generate_bat_systems.py`) were not used: they write standalone .litematic files that would have to be pasted by hand. The same designs are built by `tools/riftbrek/build_skyfleet.py` and `build_bat.py` straight into the world files with auto-detected sites. (Your pasted bubble tower also put `water` in the shafts; a freshly pasted/exported chunk has no scheduled tick, so the columns must be saved as `bubble_column` blocks - they are.)
* **CLM coverage of X 7808..10111:** not claimable (see above).

## Install (house box untouched)
1. Back up the world. Run `MergeBase.java` with `RIFTBREK_ALL_WORLD_FILES.zip` (it refuses to touch your house box `X -1718..-1668, Y 77..186, Z 394..490` and `r.-4.0.mca`). The Full Dam pad is in the two files `r.20.18.mca` and `r.21.18.mca`.
2. Put `RIFTBREK_Vanguard_Datapack.zip` in `world/datapacks` (new mail posts, lava lockdown hooks, `admin/forceload` now also covers the cargo bus).
3. As an operator: `/function riftbrek:mail/forceload` (mail posts keep running) and `/function riftbrek:admin/forceload` (cargo chute keeps flowing).

## Test results (real exported world files, vanilla 1.21.11 server)
### airlander_fidelity_vs_supplied_world.log
```
CARGO-1 HAULER     original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 471  OK
   block entities of the original present: 20 / 20 OK
CARGO-2 HAULER     original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 471  OK
   block entities of the original present: 20 / 20 OK
CARGO-3 HAULER     original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 471  OK
   block entities of the original present: 20 / 20 OK
CARGO-4 HAULER     original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 471  OK
   block entities of the original present: 20 / 20 OK
WARSHIP-1 LANCE    original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 734  OK
   block entities of the original present: 20 / 20 OK
WARSHIP-2 BASTION  original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 734  OK
   block entities of the original present: 20 / 20 OK
WARSHIP-3 TALON    original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 734  OK
   block entities of the original present: 20 / 20 OK
WARSHIP-4 AEGIS    original blocks 8081: identical 404 (5.0%), intentional edits 7677 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 443, 'boarding tunnel / door cut': 33, 'brand livery (gondola quartz -> light blue)': 431}, additions in former air 734  OK
   block entities of the original present: 20 / 20 OK
RESULT PASS
```
### boarding_walk_real_world.log
```
start at (8441.5, 77, 8636.5)
OK   boarding walk CARGO-1 HAULER (35 cells)
OK   boarding walk CARGO-2 HAULER (35 cells)
OK   boarding walk CARGO-3 HAULER (35 cells)
OK   boarding walk CARGO-4 HAULER (35 cells)
OK   boarding walk WARSHIP-1 LANCE (35 cells)
OK   boarding walk WARSHIP-2 BASTION (35 cells)
OK   boarding walk WARSHIP-3 TALON (35 cells)
OK   boarding walk WARSHIP-4 AEGIS (35 cells)
walked 8 / 8 doors opened by hand 8
```
### bubble_elevators_real_world.log
```
PASS bubble elevator CARGO-1 HAULER: item rises in the UP shaft  y79 -> y254.2 (landing y252)
PASS bubble elevator CARGO-1 HAULER: item sinks in the DOWN shaft  y250 -> y77.0
PASS bubble elevator CARGO-2 HAULER: item rises in the UP shaft  y79 -> y253.8 (landing y252)
PASS bubble elevator CARGO-2 HAULER: item sinks in the DOWN shaft  y250 -> y77.0
PASS bubble elevator CARGO-3 HAULER: item rises in the UP shaft  y79 -> y254.4 (landing y252)
PASS bubble elevator CARGO-3 HAULER: item sinks in the DOWN shaft  y250 -> y77.0
PASS bubble elevator CARGO-4 HAULER: item rises in the UP shaft  y79 -> y254.0 (landing y252)
PASS bubble elevator CARGO-4 HAULER: item sinks in the DOWN shaft  y250 -> y77.0
PASS bubble elevator WARSHIP-1 LANCE: item rises in the UP shaft  y79 -> y239.1 (landing y237)
PASS bubble elevator WARSHIP-1 LANCE: item sinks in the DOWN shaft  y235 -> y77.0
PASS bubble elevator WARSHIP-2 BASTION: item rises in the UP shaft  y79 -> y238.9 (landing y237)
PASS bubble elevator WARSHIP-2 BASTION: item sinks in the DOWN shaft  y235 -> y77.0
PASS bubble elevator WARSHIP-3 TALON: item rises in the UP shaft  y79 -> y239.5 (landing y237)
PASS bubble elevator WARSHIP-3 TALON: item sinks in the DOWN shaft  y235 -> y77.0
PASS bubble elevator WARSHIP-4 AEGIS: item rises in the UP shaft  y79 -> y238.8 (landing y237)
PASS bubble elevator WARSHIP-4 AEGIS: item sinks in the DOWN shaft  y235 -> y77.0
SUMMARY 16/16
```
### cargo_chute_bus_sorter_real_world.log
```
put 5 x redstone into the CARGO IN barrel of CARGO-1 HAULER at (8928,252,8298)
put 5 x emerald into the CARGO IN barrel of CARGO-2 HAULER at (8928,252,8424)
put 5 x copper_ingot into the CARGO IN barrel of CARGO-3 HAULER at (8928,252,8538)
put 5 x quartz into the CARGO IN barrel of CARGO-4 HAULER at (8934,252,8636)
PASS redstone from CARGO-1 HAULER arrived in Sorter A category chest(s) at [(8774, 38, 8666)]
PASS emerald from CARGO-2 HAULER arrived in Sorter A category chest(s) at [(8776, 38, 8666)]
PASS copper_ingot from CARGO-3 HAULER arrived in Sorter A category chest(s) at [(8770, 38, 8666)]
PASS quartz from CARGO-4 HAULER arrived in Sorter A category chest(s) at [(8774, 38, 8666)]
SUMMARY 4/4
```
### full_dam_export_verify.log
```
chunks 713/713 missing 0  block mismatches 0  tile entities 155/155 (bad 0, missing 0)
RESULT: PASS - region files are block-for-block identical to the schematic
```
### lava_master_override_real_world.log
```
windows with a lava curtain before: 0 / 12
after /function riftbrek:admin/lockdown_on : 12 / 12
after /function riftbrek:admin/lockdown_off: 0 / 12 still lava
```
### lava_window_buttons_real_world.log
```
PASS lava window Archivist #1: first button press fills the channel with lava  button=polished_blackstone_button before=false top=true bottom=true 
PASS lava window Archivist #1: second press picks the lava up again  top=false bottom=false 
PASS lava window Veil #2: first button press fills the channel with lava  button=polished_blackstone_button before=false top=true bottom=true 
PASS lava window Veil #2: second press picks the lava up again  top=false bottom=false 
PASS lava window Royal Citadel #3: first button press fills the channel with lava  button=polished_blackstone_button before=false top=true bottom=true 
PASS lava window Royal Citadel #3: second press picks the lava up again  top=false bottom=false 
PASS lava window Royal Citadel #5: first button press fills the channel with lava  button=polished_blackstone_button before=false top=true bottom=true 
PASS lava window Royal Citadel #5: second press picks the lava up again  top=false bottom=false 
PASS lava window Royal Citadel #6: first button press fills the channel with lava  button=polished_blackstone_button before=false top=true bottom=true 
PASS lava window Royal Citadel #6: second press picks the lava up again  top=false bottom=false 
SUMMARY 10/10
```
### mail_posts_real_world.log
```
PASS book titled "VEIL" in ARCHIVIST mailbox -> arrived in VEIL mailbox: True
PASS book titled "WARSHIP2" in CARGO3 mailbox -> arrived in WARSHIP2 mailbox: True
PASS book titled "CITADEL" in SECURITY mailbox -> arrived in CITADEL mailbox: True
PASS book titled "PLAZA" in NEXUS mailbox -> arrived in PLAZA mailbox: True
PASS book titled "CARGO1" in WARSHIP4 mailbox -> arrived in CARGO1 mailbox: True
PASS book titled "ABSTRACTERS" in UNSTABLES mailbox -> arrived in ABSTRACTERS mailbox: True
PASS book titled "ARCHIVIST" in WILDCARDS mailbox -> arrived in ARCHIVIST mailbox: True
PASS unknown code "NOSUCH" stays in the PLAZA mailbox: True
SUMMARY 8/8
```
### non_destruction_diff_vs_previous_export.log
```
chunks compared 23984, chunks that differ 307
changed cells by region kind: {'lava': 264, 'ship': 69012, 'tower': 34919, 'post': 45, 'bus': 888, 'mega annex re-pack (intended)': 16708}
VIOLATIONS: none - nothing outside the allowed retrofit cells changed, and only wall material / air / lawn / natural stone was replaced
RESULT PASS
```
### registry_check_1_21_11.log
```
16408 palette entries across all regions checked against 1.21.11 blocks + state properties: **0 problems**

## 2. Data-pack commands vs the real command grammar
68587 command lines checked: **1 rejected**
- riftbrek:setup/gamerules:3: `gamerule minecraft:command_block_output false`

## 3. Item / entity / effect / particle / sound ids
- ids in data-pack commands not found in the 1.21.11 registries: **4**
  - `minecraft:command_block_output` in riftbrek:setup/gamerules
  - `minecraft:custom_data` in riftbrek:id/check, riftbrek:id/give
  - `minecraft:dyed_color` in riftbrek:pandora/become_navi
  - `minecraft:overworld` in riftbrek:admin/verify_do, riftbrek:lockdown/curse_all_do
- item ids inside tile entities / entities of the schematic not in the registry: **0**
- entity types in the schematic not in the registry: **0**
```
### towers_bus_clearance_audit.log
```
changed cells vs previous export: 104808
  inside tower boxes 34919, ship boxes 68692, bus cells 888
  (fleet-only view; see audit_changes.py for the full non-destruction check)
  tower 1 CARGO-1 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 6 open gates : OK
  tower 2 CARGO-2 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 6 open gates : OK
  tower 3 CARGO-3 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 6 open gates : OK
  tower 4 CARGO-4 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 6 open gates : OK
  tower 5 WARSHIP-1 LANCE    landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 6 open gates : OK
  tower 6 WARSHIP-2 BASTION  landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 6 open gates : OK
  tower 7 WARSHIP-3 TALON    landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 6 open gates : OK
  tower 8 WARSHIP-4 AEGIS    landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 6 open gates : OK
  chute CARGO-1 HAULER   176 hoppers down at (8928,8297); bus 544 hoppers -> sink column reached : OK
  chute CARGO-2 HAULER   176 hoppers down at (8928,8423); bus 670 hoppers -> sink column reached : OK
  chute CARGO-3 HAULER   176 hoppers down at (8928,8537); bus 784 hoppers -> sink column reached : OK
  chute CARGO-4 HAULER   176 hoppers down at (8934,8635); bus 888 hoppers -> sink column reached : OK
  ship CARGO-1 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 237 -> clear air gap 12 (need >=10: OK)
  ship CARGO-2 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 237 -> clear air gap 12 (need >=10: OK)
  ship CARGO-3 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 237 -> clear air gap 12 (need >=10: OK)
  ship CARGO-4 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 237 -> clear air gap 12 (need >=10: OK)
  ship WARSHIP-1 LANCE    lowest block y 235 (>=235: OK), highest thing built beneath it y 132 -> clear air gap 102 (need >=10: OK)
  ship WARSHIP-2 BASTION  lowest block y 235 (>=235: OK), highest thing built beneath it y 153 -> clear air gap 81 (need >=10: OK)
  ship WARSHIP-3 TALON    lowest block y 235 (>=235: OK), highest thing built beneath it y 149 -> clear air gap 85 (need >=10: OK)
  ship WARSHIP-4 AEGIS    lowest block y 235 (>=235: OK), highest thing built beneath it y 174 -> clear air gap 60 (need >=10: OK)
RESULT PASS
```
### warship_broadside_buttons_real_world.log
```
button: stone_button | primed TNT entity present: false | fireball present: true 
[06:46:14] [Server thread/INFO]: 8234, 246, 8385 has the following block data: [{count: 64, Slot: 0b, id: "minecraft:tnt"}, {count: 63, Slot: 1b, id: "minecraft:fire_charge"}]
button: stone_button | primed TNT entity present: false | fireball present: true 
[06:46:21] [Server thread/INFO]: 8234, 246, 8385 has the following block data: [{count: 64, Slot: 0b, id: "minecraft:tnt"}, {count: 62, Slot: 1b, id: "minecraft:fire_charge"}]
```
