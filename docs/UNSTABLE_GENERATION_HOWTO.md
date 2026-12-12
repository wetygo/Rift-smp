# How to use "Unstable Generation" (Fabric) for the Great Sea and the Farlands — without touching the builds

**Mod:** Unstable Generation 1.0.7 by Tsunddere, Fabric, Minecraft 1.21.11 (also lists 1.21.5–1.21.10), needs Fabric API and Fabric Loader ≥ 0.16.6, Java 21, licence CC0. Modrinth page: https://modrinth.com/mod/unstable-generation . Its listing marks it **required on both client and server**, so every player and the server install the same jar.

> Status of this guide: the commands, coordinates and file names below come from the mod's Modrinth description and from reading the 1.0.7 jar (its command registration and `noise_settings/overworld.json`). **I have not run the mod on a server**, and the mod's author does not publish a manual. Treat the coordinates as "to confirm with F3 in a test copy".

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
