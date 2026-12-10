"""Arrival (Half-Blood Hill, the camp gate), Commons (Big House, amphitheatre, dining pavilion, forges, 12 cabins, canoe lake, fields) and Harbor (piers,
warehouses, lighthouse, the Argo II in a dry-dock basin)."""
from .camp_lib import *
from .camp_pieces import *
from .camp_gods import forge_interior, kitchen_interior
from . import build_common as C
import numpy as np

CABINS = [  # god, wall, trim, roof stair kind, bed colour
    ("zeus", "minecraft:white_concrete", "minecraft:light_blue_concrete", "stone_brick", "light_blue"), ("hera", "minecraft:white_concrete", "minecraft:purple_concrete", "purpur", "purple"),
    ("poseidon", "minecraft:prismarine_bricks", "minecraft:dark_prismarine", "prismarine_brick", "cyan"), ("demeter", "minecraft:smooth_sandstone", "minecraft:stripped_oak_log[axis=y]", "sandstone", "green"),
    ("athena", "minecraft:stone_bricks", "minecraft:chiseled_stone_bricks", "stone_brick", "gray"), ("apollo", "minecraft:white_concrete", "minecraft:gold_block", "sandstone", "yellow"),
    ("artemis", "minecraft:spruce_planks", "minecraft:stripped_spruce_log[axis=y]", "spruce", "lime"), ("ares", "minecraft:red_concrete", "minecraft:polished_blackstone_bricks", "polished_blackstone_brick", "red"),
    ("aphrodite", "minecraft:white_concrete", "minecraft:pink_concrete", "cherry", "pink"), ("hephaestus", "minecraft:deepslate_bricks", "minecraft:cut_copper", "deepslate_brick", "orange"),
    ("hermes", "minecraft:white_concrete", "minecraft:light_blue_concrete", "stone_brick", "white"), ("hestia", "minecraft:white_terracotta", "minecraft:stripped_oak_log[axis=y]", "brick", "red"),
]


def hill(isle, cx, cz, R, peak):
    zz, xx = np.mgrid[0:SZ, 0:SX]
    rho = np.hypot(xx - cx, zz - cz)
    add = np.round(peak * np.clip(1 - rho / R, 0, 1) ** 1.2).astype(np.int32)
    m = isle.land & (rho < R)
    isle.h[m] = np.maximum(isle.h[m], G + 1 + add[m])
    isle.reserve(cx - R // 2, cz - R // 2, cx + R // 2, cz + R // 2)


def big_pine(W, x, y, z, h):
    """Thalia's pine: a thick 3x3 trunk and a layered crown of spruce leaves"""
    W.fill(x - 1, y, z - 1, x + 1, y + h, z + 1, "minecraft:spruce_log[axis=y]")
    leaf = "minecraft:spruce_leaves[distance=1,persistent=true,waterlogged=false]"
    for k in range(0, h - 6, 3):
        r = 3 + (h - 6 - k) // 3
        r = min(r, 16)
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if dx * dx + dz * dz <= r * r:
                    for yy in (y + 6 + k, y + 7 + k):
                        if W.a[yy, z + dz, x + dx] == 0:
                            W.a[yy, z + dz, x + dx] = W.B(leaf)
    W.fill(x - 1, y + h + 1, z - 1, x + 1, y + h + 3, z + 1, leaf)


def pavilion(isle, x0, z0, x1, z1, L, h, mat_col, roof_m):
    W = isle.W
    y = L + 1
    W.fill(x0 - 1, y - 1, z0 - 1, x1 + 1, y, z1 + 1, "minecraft:smooth_stone")
    for x in range(x0 + 2, x1 - 1, 8):
        for z in range(z0 + 2, z1 - 1, 8):
            W.fill(x, y + 1, z, x, y + h, z, mat_col)
    W.fill(x0, y + h + 1, z0, x1, y + h + 1, z1, roof_m)
    W.fill(x0 + 1, y + h + 2, z0 + 1, x1 - 1, y + h + 2, z1 - 1, "minecraft:oak_slab[type=bottom,waterlogged=false]")
    for x in range(x0 + 6, x1 - 4, 8):                                         # long tables with benches, 4 wide aisles between rows
        for z in range(z0 + 5, z1 - 4, 10):
            W.fill(x - 2, y + 1, z, x + 2, y + 1, z, "minecraft:spruce_planks")
            W.fill(x - 2, y + 1, z - 1, x + 2, y + 1, z - 1, st("oak", "south"))
            W.fill(x - 2, y + 1, z + 1, x + 2, y + 1, z + 1, st("oak", "north"))
    for x in range(x0 + 6, x1 - 4, 16):
        for z in range(z0 + 5, z1 - 4, 16):
            W.set(x, y + h, z, lantern(True))


def plan_special(isle, god):
    B = []
    T = isle.T
    if god == "arrival":
        hill(isle, 480, 330, 130, 24)
        top = plot(isle, 450, 300, 510, 360, level=None, blend=40)
        B.append(lambda: _arrival(isle, top))
    elif god == "commons":
        B.extend(_plan_commons(isle))
    elif god == "harbor":
        B.extend(_plan_harbor(isle))
    return B


def _arrival(isle, L):
    W = isle.W
    y = L + 1
    # Thalia's pine with the golden fleece
    big_pine(W, 480, y, 330, 46)
    W.fill(481, y + 20, 332, 481, y + 26, 332, "minecraft:yellow_wool")      # the fleece hangs on a branch
    # a coiled dragon (Peleus) at the foot of the pine, built from dark green blocks
    for i in range(36):
        th = i * 0.5
        r = 10 - i * 0.12
        x_, z_ = int(480 + math.cos(th) * r) + 0, int(330 + math.sin(th) * r)
        W.fill(x_ - 1, y, z_ - 1, x_ + 1, y + 2 + (i // 12), z_ + 1, "minecraft:green_concrete")
    W.fill(468, y, 322, 470, y + 6, 324, "minecraft:green_concrete"); W.set(468, y + 6, 320, "minecraft:red_concrete")
    # the camp gate: a 44 wide marble arch over the north causeway, with the name in big letters
    gz = 165
    gx = 466
    yg = G + 1
    for dx in (-22, 21):
        W.fill(gx + dx - 2, G, gz, gx + dx + 2, yg + 34, gz + 4, "minecraft:quartz_bricks")
    W.fill(gx - 24, yg + 35, gz - 1, gx + 23, yg + 38, gz + 5, "minecraft:smooth_quartz")
    W.fill(gx - 20, yg + 39, gz, gx + 19, yg + 46, gz + 4, "minecraft:quartz_bricks")
    for k in range(10):
        W.fill(gx - 24 + k, yg + 35 + 4 + 8 + k // 2, gz, gx + 23 - k, yg + 35 + 4 + 8 + k // 2, gz + 4, 0) if False else None
    letters = "CAMP HALF-BLOOD"
    font = C.__dict__.get("FONT")
    sign(W, gx, yg, gz + 8, ["CAMP HALF-BLOOD", "Welcome, demigod", "", ""], rot=8)
    for dx in range(-18, 19, 6):
        W.set(gx + dx, yg + 44, gz + 2, "minecraft:sea_lantern")
    # lamp posts along the north causeway inside the camp
    # plaza in front of Half-Blood Hill: a wide marble square
    for x in range(430, 531):
        for z in range(380, 430):
            if isle.land[z, x]:
                W.a[int(isle.h[z, x]), z, x] = W.B("minecraft:smooth_quartz")


def _plan_commons(isle):
    B = []
    lvl = plot(isle, 405, 235, 555, 335, blend=30)

    def bighouse():
        y0 = hall(isle, 410, 240, 550, 330, lvl, 26, "minecraft:white_concrete", "minecraft:light_blue_concrete", "minecraft:oak_planks", "stone_brick", along="x", door_w=10,
                  interior=lambda is_, ix0, y0_, iz0, ix1, iz1, H: _bighouse_interior(is_, ix0, y0_, iz0, ix1, iz1, H), ceiling_m="minecraft:oak_planks")
        W = isle.W
        for x in range(414, 548, 12):                    # porch columns along the south front (the doorway stays open)
            if abs(x - 480) > 10:
                column(W, x, y0 + 1, y0 + 14, 336, "minecraft:quartz_pillar[axis=y]", "minecraft:smooth_quartz", "minecraft:chiseled_quartz_block", 3)
        W.fill(412, y0 + 15, 335, 548, y0 + 15, 338, "minecraft:smooth_quartz")
    B.append(bighouse)
    B.append(arena(isle, 272, 385, 40, 40, 0, 8, G + 6, "minecraft:stone_bricks", "minecraft:mossy_stone_bricks"))
    yp = plot(isle, 590, 340, 755, 420, blend=26)
    B.append(lambda: pavilion(isle, 590, 340, 755, 420, yp, 14, "minecraft:quartz_pillar[axis=y]", "minecraft:smooth_quartz"))
    yf = plot(isle, 600, 440, 750, 495, blend=20)
    B.append(lambda: hall(isle, 600, 440, 750, 495, yf, 18, "minecraft:stone_bricks", "minecraft:cut_copper", "minecraft:polished_deepslate", "stone_brick", along="x", interior=forge_interior, door_w=8, ceiling_m="minecraft:stone_bricks"))
    B.append(basin(isle, 410, 400, 550, 450, G + 5, 6, "minecraft:stone_bricks", "minecraft:sand"))
    B.append(farm(isle, 210, 460, 90, 48)); B.append(farm(isle, 640, 340 + 110 + 50, 90, 1)) if False else None
    cab = []
    for i, (g, wl, tr, rk, bd) in enumerate(CABINS):
        row, col = divmod(i, 4)
        x0 = 249 + col * 110
        z0 = 520 + row * 75
        lv = plot(isle, x0, z0, x0 + 22, z0 + 18, blend=8)
        cab.append((g, wl, tr, rk, bd, x0, z0, lv, row))

    def cabins():
        for (g, wl, tr, rk, bd, x0, z0, lv, row) in cab:
            Tc = dict(isle.T); Tc.update(wall=wl, trim=tr, roof=rk, bed=bd, ridge=f"minecraft:{rk}_slab[type=bottom,waterlogged=false]", floor="minecraft:oak_planks")
            isle.doors.append(house(isle.W, x0, z0, lv + 1, 23, 19, "north", Tc, isle.rng))
            sign(isle.W, x0 + 11, lv + 1, z0 - 6, ["CABIN %d" % (CABINS.index(next(c for c in CABINS if c[0] == g)) + 1), g.upper(), "", ""], rot=8)
    B.append(cabins)
    return B


def _bighouse_interior(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    cxm = (ix0 + ix1) // 2
    W.fill(cxm - 4, y0 + 1, iz0 + 2, cxm + 4, y0 + 1, iz0 + 4, "minecraft:blue_carpet")
    W.set(cxm, y0 + 1, iz0 + 3, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    for x in range(ix0 + 6, ix1 - 5, 14):
        bed(W, x, y0 + 1, iz1 - 3, "north", "blue")
        W.set(x + 2, y0 + 1, iz1 - 1, "minecraft:chest[facing=north,type=single,waterlogged=false]")


def _plan_harbor(isle):
    B = []
    # dry-dock basin for the Argo II
    bx0, bx1, bz0, bz1 = 350, 600, 640, 700
    lvl = plot(isle, bx0 - 10, bz0 - 10, bx1 + 10, bz1 + 40, blend=26)

    def argo():
        W = isle.W
        y = lvl
        # basin with rim
        W.fill(bx0 - 2, y - 12, bz0 - 2, bx1 + 2, y, bz1 + 2, "minecraft:stone_bricks")
        W.fill(bx0, y - 11, bz0, bx1, y - 11, bz1, "minecraft:stone_bricks")
        W.fill(bx0, y - 10, bz0, bx1, y - 1, bz1, "minecraft:water")
        # hull of the Argo II: solid planks below the waterline, hollow deck rooms above; bow to the east
        L0, L1 = bx0 + 30, bx1 - 30
        n = L1 - L0
        cz = (bz0 + bz1) // 2
        deck = y + 3
        for i in range(n + 1):
            t = i / n
            hw = int(round(9 * (math.sin(math.pi * min(t * 1.05, 1.0) ** 0.8) ** 0.6))) if t < 0.95 else 2
            hw = max(hw, 2)
            x = L0 + i
            keel = y - 7 + int(round(5 * (1 - math.sin(math.pi * t) ** 0.5)))
            W.fill(x, keel, cz - hw, x, deck, cz + hw, "minecraft:dark_oak_planks")
            W.fill(x, deck + 1, cz - hw, x, deck + 1, cz - hw, "minecraft:dark_oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]") if False else None
            W.fill(x, deck, cz - hw, x, deck, cz + hw, "minecraft:spruce_planks")
            W.fill(x, deck + 1, cz - hw, x, deck + 2, cz - hw, "minecraft:dark_oak_planks"); W.fill(x, deck + 1, cz + hw, x, deck + 2, cz + hw, "minecraft:dark_oak_planks")
            W.fill(x, deck + 1, cz - hw + 1, x, deck + 3, cz + hw - 1, 0)
        # bronze figurehead + masts with sails
        for mx, mh in ((L0 + n // 4, 40), (L0 + n // 2, 52), (L0 + 3 * n // 4, 40)):
            W.fill(mx, deck + 1, cz, mx, deck + mh, cz, "minecraft:stripped_dark_oak_log[axis=y]")
            for yy in range(deck + 10, deck + mh - 3, 14):
                W.fill(mx + 1, yy, cz - 12, mx + 1, yy + 10, cz + 12, "minecraft:red_wool")
                W.fill(mx, yy, cz - 12, mx, yy, cz + 12, "minecraft:dark_oak_log[axis=z]")
            W.set(mx, deck + mh + 1, cz, "minecraft:sea_lantern")
        for x in range(L0 + 6, L1 - 6, 12):
            W.set(x, deck + 3, cz - 7, lantern(False)) if W.a[deck + 2, cz - 7, x] else None
        # gangway from the rim to the deck
        for k in range(0, 4):
            W.fill(L0 + 40, y + k, bz0 - 3 - (3 - k), L0 + 43, y + k, bz0 - 3 - (3 - k), "minecraft:spruce_planks") if False else None
        W.fill(L0 + 40, deck, bz0 - 1, L0 + 42, deck, cz - 8, "minecraft:spruce_planks")
        W.fill(L0 + 40, y, bz0 - 1, L0 + 42, y, bz0 - 1, "minecraft:spruce_planks")
        sign(W, L0 + 41, y + 1, bz0 - 5, ["ARGO II", "the camp's flying ship", "", ""], rot=8)
    B.append(argo)
    # warehouses and the lighthouse
    for (wx, wz) in ((225, 420), (225, 490), (675, 420), (675, 490)):
        yw = plot(isle, wx, wz, wx + 80, wz + 50, blend=14)
        B.append((lambda yw=yw, wx=wx, wz=wz: hall(isle, wx, wz, wx + 80, wz + 50, yw, 16, "minecraft:spruce_planks", "minecraft:stripped_spruce_log[axis=y]", "minecraft:oak_planks", "spruce", along="x", door_w=8, ceiling_m="minecraft:spruce_planks")))
    B.append(tower(isle, 480, 380, 22, G + 6, 10, 12, "minecraft:white_concrete", "minecraft:smooth_quartz", "minecraft:sea_lantern", "quartz", ["LIGHTHOUSE", "Camp Half-Blood harbor", "", ""]))
    return B
