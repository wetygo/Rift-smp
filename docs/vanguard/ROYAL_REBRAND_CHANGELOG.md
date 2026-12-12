# ROYAL REBRAND CHANGELOG — RIFTBREK Vanguard Queen's Edition

Supersedes all earlier identity instructions. **Queen wetygo.wav** (she/her) is Supreme Sovereign, Ruler of the RIFT SMP, Leader of The Biggest Birds and Owner of Queen's Castle (CL-5). **King: N/A — the position is vacant.** RIFT SMP branding and "Kingdom" are unchanged.

## 1. Method
A context-aware, case-sensitive, whole-word migration script (`tools`-independent, kept in the scratchpad, rules below) over every tracked text file (md, txt, json, py, java, mcfunction, csv, sh): `His Majesty→Her Majesty`; `King Echo`/`King wetygo.wav`→`Queen wetygo.wav`; `King's/King’s`→`Queen's`; remaining whole-word `King/KING/king`→`Queen/QUEEN/queen`. Whole-word matching (no letter on either side) leaves "Kingdom", "making", "networking" etc. untouched. Result: 47 files, 340 replacements, 6 renames; then hand edits (below).

## 2. Files modified (42 tracked files vs. the previous delivery, commit a83576f)
See `CHANGED_FILES.txt`. Highlights: docs/vanguard/* (spec sections, rulebook, leadership, credentials, storage, transport, test report, status, buildings/*), docs/vanguard/spec/*, docs/*.md (commands, coordinates, install, maps, sky fleet, Half-Bloods…), generators tools/fleet_functions.py, make_fleet_model.py, make_skyfleet_doc.py, hb_docs.py, tools/riftbrek/{vg_castle,vg_birds,vg_nexus,vg_wildcards,vg_abstracters,build_surface,build_ithaca,datapack,fleet}.py (including sign text), mod/src/main/java/riftbrek/RiftCmds.java.

## 3. Files renamed (data pack, `data/riftbrek/function/`)
admin/king_on→queen_on · admin/king_off→queen_off · fleet/spawn_king→spawn_queen · fleet/despawn_king→despawn_queen · fleet/move_king→move_queen · fleet/model_king→model_queen. No directory names contained the old title.

## 4. Technical identifiers migrated
`/rift king on|off`→`/rift queen on|off` · function ids above · entity tag `rb_king`→`rb_queen` · `rb_flpart_king`→`rb_flpart_queen` · scoreboard fake players `#A_ #P_ #T_ #X_ king`→`queen` (objective rb_fl) · fleet tick/forceload/admin wrappers. `fleet/despawn_queen` additionally kills old `rb_king`/`rb_flpart_king` entities so ships spawned before the rebrand are cleaned up. No `king_*` role, tag or scoreboard exists in the data pack or mod. (Example names from the brief — queen_castle, queen_access, queen_storage, queen_kit, queen_identity, queen_permissions — did not exist as identifiers in this project; they are reserved naming in the AI prompt and registry.)

## 5. Royal permissions updated
All exclusive permissions now belong to the Queen: castle ownership, command center, private floor (Birds F11), private storage/vault/royal vault, personal equipment/kit, royal transportation and airship (QUEEN BLIMP), royal skybridge (Castle F10↔Birds F11), emergency controls/lockdown, royal identity verification, admin commands, faction oversight, Council of Olympus authority (Queen's throne). CL-5 stays the highest clearance (`rb_royal` tag, `rb_clear`=5). Machine-readable: ROYAL_LEADERSHIP_REGISTRY.json. Authorization is server-side only.

## 6. Intentional remaining "King" references
Only in the new governance texts that define the vacant role (ROYAL_LEADERSHIP.md, ROYAL_LEADERSHIP_REGISTRY.json, 04_GOVERNANCE.md, LEADERSHIP_AND_ACRONYMS.md note), this changelog/validation docs, the identifier migration map, and the two legacy-cleanup lines in `fleet/despawn_queen.mcfunction` (old tags). Plus everywhere "Kingdom" appears.

## 7. Historical references preserved
`historical_assets/` and `legacy/` (original spec package inputs; 4 + 3 files carry the old title) are kept byte-for-byte for provenance, with a `SUPERSEDED_NOTICE.md` in each stating they are obsolete and cannot override current requirements.

## 8. Notes on edits
- Test persona "King" in tools/model_test.py and the log docs/TEST_RESULTS_AUTO.txt was relabeled "Queen" as text only; the tests were **not** re-run.
- Birds F11 "private floor", Council throne room and Castle signs now read Queen wetygo.wav.
- Pronouns: no male pronouns for wetygo.wav were found in current files; she/her is used in the new texts.
- No architecture or engineering requirement was removed or weakened; floor/room counts unchanged; no castle/floors/kit created for the vacant King.

## 9. Rebuilt artifacts
Vanguard buildings (castle, birds, unstables, abstracters, veil, wildcards, nexus), connectors, wall, 12 isles, Half-Bloods district, bridges, approach, Pipeline South Annex were regenerated from code and re-merged (127 region files, 18,901 chunks) into RIFTBREK_VANGUARD_WORLD_FILES.zip and RIFTBREK_VANGUARD_MASTER.litematic; mod jar riftbrek-vanguard-1.2.0.jar, data pack zip, MOD_PACKAGE and SKYFLEET zips refreshed. The Archivist's building output was reused unchanged (it contained no old title). See VALIDATION_REPORT.md and UNRESOLVED_ISSUES.md.
