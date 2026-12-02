"""THREE MORE CITIES (768 x 768 each), one generator with three themes:
  FROSTHOLM   - snow / ice city: ice castle with spires, frozen lake, snow-roofed timber houses, igloo domes, spruce forest
  SANDSPIRE   - desert city: 3 stepped pyramids with chambers, obelisks, domed palace, oasis with palms, bazaar, sandstone houses
  EMBERFORGE  - volcanic forge city: lava moat and lava falls, the Forge Citadel with chimneys, basalt pillars, anvil statue, blackstone houses
Each has: terrain, a crenellated curtain wall with 4 command-block gatehouses, a street grid, ~200 furnished houses, a keep/landmarks, and a full
underground (build_cityunder: station hub, tunnels, minecart ring line, gated treasury, hatches).
Placement: row 2 south of the Pipeline wall - Frostholm X 8192, Sandspire X 9216, Emberforge X 10240; all Z 9728."""
import sys, os, json
import numpy as np
from .build_common import *
from . import build_common as C
from .world import World
from . import build_cityunder as CU

SX = SZ = 768
SY = 384
CX = CZ = 384

THEMES = {
    "frostholm": dict(title="FROSTHOLM", wall="minecraft:stone_bricks", wall2="minecraft:snow_block", floor="minecraft:spruce_planks", roof="minecraft:snow_block", trim="minecraft:spruce_log[axis=y]",
                      glow="minecraft:sea_lantern", glass="minecraft:light_blue_stained_glass", top="minecraft:snow_block", sub="minecraft:dirt", road="minecraft:packed_ice", accent="minecraft:blue_ice"),
    "sandspire": dict(oasis=True, title="SANDSPIRE", wall="minecraft:sandstone", wall2="minecraft:cut_sandstone", floor="minecraft:smooth_sandstone", roof="minecraft:terracotta", trim="minecraft:chiseled_sandstone",
                      glow="minecraft:glowstone", glass="minecraft:orange_stained_glass", top="minecraft:sand", sub="minecraft:sandstone", road="minecraft:smooth_sandstone", accent="minecraft:gold_block"),
    "emberforge": dict(title="EMBERFORGE", wall="minecraft:blackstone", wall2="minecraft:polished_blackstone_bricks", floor="minecraft:polished_blackstone", roof="minecraft:nether_bricks", trim="minecraft:basalt[axis=y]",
                       glow="minecraft:shroomlight", glass="minecraft:red_stained_glass", top="minecraft:netherrack", sub="minecraft:netherrack", road="minecraft:polished_basalt[axis=y]", accent="minecraft:magma_block"),
    "skyreach": dict(title="SKYREACH", wall="minecraft:quartz_block", wall2="minecraft:smooth_quartz", floor="minecraft:white_concrete", roof="minecraft:light_blue_concrete", trim="minecraft:quartz_pillar[axis=y]",
                     glow="minecraft:sea_lantern", glass="minecraft:white_stained_glass", top="minecraft:white_concrete", sub="minecraft:stone", road="minecraft:smooth_quartz", accent="minecraft:light_blue_concrete", house="flat"),
    "gearhold": dict(title="GEARHOLD", wall="minecraft:weathered_cut_copper", wall2="minecraft:cut_copper", floor="minecraft:polished_andesite", roof="minecraft:oxidized_cut_copper", trim="minecraft:iron_block",
                     glow="minecraft:shroomlight", glass="minecraft:orange_stained_glass", top="minecraft:coarse_dirt", sub="minecraft:stone", road="minecraft:gray_concrete", accent="minecraft:copper_block", house="flat"),
    "mycelia": dict(title="MYCELIA", wall="minecraft:mushroom_stem", wall2="minecraft:brown_mushroom_block", floor="minecraft:mushroom_stem", roof="minecraft:red_mushroom_block", trim="minecraft:mushroom_stem",
                    glow="minecraft:shroomlight", glass="minecraft:purple_stained_glass", top="minecraft:mycelium[snowy=false]", sub="minecraft:dirt", road="minecraft:packed_mud", accent="minecraft:red_mushroom_block", house="dome"),
    "endreach": dict(title="ENDREACH", wall="minecraft:purpur_block", wall2="minecraft:end_stone_bricks", floor="minecraft:purpur_pillar[axis=y]", roof="minecraft:purpur_block", trim="minecraft:purpur_pillar[axis=y]",
                     glow="minecraft:sea_lantern", glass="minecraft:magenta_stained_glass", top="minecraft:end_stone", sub="minecraft:end_stone", road="minecraft:obsidian", accent="minecraft:crying_obsidian", house="flat"),
    "jade": dict(canal=True, title="JADE DYNASTY", wall="minecraft:red_concrete", wall2="minecraft:stripped_cherry_log[axis=y]", floor="minecraft:cherry_planks", roof="minecraft:dark_prismarine", trim="minecraft:stripped_crimson_stem[axis=y]",
                 glow="minecraft:lantern[hanging=false]", glass="minecraft:red_stained_glass", top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:stone_bricks", accent="minecraft:gold_block", house="pagoda"),
}


def stairs_(kind, facing, half="bottom"):
    return f"minecraft:{kind}_stairs[facing={facing},half={half},shape=straight,waterlogged=false]"


def terrain(W, T, rng, ground=GROUND_TOP):
    W.fill(0, 0, 0, SX - 1, ground - 5, SZ - 1, "minecraft:deepslate")
    W.fill(0, ground - 4, 0, SX - 1, ground - 1, SZ - 1, T["sub"])
    W.fill(0, ground, 0, SX - 1, ground, SZ - 1, T["top"])
    # gentle dunes / drifts outside the walls
    z, x = np.mgrid[0:SZ, 0:SX].astype(np.float32)
    r = np.hypot(x - CX, z - CZ)
    H = (3 * np.sin(x / 31.0) * np.sin(z / 27.0) + 2 * np.sin(x / 13.0 + z / 17.0)) * np.clip((r - 330) / 40.0, 0, 1)
    H = np.clip(np.round(H).astype(int), 0, 1)                      # at most 1 block high drifts (every step stays walkable)
    top = W.B(T["top"])
    for dy in (1,):
        m = H >= dy
        W.a[ground + dy][m] = top
    return


def road(W, T, x0, z0, x1, z1):
    W.fill(x0, GROUND_TOP, z0, x1, GROUND_TOP, z1, T["road"])
    if x1 - x0 > z1 - z0:
        for x in range(x0 + 6, x1, 24):
            W.fill(x, GY, z0, x, GY + 3, z0, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
            W.set(x, GY + 4, z0, T["glow"] if "shroom" not in T["glow"] else "minecraft:sea_lantern")
    else:
        for z in range(z0 + 6, z1, 24):
            W.fill(x0, GY, z, x0, GY + 3, z, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
            W.set(x0, GY + 4, z, T["glow"] if "shroom" not in T["glow"] else "minecraft:sea_lantern")


def house(W, T, x0, z0, w, d, floors, rng, facing="south"):
    x1, z1 = x0 + w - 1, z0 + d - 1
    fh = 6
    style = T.get("house", "gable")
    if style == "dome":                                              # mushroom dome house
        cx, cz = (x0 + x1) // 2, (z0 + z1) // 2
        r = min(w, d) // 2 - 1
        W.fill(cx, GY, cz, cx, GY + 3 + r, cz, T["wall"])
        disk(W, cx, cz, r, GY, GY, T["floor"])
        disk(W, cx, cz, r, GY + 1, GY + 3, T["wall"], hollow=True)
        for dy in range(r + 1):
            rr = int(round((r * r - dy * dy) ** 0.5)); disk(W, cx, cz, rr, GY + 4 + dy, GY + 4 + dy, T["roof"], hollow=True)
            if dy % 3 == 1:
                W.set(cx + rr // 2, GY + 4 + dy, cz + rr // 2, "minecraft:mushroom_stem")
        W.fill(cx, GY, cz, cx, GY + 3 + r, cz, AIR)
        W.fill(cx - 1, GY + 1, cz + r - 1, cx + 1, GY + 3, cz + r, AIR)
        W.set(cx + 2, GY + 1, cz - 2, "minecraft:red_bed[facing=south,occupied=false,part=head]"); W.set(cx + 2, GY + 1, cz - 1, "minecraft:red_bed[facing=south,occupied=false,part=foot]")
        W.set(cx - 2, GY + 1, cz, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(cx, GY + 3 + r - 1, cz, "minecraft:shroomlight")
        return GY + 4 + r
    top = shell(W, x0, z0, x1, z1, floors, fh, wall=T["wall"], floor_b=T["floor"], roof=T["floor"], thick=1)
    if style == "flat":                                              # flat roof with a parapet and a glowing rim
        W.fill(x0 - 1, top + 1, z0 - 1, x1 + 1, top + 1, z1 + 1, T["wall2"]); W.fill(x0, top + 1, z0, x1, top + 1, z1, T["floor"])
        W.fill(x0 - 1, top + 2, z0 - 1, x1 + 1, top + 2, z0 - 1, T["wall2"]); W.fill(x0 - 1, top + 2, z1 + 1, x1 + 1, top + 2, z1 + 1, T["wall2"])
        W.fill(x0 - 1, top + 2, z0 - 1, x0 - 1, top + 2, z1 + 1, T["wall2"]); W.fill(x1 + 1, top + 2, z0 - 1, x1 + 1, top + 2, z1 + 1, T["wall2"])
        for (ex, ez) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
            W.fill(ex, top + 2, ez, ex, top + 4, ez, T["trim"]); W.set(ex, top + 5, ez, T["glow"] if "lantern[" not in T["glow"] else "minecraft:sea_lantern")
    elif style == "pagoda":                                          # tiered overhanging roofs
        for k in range(3):
            yy = top + 1 + k * 3
            W.fill(x0 - 2 + k * 2, yy, z0 - 2 + k * 2, x1 + 2 - k * 2, yy, z1 + 2 - k * 2, T["roof"])
            if k < 2:
                W.fill(x0 + k * 2, yy + 1, z0 + k * 2, x1 - k * 2, yy + 2, z1 - k * 2, T["wall"])
        W.set((x0 + x1) // 2, top + 9, (z0 + z1) // 2, "minecraft:lantern[hanging=false]")
    else:
        for k in range(w // 2 + 2):                                  # gabled roof
            if x0 + k > x1 - k:
                break
            W.fill(x0 + k, top + 1 + k, z0 - 1, x1 - k, top + 1 + k, z1 + 1, T["roof"])
    for f in range(floors):
        yy = GY + f * fh
        windows_ring(W, x0, z0, x1, z1, yy + 2, h=2, glass=T["glass"], step=5, wd=2)
    cx = (x0 + x1) // 2
    W.fill(cx - 1, GY, z1, cx + 1, GY + 2, z1, AIR)                      # doorway (south)
    W.set(x0 + 2, GY, z0 + 2, "minecraft:red_bed[facing=south,occupied=false,part=head]"); W.set(x0 + 2, GY, z0 + 3, "minecraft:red_bed[facing=south,occupied=false,part=foot]")
    W.set(x1 - 2, GY, z0 + 2, "minecraft:chest[facing=south,type=single,waterlogged=false]")
    W.set(x1 - 2, GY, z0 + 4, "minecraft:crafting_table")
    W.set(cx, GY + fh - 2, (z0 + z1) // 2, "minecraft:lantern[hanging=true]")
    if floors > 1:
        ladder_shaft(W, x0 + 1, z0 + 1, GY, top - 1, "east")
    return top


def tower(W, T, cx, cz, r, h, cap="cone"):
    """round tower: floors every 12, a door arch on the south side, a ladder with a hatch through every floor, windows, a lantern per floor, furniture"""
    disk(W, cx, cz, r - 1, GY, GY + h - 1, AIR)                                  # hollow it (the city wall may have been filled through it)
    for y in range(GY, GY + h):
        disk(W, cx, cz, r, y, y, T["wall2"] if (y - GY) % 10 else T["wall"], hollow=True)
        if (y - GY) % 9 == 4:
            for k in range(8):
                a = k * np.pi / 4
                W.set(int(cx + (r - 1) * np.cos(a)), y, int(cz + (r - 1) * np.sin(a)), T["glow"])
    for f in range(12, h, 12):
        disk(W, cx, cz, r - 1, GY + f - 1, GY + f - 1, T["floor"])
    for y in range(GY, GY + h):                                                 # ladder up the west side; it pierces every floor
        W.set(cx - r + 1, y, cz, f"minecraft:ladder[facing=east,waterlogged=false]")
    W.fill(cx - 1, GY, cz + r - 1, cx + 1, GY + 3, cz + r, AIR)                  # door arch (south)
    W.fill(cx - 2, GY + 4, cz + r - 1, cx + 2, GY + 4, cz + r, T["wall"])
    for f in range(0, h - 6, 12):
        W.set(cx, GY + f + 8, cz, "minecraft:lantern[hanging=true]") if W.a[GY + f + 9, cz, cx] != 0 else None
        if r >= 5:
            W.set(cx + 2, GY + f, cz - 2, "minecraft:red_bed[facing=south,occupied=false,part=head]"); W.set(cx + 2, GY + f, cz - 1, "minecraft:red_bed[facing=south,occupied=false,part=foot]")
            W.set(cx - 2, GY + f, cz + 2, "minecraft:chest[facing=north,type=single,waterlogged=false]")
            W.set(cx + 1, GY + f, cz + 2, "minecraft:crafting_table")
        for k in range(4):                                                      # arrow slits / windows
            a = k * np.pi / 2 + np.pi / 4
            wx, wz = int(cx + r * np.cos(a)), int(cz + r * np.sin(a))
            W.fill(wx, GY + f + 5, wz, wx, GY + f + 6, wz, T["glass"])
    if cap == "cone":
        for k in range(r + 1):
            disk(W, cx, cz, r - k, GY + h + k, GY + h + k, T["roof"])
        W.fill(cx - r + 1, GY + h, cz, cx - r + 1, GY + h, cz, f"minecraft:ladder[facing=east,waterlogged=false]")
    else:
        disk(W, cx, cz, r + 1, GY + h, GY + h, T["wall"])
        W.set(cx - r + 1, GY + h, cz, f"minecraft:ladder[facing=east,waterlogged=false]")        # roof hatch


def city_wall(W, T, gates=True):
    a, b, t, h = 30, SX - 31, 8, 26
    for (x0, z0, x1, z1) in ((a, a, b, a + t - 1), (a, b - t + 1, b, b), (a, a, a + t - 1, b), (b - t + 1, a, b, b)):
        W.fill(x0, GY, z0, x1, GY + h, z1, T["wall"])
    for x in range(a, b + 1, 2):
        W.fill(x, GY + h + 1, a, x, GY + h + 2, a + 1, T["wall2"]); W.fill(x, GY + h + 1, b - 1, x, GY + h + 2, b, T["wall2"])
    for z in range(a, b + 1, 2):
        W.fill(a, GY + h + 1, z, a + 1, GY + h + 2, z, T["wall2"]); W.fill(b - 1, GY + h + 1, z, b, GY + h + 2, z, T["wall2"])
    for (x, z) in ((a, a), (b, a), (a, b), (b, b)):
        tower(W, T, x, z, 8, 44)
    for k in range(a + 40, b - 20, 60):                                  # wall towers
        for (x, z) in ((k, a + 3), (k, b - 3), (a + 3, k), (b - 3, k)):
            tower(W, T, x, z, 4, 34, cap="flat")
    # gatehouses (12 wide, public tier command-block doors) in the middle of each wall
    gx = CX - 6
    gate(W, "public", gx, GY, a + t // 2, 12, facing="north", frame=T["wall2"], clear_z=list(range(a, a + t)), clear_h=8)
    gate(W, "public", gx, GY, b - t // 2, 12, facing="north", frame=T["wall2"], clear_z=list(range(b - t + 1, b + 1)), clear_h=8)
    W.fill(a, GY, CZ - 6, a + t - 1, GY + 7, CZ + 5, AIR); W.fill(b - t + 1, GY, CZ - 6, b, GY + 7, CZ + 5, AIR)       # west / east gates are open arches
    W.fill(a, GY + 8, CZ - 7, a + t - 1, GY + 9, CZ + 6, T["wall2"]); W.fill(b - t + 1, GY + 8, CZ - 7, b, GY + 9, CZ + 6, T["wall2"])
    # stairs up the inner face of the four walls (3 wide, one step per block, last step level with the wall top)
    runs = (("x", a + 14, +1, a + t, +1, "east"), ("x", b - 14, -1, b - t, -1, "west"), ("z", a + 14, +1, a + t, +1, "south"), ("z", b - 14, -1, b - t, -1, "north"))
    for (ax_, start, step, lane0, lane_dir, face) in runs:
        for k in range(h + 1):
            for w_ in range(3):
                lane = lane0 + w_ * (1 if lane0 < CX else -1)
                run = start + k * step
                bx, bz = (run, lane) if ax_ == "x" else (lane, run)
                if k > 0:
                    W.fill(bx, GY, bz, bx, GY + k - 1, bz, T["wall"])
                W.fill(bx, GY + k + 1, bz, bx, GY + k + 4, bz, AIR)
                W.set(bx, GY + k, bz, stairs("stone_brick", face))
    sign(W, gx + 4, GY, a - 2, [T["title"], "NORTH GATE", "public tier", ""], rot=8, color="light_blue")
    sign(W, gx + 4, GY, b + 2, [T["title"], "SOUTH GATE", "public tier", ""], rot=0, color="light_blue")


def streets(W, T):
    for k in (-3, -2, -1, 0, 1, 2, 3):
        c = CX + k * 112
        road(W, T, c - 7, 38, c + 6, SZ - 39)
        road(W, T, 38, c - 7, SX - 39, c + 6)


def houses(W, T, rng, skip_r=150):
    n = 0
    for i in range(-3, 3):
        for j in range(-3, 3):
            lx = CX + i * 112 + 14; lz = CZ + j * 112 + 14                # lot origin (98 x 98)
            if np.hypot(lx + 49 - CX, lz + 49 - CZ) < skip_r:
                continue
            if lx < 50 or lz < 50 or lx + 98 > SX - 50 or lz + 98 > SZ - 50:
                continue
            for a in range(3):
                for b in range(3):
                    if rng.random() < 0.15:
                        continue
                    w = int(rng.integers(18, 26)); d = int(rng.integers(16, 24))
                    hx0, hz0 = lx + a * 32 + 1, lz + b * 32 + 1
                    if T.get("oasis"):                                          # no house on the oasis water / palm ring
                        pts = [(hx0 + i * w / 2, hz0 + j * d / 2) for i in range(3) for j in range(3)]
                        if min(np.hypot(px_ - CX, pz_ - (CZ - 190)) for (px_, pz_) in pts) < 42:
                            continue
                    if T.get("canal"):                                          # no house may stand in the canal ring (r 112..138 round the centre)
                        pts = [(hx0 + i * w / 2, hz0 + j * d / 2) for i in range(3) for j in range(3)]
                        ds = [np.hypot(px_ - CX, pz_ - CZ) for (px_, pz_) in pts]
                        if min(ds) < 138 and max(ds) > 112:
                            continue
                    house(W, T, hx0, hz0, w, d, int(rng.integers(1, 4)), rng); n += 1
    return n


# ----------------------------------------------------------------------------------------------- theme landmarks
def frost_landmarks(W, T, rng):
    # frozen lake west of the keep
    disk(W, 190, 384, 55, GROUND_TOP, GROUND_TOP, "minecraft:blue_ice")
    disk(W, 190, 384, 52, GROUND_TOP - 1, GROUND_TOP, "minecraft:ice")
    # ice castle (keep): 5 spires on a terrace
    W.fill(CX - 50, GY, CZ - 50, CX + 50, GY + 3, CZ + 50, "minecraft:packed_ice")
    top = shell(W, CX - 36, CZ - 36, CX + 36, CZ + 36, 6, 12, wall="minecraft:white_concrete", floor_b="minecraft:blue_ice", roof="minecraft:blue_ice", thick=3, y0=GY + 4)
    windows_ring(W, CX - 36, CZ - 36, CX + 36, CZ + 36, GY + 10, h=5, glass="minecraft:light_blue_stained_glass", step=6, wd=3)
    for f in range(6):
        lattice_lights(W, CX - 36, CZ - 36, CX + 36, CZ + 36, GY + 4 + f * 12 + 11, step=8, off=4)
    ladder_shaft(W, CX - 33, CZ - 33, GY + 4, top - 1, "east")
    gate(W, "member", CX - 6, GY + 4, CZ + 36, 12, facing="north", frame="minecraft:white_concrete", clear_z=[CZ + 35, CZ + 34, CZ + 33], clear_h=7)
    for (dx, dz, hh) in ((-36, -36, 110), (36, -36, 110), (-36, 36, 110), (36, 36, 110), (0, 0, 150)):
        spire(W, CX + dx, CZ + dz, 9 if hh < 140 else 12, GY + 4, hh, body="minecraft:white_concrete", edge="minecraft:blue_ice", tip="minecraft:sea_lantern")
    sign(W, CX - 8, GY + 4, CZ + 40, ["ICE CASTLE", "member tier", "Frostholm", ""], rot=0, color="light_blue")
    # igloo domes
    for k in range(9):
        a = k * 2 * np.pi / 9
        x, z = int(CX + 210 * np.cos(a)), int(CZ + 210 * np.sin(a))
        for dy in range(7):
            rr = int(round((7 * 7 - dy * dy) ** 0.5))
            disk(W, x, z, rr, GY + dy, GY + dy, "minecraft:snow_block", hollow=True)
        W.fill(x - 1, GY, z + 7, x + 1, GY + 2, z + 7, AIR); W.set(x, GY + 5, z, "minecraft:lantern[hanging=true]")
    # snowy spruce forest in the free corners
    for _ in range(420):
        x, z = int(rng.integers(60, SX - 60)), int(rng.integers(60, SZ - 60))
        if W.a[GY, z, x] != 0 or W.a[GROUND_TOP, z, x] != W.B(T["top"]) or W.a[GY:GY + 12, z - 3:z + 4, x - 3:x + 4].any():
            continue
        h = int(rng.integers(9, 18))
        W.fill(x, GY, z, x, GY + h, z, "minecraft:spruce_log[axis=y]")
        for k in range(h // 2):
            disk(W, x, z, max(1, 4 - k // 2), GY + h - 2 * k, GY + h - 2 * k, "minecraft:spruce_leaves[distance=1,persistent=true,waterlogged=false]")
            W.set(x, GY + h - 2 * k + 1, z, "minecraft:snow[layers=1]") if False else None


def sand_landmarks(W, T, rng):
    # three stepped pyramids at the corners of the inner city + one big in the middle
    def pyramid(cx, cz, s, gold=True):
        for k in range(s // 2):
            W.fill(cx - s // 2 + k, GY + k, cz - s // 2 + k, cx + s // 2 - k, GY + k, cz + s // 2 - k, "minecraft:sandstone" if k % 4 else "minecraft:cut_sandstone")
        W.fill(cx - s // 2 + 1, GY, cz - s // 2 + 1, cx + s // 2 - 1, GY + s // 2 - 4, cz + s // 2 - 1, AIR) if False else None
        # chamber + entrance tunnel
        W.fill(cx - 6, GY, cz - 6, cx + 6, GY + 8, cz + 6, AIR)
        W.fill(cx - 6, GY - 1, cz - 6, cx + 6, GY - 1, cz + 6, "minecraft:smooth_sandstone")
        W.fill(cx - 2, GY, cz + 6, cx + 2, GY + 4, cz + s // 2, AIR)
        W.set(cx, GY + 1, cz, "minecraft:chest[facing=south,type=single,waterlogged=false]")
        W.set(cx, GY + s // 2, cz, "minecraft:gold_block")
        for dx in (-5, 5):
            for dz in (-5, 5):
                W.set(cx + dx, GY, cz + dz, "minecraft:lantern[hanging=false]")
    pyramid(CX, CZ, 90)
    for (dx, dz) in ((-170, -170), (170, -170), (-170, 170)):
        pyramid(CX + dx, CZ + dz, 56)
    # obelisks
    for k in range(8):
        a = k * np.pi / 4 + 0.39
        x, z = int(CX + 125 * np.cos(a)), int(CZ + 125 * np.sin(a))
        W.fill(x - 1, GY, z - 1, x + 1, GY + 30, z + 1, "minecraft:smooth_sandstone")
        W.fill(x, GY + 31, z, x, GY + 34, z, "minecraft:gold_block"); W.set(x, GY + 35, z, "minecraft:sea_lantern")
    # domed palace (south of centre)
    px, pz = CX, CZ + 180
    top = shell(W, px - 40, pz - 25, px + 40, pz + 25, 3, 12, wall="minecraft:cut_sandstone", floor_b="minecraft:smooth_sandstone", roof="minecraft:smooth_sandstone", thick=2)
    for dy in range(22):
        rr = int(round((22 * 22 - dy * dy) ** 0.5))
        disk(W, px, pz, rr, top + 1 + dy, top + 1 + dy, "minecraft:gold_block" if dy % 6 == 0 else "minecraft:orange_terracotta", hollow=True)
    spire(W, px, pz, 2, top + 23, 14, body="minecraft:gold_block", edge="minecraft:gold_block", tip="minecraft:sea_lantern")
    windows_ring(W, px - 40, pz - 25, px + 40, pz + 25, GY + 4, h=4, glass="minecraft:orange_stained_glass", step=6, wd=3)
    gate(W, "member", px - 6, GY, pz - 25, 12, facing="north", frame="minecraft:cut_sandstone", clear_z=[pz - 24, pz - 23], clear_h=6)
    sign(W, px - 8, GY, pz - 28, ["SULTAN'S PALACE", "member tier", "Sandspire", ""], rot=8, color="orange")
    # oasis with palms north of the centre
    disk(W, CX, CZ - 190, 28, GROUND_TOP, GROUND_TOP, "minecraft:water[level=0]")
    disk(W, CX, CZ - 190, 30, GROUND_TOP, GROUND_TOP, "minecraft:grass_block[snowy=false]", hollow=True)
    for k in range(22):
        a = k * 2 * np.pi / 22
        x, z = int(CX + 33 * np.cos(a)), int(CZ - 190 + 33 * np.sin(a))
        h = int(rng.integers(8, 14))
        W.fill(x, GY, z, x, GY + h, z, "minecraft:jungle_log[axis=y]")
        for (dx, dz) in ((1, 0), (-1, 0), (0, 1), (0, -1), (2, 0), (-2, 0), (0, 2), (0, -2)):
            W.set(x + dx, GY + h, z + dz, "minecraft:jungle_leaves[distance=1,persistent=true,waterlogged=false]")
        W.set(x, GY + h + 1, z, "minecraft:jungle_leaves[distance=1,persistent=true,waterlogged=false]")
    # bazaar stalls (striped terracotta awnings) around the plaza
    for k in range(40):
        a = k * 2 * np.pi / 40
        x, z = int(CX + 80 * np.cos(a)), int(CZ + 80 * np.sin(a))
        col = ("red", "orange", "yellow", "white")[k % 4]
        W.fill(x - 2, GY, z - 2, x + 2, GY, z + 2, "minecraft:smooth_sandstone_slab[type=bottom,waterlogged=false]")
        for (dx, dz) in ((-2, -2), (2, -2), (-2, 2), (2, 2)):
            W.fill(x + dx, GY, z + dz, x + dx, GY + 3, z + dz, "minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]")
        W.fill(x - 2, GY + 4, z - 2, x + 2, GY + 4, z + 2, f"minecraft:{col}_terracotta")
        W.set(x, GY + 1, z, "minecraft:barrel[facing=up,open=false]"); W.set(x + 1, GY + 1, z, "minecraft:chest[facing=south,type=single,waterlogged=false]")
    for _ in range(160):                                                # cactus + dead bushes outside
        x, z = int(rng.integers(50, SX - 50)), int(rng.integers(50, SZ - 50))
        if abs(x - CX) < 150 and abs(z - CZ) < 150:
            continue
        if W.a[GY, z, x] == 0 and W.a[GROUND_TOP, z, x] == W.B(T["top"]):
            W.fill(x, GY, z, x, GY + int(rng.integers(1, 4)), z, "minecraft:cactus[age=0]")


def ember_landmarks(W, T, rng):
    # lava moat ring around the citadel
    for r in range(70, 92):
        disk(W, CX, CZ, r, GROUND_TOP - 1, GROUND_TOP, "minecraft:lava[level=0]", hollow=True) if r in (70, 91) else None
    disk(W, CX, CZ, 91, GROUND_TOP - 2, GROUND_TOP, "minecraft:lava[level=0]")
    disk(W, CX, CZ, 69, GROUND_TOP - 2, GROUND_TOP, "minecraft:polished_blackstone")
    disk(W, CX, CZ, 92, GROUND_TOP, GROUND_TOP, "minecraft:blackstone", hollow=True)
    # bridges across the moat (4)
    for k in range(4):
        a = k * np.pi / 2
        for s in range(66, 96):
            px, pz = int(CX + s * np.cos(a)), int(CZ + s * np.sin(a))
            for w in range(-3, 4):
                qx, qz = px + int(-w * np.sin(a)), pz + int(w * np.cos(a))
                W.set(qx, GROUND_TOP, qz, "minecraft:nether_bricks")
                if abs(w) == 3:
                    W.set(qx, GY, qz, "minecraft:nether_brick_fence[east=false,north=false,south=false,waterlogged=false,west=false]")
    # Forge Citadel
    top = shell(W, CX - 40, CZ - 40, CX + 40, CZ + 40, 5, 14, wall="minecraft:blackstone", floor_b="minecraft:polished_blackstone", roof="minecraft:polished_blackstone_bricks", thick=3)
    windows_ring(W, CX - 40, CZ - 40, CX + 40, CZ + 40, GY + 5, h=5, glass="minecraft:red_stained_glass", step=7, wd=3)
    for f in range(5):
        lattice_lights(W, CX - 40, CZ - 40, CX + 40, CZ + 40, GY + f * 14 + 13, step=8, off=4, b="minecraft:shroomlight")
    ladder_shaft(W, CX - 37, CZ - 37, GY, top - 1, "east")
    gate(W, "member", CX - 6, GY, CZ + 40, 12, facing="north", frame="minecraft:polished_blackstone_bricks", clear_z=[CZ + 39, CZ + 38, CZ + 37], clear_h=7)
    sign(W, CX - 8, GY, CZ + 44, ["FORGE CITADEL", "member tier", "Emberforge", ""], rot=0, color="red")
    for (dx, dz) in ((-40, -40), (40, -40), (-40, 40), (40, 40)):         # chimney towers with lava falls
        tower(W, T, CX + dx, CZ + dz, 7, 90, cap="flat")
        W.fill(CX + dx - 1, GY + 91, CZ + dz - 1, CX + dx + 1, GY + 92, CZ + dz + 1, "minecraft:lava[level=0]")
        for y in range(GY + 20, GY + 91, 3):
            W.set(CX + dx + 8, y, CZ + dz, "minecraft:lava[level=8]") if False else None
    # anvil statue + forge in the courtyard
    ax, az = CX, CZ - 60
    W.fill(ax - 5, GY, az - 3, ax + 5, GY + 3, az + 3, "minecraft:polished_blackstone")
    W.fill(ax - 2, GY + 4, az - 2, ax + 2, GY + 9, az + 2, "minecraft:blackstone")
    W.fill(ax - 8, GY + 10, az - 3, ax + 8, GY + 13, az + 3, "minecraft:blackstone")
    W.fill(ax + 8, GY + 11, az - 1, ax + 14, GY + 12, az + 1, "minecraft:blackstone")
    W.fill(ax - 4, GY + 14, az - 3, ax + 4, GY + 14, az + 3, "minecraft:magma_block")
    # lava lakes + basalt pillars outside
    for k in range(10):
        a = rng.uniform(0, 6.28); rad = rng.uniform(190, 300)
        x, z = int(CX + rad * np.cos(a)), int(CZ + rad * np.sin(a))
        if 60 < x < SX - 60 and 60 < z < SZ - 60:
            disk(W, x, z, int(rng.integers(8, 16)), GROUND_TOP - 2, GROUND_TOP, "minecraft:lava[level=0]")
    for _ in range(260):
        x, z = int(rng.integers(50, SX - 50)), int(rng.integers(50, SZ - 50))
        if np.hypot(x - CX, z - CZ) < 150 or W.a[GROUND_TOP, z, x] != W.B(T["top"]) or W.a[GY, z, x] != 0:
            continue
        h = int(rng.integers(4, 18))
        W.fill(x, GY, z, x, GY + h, z, "minecraft:basalt[axis=y]")
        if h > 9:
            W.set(x, GY + h + 1, z, "minecraft:shroomlight")
    for _ in range(180):                                                 # crimson / warped fungus trees
        x, z = int(rng.integers(50, SX - 50)), int(rng.integers(50, SZ - 50))
        if np.hypot(x - CX, z - CZ) < 150 or W.a[GY, z, x] != 0 or W.a[GROUND_TOP, z, x] != W.B(T["top"]):
            continue
        h = int(rng.integers(6, 12)); crim = rng.random() < 0.5
        W.fill(x, GY, z, x, GY + h, z, "minecraft:crimson_stem[axis=y]" if crim else "minecraft:warped_stem[axis=y]")
        disk(W, x, z, 3, GY + h, GY + h + 1, "minecraft:nether_wart_block" if crim else "minecraft:warped_wart_block")
        W.set(x, GY + h - 1, z, "minecraft:shroomlight")


def sky_landmarks(W, T, rng):
    # the Sky Tower: 6 ring platforms and a spire, with floating islands tied to it by chain-and-plank bridges
    for k in range(5):
        y = GY + 20 + k * 30
        disk(W, CX, CZ, 36 - k * 3, y, y, "minecraft:white_concrete"); disk(W, CX, CZ, 36 - k * 3, y, y, "minecraft:sea_lantern", hollow=True)
        disk(W, CX, CZ, 34 - k * 3, y + 1, y + 3, "minecraft:white_stained_glass", hollow=True)
    for y in range(GY, GY + 160):
        disk(W, CX, CZ, 9, y, y, "minecraft:quartz_pillar[axis=y]", hollow=True)
        W.set(CX - 8, y, CZ, "minecraft:ladder[facing=east,waterlogged=false]")
    spire(W, CX, CZ, 10, GY + 160, 40, body="minecraft:white_concrete", edge="minecraft:light_blue_concrete", tip="minecraft:sea_lantern")
    gate(W, "member", CX - 6, GY, CZ + 9, 12, facing="north", frame="minecraft:quartz_block", clear_z=[CZ + 8, CZ + 7], clear_h=7)
    sign(W, CX - 8, GY, CZ + 14, ["SKY TOWER", "member tier", "Skyreach", ""], rot=0, color="light_blue")
    for k in range(14):
        a = rng.uniform(0, 6.28); rad = rng.uniform(150, 330)
        x, z = int(CX + rad * np.cos(a)), int(CZ + rad * np.sin(a)); r = int(rng.integers(14, 30)); cy = int(rng.integers(215, 300))
        if r + 4 < x < SX - r - 4 and r + 4 < z < SZ - r - 4:
            for dy in range(int(r * 1.2)):
                rr = int(r * (1 - dy / (r * 1.2)) ** 0.8)
                if rr >= 1:
                    disk(W, x, z, rr, cy - dy, cy - dy, "minecraft:white_concrete" if dy % 2 else "minecraft:light_gray_concrete")
            disk(W, x, z, r, cy + 1, cy + 1, "minecraft:grass_block[snowy=false]")
            for q in range(int(r)):
                xx, zz = int(x + rng.uniform(-r, r) * 0.8), int(z + rng.uniform(-r, r) * 0.8)
                if W.a[cy + 2, zz, xx] == 0 and W.a[cy + 1, zz, xx] != 0:
                    W.set(xx, cy + 2, zz, f"minecraft:{('white', 'light_blue', 'cyan')[q % 3]}_tulip" if False else "minecraft:oxeye_daisy")
            W.fill(x - 1, cy + 2, z - 1, x + 1, cy + 8, z + 1, "minecraft:quartz_block"); W.set(x, cy + 9, z, "minecraft:sea_lantern")


def gear(W, cx, cy, cz, r, axis_z=True, b="minecraft:iron_block"):
    """a vertical gear (ring + 8 spokes + teeth) in the x-y plane"""
    for a in range(0, 360, 3):
        rad = np.radians(a)
        x, y = int(round(cx + r * np.cos(rad))), int(round(cy + r * np.sin(rad)))
        W.set(x, y, cz, b)
        if a % 30 == 0:
            xx, yy = int(round(cx + (r + 2) * np.cos(rad))), int(round(cy + (r + 2) * np.sin(rad))); W.set(xx, yy, cz, b)
    for k in range(8):
        rad = k * np.pi / 4
        for s_ in range(1, r):
            W.set(int(round(cx + s_ * np.cos(rad))), int(round(cy + s_ * np.sin(rad))), cz, "minecraft:cut_copper")
    W.fill(cx - 1, cy - 1, cz, cx + 1, cy + 1, cz, "minecraft:copper_block")


def gear_landmarks(W, T, rng):
    # clock tower with 4 faces, smokestacks, giant gears along the main avenue, a forge plaza
    top = shell(W, CX - 24, CZ - 24, CX + 24, CZ + 24, 8, 16, wall="minecraft:weathered_cut_copper", floor_b="minecraft:polished_andesite", roof="minecraft:cut_copper", thick=3)
    windows_ring(W, CX - 24, CZ - 24, CX + 24, CZ + 24, GY + 6, h=6, glass="minecraft:orange_stained_glass", step=6, wd=3)
    ladder_shaft(W, CX - 21, CZ - 21, GY, top - 1, "east")
    gate(W, "member", CX - 6, GY, CZ + 24, 12, facing="north", frame="minecraft:iron_block", clear_z=[CZ + 23, CZ + 22, CZ + 21], clear_h=7)
    sign(W, CX - 8, GY, CZ + 28, ["CLOCK TOWER", "member tier", "Gearhold", ""], rot=0, color="orange")
    cy = top + 24
    W.fill(CX - 14, top + 1, CZ - 14, CX + 14, cy + 14, CZ + 14, "minecraft:polished_andesite")
    for (dx, dz, f) in ((0, 15, "south"), (0, -15, "north"), (15, 0, "east"), (-15, 0, "west")):         # 4 clock faces (white disc, black hands)
        for a in range(0, 360, 4):
            rad = np.radians(a)
            x, y = int(round(CX + dx + (0 if dx else 9 * np.cos(rad)))), int(round(cy + 9 * np.sin(rad)))
            z = int(round(CZ + dz + (9 * np.cos(rad) if dx else 0)))
            W.set(x, y, z, "minecraft:white_concrete")
        for q in range(-8, 9):
            for r_ in range(0, 9):
                x = CX + dx + (0 if dx else q); z = CZ + dz + (q if dx else 0)
                if q * q + r_ * r_ <= 64 and r_ < 9:
                    pass
        for q in range(0, 7):
            x = CX + dx + (0 if dx else 0); z = CZ + dz
            W.set(x + (q if not dx else 0), cy + q // 2 * 0, z + (q if dx else 0), "minecraft:black_concrete")
    spire(W, CX, CZ, 9, cy + 15, 30, body="minecraft:cut_copper", edge="minecraft:iron_block", tip="minecraft:sea_lantern")
    for k in range(10):                                           # smokestacks with campfire smoke
        a = k * 2 * np.pi / 10; x, z = int(CX + 90 * np.cos(a)), int(CZ + 90 * np.sin(a))
        for y in range(GY, GY + 50):
            disk(W, x, z, 4, y, y, "minecraft:bricks", hollow=True)
        W.set(x, GY + 50, z, "minecraft:campfire[facing=north,lit=true,signal_fire=true,waterlogged=false]")
    for k in range(8):                                            # giant gears standing along the avenue
        gx = 90 + k * 82
        gear(W, gx, GY + 22, CZ - 40 if k % 2 else CZ + 40, 16 if k % 3 else 22)
    disk(W, CX, CZ + 60, 20, GROUND_TOP, GROUND_TOP, "minecraft:polished_andesite"); disk(W, CX, CZ + 60, 8, GROUND_TOP, GROUND_TOP, "minecraft:lava[level=0]")
    disk(W, CX, CZ + 60, 9, GY, GY, "minecraft:iron_bars", hollow=True) if False else None


def myc_landmarks(W, T, rng):
    # Mother Mushroom (hollow, 100 high) and a field of giant mushrooms
    h = 100
    for y in range(GY, GY + h):
        disk(W, CX, CZ, 14, y, y, "minecraft:mushroom_stem", hollow=True)
        if (y - GY) % 14 == 0:
            disk(W, CX, CZ, 13, y, y, "minecraft:mushroom_stem")
            disk(W, CX, CZ, 3, y, y, AIR)
    for y in range(GY, GY + h + 1):                                             # the ladder hangs on the stem wall and pierces every floor
        W.set(CX - 13, y, CZ, "minecraft:ladder[facing=east,waterlogged=false]")
    for dy in range(34):
        rr = int(round((58 * 58 - (dy * 1.7) ** 2) ** 0.5)) if 58 * 58 > (dy * 1.7) ** 2 else 0
        if rr > 1:
            disk(W, CX, CZ, rr, GY + h + dy, GY + h + dy, "minecraft:red_mushroom_block", hollow=True)
    for k in range(30):
        a = rng.uniform(0, 6.28); rr = rng.uniform(10, 50)
        W.set(int(CX + rr * np.cos(a)), GY + h + 20, int(CZ + rr * np.sin(a)), "minecraft:mushroom_stem")
    for q in range(160):
        a = rng.uniform(0, 6.28); rr = rng.uniform(5, 52)
        W.set(int(CX + rr * np.cos(a)), GY + h + int(rng.integers(8, 28)), int(CZ + rr * np.sin(a)), "minecraft:shroomlight")
    W.fill(CX - 3, GY, CZ + 14, CX + 3, GY + 5, CZ + 14, AIR)
    gate(W, "member", CX - 6, GY, CZ + 14, 12, facing="north", frame="minecraft:mushroom_stem", clear_z=[CZ + 13, CZ + 12], clear_h=7)
    sign(W, CX - 8, GY, CZ + 18, ["MOTHER MUSHROOM", "member tier", "Mycelia", ""], rot=0, color="purple")
    for _ in range(320):
        x, z = int(rng.integers(50, SX - 50)), int(rng.integers(50, SZ - 50))
        if np.hypot(x - CX, z - CZ) < 90 or W.a[GY, z, x] != 0 or W.a[GROUND_TOP, z, x] != W.B(T["top"]):
            continue
        hh = int(rng.integers(8, 26)); red = rng.random() < 0.55
        W.fill(x, GY, z, x, GY + hh, z, "minecraft:mushroom_stem")
        for dy in range(5):
            rr = max(1, int(round(((hh // 2 + 3) ** 2 - (dy * 2.2) ** 2) ** 0.5))) if (hh // 2 + 3) ** 2 > (dy * 2.2) ** 2 else 1
            disk(W, x, z, rr, GY + hh + dy, GY + hh + dy, "minecraft:red_mushroom_block" if red else "minecraft:brown_mushroom_block")
        if hh > 14:
            W.set(x, GY + hh - 1, z, "minecraft:shroomlight")


def end_landmarks(W, T, rng):
    # End citadel: purpur towers, obsidian pillars, a dragon-egg pedestal, chorus gardens
    top = shell(W, CX - 36, CZ - 36, CX + 36, CZ + 36, 6, 14, wall="minecraft:purpur_block", floor_b="minecraft:purpur_pillar[axis=y]", roof="minecraft:end_stone_bricks", thick=3)
    windows_ring(W, CX - 36, CZ - 36, CX + 36, CZ + 36, GY + 5, h=5, glass="minecraft:magenta_stained_glass", step=7, wd=3)
    ladder_shaft(W, CX - 33, CZ - 33, GY, top - 1, "east")
    gate(W, "member", CX - 6, GY, CZ + 36, 12, facing="north", frame="minecraft:end_stone_bricks", clear_z=[CZ + 35, CZ + 34, CZ + 33], clear_h=7)
    sign(W, CX - 8, GY, CZ + 40, ["END CITADEL", "member tier", "Endreach", ""], rot=0, color="magenta")
    for (dx, dz) in ((-36, -36), (36, -36), (-36, 36), (36, 36)):
        tower_end(W, CX + dx, CZ + dz, 8, 100)
    W.fill(CX - 3, top + 1, CZ - 3, CX + 3, top + 2, CZ + 3, "minecraft:obsidian"); W.set(CX, top + 3, CZ, "minecraft:dragon_egg")
    for k in range(12):                                           # obsidian pillars with iron-bar cages (crystal columns)
        a = k * np.pi / 6; x, z = int(CX + 150 * np.cos(a)), int(CZ + 150 * np.sin(a)); h = 30 + (k % 4) * 12
        W.fill(x - 2, GY, z - 2, x + 2, GY + h, z + 2, "minecraft:obsidian"); W.fill(x - 1, GY + h + 1, z - 1, x + 1, GY + h + 5, z + 1, "minecraft:iron_bars[east=false,north=false,south=false,waterlogged=false,west=false]")
        W.set(x, GY + h + 1, z, "minecraft:sea_lantern")
    for _ in range(420):                                          # chorus plants
        x, z = int(rng.integers(40, SX - 40)), int(rng.integers(40, SZ - 40))
        if np.hypot(x - CX, z - CZ) < 90 or W.a[GY, z, x] != 0 or W.a[GROUND_TOP, z, x] != W.B(T["top"]):
            continue
        hh = int(rng.integers(3, 9))
        W.fill(x, GY, z, x, GY + hh, z, "minecraft:chorus_plant[down=true,east=false,north=false,south=false,up=true,west=false]")
        W.set(x, GY + hh + 1, z, "minecraft:chorus_flower[age=5]")


def tower_end(W, cx, cz, r, h):
    for y in range(GY, GY + h):
        disk(W, cx, cz, r, y, y, "minecraft:purpur_pillar[axis=y]" if (y - GY) % 12 else "minecraft:end_stone_bricks", hollow=True)
        if (y - GY) % 11 == 5:
            for k in range(8):
                a = k * np.pi / 4; W.set(int(cx + (r - 1) * np.cos(a)), y, int(cz + (r - 1) * np.sin(a)), "minecraft:sea_lantern")
        W.set(cx - r + 1, y, cz, "minecraft:ladder[facing=east,waterlogged=false]")
    for k in range(r + 1):
        disk(W, cx, cz, r - k, GY + h + k, GY + h + k, "minecraft:purpur_block")
    W.set(cx, GY + h + r + 1, cz, "minecraft:end_rod[facing=up]")


def jade_landmarks(W, T, rng):
    # canal ring with arched bridges, Imperial Palace with 3 tiered roofs, a 5-tier pagoda, torii gates, koi ponds, cherry groves
    for r in range(120, 131):
        disk(W, CX, CZ, r, GROUND_TOP, GROUND_TOP, "minecraft:water[level=0]", hollow=True) if r in (120, 130) else None
    disk(W, CX, CZ, 130, GROUND_TOP - 2, GROUND_TOP, "minecraft:water[level=0]")                # the canal: a 3-deep ring ...
    disk(W, CX, CZ, 119, GROUND_TOP - 2, GROUND_TOP - 1, T["sub"])                                # ... the island inside is solid again (no sealed lake under it)
    disk(W, CX, CZ, 119, GROUND_TOP, GROUND_TOP, "minecraft:grass_block[snowy=false]")
    disk(W, CX, CZ, 132, GROUND_TOP, GROUND_TOP, "minecraft:stone_bricks", hollow=True)
    for k in range(4):                                            # arched bridges
        a = k * np.pi / 2
        for s_ in range(114, 138):
            px, pz = int(CX + s_ * np.cos(a)), int(CZ + s_ * np.sin(a)); arch = int(3 * np.sin((s_ - 114) / 23.0 * np.pi))
            for w in range(-3, 4):
                qx, qz = px + int(-w * np.sin(a)), pz + int(w * np.cos(a))
                W.set(qx, GROUND_TOP + arch, qz, "minecraft:red_concrete" if abs(w) == 3 else "minecraft:stone_bricks")
                if abs(w) == 3:
                    W.set(qx, GROUND_TOP + arch + 1, qz, "minecraft:crimson_fence[east=false,north=false,south=false,waterlogged=false,west=false]")
    px, pz = CX, CZ + 5
    top = shell(W, px - 44, pz - 36, px + 44, pz + 36, 3, 14, wall="minecraft:red_concrete", floor_b="minecraft:cherry_planks", roof="minecraft:cherry_planks", thick=2)
    windows_ring(W, px - 44, pz - 36, px + 44, pz + 36, GY + 5, h=5, glass="minecraft:red_stained_glass", step=6, wd=3)
    for k in range(3):
        yy = top + 1 + k * 5
        W.fill(px - 50 + k * 8, yy, pz - 42 + k * 8, px + 50 - k * 8, yy, pz + 42 - k * 8, "minecraft:dark_prismarine")
        if k < 2:
            W.fill(px - 40 + k * 8, yy + 1, pz - 32 + k * 8, px + 40 - k * 8, yy + 4, pz + 32 - k * 8, "minecraft:red_concrete")
    spire(W, px, pz, 3, top + 17, 10, body="minecraft:gold_block", edge="minecraft:gold_block", tip="minecraft:sea_lantern")
    gate(W, "member", px - 6, GY, pz + 36, 12, facing="north", frame="minecraft:stripped_crimson_stem[axis=y]", clear_z=[pz + 35, pz + 34], clear_h=7)
    sign(W, px - 8, GY, pz + 40, ["IMPERIAL PALACE", "member tier", "Jade Dynasty", ""], rot=0, color="red")
    # pagoda (5 tiers)
    gx, gz = CX + 220, CZ - 120
    for k in range(5):
        y = GY + k * 12; r = 14 - k * 2
        W.fill(gx - r, y, gz - r, gx + r, y + 8, gz + r, "minecraft:red_concrete"); W.fill(gx - r + 1, y + 1, gz - r + 1, gx + r - 1, y + 7, gz + r - 1, AIR)
        W.fill(gx - r - 3, y + 9, gz - r - 3, gx + r + 3, y + 9, gz + r + 3, "minecraft:dark_prismarine")
        W.set(gx, y + 2, gz, "minecraft:lantern[hanging=false]")
    W.fill(gx - 1, GY, gz - 1, gx + 1, GY + 62, gz + 1, AIR); ladder_shaft(W, gx - 1, gz - 1, GY, GY + 58, "east")
    W.fill(gx - 1, GY + 1, gz + 14, gx + 1, GY + 3, gz + 14, AIR); W.fill(gx - 1, GY, gz + 15, gx + 1, GY, gz + 16, "minecraft:stone_bricks")      # pagoda door (south) + step
    spire(W, gx, gz, 2, GY + 62, 12, body="minecraft:gold_block", edge="minecraft:gold_block", tip="minecraft:sea_lantern")
    # torii gates on the 4 main avenues
    for k in range(4):
        a = k * np.pi / 2; px2, pz2 = int(CX + 175 * np.cos(a)), int(CZ + 175 * np.sin(a))
        if abs(np.cos(a)) > 0.5:
            W.fill(px2, GY, pz2 - 6, px2, GY + 9, pz2 - 6, "minecraft:red_concrete"); W.fill(px2, GY, pz2 + 6, px2, GY + 9, pz2 + 6, "minecraft:red_concrete"); W.fill(px2, GY + 9, pz2 - 8, px2, GY + 9, pz2 + 8, "minecraft:black_concrete"); W.fill(px2, GY + 7, pz2 - 6, px2, GY + 7, pz2 + 6, "minecraft:red_concrete")
        else:
            W.fill(px2 - 6, GY, pz2, px2 - 6, GY + 9, pz2, "minecraft:red_concrete"); W.fill(px2 + 6, GY, pz2, px2 + 6, GY + 9, pz2, "minecraft:red_concrete"); W.fill(px2 - 8, GY + 9, pz2, px2 + 8, GY + 9, pz2, "minecraft:black_concrete"); W.fill(px2 - 6, GY + 7, pz2, px2 + 6, GY + 7, pz2, "minecraft:red_concrete")
    for _ in range(260):                                          # cherry + bamboo
        x, z = int(rng.integers(50, SX - 50)), int(rng.integers(50, SZ - 50))
        if np.hypot(x - CX, z - CZ) < 150 or W.a[GY, z, x] != 0 or W.a[GROUND_TOP, z, x] != W.B(T["top"]):
            continue
        if rng.random() < 0.5:
            tree(W, x, z, "cherry", 7)
        else:
            W.fill(x, GY, z, x, GY + int(rng.integers(6, 14)), z, "minecraft:bamboo[age=1,leaves=large,stage=0]")


LANDMARKS = {"frostholm": frost_landmarks, "sandspire": sand_landmarks, "emberforge": ember_landmarks, "skyreach": sky_landmarks, "gearhold": gear_landmarks, "mycelia": myc_landmarks, "endreach": end_landmarks, "jade": jade_landmarks}


def build_world(name, seed):
    T = THEMES[name]
    rng = np.random.default_rng(seed)
    W = World(SX, SY, SZ)
    C.SHELLS.clear(); C.FREE_XZ.clear(); C.STAIRS.clear(); C.GATES.clear()
    log = lambda m: print("  [%s] %s" % (name, m), flush=True)
    terrain(W, T, rng); log("terrain")
    streets(W, T); log("streets")
    LANDMARKS[name](W, T, rng); log("landmarks")
    n = houses(W, T, rng); log("houses %d" % n)
    city_wall(W, T); log("wall + gatehouses")
    # underground: station hub under the keep, ring line, treasury, hatches
    U = CU.city_underground(W, CX, CZ, 230, lambda x, z: GROUND_TOP, label=T["title"], extra_hatches=[(60, 60), (700, 60), (60, 700), (700, 700)])
    nc, big = CU.connectivity(W); U["components"], U["largest"] = nc, big
    log("underground: components %d largest %d" % (nc, big))
    log("walkable shells: doors %d stairwells %d" % C.walkable_shells(W))
    from . import build_highway as HW
    log("ice boat highway: %d tunnel blocks + boat dock" % HW.city(W, name))
    return W, U, n


def main(name, out_dir, seed=5):
    W, U, n = build_world(name, seed)
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "RIFTBREK_%s.litematic" % name.upper())
    W.save(path, THEMES[name]["title"], "RIFTBREK Design", "768x768 city: %s" % THEMES[name]["title"], region_name=THEMES[name]["title"])
    json.dump(dict(name=name, houses=n, under=U, gates=len(C.GATES)), open(os.path.join(out_dir, "%s_info.json" % name), "w"), default=list)
    print("saved", path, "tiles", len(W.tiles), "gates", len(C.GATES))
    return W, path


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "dist")
