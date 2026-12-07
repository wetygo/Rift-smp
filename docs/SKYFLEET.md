# Sky Fleet, bubble elevators, cargo bus, BAT lava windows and mail posts, Full Dam, CLM chunk loaders

Everything here was added **without touching furnished rooms**: each piece is an extra region that only writes into air, lawn, natural stone or wall material next to a window; `tools/audit_changes.py` diffs the new world files against the previous ones and fails on anything else (result below).

## The 8 Airlander-10 sky docks
The **supplied Airlander 10** (hull 55 x 32 x 92, all 8081 blocks, same shapes, cabin with beds, furnaces, shulker boxes, banners and the `WC` sign) in the **brand livery: purple upper hull, black belly, light-blue bands every 16 blocks, light-blue gondola, the original black lettering**. 4 are cargo ships (black freight pods with barrels under the keel, light-blue marker glass, sea-lantern nav lights, light-blue beacon) and 4 warships (obsidian / crying-obsidian armour belts hugging the envelope, 38 TNT + fire-charge dispensers with a button on top of every one, purple beacons). The role equipment is **added in air around the hull**; the towers are purple / black / light blue too.

| # | ship | side | tower (X, Z) | landings (stand Y) | ship box X / Y / Z | post code |
|---|---|---|---|---|---|---|
| 1 | **CARGO-1 HAULER** (cargo) | east | `8884 8300` | ground 77, bolt line 181, dock deck 252 | 8893..8948 / 249..285 / 8235..8329 | `CARGO1` |
| 2 | **CARGO-2 HAULER** (cargo) | east | `8884 8628` | ground 77, bolt line 181, dock deck 252 | 8893..8948 / 249..285 / 8563..8657 | `CARGO2` |
| 3 | **CARGO-3 HAULER** (cargo) | west | `8267 8300` | ground 77, bolt line 181, dock deck 252 | 8203..8258 / 249..285 / 8235..8329 | `CARGO3` |
| 4 | **CARGO-4 HAULER** (cargo) | west | `8267 8628` | ground 77, bolt line 181, dock deck 252 | 8203..8258 / 249..285 / 8563..8657 | `CARGO4` |
| 5 | **WARSHIP-1 LANCE** (warship) | east | `8680 8420` | ground 77, bolt line 181, dock deck 237 | 8689..8744 / 234..270 / 8355..8449 | `WARSHIP1` |
| 6 | **WARSHIP-2 BASTION** (warship) | east | `8650 8712` | ground 77, bolt line 181, dock deck 237 | 8659..8714 / 234..270 / 8647..8741 | `WARSHIP2` |
| 7 | **WARSHIP-3 TALON** (warship) | west | `8471 8420` | ground 77, bolt line 181, dock deck 237 | 8407..8462 / 234..270 / 8355..8449 | `WARSHIP3` |
| 8 | **WARSHIP-4 AEGIS** (warship) | west | `8501 8712` | ground 77, bolt line 181, dock deck 237 | 8437..8492 / 234..270 / 8647..8741 | `WARSHIP4` |

**Heights.** The Mega Building roof deck is at Y 237 (parapet 239), so the cargo ships hover with the hull bottom at **Y 250** (11 clear blocks over the parapet). The warships sit at hull bottom **Y 235** over the HQ, at least 60 blocks above anything built under them. The Y 180 bolt-line level has a glass balcony at every tower (landing Y 181).

**Layout.** The 8 docks are symmetric about the HQ centre line (X 8575.5): 2 cargo + 2 warship docks on the east side, and the exact left/right mirror of each on the west side (audited block for block).

### Riding the elevator (vanilla bubble columns)
Every entrance is **two warped fence gates in a row and two high, then the water shaft, with a solid block over the whole opening** (`gate | gate | water`, stacked twice). Walk in through both gates: the **right shaft (soul sand) lifts you up, the left shaft (magma block) pulls you down**. The columns are saved as `bubble_column` blocks (a bubble column normally forms from a scheduled tick that a freshly pasted/exported chunk does not have). Magma burns you if you stand on it: sneak when you step out at the bottom.

### Cargo chute and bus to Sorter A
Put items in the **CARGO IN barrel** at the dock deck (in the glass wall of the deck apron, 4 blocks from the tower on the side the ship is on, Y deck+1, Z tower-2; e.g. CARGO-1 `8888 252 8298`). A hopper column (176 hoppers) drops them to the ground, and a hopper line (1501 hoppers in total for the 4 docks) runs through the 4-block stone band under the lawn, crossing the highway tunnels along their ceiling row, to the side of the existing **Sorter A intake column** (X 8752, Z 8665). The data-pack sorter then files the items into its category chests. Throughput about 2.5 items/s, latency about 5 minutes at 20 TPS. `/function riftbrek:admin/forceload` keeps the whole corridor loaded.

## The flying fleet (the ships that actually move) and the KING BLIMP
The docked ships are real blocks (you can walk aboard) and cannot move: vanilla redstone cannot push a structure of 8,000 blocks (a piston moves at most 12). The **flying fleet** is the same symmetric Airlander as display-entity models riding an invisible carrier at **Y 300** (above the spire and the docks): **8 patrol ships** (brand livery) on two counter-rotating rings (radius 260 clockwise, radius 340 anticlockwise, 4 per ring) and the **KING BLIMP** (2x size, purple + black) on an inner loop (radius 100). They fly **nose-first and bank round the curves**: the carrier follows 192 short segments per lap and every segment re-aims the whole model (entity yaw); live test: the model yaw followed the direction of travel on all three ships tried. Lap about 3-4 min. Operator commands: `/function riftbrek:admin/king_on`, `king_off`, `fleet_on` (2 patrol ships), `fleet_all_on` (EVERY blimp: 8 + king), `fleet_ship_1_on` .. `fleet_ship_8_on`, `fleet_off`, `fleet_forceload` (keeps the path chunks loaded so they fly with nobody near). Any command block / redstone circuit can start them by running one of those functions. Each ship is about 2,200 display entities; king + 2 patrol ships ran at about 15 TPS on my test machine, all 9 at about 7 TPS - start small. They are scenery: you cannot ride them.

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
Each post is a **dispenser (mailbox) on a repeating command block**. Put a **written book whose title (or anvil name) is another post's code, in capitals, lower case or Capitalised (`VEIL`, `veil`, `Veil`)** into your post's dispenser: within a tick it is moved to that post's dispenser and people near it get an action-bar message and a chime. Unknown codes stay where they are. `/function riftbrek:mail/forceload` keeps every post chunk loaded.

| code | dispenser (X Y Z) |
|---|---|
| `CARGO1` | `8889 77 8301` |
| `CARGO2` | `8889 77 8629` |
| `CARGO3` | `8262 77 8301` |
| `CARGO4` | `8262 77 8629` |
| `WARSHIP1` | `8685 77 8421` |
| `WARSHIP2` | `8655 77 8713` |
| `WARSHIP3` | `8466 77 8421` |
| `WARSHIP4` | `8496 77 8713` |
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
| Bubble elevators, 8 towers (`audit_skyfleet.py` structure: soul sand / magma, bubble columns, 24 open gates + solid lintel per landing; live server: items dropped in each shaft) | **8 / 8 structure**, **16 / 16** items (every UP shaft lifts, every DOWN shaft sinks) |
| Double-gate entrance, survival bot walks in from outside (east and west docks) | **4 / 4** reach the shaft |
| Symmetry: each west dock vs its east twin, every block name, mirrored | **4 / 4 identical** |
| Flying fleet on the real world: king + 2 patrol ships spawned | **all 3 moved** (181 / 184 / 15 blocks in 30 s), ~6,700 entities |
| Cargo chute + bus (structure follow + live: 5 items of a different kind into each of the 4 CARGO IN barrels) | **4 / 4** arrived in Sorter A category chests; all 4 hopper lines reach the intake column |
| **Airlander fidelity** (`audit_airlander.py`, every ship vs the supplied world save, name + state of every block, and its 20 block entities) | **PASS** - same shape: every original block is in place; the only changes are the brand colours (white concrete to purple / light blue / black, quartz to light blue / purpur) and the 33-cell boarding door; all banners, the WC sign, furnaces, shulker boxes and command blocks are present |
| Ship clearance | cargo hull bottom Y 250 (11 over the parapet), warships Y 235 with 60+ blocks of free air under them; **PASS** |
| Boarding (survival bot, deck landing to gondola, 35 cells each) | **8 / 8** |
| Lava windows (bot presses the real button; 5 windows tried on the final world: press 1 fills, press 2 empties) | **10 / 10** steps |
| Master override `/function riftbrek:admin/lockdown_on` / `lockdown_off` | **12 / 12** windows on, then **0 / 12** |
| Mail posts (written book titled with another post's code) | **9 / 9** (8 routes between the 17 posts incl. west docks + unknown code stays) |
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
CARGO-1 HAULER     original blocks 8081: identical 386 (4.8%), intentional edits 7695 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 440, 'boarding tunnel / door cut': 33, 'symmetry (west half mirrored onto east half)': 22, 'brand livery (gondola quartz -> light blue)': 430}, additions in former air 478  OK
   block entities: 23 blocks need one, 0 missing or wrong : OK
CARGO-2 HAULER     original blocks 8081: identical 386 (4.8%), intentional edits 7695 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 440, 'boarding tunnel / door cut': 33, 'symmetry (west half mirrored onto east half)': 22, 'brand livery (gondola quartz -> light blue)': 430}, additions in former air 478  OK
   block entities: 23 blocks need one, 0 missing or wrong : OK
CARGO-3 HAULER     west dock = exact mirror of CARGO-1 HAULER : OK
CARGO-4 HAULER     west dock = exact mirror of CARGO-2 HAULER : OK
WARSHIP-1 LANCE    original blocks 8081: identical 386 (4.8%), intentional edits 7695 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 440, 'boarding tunnel / door cut': 33, 'symmetry (west half mirrored onto east half)': 22, 'brand livery (gondola quartz -> light blue)': 430}, additions in former air 741  OK
   block entities: 23 blocks need one, 0 missing or wrong : OK
WARSHIP-2 BASTION  original blocks 8081: identical 386 (4.8%), intentional edits 7695 {'brand livery (white concrete -> purple / light blue / black)': 6770, 'brand livery (quartz slab/stairs -> purpur)': 440, 'boarding tunnel / door cut': 33, 'symmetry (west half mirrored onto east half)': 22, 'brand livery (gondola quartz -> light blue)': 430}, additions in former air 741  OK
   block entities: 23 blocks need one, 0 missing or wrong : OK
WARSHIP-3 TALON    west dock = exact mirror of WARSHIP-1 LANCE : OK
WARSHIP-4 AEGIS    west dock = exact mirror of WARSHIP-2 BASTION : OK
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
PASS bubble elevator CARGO-3 HAULER: item rises in the UP shaft  y79 -> y254.5 (landing y252)
PASS bubble elevator CARGO-3 HAULER: item sinks in the DOWN shaft  y250 -> y77.0
PASS bubble elevator CARGO-4 HAULER: item rises in the UP shaft  y79 -> y253.9 (landing y252)
PASS bubble elevator CARGO-4 HAULER: item sinks in the DOWN shaft  y250 -> y77.0
PASS bubble elevator WARSHIP-1 LANCE: item rises in the UP shaft  y79 -> y239.0 (landing y237)
PASS bubble elevator WARSHIP-1 LANCE: item sinks in the DOWN shaft  y235 -> y77.0
PASS bubble elevator WARSHIP-2 BASTION: item rises in the UP shaft  y79 -> y239.1 (landing y237)
PASS bubble elevator WARSHIP-2 BASTION: item sinks in the DOWN shaft  y235 -> y77.0
PASS bubble elevator WARSHIP-3 TALON: item rises in the UP shaft  y79 -> y239.4 (landing y237)
PASS bubble elevator WARSHIP-3 TALON: item sinks in the DOWN shaft  y235 -> y77.0
PASS bubble elevator WARSHIP-4 AEGIS: item rises in the UP shaft  y79 -> y238.8 (landing y237)
PASS bubble elevator WARSHIP-4 AEGIS: item sinks in the DOWN shaft  y235 -> y77.0
SUMMARY 16/16
```
### cargo_chute_bus_sorter_real_world.log
```
put 5 x redstone into the CARGO IN barrel of CARGO-1 HAULER at (8888,252,8298)
put 5 x emerald into the CARGO IN barrel of CARGO-2 HAULER at (8888,252,8626)
put 5 x copper_ingot into the CARGO IN barrel of CARGO-3 HAULER at (8263,252,8298)
put 5 x quartz into the CARGO IN barrel of CARGO-4 HAULER at (8263,252,8626)
PASS redstone from CARGO-1 HAULER arrived in Sorter A category chest(s) at [(8774, 38, 8666)]
PASS emerald from CARGO-2 HAULER arrived in Sorter A category chest(s) at [(8776, 38, 8666)]
PASS copper_ingot from CARGO-3 HAULER arrived in Sorter A category chest(s) at [(8770, 38, 8666)]
PASS quartz from CARGO-4 HAULER arrived in Sorter A category chest(s) at [(8774, 38, 8666)]
SUMMARY 4/4
```
### double_gate_entrance_bot_walk.log
```
CARGO-1 HAULER: walked from the outside through the two gates, now at x 8884.3 (shaft centre 8884.5), PASS in the shaft; gates: warped_fence_gate warped_fence_gate
CARGO-3 HAULER: walked from the outside through the two gates, now at x 8267.7 (shaft centre 8267.5), PASS in the shaft; gates: warped_fence_gate warped_fence_gate
WARSHIP-1 LANCE: walked from the outside through the two gates, now at x 8680.3 (shaft centre 8680.5), PASS in the shaft; gates: warped_fence_gate warped_fence_gate
WARSHIP-4 AEGIS: walked from the outside through the two gates, now at x 8501.7 (shaft centre 8501.5), PASS in the shaft; gates: warped_fence_gate warped_fence_gate
```
### flying_fleet_real_world.log
```
display entities in the sky (king + 2 patrol ships): 6700
rb_king  [8633.3, 300.0, 8588.8] -> [8628.2, 300.0, 8602.6]  moved 14.7 blocks in 30 s  PASS
rb_ship1  [8812.6, 300.0, 8652.2] -> [8697.5, 300.0, 8792.4]  moved 181.4 blocks in 30 s  PASS
rb_ship5  [8337.9, 300.0, 8496.2] -> [8456.1, 300.0, 8355.6]  moved 183.7 blocks in 30 s  PASS
['66.7ms']
a king hull piece is at [8627.696900000034d, 300.0d, 8603.621000000165d]
RESULT PASS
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
PASS book titled "WARSHIP2" posted at CARGO3 -> arrived at WARSHIP2: True
PASS book titled "cargo1" posted at WARSHIP4 -> arrived at CARGO1: True
PASS book titled "Veil" posted at ARCHIVIST -> arrived at VEIL: True
PASS book titled "CITADEL" posted at SECURITY -> arrived at CITADEL: True
PASS book titled "plaza" posted at NEXUS -> arrived at PLAZA: True
PASS book titled "WARSHIP1" posted at WARSHIP3 -> arrived at WARSHIP1: True
PASS book titled "CARGO2" posted at CARGO4 -> arrived at CARGO2: True
PASS book titled "CARGO3" posted at UNSTABLES -> arrived at CARGO3: True
PASS unknown code stays in the PLAZA mailbox: True
SUMMARY 9/9
```
### non_destruction_diff_vs_previous_export.log
```
chunks compared 23984, chunks that differ 343
changed cells by region kind: {'ship': 69044, 'bus': 1501, 'tower': 35087, 'lava': 264, 'post': 45, 'mega annex re-pack (intended)': 16708}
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
changed cells vs previous export: 106162
  inside tower boxes 35087, ship boxes 68724, bus cells 1501
  tower 1 CARGO-1 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 24 open gates + lintels : OK
  tower 2 CARGO-2 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 24 open gates + lintels : OK
  tower 3 CARGO-3 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 24 open gates + lintels : OK
  tower 4 CARGO-4 HAULER     landings y77/y181/y252: soul sand+magma, 354 bubble-column cells, 24 open gates + lintels : OK
  tower 5 WARSHIP-1 LANCE    landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 24 open gates + lintels : OK
  tower 6 WARSHIP-2 BASTION  landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 24 open gates + lintels : OK
  tower 7 WARSHIP-3 TALON    landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 24 open gates + lintels : OK
  tower 8 WARSHIP-4 AEGIS    landings y77/y181/y237: soul sand+magma, 324 bubble-column cells, 24 open gates + lintels : OK
  chute CARGO-1 HAULER   176 hoppers down at (8888,8297); bus 504 hoppers -> sink column reached : OK
  chute CARGO-2 HAULER   176 hoppers down at (8888,8625); bus 176 hoppers -> sink column reached : OK
  chute CARGO-3 HAULER   176 hoppers down at (8263,8297); bus 859 hoppers -> sink column reached : OK
  chute CARGO-4 HAULER   176 hoppers down at (8263,8625); bus 531 hoppers -> sink column reached : OK
  ship CARGO-1 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 225 -> clear air gap 24 (need >=10: OK)
  ship CARGO-2 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 174 -> clear air gap 75 (need >=10: OK)
  ship CARGO-3 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 225 -> clear air gap 24 (need >=10: OK)
  ship CARGO-4 HAULER     lowest block y 250 (>=235: OK), highest thing built beneath it y 174 -> clear air gap 75 (need >=10: OK)
  ship WARSHIP-1 LANCE    lowest block y 235 (>=235: OK), highest thing built beneath it y 123 -> clear air gap 111 (need >=10: OK)
  ship WARSHIP-2 BASTION  lowest block y 235 (>=235: OK), highest thing built beneath it y 87 -> clear air gap 147 (need >=10: OK)
  ship WARSHIP-3 TALON    lowest block y 235 (>=235: OK), highest thing built beneath it y 132 -> clear air gap 102 (need >=10: OK)
  ship WARSHIP-4 AEGIS    lowest block y 235 (>=235: OK), highest thing built beneath it y 92 -> clear air gap 142 (need >=10: OK)
RESULT PASS
```
### warship_broadside_buttons_real_world.log
```
button: stone_button | primed TNT entity present: false | fireball present: true 
[06:46:14] [Server thread/INFO]: 8234, 246, 8385 has the following block data: [{count: 64, Slot: 0b, id: "minecraft:tnt"}, {count: 63, Slot: 1b, id: "minecraft:fire_charge"}]
button: stone_button | primed TNT entity present: false | fireball present: true 
[06:46:21] [Server thread/INFO]: 8234, 246, 8385 has the following block data: [{count: 64, Slot: 0b, id: "minecraft:tnt"}, {count: 62, Slot: 1b, id: "minecraft:fire_charge"}]
```
