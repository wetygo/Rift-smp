# RIFTBREK Vanguard — Rulebook, protocols RVP-001 … RVP-040, classification

All authority in this document applies **only inside Minecraft and the RIFT SMP community**. Server rules override everything here. Nothing here permits harassment, cheating, griefing, crash exploits or any real-world surveillance. Veil identities are private; Discord names are recorded only with consent.

## General rules
1. Follow RIFT SMP server rules. 2. Respect the chain of command (Queen → faction leaders → officers → specialists → members → visitors). 3. Keep your credential valid. 4. Respect faction jurisdiction. 5. Never impersonate a member or leader. 6. No stealing, no griefing. 7. Never misuse permissions or tools. 8. No exploits of server vulnerabilities — report them instead. 9. Respect member privacy. 10. Report broken infrastructure. 11. Keep records accurate. 12. Authority applies only to the game and its community.

## Secure-area rules
* Everyone inside a secure area is visible, **except Veil**, who stay invisible and use anonymous credentials. (Server option: invisibility is currently allowed everywhere — see DECISIONS.md D-07.)
* Only authorised leaders may read Veil identity records.
* **Possessing a book never authorises access.** Doors check the player's tags/scores server-side (the datapack), not the item.
* Clearance: CL-5 Queen · CL-4 faction leaders · CL-3 officers · CL-2 specialists · CL-1 members · CL-0 visitors. Zones: A public · B Vanguard · C restricted · D leadership · E royal · V Veil.

## Information classification
Public · Internal · Restricted · Confidential · Classified · Royal · Veil Classified. Default for new documents is Internal. Anything naming a Veil member is Veil Classified. Royal material is shared only with CL-5.

## Protocols
Format: **RVP-nnn Title** — *Owner / clearance* — what happens, in order — record kept.

* **RVP-001 Identity Verification** — Sentinels / CL-0+ — a player states their Minecraft name at a checkpoint; the datapack looks up the registry (`/idcheck`, checkpoint door functions); the staff member compares the book to the registry; mismatch → RVP-009. — checkpoint log.
* **RVP-002 Secure Area Access** — Sentinels / zone owner — doors open only for tagged, un-revoked players with a credential and sufficient clearance; escorts follow RVP-024. — door denials counted by the datapack.
* **RVP-003 Veil Anonymity** — Director of Veil / CL-4 — Veil members use anonymous operative IDs, hide their nametag and stay invisible on duty; no one repeats a Veil name outside Zone V. — none (privacy).
* **RVP-004 Leadership Authentication** — Queen, Sentinels / CL-4 — leaders prove identity by registry + book + a challenge answered in the leaders' channel (`/bookmsg leaders`). — leader registry entry.
* **RVP-005 Credential Registry** — Archivist / CL-3 — every credential has an ID, faction, rank, clearance, issuer, status in `riftbrek:registry`; changes go through `/rift register`, `/rift leader`, `/rift revoke`. — registry + incident log.
* **RVP-006 Kit Distribution** — Archivist / CL-1 — members step on their faction pad; the datapack checks tags and the 10-minute cooldown; royals bypass. — kit counter in the registry.
* **RVP-007 Storage Management** — Archivist, Nexus, Wildcards — intake → pre-sort → sort → store; overflow chests are emptied weekly; shutdown switches are labelled; changes to sorters are tested in the maintenance bay first. — storage operations log.
* **RVP-008 Information Classification** — all — label documents with a class; unlabeled = Internal; downgrade only by the owner.
* **RVP-009 Incident Response** — Sentinels / CL-3 — contain (lock doors / `/rift lockdown on` if needed), record with `/rift incident <player>`, notify the faction leader, resolve, lift lock. — incident log.
* **RVP-010 Emergency Lockdown** — Queen, leaders / CL-4 — `/rift lockdown on` (Castle F9 / B14 consoles, HQ security room); portcullises drop, intruders get a warning effect; exits stay usable; lift with `lockdown off`; review within 24 h. — lock log.
* **RVP-011 Leadership Succession** — Queen / CL-5 — the Queen names a successor in writing; if no response in 14 days the Council of Olympus and faction leaders vote (RVP-035). — royal archive.
* **RVP-012 Inter-Faction Coordination** — Nexus (Eclipse) / CL-3 — projects touching two factions get an Eclipse liaison and a shared checklist.
* **RVP-013 Lost Credentials** — Archivist / CL-2 — report; the old ID is revoked (RVP-023); a new book is issued after RVP-001.
* **RVP-014 Security Auditing** — Sentinels / CL-4 — quarterly: sample doors, registry vs. rosters, orphan credentials, Veil registry access log.
* **RVP-015 Recruitment** — faction leader / CL-4 — candidates are visitors first (RVP-025), then registered by `/rift register`; the leader signs off.
* **RVP-016 Equipment Recovery** — Archivist / CL-2 — items found or returned are logged and restocked into kit stores.
* **RVP-017 Veil Identity Disclosure** — Director of Veil + Queen / CL-5 — only for rule violations; written reason; disclosure limited to named leaders; logged Veil Classified.
* **RVP-018 Leadership Meetings** — Queen / CL-4 — monthly council on Castle F7 or Olympus F15; agenda posted via `/bookmsg announce`.
* **RVP-019 Kit Restocking** — Archivist / CL-2 — weekly check of pad stocks; shortfalls to Wildcards for crafting.
* **RVP-020 Membership Changes** — faction leader / CL-4 — joins, rank changes, transfers recorded in the registry the same day.
* **RVP-021 Credential Issuance** — Archivist / CL-3 — `/rift idbook <player> <rank>`; one active credential per player.
* **RVP-022 Credential Renewal** — Archivist / CL-3 — yearly confirmation of Discord consent and clearance.
* **RVP-023 Credential Revocation** — leader or Sentinels / CL-4 — `/rift revoke`; tags removed, doors close, kits stop, book becomes void; `restore` reverses.
* **RVP-024 Visitor Escort** — host member — visitors stay with their host in Zones B+; the host is responsible.
* **RVP-025 Temporary Clearance** — officer / CL-3 — time-limited visitor credential; expires automatically; no zone above B.
* **RVP-026 Restricted Storage** — Archivist, Queen's staff — vaults open only to the listed tier; two-person rule for Royal Vault contents.
* **RVP-027 Equipment Checkout** — Archivist / CL-2 — items outside standard kits are signed out on a lectern book.
* **RVP-028 Equipment Return** — returns are checked in at the same desk within 14 days.
* **RVP-029 Inventory Reconciliation** — Archivist / CL-3 — monthly counts vs. ledger; discrepancies → RVP-031.
* **RVP-030 Equipment Replacement** — broken/lost standard gear is replaced from stock after RVP-031 note.
* **RVP-031 Incident Documentation** — any officer — who, where, when, what, evidence, outcome.
* **RVP-032 Evidence Management** — Sentinels — screenshots/logs stored read-only; named custodian; retention 90 days.
* **RVP-033 Dispute Resolution** — leaders / CL-4 — parties state cases; neutral leader decides; appeal to the Queen.
* **RVP-034 Disciplinary Review** — leaders — proportionate, written, appealable; privacy respected; never public shaming.
* **RVP-035 Leadership Elections** — Council / CL-4 — nominations, 7 days, simple majority of leaders of the faction; Queen confirms.
* **RVP-036 Temporary Command** — Queen or senior officer — an acting leader named for absences ≤ 30 days; powers limited to routine.
* **RVP-037 Faction Transfers** — both leaders / CL-4 — consent of the player and both leaders; kit and clearance reset.
* **RVP-038 Facility Maintenance** — Wildcards — isolation switch off → work → test → switch on; maintenance corridors stay clear.
* **RVP-039 Emergency System Recovery** — Wildcards + Nexus — after crash/restart: check chunk loaders, restart storage in order intake → sorters → retrieval, verify overflow empty.
* **RVP-040 Policy Review** — Queen / CL-5 — every protocol reviewed yearly; changes announced.

*Not covered by code:* RVP-011, -018, -033…-037 are human procedures; the server only enforces credential/door/kit/lockdown parts.
