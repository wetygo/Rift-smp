# Build-quality pass (vanilla mechanics)

A world written straight into region files never gets the block updates a player's placement triggers, so several things looked wrong or would break the first time something was updated. `tools/riftbrek/fixup.py` now applies the vanilla rules once to every build (HQ, ward, 11 cities, highways, Pipeline wall, sky fleet):

| problem | what the pass does |
|---|---|
| stairs all "straight" (no inner/outer corners) | recomputes every stair shape with the vanilla corner rules (159 corner stairs in the HQ alone) |
| iron bars, glass panes, fences, walls standing as lone posts (gaps) | connects them to neighbours exactly as vanilla does (about 15,000 blocks in the HQ) |
| rails / redstone / carpets / plates / anvils / sand / gravel over thin air | puts a solid block under them so they do not pop off or fall |
| ladders, wall torches, buttons, levers with nothing behind them | adds the solid block behind them; a button on a door slides onto the frame beside it |
| water / lava sources open to air at the side or below (would flow out) | seals the opening (the HQ plaza fountain had no floor) |
| door halves without the other half | completes the pair |
| signs / banners without support, orphan sign block entities | (already done) |

`tools/audit_mechanics.py <litematic>` re-checks all of this; the HQ now reports 0 problems. Live check on a Fabric server with the real world files: the fountain has a floor, iron bars connect on all four sides, and corner stairs read `inner_left`.
Not changed: the builds themselves (nothing rebuilt or moved), only fixed in place.
