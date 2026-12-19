# RIFTBREK Vanguard Headquarters — master schematic + data pack

Minecraft Java **1.21.11**, Fabric + Litematica. Built to the concept render in `docs/concept/RIFTBREK_concept.png`.

## Queen’s Edition 1.2.1

The current capital has eight faction headquarters and Queen’s Castle. Get the [1.2.1 SMP update ZIP](dist/RIFTBREK_VANGUARD_SMP_UPDATE.zip) for the Queen’s Identity Book, royal armoury and credential fixes. The [credentials guide](docs/vanguard/CREDENTIALS_GUIDE.md) covers installation and commands. Use the [Vanguard master schematic](dist/RIFTBREK_VANGUARD_MASTER.litematic) or the [Vanguard world region files](dist/RIFTBREK_VANGUARD_WORLD_FILES.zip) for the capital itself. The rest of this README describes the earlier headquarters.

| deliverable | file |
|---|---|
| ONE master schematic: 768 × 384 × 768 HQ + east annex quarter with 27 imported builds (29 regions) | `dist/RIFTBREK_Vanguard_Headquarters_MASTER.litematic` |
| ONE data pack (format 94.1) | `dist/RIFTBREK_Vanguard_Datapack.zip` (source: `datapack/RIFTBREK_Vanguard_Datapack/`) |
| everything in one ZIP | `dist/RIFTBREK_Vanguard_FINAL_BUNDLE.zip` |
| install guide | `docs/INSTALL.md` |
| every command, numbered | `docs/COMMAND_HANDBOOK.md` |
| where every machine is | `docs/MODULE_INDEX.md` |
| what is tested / untested | `docs/TEST_REPORT.md`, `docs/TEST_RESULTS_AUTO.txt` |
| 27 imported builds (inside the master) | `docs/ANNEX.md`, `docs/ANNEX_MAP.md`, `dist/annex/*.litematic` |
| what is NOT built | `docs/KNOWN_GAPS.md` |
| credits | `docs/CREDITS.md` |

![oblique preview of the generated schematic](docs/previews/oblique_view.png)

*(Preview rendered from the shipped .litematic by `tools/previews.py` — flat colours, not a Minecraft screenshot.)*

## Status in one paragraph (read this)

Nothing here has been run inside Minecraft — the build sandbox cannot download or start a game server. What *was* done: the old
datapack's real bugs were fixed (unparseable enchantment SNBT, no real redstone output from doors, books that could not carry
usernames, no player-usable commands, etc.), the schematic was rebuilt from scratch with real block entities (command blocks,
chests, hoppers, signs, dispensers) and then **statically** verified: block-support checks, geometry-vs-datapack offset checks,
walkability from outside the gate to every wing, the throne room, every sorter hall, vaults and the B1–B12 levels, and a scripted access-logic model test (doors, lockdown, revoke/restore, visitors, Veil privacy, kits) run against the real `.mcfunction` files. The
airship is an experimental data-pack vehicle, mob/iron output is command-driven, and a pure-redstone sorter is not built — see `docs/KNOWN_GAPS.md`. Expect to find and fix
in-game bugs; `docs/TEST_REPORT.md` has a 15-minute smoke-test checklist that finds them fastest.

## What the schematic contains (all real blocks, concept layout)

* 16-thick, 96-tall perimeter wall with parapet, patrol tunnels, 4 corner towers, 8 wall towers, south gatehouse with 12 command-block doors, Chunk Ban Square (safe simulation) behind it
* Royal Citadel (192×192, keep, 48-step grand ramp, **Throne Room** behind royal-tier doors, great spire), Central Plaza with crystal fountain
* Six faction wings: Archivist (Grand Archive), Unstables (dome + 4 wind-charge chicken chambers), Abstracters (arena), Veil, Wildcards, Storage Nexus
* Transit terminal hall (the Airlander / blimp was removed on request)
* Underground B1–B12: security, offices, 2-level Grand Archive, **2 sorter halls**, kit hall, industry (smelters, crafters, crop plots, shulker loaders/unloaders), B11 command-driven synthesis hall, transport (powered-rail ring + blue-ice highway), Veil HQ + secret tunnels, royal vaults, reserves
* 20 command-block door gates in 4 widths/tiers (public, member, leader, royal, 6 factions), lockdown-aware

## Added in the latest pass
* **Furnished:** towers, citadel floors, terminal, wing basements, B1 barracks/cells, B2 offices, B9 Veil lounge, B6 kit hall (beds, chests, tables + chairs, bookshelves, lecterns, workstations, banners).
* **Rooms and tunnels:** furnished basement rooms under every wing, E-W tunnels under the three roads, N-S tunnels flanking the citadel, stub tunnels to the service ring, a B2 comms room. Zero disconnected underground pockets (checked).
* **Message system:** `/trigger rb_req set 30..37` radio calls, `40/41/42` book messages (faction / all / leaders), `43` announcements (leaders/royal; title, bell, live bulletin-board signs), `44` history, `45` last announcement. Veil are always anonymous.
* **Paste problem solved:** see `docs/PASTE_GUIDE.md` (ready-made world files + zone method) and `docs/SIMULATED_TEST_REPORT.md`.

* **Member Quarters (BAT-style):** 22 rooms with emergency buttons, a per-room/all-room alarm control room, book mail between room dispensers, lava-curtain windows, elytra launch pads (1,000 blocks up) and a blown-up treasure vault — see `docs/QUARTERS.md`.

* **Audit:** `docs/REQUIREMENTS_AUDIT.md` lists every request, its status, and everything that is not verified.

## Rebuild / re-verify

```bash
tools/build_all.sh          # regenerates datapack + schematic, runs every check
python3 tools/model_test.py datapack/RIFTBREK_Vanguard_Datapack
```
