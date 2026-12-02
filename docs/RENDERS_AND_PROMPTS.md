# Renders, floor plans and ChatGPT prompts

## WARNING - where your base is and where to avoid
Your main base is in region file **`r.-4.0.mca`** (world X -2048..-1537, Z 0..511). The house box inside it is:

**X -1718..-1668, Y 77..186, Z 394..490**  (centre about -1693, 440)

Rules, all keep it safe:
- Never copy `r.-4.0.mca` from this package over your world, and never paste, `/fill`, `/clone`, WorldEdit-paste or run a litematic anywhere in X -1760..-1630, Z 350..530 (a 40-block safety margin around the house).
- Install ONLY with `MergeBase.java` (it skips the house box and `r.-4.0.mca`), or copy region files by name and keep your own `r.-4.0.mca`.
- It sits inside the spawn kingdom (X -2736..14079, Z -624..11519), about 1,000 blocks east of the West Pipeline wall (west gate `-2733 35 5442`) and ~1,000 blocks south of the north wall (Z -624). No city, highway, ward or lockdown area is built near it. The Pipeline wall is the nearest build; stay out of corners of the kingdom map when pasting.
- The HQ lockdown (mining fatigue + elder guardian) only affects the HQ box X 7808..10111, Z 7808..9343 - roughly 9,500 blocks from your base.
- Do not teleport the world border, run `/fill` with ~ coordinates, or use a "place everything" tool while standing near the base.

Where to avoid when building/pasting: the HQ area (X 7808..10111, Z 7808..9343) is built; all cities are at the origins below; the underground highways run between cities, so do not dig there with creative tools unless you want to break the ice-boat lane (blue ice at y 70).

## Files in this package
All images are in `renders/`: `RENDER_<place>_3D.png` (whole place, oblique), `_3D_centre.png` (close-up), `PLAN_<place>_ground.png` (street/ground-floor plan), `_upper.png`, `_landmark_floor_centre.png`. Also HQ (`RENDER_HQ_3D`, `RENDER_HQ_castle_3D`, `PLAN_HQ_*` for ground, 7 castle floors, U1 distribution centre, U3, U7, U9, U10, living floors U14-U18), the Pipeline (`RENDER_PIPELINE_*`, `PLAN_PIPELINE_*`) and the ice boat highways (`RENDER_HIGHWAY_*`, `PLAN_HIGHWAY_tunnel`).

## ChatGPT prompts (one per place)
Paste a prompt, and attach the matching `RENDER_<place>_3D.png` image when ChatGPT asks for a reference.

### Pandora  (origin X,Z 10240,8192; images: RENDER_pandora_3D.png, PLAN_pandora_ground.png)
> Create a detailed concept-art illustration of **Pandora**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: Na'vi homeland: giant Hometree at the centre, bioluminescent forest, floating-island spires with ikran roosts, village, Tree of Souls, glowing blue/purple plants. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### The Redstone City  (origin X,Z 11264,8192; images: RENDER_redstone_city_3D.png, PLAN_redstone_city_ground.png)
> Create a detailed concept-art illustration of **The Redstone City**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: grid city of working redstone: 125-high Core Tower, Redstone Haven, Redstone Center, furnace/farm/storage yards, express minecart avenue, lamp posts. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Ithaca City  (origin X,Z 12288,8192; images: RENDER_ithaca_3D.png, PLAN_ithaca_ground.png)
> Create a detailed concept-art illustration of **Ithaca City**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: walled capital: Royal Palace with throne hall, Capitol, central monument and market, Grand Library, barracks, industrial quarter, royal vault underground. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Frostholm  (origin X,Z 8192,9728; images: RENDER_frostholm_3D.png, PLAN_frostholm_ground.png)
> Create a detailed concept-art illustration of **Frostholm**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: snow and ice: ice castle with 5 spires, frozen lake, igloo domes, snow-roofed timber houses, spruce forest. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Sandspire  (origin X,Z 9216,9728; images: RENDER_sandspire_3D.png, PLAN_sandspire_ground.png)
> Create a detailed concept-art illustration of **Sandspire**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: desert: great pyramid with 3 smaller ones, 8 obelisks, Sultan's Palace with gold dome, oasis with palms, bazaar ring, sandstone houses. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Emberforge  (origin X,Z 10240,9728; images: RENDER_emberforge_3D.png, PLAN_emberforge_ground.png)
> Create a detailed concept-art illustration of **Emberforge**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: volcanic forge: Forge Citadel inside a lava moat with 4 bridges, chimney towers, giant anvil statue, basalt pillars, lava lakes, fungus trees. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Skyreach  (origin X,Z 6144,6656; images: RENDER_skyreach_3D.png, PLAN_skyreach_ground.png)
> Create a detailed concept-art illustration of **Skyreach**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: sky city: quartz and light-blue towers, 250-high Sky Tower with 6 ring platforms, 14 floating islands. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Gearhold  (origin X,Z 7168,6656; images: RENDER_gearhold_3D.png, PLAN_gearhold_ground.png)
> Create a detailed concept-art illustration of **Gearhold**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: steampunk copper city: 8-floor Clock Tower with 4 clock faces, ring of 10 smokestacks, 8 giant gears along the avenue, lava forge plaza. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Mycelia  (origin X,Z 8192,6656; images: RENDER_mycelia_3D.png, PLAN_mycelia_ground.png)
> Create a detailed concept-art illustration of **Mycelia**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: mushroom city on mycelium: hollow Mother Mushroom (100 high, red cap), 320 giant mushrooms, mushroom-dome houses. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Endreach  (origin X,Z 9216,6656; images: RENDER_endreach_3D.png, PLAN_endreach_ground.png)
> Create a detailed concept-art illustration of **Endreach**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: End city: purpur End Citadel with 4 towers and dragon egg, 12 obsidian pillars with cages, chorus gardens on end stone. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### Jade Dynasty  (origin X,Z 10240,6656; images: RENDER_jade_3D.png, PLAN_jade_ground.png)
> Create a detailed concept-art illustration of **Jade Dynasty**, a walled Minecraft-style city (768 x 768 blocks, crenellated curtain wall with four corner towers, a street grid, about 150 furnished houses). Theme: pagoda city: Imperial Palace with 3 tiered roofs, canal ring with 4 arched bridges, 5-tier pagoda, torii gates, cherry and bamboo groves. Blocky voxel look, bright cinematic lighting, isometric three-quarter view from the south-west and high up, plus a second close-up of the centrepiece landmark. Keep the layout of the attached reference render and floor plan. No text or logos.

### RIFTBREK HQ and the castle  (images: RENDER_HQ_3D.png, RENDER_HQ_castle_3D.png, PLAN_HQ_*)
> Concept art of a huge fortress headquarters in Minecraft voxel style: a seven-floor Royal Citadel castle with spires and a throne room on floor 3, district buildings (Archivist, Unstables, Veil, Abstracters, Wildcards wings), a Transit Terminal and a security control room, all inside a giant outer wall with a portcullis gate. Beneath it, an 18-floor underground complex, the first floor being an ice-boat highway distribution centre with blue-ice lanes. Isometric view from the south-east, dramatic dusk lighting, purple and deepslate palette.

### The Pipeline  (images: RENDER_PIPELINE_north_gate_3D.png, RENDER_PIPELINE_tower_3D.png, PLAN_PIPELINE_whole_ring.png)
> Concept art of a colossal Minecraft-style wall ring ("the Pipeline") enclosing a whole kingdom, about 16,800 x 12,100 blocks: a thick walkable wall with a rail line on top, four gatehouses (north, south, west, east) and corner towers with multi-floor interiors. Show one gatehouse and one corner tower close-up, plus a distant aerial view of the wall disappearing to the horizon.

### The Ice Boat Highways  (images: RENDER_HIGHWAY_surface_3D.png, RENDER_HIGHWAY_tunnel_3D.png, PLAN_HIGHWAY_tunnel.png)
> Concept art of an underground ice-boat highway in Minecraft style: a seven-wide, five-high tunnel with a three-wide lane of blue ice, lantern-lit walls, boat docks with stairs and kiosks at each city, and a large circular distribution hub where trunks from every city cross. A boat is racing down the blue ice. Cutaway and first-person views.
