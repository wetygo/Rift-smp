# Identity and credential guide (all commands are real slash commands)

**Books:** Royal · Leader · Member · Anonymous Veil · Visitor · Temporary. A book is a *receipt*. **Doors, kits and registries check the player's server-side tags and scores, never the item** (RVP-002).
Fields: Minecraft username · Discord username *with consent* · faction · rank · clearance · credential ID · issuer · status. Veil: anonymous operative ID, clearance, status; the name↔ID map is a leader-only registry.

## Operator (Queen / leaders)
* `/rift register <player> <discord> <faction>` — factions: birds, unstables, abstracters, veil, archivist, wildcards, **halfbloods, nexus**.
* `/rift leader|unleader|royal|unroyal|revoke|restore|visitor|incident <player>` · `/rift whois <id>`
* `/rift idbook <player> <rank> [discord]` — rank visitor/member/leader/royal. Same player = same ID.
* `/rift lockdown on|off`, `/rift alarm all|reset`, `/rift lava on|off`.
## Everyone
* `/idbook` — your own book once registered · `/idcheck` · `/mystatus` · `/roster` · `/ledger` (leaders) · `/kit` and the six creator-inspired kits (`/kit-flame`, `/kit-wemmbu`, `/kit-theobald`, `/kit-parrot`, `/kit-manepear`, `/kit-spoke`).
* Revocation (RVP-023) removes tags, closes doors, stops kits, voids the book.

## Zones and doors
Public archways need nothing. Command-controlled security doors (Castle F1 checkpoint, B1/B6, Veil) run `riftbrek:door/<tier>_w6|w12`: an authorised player (tag + `rb_cred >= 1` + clearance) within 6 blocks makes the door open (redstone block in the slot above the iron doors), otherwise iron bars close it. Exits from secured halls use one-way button doors (e.g. Castle F1 emergency exit) so nobody is trapped.
