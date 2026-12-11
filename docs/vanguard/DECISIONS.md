# Engineering decisions (proposals vs. verified)

| id | decision | reason | status |
|---|---|---|---|
| D-01 | The capital is NOT one contiguous 1,536² block with the Half-Bloods district inside: the Half-Bloods district (with its 12 isles) was built first at X 5296..6063 / Z 14016..14783 and stays; the other 8 buildings sit on a 3×3 grid of 512 cells at X 7200..8735 / Z 13824..15359; the NW cell is the Half-Bloods gateway; a rail/ice/road link joins them | the isles ring (radius 820, floating y 125..255) would collide with ground buildings in the proposed layout | built |
| D-02 | Everything sits inside the Pipeline South Annex (X -2736..14079, Z 11520..16943) | room for giant projects without touching the existing kingdom wall | built, walk-tested |
| D-03 | Frame: ground top local 140 = world 76 (not the proposed Y96), floors 13 high above ground, 10 below (Castle 8, Veil 9) | existing server frame; keeps 16 Castle basements ≥ world -51 | documented |
| D-04 | Footprints adopted as proposed except Half-Bloods tower 192² and isles 320² (not 64²) | owner asked for gigantic isles; tower reduced for buildability | documented |
| D-05 | Shared transit at local y 101 (= world 37) for rail + ice lanes; buildings whose native terminal is elsewhere (Castle B9/B10, Veil B12/B13, Nexus B1/B2) need a lift/ramp — see each building doc | different basement depths in the spec | partly built |
| D-06 | Machines are only called functional where a live test was recorded in the building doc; all else "model" | owner contract §19 | rule |
| D-07 | Invisibility is allowed for every player everywhere (owner request, 2026-12-07) — this overrides "everyone visible except Veil" in secure areas | owner decision | in force |
| D-08 | Datapack ships inside the Fabric mod (riftbrek-vanguard 1.2.0); factions are now 8 (halfbloods, nexus added) | owner: "not a data pack anymore, a mod" | built |
| D-09 | Wildezz / Storage Tech designs were NOT available to the builders: nothing copied, nothing claimed; storage cores are generic hopper-filter sorters written from scratch | contract §03 | rule |
| D-10 | Airlander-inspired blimps are display-entity ships (shuttle back and forth), not a rigid vanilla flying machine | vanilla piston limit 12 | built, tested |
