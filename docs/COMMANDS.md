# RIFTBREK commands (mod 1.2.0) - real slash commands, no /function needed

## Queen / operators (`/rift ...`, `/rift help` lists them)
| command | does |
|---|---|
| `/rift register <player> <discord> <faction>` | register an ONLINE player (birds, unstables, abstracters, veil, archivist, wildcards) |
| `/rift leader <player>` / `unleader` / `royal` / `unroyal` | promote / demote (royal = you, queen) |
| `/rift revoke <player>` / `revokecredential` / `restore` / `visitor` / `incident` | revoke, restore, make visitor, log an incident |
| `/rift idbook <player> <rank> [discord]` | ID book for anyone (rank visitor/member/leader/royal); same name = same ID |
| `/rift whois <id>` | who owns a credential id |
| `/rift lockdown on` / `off` | HQ lockdown (portcullis + mining fatigue) |
| `/rift lava on` / `off` | every lava privacy window |
| `/rift alarm all` / `reset` | all alarms / reset |
| `/rift fleet on` / `off` / `forceload` / `unload` | the 8 docked blimps (fly back and forth) |
| `/rift fleet ship <1-8> on` / `off`, `/rift queen on` / `off` | single ships, the QUEEN BLIMP |
| `/rift forceload` / `forceload off` / `forceload mail` | keep HQ machines / mail posts loaded |
| `/rift origin <x> <z>`, `/rift verify`, `/rift board`, `/rift recover`, `/rift setup`, `/rift teams`, `/rift gatetest`, `/rift resetcooldown` | setup and maintenance |

## Everyone
`/idbook` (your ID book) `/kit` `/roster` `/ledger` (leaders) `/mystatus` `/idcheck` `/riftkits` `/history` `/lastannouncement`
`/kit-flame` `/kit-wemmbu` `/kit-theobald` `/kit-parrot` `/kit-manepear` `/kit-spoke`
`/radio backup|allclear|intruder|meet|supplies|heading|medic|lockdown`
`/bookmsg faction|all|leaders|announce` (hold a Book & Quill, text on page 1)
`/riftmap all` or `/riftmap hq|pandora|redstone|ithaca|frostholm|sandspire|emberforge|skyreach|gearhold|mycelia|endreach|jade|kingdom`

First run as queen: `/rift origin 8192 8192`, `/rift forceload`, `/rift forceload mail`, `/rift fleet forceload`, `/rift register <you> <discord> birds`, `/rift royal <you>`, `/idbook`.

## Camp Half-Blood (Half-Bloods district, 12 isles)
`/camp` - everyone: lists every place (Camp entrance, Mount Olympus, hub, council, Hades, Hestia, labyrinth, CTF, elytra tower, the 12 isle arrival platforms and 12 temple doors) with coordinates.
`/camp <id>` - operators only: teleports there (e.g. `/camp hub`, `/camp isle_athena`, `/camp temple_poseidon`). Ordinary access is on foot: boulevard from the Pipeline South Annex gate -> Mount Olympus -> stairs to the F9 hub -> bridge -> isle.
`/riftmap camp` - map of the whole camp (district + the 12 isles on their ring).
