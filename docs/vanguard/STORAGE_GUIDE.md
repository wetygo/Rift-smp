# Storage operations guide

Responsibilities (spec 12): The Archivist = central storage; Queen's Castle = private royal storage; every faction = local storage; Nexus = infrastructure monitoring; Wildcards = machinery maintenance.
**Reality check:** the only storage logic that was tested live is small hopper-filter cores in Birds B2 (8 lanes), Veil B9 (4 filters), Nexus B4 (192 items), Wildcards B2, and the Archivist's (see archivist.md). Everything named "bank", "bulk", "shulker" elsewhere is a **model** (chests/barrels/hoppers placed in rows, not automated).
Operation (tested cores): put items in the intake chest → hopper chain → per-lane filter hoppers → lane chests; unknown items go to the overflow chest; each lane keeps its filter buffer (e.g. 18 items). Empty overflow regularly (RVP-007). The cores only run while a player is within simulation distance. Shut down by the building's isolation lever; restart in order intake → sorters → retrieval (RVP-039).
Limits: no universal sorting of component-bearing items; no throughput numbers claimed.
