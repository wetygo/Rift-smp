# Worker brief — building one RIFTBREK Vanguard headquarters

You are one of 8 parallel workers. The lead (not you) owns: the site plan, the Queen's Castle, street/transit connectors between buildings, the perimeter wall, the datapack/governance, the master package and git. **Do not run git. Do not edit files other than your own listed below.**

## Read first (in this order)
1. `docs/vanguard/MASTER_SPEC_SECTIONS_01-22.md` (owner's spec, your section) and `docs/vanguard/spec/*` (01_MASTER_SPEC, 02_BUILDINGS.json, 03_MECHANICS_AND_ACCEPTANCE.md = **your contract**, 04_GOVERNANCE).
2. `tools/riftbrek/vg_common.py` — the framework (Building class: terrain / shell / facade / floors / transit_stubs / save, room helpers, site plan). Example of a finished multi-floor building built the same way: `tools/riftbrek/hb_district.py` (floors, council hall, maze, Hades temple, rail loop, hub) and `tools/riftbrek/hb_isle.py`, `camp_temple.py`, `camp_pieces.py` (halls, towers, arenas, farms, basins, colossal statue).
3. `docs/BUILD_QUALITY.md` — `fixup.py` runs automatically on save (stair corner shapes, bars/panes/fences connect, supports behind ladders/buttons, fluids sealed, door halves). Still follow the rules below when you place blocks.

## What you deliver
* `tools/riftbrek/vg_<key>.py` with `build(out_dir)` and a `__main__` (`PYTHONPATH=tools python3 -m riftbrek.vg_<key> <outdir>`): the building as ONE canvas litematic via `vg_common.Building` (canvas size/origin are fixed by `vg_common.SPEC`; do not change them).
* Outputs in `$SP/vg/<key>/` (SP = `/tmp/claude-0/-home-user-Rift-smp/c0c70918-fd99-5a53-b0c8-00ee66e581e0/scratchpad`): `RIFTBREK_VG_<KEY>.litematic` + `.sites.json` (every floor Fk/Bk and every key room, door, machine input/output as a standing-cell site; `causeway south` seed is set by `facade()`), audit logs.
* `docs/vanguard/buildings/<key>.md`: coordinates (world), floor schedule with stand y (world = local - 64), room list, machine list with **status per system: not started / built / static checked / runtime passed / failed**, how to test, observed results, limitations, datapack/command requests for the lead, creator credits for anything inspired by a creator.
* Final reply to the lead (short): what exists, what is runtime-tested (with evidence), what is not, known gaps.

## Hard requirements (from the owner's spec — the contract)
* EVERY floor named in your spec exists, is reachable on foot from the entrance (stairs; the framework builds two stairwells A/B above ground and C below), has a practical size and the named function furnished with real blocks. Spec names are mandatory; proposed dimensions may change only if needed — document it.
* The owner's rules: functional systems over decoration; **never call a decorative machine functional**; label models honestly. Do not invent or copy Wildezz / Storage Tech designs — you may build your own standard, well-known mechanics (e.g. hopper-filter item sorter, hopper clock-free chute, observer/piston doors) and credit generic technique only; say "inspired by, not a copy".
* Palette purple / black / white (polished blackstone bricks, black/white/purple concrete, purple terracotta, amethyst, quartz, calcite, purple stained glass, tinted glass, end rods, redstone lamps/concealed lighting, obsidian accents).
* Vanilla mechanics: nothing floating (support blocks), water only in sealed basins, lava only rimmed, falling blocks supported, farmland within 4 of water with crops, doors as 2 blocks, beds 2 blocks, all rooms lit (no dark spawn spots), no pillar in front of a throne / dais / door, 2-high doorways, stairs 1:1 with headroom 2, ladders with a block behind. Redstone: signal decay 15, repeaters/observers/pistons correct orientation, piston push limit 12, hopper 2.5 items/s, quasi-connectivity, no unnecessary clocks, a shutdown switch for every machine, overflow protection.
* "Hidden piston doors" and "redstone lighting" are required in every building: build at least one real working piston door (flush 2×2 or 1×3, powered by a hidden lever/pressure plate behind a book-shelf/wall, verified live) and a redstone-lamp lighting circuit with a switch for a hall — and say what you tested.
* Automatic storage / kit distribution / arena reset etc.: build the smallest REAL working core (e.g. 8-item hopper sorter with overflow chest; dispenser kit pad driven by a datapack function call; arena reset = datapack `fill/clone` of a bounded region from a hidden backup) and test it live with items/commands. Everything beyond the tested core is "model — untested". Never claim throughput numbers you did not measure.
* Transit: call `b.transit_stubs()` so rail + ice stubs reach the canvas edges at y=101 (build your own ramp/lift to your native terminal level and test it, or document the gap).
* The simulated "Chunk Ban Square" and any security are Minecraft gameplay only — never crash/exclusion exploits, no real-world tracking.

## Verification you must run (all logs go in `$SP/vg/<key>/`)
1. `python3 -I tools/camp_walk.py <litematic>` → **PASS** (seeds: `causeway south`; add `sites` for each floor and key room; stair exits count).
2. `python3 -I tools/audit_mechanics.py <litematic>` → 0 findings (or explain each).
3. Live test on a real Fabric 1.21.11 server: copy `/tmp/fs` (fabric-server-launch.jar, libraries, mods/ with riftbrek-vanguard-1.2.0.jar + fabric-api.jar) to `/tmp/fs_<key>`, use your **own port** (25570 + your index: birds 1, unstables 2, abstracters 3, veil 4, archivist 5, wildcards 6, hb 7, nexus 8), `-Xmx1500M`, `view-distance=4`, `level-type=minecraft:flat`, `online-mode=false`, `enable-command-block=true`, console through a fifo like `/tmp/fs/cmd.fifo` usage; export your litematic first: `python3 -I tools/export_sparse.py <lit> <outdir> <ox> <oz>` (ox,oz from `vg_common.origin(key)`) and copy only the `region/` files into the server world. Mineflayer is in `$SP/ex/bot/node_modules` (see `$SP/ex/bot/hb_walk.js` for a pathfinder walk script; use `difficulty peaceful` and issue console commands by appending to your fifo). Stop your server when finished. Only run ONE server at a time per worker (RAM is shared: ~15 GB total).
4. Fix what fails; re-run. Report exactly what passed.

## Practical notes
* Builds take minutes; run long commands in the background and poll (`timeout`), never `sleep` > 60 s in one call.
* `World` canvases are `uint16 [y][z][x]`; use `W.fill`, `W.set`, `W.B(blockstring)`; many `W.set` calls are fine up to ~1M.
* Tile entities (signs, chests with items, command blocks): `C.sign`, `W.tile(x,y,z,{...})` (see `build_common.cmdblock`). Command blocks need a datapack function that exists; list any new function in your doc (lead adds them) — do not edit the datapack.
* Credit creators you reference (creator rooms etc.): "inspired by <name>'s public work; not canonical gear/builds" — do not claim canonical items.
* Keep your final doc honest; the lead copies your status table into the master test report.
