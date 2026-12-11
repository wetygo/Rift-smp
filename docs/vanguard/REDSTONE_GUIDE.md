# Redstone operations guide

Rules used: signal decays after 15 blocks (repeaters every ≤12); piston push limit 12 (verified: 12 moves, 13 does not); hopper ≈2.5 items/s; comparator/repeater `facing` = input side in 1.21; observer facing = the face that watches; quasi-connectivity respected (verified in Unstables F4); every machine has an isolation lever; no always-on clocks.
Tested circuits: hidden piston doors (Birds F11, Unstables F1, Abstracters F10, Veil F1, Wildcards F1, Nexus F10, Half-Bloods F3) — lever in a bookshelf recess, sticky pistons, torch inverter; lamp circuits (each building) with repeaters; arena resets (Abstracters, datapack `clone` from sealed replicas; `abs_ref` tag required); credential doors (`riftbrek:door/<tier>`); lockdown lamp (Nexus).
Startup: enable `enable-command-block=true`, run `/rift setup`, `/rift forceload`, then switch machines on at their consoles. Shutdown: building isolation levers, then `/rift lockdown on` if needed.
Not verified: restart behaviour, chunk unload, TPS.
