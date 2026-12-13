# How to use "Unstable Generation" (Fabric) for the Great Sea and the Farlands — without touching the builds

**Mod:** Unstable Generation 1.0.7 by Tsunddere, Fabric, Minecraft 1.21.11 (also lists 1.21.5–1.21.10), needs Fabric API and Fabric Loader ≥ 0.16.6, Java 21, licence CC0. Modrinth page: https://modrinth.com/mod/unstable-generation . Its listing marks it **required on both client and server**, so every player and the server install the same jar.

> Status: the commands, coordinates and file names come from the Modrinth description and from reading the 1.0.7 jar, and the main points were then **tested on a throw-away Fabric 1.21.11 test server** (section 6). The mod's author publishes no manual, so anything not listed in section 6 is still unverified.

## 1. What it does to a world (read this first)
- It **replaces the vanilla overworld terrain recipe** (`data/minecraft/worldgen/noise_settings/overworld.json`) and the Nether dimension type with its own. That affects **every chunk that has not been generated yet**. Chunks that already exist on disk are not regenerated, so the Vanguard capital, annex, Half-Bloods district, the circus, the HQ and your house stay as they are.
- The special regions are placed **very far out**, so normal play is nowhere near them (taken from the teleport targets in the jar):

| Region | Command | Teleport target (x, y, z) |
|---|---|---|
| Amplified | `/amplified` | see command; amplified terrain switch |
| Great Sea | `/greatsea start` / `/greatsea end` | (-250,000, 230, 0) / (-1,000,000, 230, 0) |
| Mist | `/mist` | (0, 100, -100,000) |
| Smuggler's Past | `/smuggler` | (-600,000, 150, 0) |
| Farlands (normal / negative) | `/farlands normal` / `negative` | x = +12,550,821 / −12,550,821 |
| Farlands variants | `/farlands spikes · repeating · floating · cherry · grasshills · sandhills · sand · grasschunks · chunks · decay · grids` | x ≈ 12,570,000 – 12,802,100 (e.g. floating 12.57M, repeating 12.58M, cherry 12.60M, chunks 12.65M, decay 12.80M) |
| Spokelands (+ normal, flowerfield, wartsfield, waveylands, darkforest, fibers, bridges, rainbow, ravenger, warpforest) | `/spokelands …` | z ≈ 12,550,825 – 12,620,000 |
| Underworld | `/underworld` | its own biome (teleport) |

All of these are **teleport commands** ("Teleported to …"). You do not build or paste anything: the terrain generates as the first player arrives.
- Your builds are all within |X| < 11,000 and Z < 17,000. The nearest region start in the table is the Great Sea at X −250,000, so the builds should be nowhere near any special terrain. That is an inference from the coordinates, not something I verified: whether the mod's normal-terrain area around spawn matches vanilla was not tested.

## 2. Install (do it on a COPY first)
1. **Stop the server and back up the whole world folder.** Never test on the live world.
2. Copy the world to `world_test/` and point a test server at it.
3. Put `unstable-generation-1.0.7.jar` and `fabric-api.jar` in `mods/` on the server **and** on every client (the mod is client-required). Keep `riftbrek-vanguard-1.2.0.jar`; it does not change terrain.
4. **Remove every other world-generation mod** (the author's own warning: other generation mods cause layout conflicts and stop the Farlands from generating).
5. Start once; the mod writes `config/unstable-generation.json` (fields seen in the jar: `mobsSpawnFarlands`, `fireworkFarlands`, `netherportalFarlands`, `mistChunks`).

## 3. Visit the Great Sea and Farlands without hurting builds
- Use the teleport commands (operators): `/greatsea start`, `/greatsea end`, `/farlands normal`, `/farlands floating`, `/mist`, etc. Come back with `/tp @s <x> <y> <z>` or `/rift …` as usual.
- **Do not pre-generate (Chunky etc.) around the builds, around spawn, or along the line from spawn to a region** until you have looked at the result in the test copy. New chunks near existing builds would use the new terrain recipe and could leave a visible seam at the edge of generated area.
- If you want to pre-generate a region, give Chunky a **centre and radius inside that region only** (for example centre −250000 0, radius 2000 for the Great Sea start) and keep the world border/`chunky` selection far from X ±12,000, Z 0–17,000 where the builds are.
- Use a small, separate test player or `/gamemode spectator` for scouting: Farlands terrain is huge, slow to generate and can lag the server. Check TPS with `/tick query` while exploring.

## 4. Server utilities to leave alone unless you mean them
`/unstable utility enderchest_wipe`, `remove_villages`, `remove_ominousvaults`, `remove_vaults`, `mobs_spawn_farlands`, `firework_farlands`, `ancient_debris`, `netherportal_farlands`. These are on/off switches; `enderchest_wipe` is destructive to players' items, and `remove_*` change structure generation. The page gives no more detail than the names, so leave them off until tested. `/fun totem_stasis` also exists.

## 5. Checklist before using it on the real world
1. Backup + test copy; mod installed on server and all clients; no other world-gen mod.
2. Teleport to a Great Sea and a Farlands location in the test copy; confirm the terrain and that the Vanguard, circus and house areas are unchanged (fly to them, compare with F3 coordinates).
3. Generate a few chunks next to (but not on) a build in the test copy and look for a seam.
4. Only then repeat on the real world, and keep `r.-4.0.mca` and the house box out of any pre-generation range.

## 6. Test-world results (Fabric 1.21.11 server, seed 424242, Unstable Generation 1.0.7 + Fabric API + the RIFT mod + the rebuilt Vanguard world files)
Run with a mineflayer bot (operator, spectator) that teleported and read the top block of 6 columns at each stop. Terrain was generated live.
- The server started with all mods; the mod logged "Unstable Generation Initialized!". It also printed one stack trace, `ClassNotFoundException: net.minecraft.world.dimension.PortalForcer` from its `MemberChecker` (a debug check of old class names). The server still finished starting and every command below worked.
- `/greatsea start` (X −250,000): all six sampled columns were ocean water at y 62. `/greatsea end` (X −1,000,000): water with the surface at y 125. `/mist` (Z −100,000): snow terrain, surface y 73–109. `/farlands normal` (X 12,550,821): grass, surface y 215–255 plus one water column; `/farlands floating` (X 12,570,000): oak leaves up to y 266 with ground pieces far below, i.e. floating islands. Each command answered "Teleported to …".
- `/underworld` put the bot in a space with a bedrock ceiling at y 127 and the next overworld `/tp` stayed in it; it behaves like the Nether (the mod replaces the Nether dimension type). Use `/execute in minecraft:overworld run tp @s X Y Z` to get back to the overworld.
- **Seams / builds:** I teleported to 10 overworld points around the builds and compared the same seed with and without the mod: (0,0), (3000,3000), (5000,13000), (7000,14500), capital centre (7968,14592), (8800,14500), (9500,14500), (−2000,12000), (8000,12000), (7968,16000). Terrain height, water level and biome surface blocks were the same with and without the mod at every point. A few leaf/grass/short-grass samples differed (3 points: 5000/13000, 7000/14500, 7968/16000), which looks like tree/plant placement noise, not terrain, but I did not confirm that. The Vanguard capital at (7968,14592) read as polished blackstone bricks at y 207 in both runs, so the pasted builds were intact. The circus and old HQ areas were not in this test world.
- Default config written to `config/unstable-generation.json`: `enderchestWipe: true`, `mobsSpawnFarlands/fireworkFarlands/netherportalFarlands/ancientDebris/removeVillages/removeOminousVaults/removeVaults: false`. From the bytecode, `enderchestWipe` makes ender chests opened far from the origin (the check compares |X| and |Z|) open as a fresh empty inventory; I did not test it with an ender chest. Set it to `false` in the config or with `/unstable utility enderchest_wipe false` if you do not want that.
- Not tested: pre-generation with Chunky, the other Farlands/Spokelands variants, the `/unstable utility` switches, Nether portals, multi-client play, TPS under load, and the real world (only a test world).
