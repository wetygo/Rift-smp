# Current master architectural specification
Minecraft Java 1.21.11 Fabric. Purple, black, white throughout. Queen wetygo.wav. Eight factions plus independent castle. Proposed 1536 × 1536 chunk-aligned site (96 × 96 chunks); 87 aboveground + 70 underground = 157 levels. Proposed terrain Y=96; validate all floors against -64..319. Site arrangement: north row Half-Bloods / Birds / Unstables; middle Archivist / Castle / Abstracters; south Wildcards / Nexus / Veil. Main gate south. Dimensions and styles are proposed, not fixed user requirements.
All buildings: automatic storage, hidden piston doors, automatic kit distribution, redstone lighting, railway and ice-boat links. Airship links except Unstables and Archivist. Castle and Veil explicitly require command-controlled security doors; shared secure areas use server-side permissions. Castle explicitly requires emergency controls.

## Queen’s Castle
320 × 320 proposed footprint; 10 aboveground / 16 underground. Gothic royal fantasy / futuristic.
Private rooftop airship hangar; F10 bridge to Birds F11; private storage inspired by Wildezz and Storage Tech; all systems including command doors and emergency controls
### Aboveground
- F10: Royal penthouse: bedroom, lounge, dressing, balcony, personal displays
- F9: Royal command: maps, communications, emergency controls
- F8: Royal library: books, history, enchanting, reading
- F7: Royal council: leadership offices, meeting rooms
- F6: Royal gardens: greenhouse, fountains
- F5: Guest suites: bedrooms, lounges, dining
- F4: Banquet: kitchen, dining, stage
- F3: Personal equipment: armory, kits, displays
- F2: Throne chamber: throne, banners, balconies
- F1: Entrance: reception, stairs, credential checkpoint
### Underground
- B1: Security and credentials
- B2: Personal storage intake and retrieval
- B3: Multi-item sorting
- B4: Bulk storage
- B5: Shulker processing
- B6: Royal valuables vault
- B7: Private equipment and enchanting
- B8: Autocrafting, smelting, brewing
- B9: Private railway
- B10: Ice-boat terminal
- B11: Nether portal
- B12: End portal chamber
- B13: Royal connection tunnels
- B14: Emergency operations
- B15: Backup storage
- B16: Royal sanctuary and exit

## The Biggest Birds
224 × 224 proposed footprint; 11 aboveground / 5 underground. Royal governmental palace.
F11 exclusively Queen; bridge to Castle F10; airship dock; Wildezz/Storage Tech storage
### Aboveground
- F11: Queen’s exclusive floor: lounge, office, vault, castle bridge
- F10: Executive offices
- F9: Government chamber
- F8: Diplomatic hall and treaties
- F7: Embassies
- F6: Administration
- F5: Equipment vault and kits
- F4: Guard quarters
- F3: Member accommodation
- F2: Ceremonial meeting hall
- F1: Reception and monument
### Underground
- B1: Credentials and maintenance
- B2: Automatic sorting
- B3: Bulk and shulker storage
- B4: Rail and ice station
- B5: Royal tunnels

## The Unstables
224 × 224 proposed footprint; 10 aboveground / 5 underground. Unstable SMP-inspired research complex.
32 creator rooms, distributed across floors as necessary; no required airship dock
### Aboveground
- F10: Leader suite and observation
- F9: ParrotX2 and SpokeIsHere rooms
- F8: Wemmbu and FlameFrags rooms
- F7: Additional creator rooms
- F6: Unstable SMP museum
- F5: Creator kit vault
- F4: Mechanics testing lab
- F3: Experimental redstone lab
- F2: Puzzle and escape rooms
- F1: Reception and meeting area
### Underground
- B1: Machine testing
- B2: Automatic storage
- B3: Kit distribution
- B4: Rail and ice terminal
- B5: Research archive and testing

## Abstracters
256 × 256 proposed footprint; 10 aboveground / 5 underground. Fortified Minecraft PvP academy.
In-game arenas with bounded reset regions, match controls, airship dock
### Aboveground
- F10: Commander suite
- F9: Barracks
- F8: Armory
- F7: Archery
- F6: Mace arena
- F5: Crystal PvP arena
- F4: General PvP
- F3: Obstacle course
- F2: Spectator stands
- F1: Main tournament arena and reception
### Underground
- B1: Arena reset controls
- B2: Kit distribution
- B3: Equipment storage
- B4: Rail and ice terminal
- B5: Backup arenas and maintenance

## Veil
192 × 192 proposed footprint; 1 aboveground / 14 underground. Concealed underground cyberpunk.
Anonymous books, server-side permissions, invisibility, hidden piston doors, authorized airship access
### Aboveground
- F1: Surface pavilion, anonymous credential checkpoint and hidden entrance
### Underground
- B1: Identity verification
- B2: Invisibility stations
- B3: Anonymous meeting hall
- B4: Anonymous quarters
- B5: Additional quarters
- B6: Director office
- B7: Potion brewery
- B8: Kit distribution
- B9: Automatic storage
- B10: Classified archive
- B11: Restricted credential records
- B12: Private railway
- B13: Ice transport and royal connection
- B14: Backup facilities and exits

## The Archivist
320 × 256 proposed footprint; 10 aboveground / 5 underground. Gothic library and industrial storage.
Largest storage installation; Wildezz and Storage Tech references; no required airship dock
### Aboveground
- F10: Grand Archivist office, suite, leadership archive
- F9: Credential administration
- F8: Historical museum
- F7: Faction histories
- F6: Library galleries
- F5: Main reading halls
- F4: Valuables vault
- F3: Kit distribution
- F2: Public deposit and retrieval
- F1: Reception and information
### Underground
- B1: Central intake and sorting
- B2: Bulk and shulker processing
- B3: Autocrafting and super smelter
- B4: Freight rail and ice logistics
- B5: Backup, overflow and maintenance

## Wildcards
256 × 256 proposed footprint; 10 aboveground / 5 underground. Industrial engineering complex.
Airship connection; farms only where dimension/biome/spawning rules allow
### Aboveground
- F10: Coordinator suite
- F9: Project planning
- F8: Member quarters
- F7: Workshops
- F6: Redstone lab
- F5: Flying-machine testing
- F4: Maintenance
- F3: Materials warehouse
- F2: Industrial farms
- F1: Main hangar and reception
### Underground
- B1: Machine controls
- B2: Automatic materials storage
- B3: Production and autocrafting
- B4: Rail depot
- B5: Backup machinery

## The Half-Bloods
320 × 320 proposed footprint; 15 aboveground / 5 underground. Greek temples and Camp Half-Blood.
Floating Olympus, outdoor cabins, capture-the-flag, elytra launch, 14 temples, 12 leaders; Hades/Hestia honorary
### Aboveground
- F15: Council of Olympus, 12 thrones and royal guest throne
- F14: Zeus and Hera temples/suites
- F13: Poseidon and Demeter temples/suites
- F12: Athena and Apollo temples/suites
- F11: Artemis and Ares temples/suites
- F10: Hephaestus and Aphrodite temples/suites
- F9: Hermes and Dionysus temples/suites
- F8: Hestia temple and hearth
- F7: Celestial gardens
- F6: Equipment vault and quest rewards
- F5: Demigod cabins
- F4: Additional cabins and commons
- F3: Big House
- F2: Dining pavilion and campfire amphitheater
- F1: Camp entrance and training
### Underground
- B1: Labyrinth and puzzles
- B2: Automatic storage and kits
- B3: Hades temple and Underworld palace
- B4: Rail and ice transport
- B5: Underworld vaults and maintenance

## The Nexus
256 × 256 proposed footprint; 10 aboveground / 10 underground. Cyberpunk celestial futuristic spire.
Attached Aether airship terminal; eight departments; floating islands
### Aboveground
- F10: Director suite
- F9: Council and department offices
- F8: Celestials observatory and floating platforms
- F7: Eclipse coordination
- F6: Architects studios
- F5: Wayfarers expeditions
- F4: Syndicate bank, treasury, market
- F3: Sentinels security and emergency response
- F2: Central command and monitoring
- F1: Reception and interchange
### Underground
- B1: Central railway
- B2: Central ice highway
- B3: Freight logistics
- B4: Automatic storage
- B5: Redstone monitoring
- B6: Datapack maintenance
- B7: Backup control
- B8: Service tunnels
- B9: Reserve equipment
- B10: Emergency supplies

## Creator rooms
ParrotX2, SpokeIsHere, Wemmbu, FlameFrags, Wifies, TheobaldTheBird, ManePear, JumperWho, Kenadian, Horace Altman, ClownPierce, Boosfer, Ashswagg, Eggchan, Jaden_MAN, RainaDrop, MinuteTech, PrinceZam, FerreMC, LettuceK, JamatoP, Mapicc, Lomedy, Derapchu, Deputy Ace, Marlowww, Fantst, Dol9hin, Rekrap2, Reddoons, 4CVIT, Leow0ok. Verify references; no claims of canonical gear.
## Olympian temple interiors
Zeus: sky observation and governance; Poseidon: aquarium and aquatic equipment; Hera: diplomacy and gardens; Demeter: greenhouses and farms; Athena: library, maps, enchanting; Apollo: note blocks, archery, potion supplies; Artemis: forest sanctuary; Ares: Minecraft PvP; Hephaestus: forge, smelting, crafting; Aphrodite: art and community gardens; Hermes: trade and transit; Dionysus: theater and camp administration. Each of these twelve gets a private suite. Hades: underground throne and vault; Hestia: hearth, kitchen and communal sanctuary.
## Nexus departments
Nexus technology and automation; Celestials End resources and observatory; Eclipse inter-faction coordination; Wayfarers exploration and cartography; Syndicate trade and economy; Sentinels access and emergency response; Aether aviation; Architects planning. Nexus Director plus eight proposed department directors.
## Storage
Central intake buffer → shulker unloading → pre-sort → multi-item, bulk, non-stackable, shulker storage, autocrafting, overflow → retrieval and faction distribution. Local faction storage and private royal storage remain distinct. Verify Wildezz and Storage Tech designs and credit creators; do not invent sources.
## Materials
Polished blackstone bricks, black concrete, obsidian accents, purple concrete/terracotta, amethyst, quartz, white concrete, calcite, purple stained glass, end rods, redstone lamps, tinted glass.
## Shared infrastructure
Giant perimeter wall, checkpoints, safe simulated Chunk Ban Square (no crashing or exclusion exploits), central plaza, common transit Y levels, private royal bridge, chicken wind-charge chambers with entity limits, maintenance corridors, emergency exits. Airlander reference: https://youtu.be/IZTobBVAJ6U?is=06HuEmqhQsWRgpaF. Farms: crops, bamboo, sugar cane, stone, basalt, wood, moss, iron, gold, wool, leather, XP, paper, gunpowder, honey, slime, kelp, cactus; remote sites when necessary.

Mandatory expansion: read 05_OLYMPIAN_ISLES.md and 05_OLYMPIAN_ISLES.json. Include twelve distinct deity islands in the Half-Bloods district and master schematic, retaining existing rooms and twelve council seats. Validate space, height, access and functionality.
