# Identity and credentials

Clearance runs from CL-0 visitor through CL-1 member, CL-2 specialist, CL-3 officer, CL-4 leader and CL-5 royal. The update migrates old clearances as registered players join. Doors, kits, registries and lockdown controls use the live server credential (RVP-002).

## Update an existing world

Use Minecraft Java 1.21.11 and Java 21. On a Fabric server, replace the old RIFTBREK mod with `riftbrek-vanguard-1.2.1.jar` and keep Fabric API installed. Use the embedded datapack that ships in the mod. On a datapack-only server, replace the existing RIFTBREK datapack with `RIFTBREK_Vanguard_Datapack.zip` in the world's `datapacks` folder. Start the server with its existing world and player data.

## Queen’s Identity Book

1. Have the Queen join with her actual Java account. An operator runs `/rift register <player> - birds` if that account is new. Use `-` if the player has not consented to recording a Discord handle.
2. Run `/rift queen bind <player>` once. It binds the active Birds account and issues a signed **Queen's Identity Book**. The in-game title reads Queen wetygo.wav and the credential page displays the registered Java account, CL-5, Zone E, issuer, status, and credential ID.
3. The Queen can reissue it with `/idbook` and verify it in her main hand with `/idcheck`. The King’s entry remains vacant.

On a datapack-only server, the operator can use `/function riftbrek:admin/register {mc:"PlayerName",discord:"-",faction:"birds"}` and `/function riftbrek:admin/queen_bind {mc:"PlayerName"}`. The player uses `/trigger rb_req set 1` to issue a book or `/trigger rb_req set 6` to check it.

The Castle F3 armoury pad and `/queenkit` (`/trigger rb_req set 7`) issue the personal royal set to the active Queen account. It has a 10-minute cooldown. The kit keeps standard item names pending a source for the Queen’s personal names.

## Operator commands

* `/rift register <player> <discord> <faction>` registers an online player. Faction keys are `birds`, `unstables`, `abstracters`, `veil`, `archivist`, `wildcards`, `halfbloods` and `nexus`.
* `/rift rank member|specialist|officer <player>` sets the base rank. `/rift leader|unleader|royal|unroyal <player>` controls the higher roles.
* `/rift veil-ledger grant|revoke <leader>` controls private Veil lookup. The active Queen and explicitly delegated leaders can use `/ledger`. Operator `/rift whois <id>` follows that same rule for Veil lookups from player accounts.
* `/rift revoke|revokecredential|restore|visitor|incident <player>` manages access and incidents. Full revocation requires re-registration. Suspension can be reversed with `restore`.
* `/rift idbook <player> <rank> [discord]` keeps the legacy book issuance format. Players use `/idbook` for current registry-based books.
* `/rift lockdown on|off`, `/rift alarm all|reset` and `/rift lava on|off` operate emergency controls.

## Everyone

* Use `/idbook` to receive your active identity book. Veil books show the anonymous operative code and omit player account names. Use `/idcheck` to compare your held book to your current clearance and credential.
* Use `/mystatus` for your record, `/roster` for the public list, and `/kit` for faction gear. Creator kits are `/kit-flame`, `/kit-wemmbu`, `/kit-theobald`, `/kit-parrot`, `/kit-manepear` and `/kit-spoke`.

## Zones and doors
Public archways are open. Command-controlled doors open near players with active credentials and the required clearance or faction. Marked visibility zones remove invisibility from non-Veil players. The full capital still needs a walkthrough to verify the placement of those zones, exits and controllers.
