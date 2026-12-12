# Installation

## MOD INSTALL (current: mod 1.2.0, no data pack)
See `RIFTBREK_MOD_PACKAGE.zip` -> INSTALL_MOD.txt: Fabric + `mods/riftbrek-vanguard-1.2.0.jar` + `fabric-api.jar`, world files from `RIFTBREK_ALL_WORLD_FILES.zip` (MergeBase.java for an existing world). The mod carries all functions, so step 3 below (data pack) is NOT needed. Maps: `/riftmap all`, Map Room in the HQ throne hall (docs/MAPS.md).

## QUICK INSTALL (older - world files + data pack)
Minecraft Java 1.21.11. Back up your world first, and close it / stop the server.
1. Unzip `RIFTBREK_ALL_WORLD_FILES.zip` into a new folder (it holds `region/` and `entities/`).
2. Into an EXISTING world, merge safely (Java 17+):
   `java install/MergeBase.java "<your world folder>" "<unzipped folder>" --dry-run`, read the plan, then run it again without `--dry-run`.
   It checks every file first, backs up what it changes (`<world>/riftbrek_backup_<time>/`), stops if one of YOUR chunks is in the way (only `--replace-existing` overrides that),
   and never writes the owner's house box (X -1718..-1668, Z 394..490): such chunks are skipped and reported. Into a NEW empty world you can copy `region/` and `entities/` straight in.
3. Copy `RIFTBREK_Vanguard_Datapack.zip` (unzipped NOT) into `<world>/datapacks/`, then `/reload` (`/datapack list enabled` shows `file/RIFTBREK_Vanguard_Datapack.zip`).
4. Servers: `enable-command-block=true` in `server.properties`, restart. Once: `/gamerule command_block_output false`.
5. As OP, once: `/function riftbrek:admin/origin {x:8192,z:8192}`, `/function riftbrek:admin/forceload` (HQ machines + the cargo corridor), `/function riftbrek:mail/forceload` (mail posts).
6. Look around: `/tp @s 8575 77 8962` (HQ gate), `/tp @s 8884 77 8300` (a sky-dock tower), docs/SKYFLEET.md for the fleet, flying ships (`/function riftbrek:admin/fleet_on` then `queen_on`), mail posts, lava windows.
Then continue with section 5 (first-run configuration) below.

---
# (older) Installation by schematic - kept for reference

## 0. Requirements
Minecraft Java 1.21.11 · Fabric Loader + Fabric API · Litematica (+ MaLiLib) for 1.21.11 · ≥ 6 GB RAM for the client when placing the whole schematic
(it is 768×384×768 = 226 M blocks, ~60 M non-air).

## 1. Create a disposable creative world
**Single-player + Essential (host's client runs the world):** command blocks work in single-player when cheats are on, so `enable-command-block` needs no edit. You (host) are OP. Invited friends are *not* OP — that is intended: they only use `/trigger rb_req set N`. Everything only runs near loaded chunks, i.e. near the host and guests, so run the forceload step below.

Use a **flat/void world** so the 768×768 footprint is empty. Back up anything else. Server owners: set in `server.properties`
```
enable-command-block=true
```
(without it every door, sorter and pad is dead) and restart. Add yourself as OP.

## 2. Data pack
Copy `RIFTBREK_Vanguard_Datapack.zip` **unextracted** into `<world>/datapacks/`, then `/reload`, then `/datapack list enabled`
(look for `file/RIFTBREK_Vanguard_Datapack.zip`). Chat shows `[RIFTBREK] Vanguard datapack loaded.` Check the log for load errors.
Then (once):
```
/gamerule command_block_output false
```
(1.21.11 snake_case name; the pack also tries to set it). This stops command-block feedback spamming OPs.

## 3. Schematic
1. Put `RIFTBREK_Vanguard_Headquarters_MASTER.litematic` in `.minecraft/schematics/`.
2. Litematica → Load Schematic → place it. **Origin Y must be -64** (so B12 sits on the world floor; the ground surface is then world Y 32; the top is Y 319 = build limit). X/Z origin is your choice — pick a corner.
3. In Litematica's settings turn **Paste replace behavior = All** (the schematic's air clears the site). Open the Schematic Placement and press *Paste schematic in world (creative)* with the player at the origin (be OP, creative). Pasting 132 M blocks takes a while and may require paste-in-sections: use *Placement → Sub-regions / “paste layers”* if the client struggles.
4. Command blocks are pasted with their command text and `auto=1`; they start running immediately.

## 4. Keep the machines loaded
Command blocks and hoppers only run in loaded chunks. Stand nearby or `/forceload add x1 z1 x2 z2` the rectangles in `docs/MODULE_INDEX.md` (add your origin X/Z). Spawn chunks near the origin are loaded automatically.

## 4b. Force-load the machines (recommended)
```
/function riftbrek:admin/origin {x:<world X of schematic local 0>,z:<world Z of local 0>}
/function riftbrek:admin/forceload
```
(`admin/forceload_off` undoes it.) Keeps sorters, industry, synthesis hall, checkpoint and the blimp lane running when nobody is close.

## 4c. Flying ships
The old rideable blimp was removed. The flying fleet and the QUEEN BLIMP are `/function riftbrek:admin/queen_on`, `fleet_on`, `fleet_off` (see docs/SKYFLEET.md).

## 5. First-run configuration (as OP)
```
/function riftbrek:admin/register {mc:"wetygo",discord:"your_discord",faction:"birds"}
/function riftbrek:admin/royal {mc:"wetygo"}
/function riftbrek:admin/register {mc:"SomeMember",discord:"their_discord",faction:"unstables"}
```
Players then use `/trigger rb_req set 1` (ID book), `... set 2` (faction kit), `... set 9` (help). Full list: `docs/COMMAND_HANDBOOK.md`.

## 6. Smoke test (15 minutes) → `docs/TEST_REPORT.md`
