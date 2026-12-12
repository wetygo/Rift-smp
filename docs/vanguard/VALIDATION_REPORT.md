# VALIDATION REPORT (Queen's Edition)

Performed in the build container on 2026-12-12. Static checks only; no Minecraft runtime tests were performed for this rebrand.

## Checks and results
- JSON validity (current files): 34 parsed, 0 invalid.
- Python generators compile: PASS.
- Old-title search (King Echo / King's Castle / King wetygo.wav / His Majesty) over current project files: 0 occurrences outside historical_assets/ and legacy/.
- Remaining whole-word 'King': only intentional vacant-role/governance text, changelog/validation, migration maps (see changelog §6).
- Remaining king_/_king identifiers: only the legacy-cleanup lines in fleet/despawn_queen.mcfunction and the migration map in the registry.
- Data pack: 1018 functions, 42,195 function references; 0 unresolved except the pre-existing runtime macro admin/_faction_$(faction).
- Mod: gradle build succeeded; jar contains riftbrek/RiftCmds with literal 'queen' and admin/queen_on, queen_off; no king_ entries.
- Vanguard world files: 127 region files, 18,901 chunks (same as pre-rebrand); decompressed chunk scan found 0 'King'/'Echo' strings.
- Registry: King status vacant, holder null, permissions [], outranks_queen false; Queen CL-5.
- Requirements preserved: no architecture/engineering text removed (migration only substituted names); floor, room and faction counts unchanged.
