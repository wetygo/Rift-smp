# The Half-Bloods (spec sections 09 and 10) — status after the gap-closing pass

Building, isles, hub, bridges and the Pipeline South Annex are described in `docs/HALF_BLOODS.md` (coordinates, floor schedule, isle table). This file records what the gap-closing pass changed and **what was actually tested**. Source: `tools/riftbrek/hb_*.py`, `camp_*.py`. (This status was written by the lead from the Half-Bloods worker's report; the worker's own test logs were lost when the build container was replaced — the results below are the worker's report, not re-run.)

## Added in this pass
* **Lighting:** flush sea-lantern floor inlays in every roofed area plus lantern posts in the Demeter farms. Audit (`tools/hb_lightaudit.py`): 0 standable roofed cells more than 8 blocks from a light, on the district and all 12 isles (before: about 336,000 in the district, about 10,000 per isle).
* **Stair slab hole:** the shared `C.stairwell` opened the flight-B hole one cell too late (step under the slab edge unclimbable). Fixed at the source (`build_common.py`); also patched at save by `hb_gaps.fix_stair_holes`.
* **Isle facilities:** per-isle equipment room, storage and private suite behind door tiers (member door for storage, leader door for the suite), elytra launch tower + landing platform, switched office lamp circuit.
* **Camp:** 14-shrine temple garden, F6 quest board + reward dispenser, Pegasus-inspired landing field, capture-the-flag midline.
* **Transit:** B4 stub to the district's east edge (X 6063) toward the capital.

## Status table
| system | status |
|---|---|
| walk audit (`camp_walk`): district + 12 isles | static checked PASS (district 12/12 doors) |
| mechanics audit | static checked, 0 findings |
| lighting audit | static checked, 0 dark roofed cells |
| stairs F1→F15 | **runtime passed**: 14/14 flights walked by a survival bot with real controls (after the hole fix) |
| hidden piston door (F3 library → secret study) | **runtime passed** (both levers, open and closed) |
| lamp circuit F3 (15 cells + repeater) | **runtime passed** |
| kit dispensers (B2 pad, F6 reward) | **runtime passed** (button gives 1 item). No `riftbrek:kit/halfbloods` automation beyond the pad (the generated `kit/pad_halfbloods` exists in the datapack) |
| B2 hopper chute + overflow | **runtime passed** for transport only; **there is no per-item sorter** (the comparator-lock prototype never worked) |
| B4 transit stub | **runtime passed**: an empty minecart rode 224 blocks on the stub. It is **not joined** to the B4 rail loop (2 cells short, no junction) |
| isle door tiers | **runtime passed**: member door opens at clearance ≥2, leader door at ≥4, a revoked tag with clearance 5 stays closed |
| isle walks | **runtime passed** for Poseidon, Athena (from a teleport to its platform), Hephaestus and, earlier, Zeus / Hera / Dionysus: arrival → temple door → office → storage → suite → equipment room; 500-block bridges walked on foot; Poseidon's 13-step elytra tower walked up and down |
| elytra flight | **not tested** anywhere; routes from the equipment room to the launch towers were poor on three isles |
| isle redstone lamp circuits | built, not clicked live |
| temple garden, quest board, landing field, CTF midline, per-isle elytra pads | built, static checked only |
| TPS / MSPT | not measured |

## Findings that affect every building
1. **Stairwell hole** (above) — fixed in the shared framework.
2. **Command-block door position:** a repeating command block 3 blocks above the doorway of the *width-1* door function (`door/<tier>.mcfunction`, `distance=..3`) never opened for a player standing next to it; placing it beside the door works (`hb_isle.gate_beside`). The width-6/12 functions measure from the lintel (`distance=..6/9`) and were live-tested above the door by the Veil and Nexus workers.

## Gaps / requests
* No sorter on B2 (hopper chute only); no automatic kit function for the Half-Bloods beyond the pad; B4 loop-to-stub junction missing; Athena bridge walk had one failed waypoint under server load; elytra routes not walked.
