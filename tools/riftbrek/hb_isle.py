"""Build one floating Olympian isle:  python -m riftbrek.hb_isle <god> <outdir>"""
import os, sys, json, math
import numpy as np
from . import hb_lib as H
H.patch_sizes(H.ISLE)
from . import camp_pieces as _cp
_cp.PLOT_MARGIN = 12
from .camp_lib import *
from . import camp_lib as CL
from .camp_pieces import *
from .camp_temple import build_temple, SMALL
from .camp_build import PAL, THEME
from . import camp_build as CB
from .hb_lib import FloatIsle, DECK_Y, ORDER, NAME
from .hb_gods import plan_facilities
from . import build_common as C

DECK = DECK_Y
SIZE = H.ISLE


def landing_cells(side):
    c = SIZE // 2
    if side == "south":
        return [(x, z) for x in range(c - 9, c + 10) for z in range(SIZE - 40, SIZE)]
    if side == "north":
        return [(x, z) for x in range(c - 9, c + 10) for z in range(0, 40)]
    if side == "west":
        return [(x, z) for x in range(0, 40) for z in range(c - 9, c + 10)]
    return [(x, z) for x in range(SIZE - 40, SIZE) for z in range(c - 9, c + 10)]


def furnish_complex(isle, x0, z0, x1, z1, y0, fh, floors, god):
    W = isle.W
    fx0, fx1, fz0, fz1 = x0 + 10, x1 - 3, z0 + 3, z1 - 3
    for f in range(floors):
        yb = y0 + f * fh
        if f == 0:                                                  # OFFICE
            for x in range(fx0 + 1, fx1 - 1, 3):
                W.set(x, yb, fz0 + 1, "minecraft:lectern[facing=south,has_book=false,powered=false]"); W.set(x, yb, fz0 + 3, st("oak", "north"))
            W.fill(fx0, yb, fz1, fx1, yb + 3, fz1, "minecraft:bookshelf")
            W.set(fx0 + 1, yb, fz1 - 2, "minecraft:crafting_table")
        elif f == 1:                                                # STORAGE
            for x in range(fx0, fx1, 2):
                W.set(x, yb, fz0, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(x, yb, fz1, "minecraft:barrel[facing=up,open=false]")
                W.set(x, yb + 1, fz0, "minecraft:chest[facing=south,type=single,waterlogged=false]") if False else None
            W.set(fx0, yb, fz0 + 3, "minecraft:ender_chest[facing=south,waterlogged=false]")
        elif f == 2:                                                # LEADER SUITE
            bed(W, fx0 + 1, yb, fz0 + 1, "south", "purple")
            W.set(fx1 - 1, yb, fz0 + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]")
            for x in range(fx0 + 2, fx0 + 7):
                W.set(x, yb, fz1 - 1, st("quartz", "north"))
            W.set(fx0 + 4, yb, fz1 - 3, "minecraft:smooth_quartz"); W.set(fx1 - 1, yb, fz1 - 1, "minecraft:enchanting_table") if False else None
            W.set(fx1 - 1, yb, fz1 - 1, "minecraft:furnace[facing=north,lit=false]")
        else:                                                       # TERRACE ROOM
            W.fill(fx0, yb, fz0, fx0, yb + 1, fz1, "minecraft:bookshelf")


def build_isle(god, out):
    seed = 7000 + ORDER.index(god)
    T = dict(THEME[god]); T["stone"] = "minecraft:stone"
    isle = FloatIsle(god, seed, T)
    isle.shape(hill=4)
    P = dict(PAL[god]); P["Q"] = SMALL
    W = isle.W
    log = lambda m: print("  [%s] %s" % (god, m), flush=True)
    c = SIZE // 2
    # ---- plan (levels) ----
    TW, TD, tcx, tzc = 52, 96, c, 98
    Lt = isle.flatten(tcx - TW // 2 - 8, tzc - TD // 2 - 6, tcx + TW // 2 + 8, tzc + TD // 2 + 12, level=DECK, blend=20)
    isle.reserve(tcx - TW // 2 - 8, tzc - TD // 2 - 6, tcx + TW // 2 + 8, tzc + TD // 2 + 12)
    plaza = isle.flatten(c - 26, 160 - 22, c + 26, 160 + 22, level=DECK, blend=14); isle.reserve(c - 28, 138, c + 28, 184)
    builders = plan_facilities(isle, god)
    cx_t, cz_t, fl_n = 235, 200, 4
    cplx = tower(isle, cx_t, cz_t, 22, DECK + 1, fl_n, 10, "minecraft:quartz_bricks", "minecraft:smooth_quartz", "minecraft:smooth_quartz", "quartz",
                 ["LEADER COMPLEX", NAME[god], "1 office  2 storage", "3 suite"])
    mhx, mhz = 95, 95
    mh = isle.flatten(mhx - 8, mhz - 8, mhx + 8, mhz + 8, level=DECK, blend=10); isle.reserve(mhx - 10, mhz - 10, mhx + 10, mhz + 10)
    isle.clamp_slopes()
    isle.commit_terrain()
    log("floating terrain: %d land columns" % int(isle.land.sum()))
    # ---- roads (avenues through the plaza) ----
    isle.road([(12, 160), (SIZE - 13, 160)], width=9, mat=T["road"])
    isle.road([(c, 12), (c, SIZE - 13)], width=9, mat=T["road"])
    for t in range(24, SIZE - 20, 16):
        for xx, zz in ((t, 160 - 6), (t, 160 + 6), (c - 6, t), (c + 6, t)):
            if 0 <= xx < SIZE and 0 <= zz < SIZE and isle.land[zz, xx] and not isle.used[zz, xx]:
                y = int(isle.h[zz, xx]); W.fill(xx, y + 1, zz, xx, y + 3, zz, CL.wall("stone_brick")); W.set(xx, y + 4, zz, CL.lantern(False))
    # plaza ring + the god's emblem fountain
    for dx in range(-24, 25):
        for dz in range(-24, 25):
            r = math.hypot(dx, dz)
            if r <= 24 and isle.land[160 + dz, c + dx]:
                W.a[int(isle.h[160 + dz, c + dx]), 160 + dz, c + dx] = W.B("minecraft:smooth_quartz" if r > 7 else "minecraft:polished_diorite")
    yq = int(isle.h[160, c])
    for dx in range(-6, 7):
        for dz in range(-6, 7):
            r = math.hypot(dx, dz)
            if r <= 6:
                W.set(c + dx, yq, 160 + dz, "minecraft:quartz_bricks" if r > 4.5 else ("minecraft:water" if r < 4.5 else "minecraft:quartz_bricks"))
    W.fill(c - 6, yq, 160, c + 6, yq, 160, "minecraft:smooth_quartz") if False else None
    # fountain basin: floor under the water + rim ring (contained)
    for dx in range(-6, 7):
        for dz in range(-6, 7):
            r = math.hypot(dx, dz)
            if r <= 5.2:
                W.set(c + dx, yq - 1, 160 + dz, "minecraft:quartz_bricks"); W.set(c + dx, yq, 160 + dz, "minecraft:water")
            elif r <= 6.4:
                W.set(c + dx, yq, 160 + dz, "minecraft:quartz_bricks"); W.set(c + dx, yq + 1, 160 + dz, "minecraft:quartz_bricks")
    W.fill(c, yq - 1, 160, c, yq + 8, 160, "minecraft:quartz_pillar[axis=y]"); W.set(c, yq + 9, 160, "minecraft:sea_lantern")
    # ---- temple ----
    info = build_temple(isle, tcx, tzc, TW, TD, Lt, god, P)
    assert clear_box(W, *info["front_clear"]), "%s: something stands in front of the statue" % god
    log("temple + statue (clear nave %s)" % (info["front_clear"],))
    isle.sites["temple door"] = (tcx, info["fl"] + 1, info["door_z"] + 4)
    isle.sites["statue front"] = (tcx, info["fl"] + 1, info["statue_z"] + SMALL["fc0"] - 2)
    # ---- facilities + leader complex ----
    for b_ in builders:
        r_ = b_()
    top = cplx()
    isle.sites.pop("tower inside LEADER COMPLEX", None)
    x0c, z0c = cx_t - 11, cz_t - 11
    furnish_complex(isle, x0c, z0c, x0c + 21, z0c + 21, DECK + 2, 10, fl_n, god)
    log("leader complex (office, storage, suite) top y=%d" % top)
    # ---- maintenance access: a hut on the isle, stairs down through the rock to a service chamber under the plaza side ----
    y = mh
    hut = (mhx - 5, mhz - 5, mhx + 5, mhz + 5)
    W.fill(hut[0], y, hut[1], hut[2], y, hut[3], "minecraft:stone_bricks")
    for yy in range(y + 1, y + 5):
        W.fill(hut[0], yy, hut[1], hut[2], yy, hut[1], "minecraft:stone_bricks"); W.fill(hut[0], yy, hut[3], hut[2], yy, hut[3], "minecraft:stone_bricks")
        W.fill(hut[0], yy, hut[1], hut[0], yy, hut[3], "minecraft:stone_bricks"); W.fill(hut[2], yy, hut[1], hut[2], yy, hut[3], "minecraft:stone_bricks")
    W.fill(hut[0] + 1, y + 1, hut[1] + 1, hut[2] - 1, y + 4, hut[3] - 1, 0)
    W.fill(hut[0], y + 5, hut[1], hut[2], y + 5, hut[3], "minecraft:stone_bricks")
    W.set(mhx, y + 4, mhz, CL.lantern(True))
    W.fill(mhx + 5, y + 1, mhz, mhx + 5, y + 3, mhz, 0)                                  # door (east wall, opening to the avenue side)
    # stairs down: a 3 wide 3 high tunnel descending 1:1 toward +z from the hut floor
    sx0 = mhx - 1
    for k in range(0, 26):
        zz = mhz + 3 + k
        W.fill(sx0, y - k, zz, sx0 + 2, y - k + 3, zz, 0)                              # carve (3 wide, 4 high)
        W.fill(sx0, y - k - 1, zz, sx0 + 2, y - k - 1, zz, "minecraft:stone_bricks")
        for dxs in (0, 1, 2):
            W.set(sx0 + dxs, y - k, zz, st("stone_brick", "north"))
        if k % 5 == 0:
            W.set(sx0, y - k + 3, zz, "minecraft:sea_lantern")
    W.fill(mhx - 3, y + 1, mhz + 1, mhx + 3, y + 1, mhz + 1, 0)
    cy = y - 25
    cz0 = mhz + 3 + 26
    W.fill(sx0 - 6, cy - 1, cz0, sx0 + 8, cy - 1, cz0 + 12, "minecraft:stone_bricks")
    W.fill(sx0 - 6, cy, cz0, sx0 + 8, cy + 3, cz0 + 12, 0)
    for xx in range(sx0 - 5, sx0 + 8, 3):
        W.set(xx, cy, cz0 + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(xx, cy + 3, cz0 + 6, "minecraft:sea_lantern")
    W.set(sx0, cy, cz0 + 9, "minecraft:ladder[facing=south,waterlogged=false]") if False else None
    sign(W, mhx + 8, y + 1, mhz + 6, ["MAINTENANCE", "stairs to the service", "chamber below", ""], rot=4)
    isle.sites["maintenance hut"] = (mhx + 8, y + 1, mhz + 1)
    isle.sites["maintenance chamber"] = (sx0 + 1, cy, cz0 + 5)
    # ---- arrival platform on the hub side ----
    side = H.arrival_side(god)
    for (x, z) in landing_cells(side):
        W.a[DECK, z, x] = W.B("minecraft:smooth_quartz")
        W.a[DECK + 1:DECK + 6, z, x] = 0
    # open the parapet on the arrival side (clear 4 blocks either side of the avenue)
    zs, xs = np.nonzero(isle.rim)
    for z_, x_ in zip(zs, xs):
        near = (side in ("north", "south") and abs(x_ - c) <= 5 and (z_ < c if side == "north" else z_ > c)) or (side in ("east", "west") and abs(z_ - 160) <= 5 and (x_ > c if side == "east" else x_ < c))
        if near:
            y_ = int(isle.h[z_, x_]); W.a[y_ + 1:y_ + 3, z_, x_] = 0
    # a gate arch + sign on the platform
    if side in ("north", "south"):
        zz = 22 if side == "north" else SIZE - 23
        for dx in (-8, 8):
            W.fill(c + dx, DECK + 1, zz, c + dx, DECK + 12, zz, "minecraft:quartz_pillar[axis=y]")
        W.fill(c - 8, DECK + 13, zz, c + 8, DECK + 13, zz, "minecraft:smooth_quartz")
        sign(W, c + 2, DECK + 1, zz + (3 if side == "north" else -3), ["ISLE OF " + god.upper(), NAME[god], "arrival platform", "hub bridge"], rot=0 if side == "north" else 8)
        isle.sites["arrival platform"] = (c, DECK + 1, zz + (6 if side == "north" else -6))
    else:
        xx = 22 if side == "west" else SIZE - 23
        for dz in (-8, 8):
            W.fill(xx, DECK + 1, 160 + dz, xx, DECK + 12, 160 + dz, "minecraft:quartz_pillar[axis=y]")
        W.fill(xx, DECK + 13, 152, xx, DECK + 13, 168, "minecraft:smooth_quartz")
        sign(W, xx + (3 if side == "west" else -3), DECK + 1, 164, ["ISLE OF " + god.upper(), NAME[god], "arrival platform", "hub bridge"], rot=4 if side == "west" else 12)
        isle.sites["arrival platform"] = (xx + (6 if side == "west" else -6), DECK + 1, 160)
    edge_seed = {"north": (c, DECK + 1, 3), "south": (c, DECK + 1, SIZE - 4), "west": (3, DECK + 1, 160), "east": (SIZE - 4, DECK + 1, 160)}[side]
    isle.sites["causeway " + side] = edge_seed
    isle.sites["plaza"] = (c + 14, DECK + 1, 160)
    isle.sites["leader complex"] = (cx_t, DECK + 2, cz_t + 14)
    isle.sites["leader complex inside"] = (cx_t + 6, DECK + 2, cz_t + 4)
    # trees for green isles (kept off every building)
    n = isle.trees(30, [t for t in T["trees"] if t != "pine_x"], minr=40, hmax=9)
    log("%d trees; arrival %s" % (n, side))
    return isle


def save(isle, out, god):
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "RIFTBREK_ISLE_%s.litematic" % god.upper())
    bits, total = isle.W.save(path, "ISLE OF " + god.upper(), "RIFTBREK Design", "floating Olympian isle %s (%s)" % (god, NAME[god]), region_name="Isle of " + god.title())
    json.dump(dict(sites=isle.sites, doors=isle.doors), open(path.replace(".litematic", ".sites.json"), "w"))
    print("saved", path, "blocks", total, flush=True)


if __name__ == "__main__":
    god, out = sys.argv[1], sys.argv[2]
    save(build_isle(god, out), out, god)
