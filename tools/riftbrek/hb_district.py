"""THE HALF-BLOODS DISTRICT (768 x 384 x 768): Mount Olympus tower (15 aboveground floors F1-F15 + 5 underground levels B1-B5), the hub terrace at F9 with the twelve bridge gates,
Camp Half-Blood on the ground (gate, 12 cabins, training, capture-the-flag field, elytra launch tower).
Local frame: world origin (5296, 14016); local y = world y + 64; ground top block 140; floor Fk stands on y = 141 + 13 (k-1); level Bk floor block y = 140 - 10 k + 1.
usage: python -m riftbrek.hb_district <outdir>"""
import os, sys, json, math
import numpy as np
from . import hb_lib as H
H.patch_sizes(768)
from .camp_lib import *
from . import camp_lib as CL
from .camp_pieces import *
from . import camp_pieces as CP
from .camp_temple import seated_statue, column
from .camp_build import PAL, THEME
from .camp_special import CABINS, big_pine
from . import build_common as C
from . import hb_bridges as HB
from scipy import ndimage

CP.PLOT_MARGIN = -9999
GY = G + 1
FH = 13
TX0, TZ0, TX1, TZ1 = 288, 288, 479, 479          # tower footprint (192 x 192, adjusted from the proposed 320 x 320 - documented)
TT = 3                                             # wall thickness
IX0, IZ0, IX1, IZ1 = TX0 + TT, TZ0 + TT, TX1 - TT, TZ1 - TT
CX = 384
WELLS = {"A": (IX0 + 2, IZ1 - 14), "B": (IX1 - 6, IZ1 - 14), "C": (IX0 + 2, IZ0 + 3)}
GODS_BY_FLOOR = {14: ("zeus", "hera"), 13: ("poseidon", "demeter"), 12: ("athena", "apollo"), 11: ("artemis", "ares"), 10: ("hephaestus", "aphrodite"), 9: ("hermes", "dionysus")}
NAME = H.NAME
NAME_EXTRA = {"dionysus": "Festival Isle"}


def fy(k):                       # standing y of floor Fk
    return GY + (k - 1) * FH


def by(k):                       # standing y of underground level Bk
    return GY - 10 * k


class Dist(CL.Isle):
    def shape(self, **kw):
        n = 768
        z, x = np.mgrid[0:n, 0:n].astype(np.float32)
        self.r = np.hypot(x - 384, z - 384); self.edge = np.full((n, n), 1e6, dtype=np.float32)
        self.land = np.ones((n, n), bool)
        noise = ndimage.gaussian_filter(self.rng.standard_normal((n, n)).astype(np.float32), 40)
        noise = noise / np.abs(noise).max()
        hh = G + np.round(2.2 * noise * np.clip((self.r - 150) / 100.0, 0, 1)).astype(np.int32)
        self.h = np.maximum(hh, G).astype(np.int32)

    def commit_terrain(self):
        W = self.W; a = W.a
        h = self.h
        stone = W.B("minecraft:stone"); dirt = W.B("minecraft:dirt"); grass = W.B("minecraft:grass_block[snowy=false]"); bed = W.B("minecraft:deepslate")
        a[40:G - 4] = bed
        for y in range(G - 4, int(h.max()) + 1):
            m = h >= y
            a[y][m] = stone if y < G - 3 else dirt
        zs, xs = np.nonzero(np.ones_like(h, bool))
        a[h, zs.reshape(h.shape), xs.reshape(h.shape)] = grass


def build():
    isle = Dist("hb_district", 4242, dict(THEME["zeus"]))
    isle.shape()
    W = isle.W
    log = lambda m: print("  [district] %s" % m, flush=True)
    # ---- plan the ground: tower plot, cabins, CTF field -------------------------------------------------
    isle.flatten(TX0 - 60, TZ0 - 60, TX1 + 60, TZ1 + 60, level=G, blend=40)
    cabin_plots = []
    for i, c in enumerate(CABINS):
        row, col = divmod(i, 6)
        side = -1 if col < 3 else 1
        x0 = 384 + side * (40 + (col % 3) * 70) - (23 if side < 0 else 0)
        z0 = 70 + row * 90
        isle.flatten(x0, z0, x0 + 22, z0 + 18, level=G, blend=8)
        cabin_plots.append((c, x0, z0))
    isle.flatten(578, 336, 650, 460, level=G, blend=10); isle.flatten(680, 296, 725, 330, level=G, blend=8)
    isle.clamp_slopes(); isle.commit_terrain()
    log("terrain done")
    # ---- underground shell B5..B1 (5 levels of 10), top slab = the ground line --------------------------
    keep = C.BRK
    C.BRK = "minecraft:polished_blackstone_bricks"
    try:
        topb = C.shell(W, TX0, TZ0, TX1, TZ1, 5, 10, wall="minecraft:polished_blackstone_bricks", floor_b="minecraft:deepslate_tiles", roof="minecraft:deepslate_tiles", thick=TT, y0=GY - 50)
        C.stairwell(W, WELLS["C"][0], WELLS["C"][1], GY - 50, 6, 10, material="polished_blackstone_brick")
    finally:
        C.BRK = keep
    log("underground shell top y=%d" % topb)
    # ---- the tower: 15 floors ------------------------------------------------------------------------------
    C.BRK = "minecraft:white_concrete"
    try:
        top = C.shell(W, TX0, TZ0, TX1, TZ1, 15, FH, wall="minecraft:white_concrete", floor_b="minecraft:smooth_quartz", roof="minecraft:purple_concrete", thick=TT, y0=GY)
        for k in ("A", "B"):
            C.stairwell(W, WELLS[k][0], WELLS[k][1], GY, 15, FH, material="quartz")
    finally:
        C.BRK = keep
    log("tower top y=%d" % top)
    # purple/black/white trim bands, windows, lighting
    for f in range(15):
        yb = GY + f * FH
        W.fill(TX0, yb + FH - 2, TZ0, TX1, yb + FH - 2, TZ0, "minecraft:purple_concrete"); W.fill(TX0, yb + FH - 2, TZ1, TX1, yb + FH - 2, TZ1, "minecraft:purple_concrete")
        W.fill(TX0, yb + FH - 2, TZ0, TX0, yb + FH - 2, TZ1, "minecraft:purple_concrete"); W.fill(TX1, yb + FH - 2, TZ0, TX1, yb + FH - 2, TZ1, "minecraft:purple_concrete")
        for x in range(TX0 + 8, TX1 - 6, 8):
            for yy in range(yb + 4, yb + 9):
                W.set(x, yy, TZ0, "minecraft:purple_stained_glass_pane[east=false,north=false,south=false,waterlogged=false,west=false]") if False else None
                W.fill(x, yy, TZ0, x + 3, yy, TZ0 + TT - 1, "minecraft:purple_stained_glass"); W.fill(x, yy, TZ1 - TT + 1, x + 3, yy, TZ1, "minecraft:purple_stained_glass")
        for z in range(TZ0 + 8, TZ1 - 6, 8):
            for yy in range(yb + 4, yb + 9):
                W.fill(TX0, yy, z, TX0 + TT - 1, yy, z + 3, "minecraft:purple_stained_glass"); W.fill(TX1 - TT + 1, yy, z, TX1, yy, z + 3, "minecraft:purple_stained_glass")
        for x in range(IX0 + 8, IX1 - 6, 12):
            for z in range(IZ0 + 8, IZ1 - 6, 12):
                if not any(w[0] - 2 <= x <= w[0] + 8 and w[1] - 2 <= z <= w[1] + 14 for w in WELLS.values()):
                    W.set(x, yb + FH - 2, z, "minecraft:sea_lantern")
    # entrance on the north side (F1) - 14 wide, 8 high, no door tiers needed (public) + sign
    for y in range(GY, GY + 8):
        W.fill(CX - 7, y, TZ0, CX + 7, y, TZ0 + TT - 1, 0)
    sign(W, CX + 9, GY, TZ0 - 3, ["MOUNT OLYMPUS", "Half-Bloods district", "stairs inside", ""], rot=8)
    # ---- floors --------------------------------------------------------------------------------------------
    sites = {}
    f1(isle, sites); f2(isle, sites); f3(isle, sites); f4(isle, sites); f5(isle, sites); f6(isle, sites); f7(isle, sites); f8(isle, sites)
    for k, pair in GODS_BY_FLOOR.items():
        god_floor(isle, k, pair, sites)
    f15(isle, sites)
    log("15 floors furnished")
    # ---- underground levels ----------------------------------------------------------------------------------
    b1_maze(isle, sites); b2_storage(isle, sites); b3_hades(isle, sites); b4_rail(isle, sites); b5_vaults(isle, sites)
    log("5 underground levels")
    from . import hb_gaps as GP
    GP.secret_study(W, fy(3)); GP.bookshelf_door(W, fy(3)); GP.lamp_circuit(W, fy(3))
    GP.quest_board(W, fy(6), sites); GP.b2_core(W, by(2), sites); GP.b4_stub(W, by(4), CX, CX, sites)
    log("gap closers: hidden door, lamp row, quest board, B2 chute + kit pad, B4 east stub")
    # ---- hub terrace at F9 and the bridge gates ---------------------------------------------------------------
    hub(isle, sites)
    cells, piers = HB.bridge_cells()
    HB.draw(W, H.DIST["x"], H.DIST["z"], cells, piers)
    log("hub terrace + bridges")
    # ---- camp on the ground --------------------------------------------------------------------------------------
    camp(isle, cabin_plots, sites)
    # approach avenue from the north edge to the entrance
    isle.road([(CX, 0), (CX, TZ0 - 1)], width=15, mat="minecraft:stone_bricks")
    isle.sites.update(sites)
    isle.sites["causeway north"] = (CX, GY, 3)
    isle.sites["entrance"] = (CX, GY, TZ0 + 6)
    return isle


# =========================================================================================== floors
def free_rect(x, z, w, d):
    """True if the rectangle does not touch a stairwell footprint"""
    for (wx, wz) in WELLS.values():
        if x <= wx + 7 and x + w >= wx - 2 and z <= wz + 14 and z + d >= wz - 2:
            return False
    return True


def room(W, x, y, z, w, d, h, wall_m, floor_m, door="south", lamp=True):
    """walled room (interior w x d, wall 1 thick), floor at y-1 already placed; door opening 3 wide 3 high (both halves are air - an opening, not a door)"""
    W.fill(x - 1, y, z - 1, x + w, y + h - 1, z - 1, wall_m); W.fill(x - 1, y, z + d, x + w, y + h - 1, z + d, wall_m)
    W.fill(x - 1, y, z - 1, x - 1, y + h - 1, z + d, wall_m); W.fill(x + w, y, z - 1, x + w, y + h - 1, z + d, wall_m)
    W.fill(x, y, z, x + w - 1, y + h - 1, z + d - 1, 0)
    W.fill(x - 1, y + h, z - 1, x + w, y + h, z + d, wall_m)
    if lamp:
        W.set(x + w // 2, y + h - 1, z + d // 2, "minecraft:sea_lantern")
    if door == "south":
        W.fill(x + w // 2 - 1, y, z + d, x + w // 2 + 1, y + 2, z + d, 0)
    elif door == "north":
        W.fill(x + w // 2 - 1, y, z - 1, x + w // 2 + 1, y + 2, z - 1, 0)


def cabin_room(W, x, y, z, color, door="south"):
    room(W, x, y, z, 14, 9, 6, "minecraft:white_concrete", "", door=door)
    bed(W, x + 1, y, z + (1 if door == "south" else 6), "south" if door == "south" else "north", color)
    W.set(x + 12, y, z + (1 if door == "south" else 7), "minecraft:chest[facing=%s,type=single,waterlogged=false]" % ("south" if door == "south" else "north"))
    W.set(x + 7, y, z + (1 if door == "south" else 7), "minecraft:crafting_table")


def f1(isle, S):
    """F1 Camp entrance and training: entrance hall, archery targets, practice yard with hay dummies, sign posts"""
    W = isle.W; y = fy(1)
    for x in range(IX0 + 20, IX1 - 20, 10):
        W.fill(x, y, IZ0 + 20, x, y + 1, IZ0 + 20, "minecraft:hay_block")
        W.set(x, y + 2, IZ0 + 20, "minecraft:carved_pumpkin[facing=south]")                 # training dummy (hay + pumpkin head)
    for x in range(IX0 + 20, IX1 - 20, 12):
        W.set(x, y + 1, IZ0 + 50, "minecraft:target")
        W.fill(x, y, IZ0 + 50, x, y, IZ0 + 50, "minecraft:hay_block") if False else None
    W.fill(IX0 + 18, y, IZ0 + 48, IX1 - 18, y, IZ0 + 48, "minecraft:oak_planks")
    sign(W, CX, y, IZ0 + 14, ["CAMP HALF-BLOOD", "training grounds", "archery & sword dummies", ""], rot=0)
    S["F1 training"] = (CX, y, IZ0 + 24)
    S["F1 stair A"] = (WELLS["A"][0] + 1, y, WELLS["A"][1] - 2)


def f2(isle, S):
    """F2 Dining pavilion and campfire amphitheater"""
    W = isle.W; y = fy(2)
    for x in range(IX0 + 14, IX1 - 60, 12):                    # long tables with benches on the west two thirds
        for z in range(IZ0 + 20, IZ0 + 120, 20):
            W.fill(x, y, z, x + 8, y, z, "minecraft:spruce_planks"); W.fill(x, y, z - 1, x + 8, y, z - 1, st("oak", "south")); W.fill(x, y, z + 1, x + 8, y, z + 1, st("oak", "north"))
    cx, cz = IX1 - 50, IZ0 + 60                                # amphitheater: stepped rings around the campfire (each ring 1 higher, 2 wide)
    for dz in range(-36, 37):
        for dx in range(-36, 37):
            r = math.hypot(dx, dz)
            if 6 < r <= 36 and cz + dz > IZ0 and cx + dx < IX1:
                if abs(dz) <= 1 and dx > 0:                                       # the aisle (a trench at floor level) towards the east side
                    continue
                hgt = int((r - 6) // 4)
                W.fill(cx + dx, y, cz + dz, cx + dx, y + hgt, cz + dz, "minecraft:stone_bricks" if hgt % 2 else "minecraft:mossy_stone_bricks")
    W.fill(cx - 2, y, cz - 2, cx + 2, y, cz + 2, "minecraft:stone_bricks")
    W.set(cx, y + 1, cz, "minecraft:campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]")
    S["F2 pavilion"] = (IX0 + 20, y, IZ0 + 24)
    S["F2 amphitheater"] = (cx + 34, y + 8, cz + 3)


def f3(isle, S):
    """F3 Big House: reception, library, infirmary, meeting room, offices"""
    W = isle.W; y = fy(3)
    room(W, 330, y, 330, 60, 40, 8, "minecraft:white_concrete", "", door="south")
    W.fill(332, y, 332, 388, y, 332, "minecraft:bookshelf"); W.fill(332, y + 1, 332, 388, y + 3, 332, "minecraft:bookshelf")
    for x in range(336, 384, 8):
        W.set(x, y, 350, "minecraft:lectern[facing=south,has_book=false,powered=false]"); W.set(x, y, 352, st("oak", "north"))
    room(W, 400, y, 330, 40, 30, 8, "minecraft:white_concrete", "", door="south")
    for x in range(404, 436, 6):
        bed(W, x, y, 333, "south", "white"); bed(W, x, y, 355, "north", "white")
    S["F3 big house"] = (360, y, 372)
    S["F3 infirmary"] = (420, y, 365)


def f4(isle, S):
    """F4 additional cabins and commons"""
    W = isle.W; y = fy(4)
    cols = ["red", "orange", "yellow", "lime", "cyan", "blue", "purple", "pink"]
    for i in range(8):
        x = 300 + (i % 4) * 44
        cabin_room(W, x, y, 300 if i < 4 else 440, cols[i], "south" if i < 4 else "north") if free_rect(x, 300 if i < 4 else 440, 14, 9) else None
    for x in range(320, 450, 14):                                     # commons: benches round a central table
        W.set(x, y, 375, st("oak", "south")); W.set(x, y, 381, st("oak", "north"))
    W.fill(320, y, 377, 446, y, 379, "minecraft:spruce_planks")
    S["F4 commons"] = (CX, y, 390)


def f5(isle, S):
    """F5 demigod cabins (12)"""
    W = isle.W; y = fy(5)
    cols = ["light_blue", "purple", "cyan", "green", "gray", "yellow", "lime", "red", "orange", "pink", "white", "magenta"]
    for i in range(12):
        x = 297 + (i % 6) * 28
        z = 300 if i < 6 else 440
        if free_rect(x, z, 14, 9):
            cabin_room(W, x, y, z, cols[i], "south" if i < 6 else "north")
            sign(W, x + 7, y, z + (11 if i < 6 else -3), ["CABIN %d" % (i + 1), CABINS[i][0].upper(), "", ""], rot=0 if i < 6 else 8)
    S["F5 cabins"] = (CX, y, 390)


def f6(isle, S):
    """F6 Equipment vault and quest rewards"""
    W = isle.W; y = fy(6)
    room(W, 320, y, 320, 128, 60, 8, "minecraft:purple_concrete", "", door="south")
    for x in range(324, 444, 6):
        W.set(x, y, 322, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(x + 1, y, 322, "minecraft:chest[facing=south,type=single,waterlogged=false]")
        W.set(x, y, 374, "minecraft:barrel[facing=up,open=false]")
    room(W, 330, y, 420, 40, 24, 8, "minecraft:purple_concrete", "", door="north")                       # quest reward room (pedestals)
    for x in range(334, 366, 6):
        W.fill(x, y, 428, x + 1, y, 429, "minecraft:gold_block"); W.set(x, y + 1, 428, "minecraft:enchanting_table") if False else None
    S["F6 vault"] = (CX, y, 390)


def f7(isle, S):
    """F7 Celestial gardens: indoor garden under purple skylights; ponds are walled"""
    W = isle.W; y = fy(7)
    W.fill(IX0 + 1, y - 1, IZ0 + 1, IX1 - 1, y - 1, IZ1 - 1, "minecraft:grass_block[snowy=false]") if False else None
    rng = isle.rng
    for x in range(IX0 + 6, IX1 - 6, 3):
        for z in range(IZ0 + 6, IZ1 - 6, 3):
            if not free_rect(x - 2, z - 2, 4, 4) or (abs(x - CX) < 8) or (abs(z - CX) < 8):
                continue
            if rng.random() < 0.35:
                W.set(x, y - 1, z, "minecraft:grass_block[snowy=false]")
                W.set(x, y, z, "minecraft:%s" % ["poppy", "dandelion", "allium", "azure_bluet", "cornflower", "oxeye_daisy"][int(rng.integers(6))])
    for (px, pz) in ((330, 330), (440, 330), (330, 440), (440, 440)):
        W.fill(px - 1, y - 2, pz - 1, px + 10, y - 2, pz + 10, "minecraft:stone_bricks"); W.fill(px, y - 1, pz, px + 9, y - 1, pz + 9, "minecraft:water")
        W.fill(px - 1, y - 1, pz - 1, px + 10, y - 1, pz - 1, "minecraft:stone_bricks"); W.fill(px - 1, y - 1, pz + 10, px + 10, y - 1, pz + 10, "minecraft:stone_bricks")
        W.fill(px - 1, y - 1, pz - 1, px - 1, y - 1, pz + 10, "minecraft:stone_bricks"); W.fill(px + 10, y - 1, pz - 1, px + 10, y - 1, pz + 10, "minecraft:stone_bricks")
    for (tx, tz) in ((310, 310), (460, 310), (310, 460), (460, 460)):
        if free_rect(tx - 2, tz - 2, 5, 5):
            W.set(tx, y - 1, tz, "minecraft:grass_block[snowy=false]"); CL.tree(W, tx, y, tz, "cherry", 7)
    S["F7 gardens"] = (CX, y, 400)


def f8(isle, S):
    """F8 Hestia temple and hearth: round hearth, kitchen, communal sanctuary"""
    W = isle.W; y = fy(8)
    cx, cz = CX, 380
    for r in range(8, 22):
        for a_ in range(0, 360, 2):
            x = int(cx + math.cos(math.radians(a_)) * r); zz = int(cz + math.sin(math.radians(a_)) * r)
            W.set(x, y - 1, zz, "minecraft:bricks" if r < 16 else "minecraft:polished_diorite")
    W.fill(cx - 3, y - 1, cz - 3, cx + 3, y - 1, cz + 3, "minecraft:bricks"); W.fill(cx - 2, y, cz - 2, cx + 2, y, cz + 2, "minecraft:bricks")
    W.fill(cx - 1, y + 1, cz - 1, cx + 1, y + 1, cz + 1, "minecraft:netherrack")
    W.fill(cx - 1, y + 2, cz - 1, cx + 1, y + 2, cz + 1, "minecraft:fire[age=0,east=false,north=false,south=false,up=false,west=false]")
    for k in range(10):                                                       # communal benches round the hearth
        th = math.radians(36 * k)
        W.set(int(cx + math.cos(th) * 12), y, int(cz + math.sin(th) * 12), st("oak", "south"))
    for x in range(310, 360, 5):
        W.set(x, y, 320, "minecraft:smoker[facing=south,lit=false]"); W.set(x + 1, y, 320, "minecraft:furnace[facing=south,lit=false]"); W.set(x + 2, y, 320, "minecraft:barrel[facing=up,open=false]")
    sign(W, cx, y, cz - 26, ["HESTIA", "temple of the hearth", "honorary - not an isle", ""], rot=0)
    S["F8 hearth"] = (cx + 14, y, cz)


def god_floor(isle, k, pair, S):
    """two temples + two private suites + offices (F9..F14); left half = first god, right half = second"""
    W = isle.W; y = fy(k)
    for side, god in enumerate(pair):
        x0 = IX0 + 6 + side * 96
        P = dict(PAL[god])
        # temple chamber 84 x 52
        room(W, x0, y, IZ0 + 12, 84, 52, FH - 3, "minecraft:white_concrete", "", door="south", lamp=False)
        for x in range(x0 + 6, x0 + 80, 10):
            W.set(x, y + FH - 4, IZ0 + 14, "minecraft:sea_lantern")
        for xo in (-26, 26):
            for z in range(IZ0 + 34, IZ0 + 58, 12):
                column(W, x0 + 42 + xo, y, y + FH - 4, z, P["col"], P["base"], P["cap"], 3)
        W.fill(x0 + 22, y, IZ0 + 13, x0 + 62, y, IZ0 + 16, P["steps"])
        seated_statue(W, x0 + 42, y + 1, IZ0 + 17, god, P, 0.2)
        W.set(x0 + 42, y, IZ0 + 46, "minecraft:campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]")
        sign(W, x0 + 30, y, IZ0 + 60, ["TEMPLE OF " + god.upper(), NAME[god], "isle: bridge from the F9 hub", ""], rot=0) if False else sign(W, x0 + 30, y, IZ0 + 66, ["TEMPLE OF " + god.upper(), NAME[god], "isle bridge: F9 hub", ""], rot=0)
        # private suite 40 x 28 + office 28 x 20
        room(W, x0 + 4, y, IZ0 + 84, 40, 28, 7, "minecraft:white_concrete", "", door="north")
        bed(W, x0 + 6, y, IZ0 + 86, "south", "purple"); W.set(x0 + 40, y, IZ0 + 86, "minecraft:chest[facing=south,type=single,waterlogged=false]")
        for xx in range(x0 + 10, x0 + 18):
            W.set(xx, y, IZ0 + 108, st("quartz", "north"))
        room(W, x0 + 52, y, IZ0 + 84, 28, 20, 7, "minecraft:white_concrete", "", door="north")
        W.set(x0 + 56, y, IZ0 + 90, "minecraft:lectern[facing=south,has_book=false,powered=false]"); W.set(x0 + 56, y, IZ0 + 92, st("oak", "north"))
        W.fill(x0 + 54, y, IZ0 + 85, x0 + 76, y + 2, IZ0 + 85, "minecraft:bookshelf") if False else None
        isle_site = (x0 + 42, y, IZ0 + 14 + 40)
        S["F%d %s temple front" % (k, god)] = (x0 + 42, y, IZ0 + 36)
        S["F%d %s suite" % (k, god)] = (x0 + 24, y, IZ0 + 100)
    if k == 9:
        pass


def f15(isle, S):
    """F15 Council of Olympus: 12 thrones + the royal guest throne on an arc facing a clear floor; nothing stands in front of any throne"""
    W = isle.W; y = fy(15)
    cx, cz = CX, 395
    for xx in range(IX0 + 1, IX1):
        for zz in range(IZ0 + 1, IZ1):
            if free_rect(xx, zz, 0, 0):                      # never close the stairwell holes in the slab
                W.set(xx, y - 1, zz, "minecraft:smooth_quartz")
    for r in range(0, 56):                                                      # inlaid floor emblem (purple star ring), clear of furniture
        for a_ in range(0, 360, 1):
            if r in (54, 55) or (r < 6):
                W.set(int(cx + math.cos(math.radians(a_)) * r), y - 1, int(cz + math.sin(math.radians(a_)) * r), "minecraft:purple_concrete")
    thrones = []
    for i in range(13):
        ang = math.radians(215 + 110 * i / 12.0)                                         # 180..360 degrees = the north half circle; i = 6 is the royal guest throne at the top
        tx = int(round(cx + math.cos(ang) * 68)); tz = int(round(cz + math.sin(ang) * 68))
        thrones.append((tx, tz, i == 6))
    god_order = ["zeus", "hera", "poseidon", "demeter", "athena", "apollo", None, "artemis", "ares", "hephaestus", "aphrodite", "hermes", "dionysus"]
    for (tx, tz, royal), god in zip(thrones, god_order):
        w = 9 if royal else 7
        col = "minecraft:gold_block" if royal else "minecraft:purple_concrete"
        W.fill(tx - w // 2, y, tz - 1, tx + w // 2, y, tz + 1, "minecraft:quartz_block")                          # dais
        W.fill(tx - w // 2, y + 1, tz - 3, tx + w // 2, y + 6, tz - 1, col) if False else None
        W.fill(tx - 2, y, tz - 2, tx + 2, y + 6, tz - 2, col)                                                   # throne back
        W.fill(tx - 3, y, tz - 1, tx - 3, y + 2, tz + 1, col); W.fill(tx + 3, y, tz - 1, tx + 3, y + 2, tz + 1, col)  # arms
        W.fill(tx - 1, y, tz, tx + 1, y, tz, st("quartz", "north"))                                              # seat: stairs whose tall side is the throne back (north)
        W.set(tx, y + 7, tz - 2, "minecraft:sea_lantern")
        label = "ROYAL GUEST" if royal else god.upper()
        sign(W, tx, y + 1, tz + 3, [label, "throne", "", ""], rot=0) if False else None
        W.set(tx, y, tz + 2, "minecraft:oak_wall_sign[facing=south,waterlogged=false]") if False else None
    for (tx, tz, royal), god in zip(thrones, god_order):
        label = "ROYAL GUEST" if royal else god.upper()
        sign(W, tx + 4, y, tz + 4, [label, "throne seat", "", ""], rot=0)
    # clear check: a 100 x 55 area in front of the arc is air
    ok = bool((W.a[y:y + 9, cz - 40:cz + 50, cx - 40:cx + 40][:, :, :] == 0).all())
    S["F15 council floor"] = (cx, y, cz + 20)
    S["F15 royal throne front"] = (cx, y, cz - 62)
    S["F15 stairs A"] = (WELLS["A"][0] + 1, y, WELLS["A"][1] - 2)


# =========================================================================================== underground
def b_level_floor(isle, k, wallm="minecraft:polished_blackstone_bricks"):
    W = isle.W; y = by(k)
    return y


def b1_maze(isle, S):
    """B1 Labyrinth and puzzles: a perfect maze (3 wide corridors) with a puzzle chamber at the centre"""
    W = isle.W; y = by(1); rng = isle.rng
    n = 26                                                                 # cells of 6 blocks (3 corridor + 3 wall)
    x0, z0 = IX0 + 8, IZ0 + 20
    seen = np.zeros((n, n), bool); stack = [(0, 0)]; seen[0, 0] = True
    W.fill(x0, y, z0, x0 + n * 6, y + 5, z0 + n * 6, "minecraft:blackstone")
    def carve(cx_, cz_):
        W.fill(x0 + cx_ * 6 + 1, y, z0 + cz_ * 6 + 1, x0 + cx_ * 6 + 3, y + 3, z0 + cz_ * 6 + 3, 0)
    carve(0, 0)
    while stack:
        cx_, cz_ = stack[-1]
        nb = [(cx_ + dx, cz_ + dz, dx, dz) for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)) if 0 <= cx_ + dx < n and 0 <= cz_ + dz < n and not seen[cz_ + dz, cx_ + dx]]
        if not nb:
            stack.pop(); continue
        nx, nz, dx, dz = nb[int(rng.integers(len(nb)))]
        seen[nz, nx] = True
        carve(nx, nz)
        W.fill(x0 + min(cx_, nx) * 6 + (4 if dx else 1), y, z0 + min(cz_, nz) * 6 + (1 if dx else 4), x0 + min(cx_, nx) * 6 + (6 if dx else 3), y + 3, z0 + min(cz_, nz) * 6 + (3 if dx else 6), 0) if False else None
        # open the wall block between the two cells
        if dx:
            xa = x0 + (cx_ * 6 + 4 if dx > 0 else nx * 6 + 4)
            W.fill(xa, y, z0 + cz_ * 6 + 1, xa + 2, y + 3, z0 + cz_ * 6 + 3, 0)
        else:
            za = z0 + (cz_ * 6 + 4 if dz > 0 else nz * 6 + 4)
            W.fill(x0 + cx_ * 6 + 1, y, za, x0 + cx_ * 6 + 3, y + 3, za + 2, 0)
        stack.append((nx, nz))
    for cz_ in range(0, n, 3):
        for cx_ in range(0, n, 3):
            W.set(x0 + cx_ * 6 + 2, y + 3, z0 + cz_ * 6 + 2, "minecraft:sea_lantern")
    sign(W, x0 + 2, y, z0 - 2, ["LABYRINTH", "B1 - find the centre", "puzzle: the 4 plates", ""], rot=8)
    S["B1 labyrinth start"] = (x0 + 2, y, z0 + 2)
    # exit to the stairwell C: the NW corner of the footprint is the well; open a corridor from the maze start to it
    wx, wz = WELLS["C"]
    W.fill(wx, y, IZ0 + 1, x0 + 3, y + 3, IZ0 + 3, 0); W.fill(x0 + 1, y, IZ0 + 1, x0 + 3, y + 3, z0 + 3, 0)
    W.fill(wx + 6, y, z0 - 8, x0 + 3, y + 3, z0 + 3, 0) if False else None
    W.fill(wx + 1, y, wz - 1, x0 + 3, y + 3, wz + 1, 0) if False else None


def b2_storage(isle, S):
    W = isle.W; y = by(2)
    for x in range(IX0 + 14, IX1 - 14, 4):
        for z in range(IZ0 + 30, IZ1 - 40, 6):
            W.set(x, y, z, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(x, y + 1, z, "minecraft:chest[facing=south,type=single,waterlogged=false]") if False else None
        W.fill(x, y, IZ0 + 30 + 3, x, y, IZ1 - 40 + 3, "minecraft:hopper[facing=south,enabled=true]") if False else None
    for z in range(IZ0 + 30, IZ1 - 40, 6):
        W.fill(IX0 + 14, y, z + 1, IX1 - 14, y, z + 1, "minecraft:stone_bricks") if False else None
    sign(W, CX, y, IZ0 + 12, ["B2 - STORAGE & KITS", "chest bank (model, untested)", "", ""], rot=0)
    S["B2 storage"] = (CX, y, IZ0 + 16)


def b3_hades(isle, S):
    """B3 Hades temple and Underworld palace: obsidian throne hall, river of lava held in an obsidian channel, soul-fire braziers"""
    W = isle.W; y = by(3)
    x0, z0 = CX - 40, IZ0 + 30
    W.fill(x0, y, z0, x0 + 80, y + 7, z0 + 90, 0)
    W.fill(x0, y - 1, z0, x0 + 80, y - 1, z0 + 90, "minecraft:polished_blackstone")
    for yy in range(y, y + 8):
        W.fill(x0 - 1, yy, z0 - 1, x0 + 81, yy, z0 - 1, "minecraft:obsidian"); W.fill(x0 - 1, yy, z0 + 91, x0 + 81, yy, z0 + 91, "minecraft:obsidian")
        W.fill(x0 - 1, yy, z0 - 1, x0 - 1, yy, z0 + 91, "minecraft:obsidian"); W.fill(x0 + 81, yy, z0 - 1, x0 + 81, yy, z0 + 91, "minecraft:obsidian")
    W.fill(x0 - 1, y + 8, z0 - 1, x0 + 81, y + 8, z0 + 91, "minecraft:obsidian")
    W.fill(x0 + 38, y - 1, z0 + 20, x0 + 42, y - 1, z0 + 90, "minecraft:obsidian"); W.fill(x0 + 39, y - 1, z0 + 20, x0 + 41, y - 1, z0 + 90, "minecraft:lava")      # a lava river (1 deep, lined, bridged)
    W.fill(x0 + 36, y - 2, z0 + 20, x0 + 44, y - 2, z0 + 90, "minecraft:obsidian")
    for z in range(z0 + 30, z0 + 88, 20):
        W.fill(x0 + 37, y - 1, z, x0 + 43, y - 1, z + 3, "minecraft:polished_blackstone_bricks")                                  # bridges over the river
    W.fill(x0 + 20, y, z0 + 2, x0 + 60, y + 3, z0 + 12, "minecraft:blackstone")
    W.fill(x0 + 37, y + 4, z0 + 3, x0 + 43, y + 9, z0 + 5, "minecraft:obsidian") if False else None
    for dx in (-2, 0, 2):
        W.fill(x0 + 40 + dx - 1, y + 4, z0 + 4, x0 + 40 + dx + 1, y + 4, z0 + 6, "minecraft:obsidian")
    W.fill(x0 + 38, y + 4, z0 + 4, x0 + 42, y + 12, z0 + 4, "minecraft:crying_obsidian") if False else None
    W.set(x0 + 40, y + 4, z0 + 5, st("polished_blackstone_brick", "south"))
    for x in range(x0 + 6, x0 + 76, 10):
        W.set(x, y, z0 + 15, "minecraft:soul_campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]")
        W.set(x, y + 7, z0 + 30, "minecraft:soul_lantern[hanging=true,waterlogged=false]") if False else None
    W.fill(x0 + 36, y, z0 + 91, x0 + 44, y + 5, z0 + 91, 0)                                                    # the entrance (south wall)
    sign(W, x0 + 30, y, z0 + 88, ["TEMPLE OF HADES", "honorary - underworld", "", ""], rot=8)
    S["B3 hades"] = (x0 + 30, y, z0 + 80)


def b4_rail(isle, S):
    """B4 Rail and ice transport: a powered-rail loop and a blue-ice boat lane (3 wide, slab-roofed) sharing a station"""
    W = isle.W; y = by(4)
    x0, x1, z0, z1 = IX0 + 12, IX1 - 12, IZ0 + 40, IZ1 - 40
    W.fill(x0 - 2, y, z0 - 2, x1 + 2, y + 5, z1 + 2, 0) if False else None
    for x in range(x0, x1 + 1):
        for z in (z0, z1):
            W.set(x, y - 1, z, "minecraft:redstone_block" if x % 3 == 0 else "minecraft:stone_bricks")
            W.set(x, y, z, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if x % 3 == 0 else "minecraft:rail[shape=east_west,waterlogged=false]")
    for z in range(z0 + 1, z1):
        for x in (x0, x1):
            W.set(x, y - 1, z, "minecraft:redstone_block" if z % 3 == 0 else "minecraft:stone_bricks")
            W.set(x, y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]" if z % 3 == 0 else "minecraft:rail[shape=north_south,waterlogged=false]")
    for (xx, zz, sh) in ((x0, z0, "south_east"), (x1, z0, "south_west"), (x0, z1, "north_east"), (x1, z1, "north_west")):
        W.set(xx, y - 1, zz, "minecraft:stone_bricks"); W.set(xx, y, zz, f"minecraft:rail[shape={sh},waterlogged=false]")
    for z in range(z0 + 6, z1 - 5):                                         # ice lane inside the loop
        for x in range(CX - 1, CX + 2):
            W.set(x, y - 1, z, "minecraft:blue_ice")
    sign(W, CX + 4, y, z0 + 8, ["B4 RAIL & ICE", "rail loop + ice lane", "", ""], rot=0)
    S["B4 station"] = (x0 + 4, y, z0 + 1)


def b5_vaults(isle, S):
    W = isle.W; y = by(5)
    for i in range(6):
        x = IX0 + 20 + i * 28
        room(W, x, y, IZ0 + 30, 20, 16, 5, "minecraft:polished_blackstone_bricks", "", door="south")
        for xx in range(x + 2, x + 18, 3):
            W.set(xx, y, IZ0 + 32, "minecraft:chest[facing=south,type=single,waterlogged=false]")
        W.fill(x + 8, y, IZ0 + 30 + 16, x + 11, y + 2, IZ0 + 30 + 16, "minecraft:iron_bars[east=false,north=false,south=false,waterlogged=false,west=false]")
    W.fill(IX0 + 14, y, IZ0 + 60, IX1 - 14, y + 3, IZ0 + 66, 0)
    sign(W, CX, y, IZ0 + 62, ["B5 VAULTS", "maintenance corridor", "", ""], rot=0)
    S["B5 corridor"] = (CX, y, IZ0 + 63)


# =========================================================================================== hub + camp
def hub(isle, S):
    """the terrace ring around the tower at F9 (deck block y 244, 60 wide), 12 labelled gates, doors into F9 on all four sides"""
    W = isle.W
    yd = H.DECK_Y
    c = CX
    for x in range(c - 156, c + 157):
        for z in range(c - 156, c + 157):
            if TX0 <= x <= TX1 and TZ0 <= z <= TZ1:
                continue
            W.a[yd, z, x] = W.B("minecraft:smooth_quartz" if (x + z) % 16 else "minecraft:purple_concrete")
    for x in range(c - 156, c + 157):
        for z in (c - 156, c + 156):
            W.a[yd + 1, z, x] = W.B(CL.wall("quartz"))
            if x % 12 == 0:
                W.a[yd + 2, z, x] = W.B(CL.lantern(False))
    for z in range(c - 156, c + 157):
        for x in (c - 156, c + 156):
            W.a[yd + 1, z, x] = W.B(CL.wall("quartz"))
            if z % 12 == 0:
                W.a[yd + 2, z, x] = W.B(CL.lantern(False))
    for x in range(c - 150, c + 151, 24):                                    # pillars to the ground
        for z in (c - 150, c + 150):
            W.fill(x - 1, GY, z - 1, x + 1, yd - 1, z + 1, "minecraft:stone_bricks")
    for z in range(c - 150, c + 151, 24):
        for x in (c - 150, c + 150):
            W.fill(x - 1, GY, z - 1, x + 1, yd - 1, z + 1, "minecraft:stone_bricks")
    # staircase from the ground to the terrace: the F9 level is reached from inside the tower; also outside stairs on the north side for convenience
    for k in range(0, yd - G):
        W.fill(c + 40, G + 1 + k, c - 157 - (yd - G - k) , c + 47, G + 1 + k, c - 157 - (yd - G - k), st("quartz", "south")) if False else None
    # doors from the tower into the terrace at F9 (4 sides, 14 wide, 7 high, opening through the 3 thick wall)
    y9 = fy(9)
    for y in range(y9, y9 + 7):
        W.fill(CX - 7, y, TZ0, CX + 7, y, TZ0 + TT - 1, 0); W.fill(CX - 7, y, TZ1 - TT + 1, CX + 7, y, TZ1, 0)
        W.fill(TX0, y, CX - 7, TX0 + TT - 1, y, CX + 7, 0); W.fill(TX1 - TT + 1, y, CX - 7, TX1, y, CX + 7, 0)
    # twelve gates with labels
    for god in H.ORDER:
        gx, gz = H.hub_gate(god)
        lx, lz = int(round(gx)) - H.DIST["x"], int(round(gz)) - H.DIST["z"]
        for dx in (-5, 5):
            ux = 0 if abs(lz - c) > abs(lx - c) else dx
            uz = dx if abs(lz - c) > abs(lx - c) else 0
            W.fill(lx + ux, yd + 1, lz + uz, lx + ux, yd + 9, lz + uz, "minecraft:quartz_pillar[axis=y]")
        sign(W, lx, yd + 1, lz, [god.upper(), NAME[god], "bridge to the isle", ""], rot=0 if lz < c else 8)
        S["hub gate " + god] = (lx, yd + 1, lz)
    sign(W, CX + 6, y9, TZ0 + 8, ["OLYMPUS TRANSIT HUB", "F9 - 12 gates round", "the terrace", ""], rot=0)
    S["F9 hub door"] = (CX, y9, TZ0 + 6)


def camp(isle, cabin_plots, S):
    W = isle.W
    rk_map = dict()
    n = 0
    for (c, x0, z0) in cabin_plots:
        g, wl, tr, rk, bd = c
        lv = int(isle.h[z0 + 9, x0 + 11])
        Tc = dict(isle.T); Tc.update(wall=wl, trim=tr, roof=rk, bed=bd, ridge=f"minecraft:{rk}_slab[type=bottom,waterlogged=false]", floor="minecraft:oak_planks", foundation="minecraft:cobblestone")
        isle.doors.append(house(W, x0, z0, lv + 1, 23, 19, "south", Tc, isle.rng)); n += 1
        sign(W, x0 + 11, lv + 1, z0 + 24, ["CABIN %d" % (CABINS.index(c) + 1), g.upper(), "", ""], rot=0)
    # CTF field south of the tower: two bases with flags (banners on posts), a river-free midline of fences, forest patches
    fx0, fx1, fz0, fz1 = 140, 628, 560, 740
    isle.flatten(fx0, fz0, fx1, fz1, level=G, blend=20) if False else None
    for x in range(fx0, fx1 + 1):
        for z in (fz0, fz1):
            W.set(x, G + 1, z, "minecraft:oak_fence[east=true,north=false,south=false,waterlogged=false,west=true]") if x % 2 == 0 else None
    for (bx, col) in ((fx0 + 40, "red"), (fx1 - 40, "blue")):
        W.fill(bx - 3, G + 1, 640, bx + 3, G + 1, 646, "minecraft:stone_bricks")
        W.fill(bx, G + 2, 643, bx, G + 8, 643, "minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]")
        W.set(bx, G + 9, 643, f"minecraft:{col}_banner[rotation=0]")
        sign(W, bx + 4, G + 2, 643, [col.upper() + " TEAM", "flag base", "capture the flag", ""], rot=4)
        S["CTF base " + col] = (bx + 5, G + 2, 643)
    for _ in range(40):
        x = int(isle.rng.integers(fx0 + 60, fx1 - 60)); z = int(isle.rng.integers(fz0 + 10, fz1 - 10))
        if abs(x - CX) > 12:
            CL.tree(W, x, int(isle.h[z, x]) + 1, z, "oak", int(isle.rng.integers(5, 9)))
    # elytra launch tower (east of the tower): 14 wide, 8 floors with stairs, open launch deck on top
    ex, ez = 600, 300
    lvl = G
    keep = C.BRK
    C.BRK = "minecraft:quartz_bricks"
    try:
        top = C.shell(W, ex, ez, ex + 24, ez + 24, 8, 12, wall="minecraft:quartz_bricks", floor_b="minecraft:smooth_quartz", roof="minecraft:smooth_quartz", thick=2, y0=GY)
        C.stairwell(W, ex + 3, ez + 3, GY, 8, 12, material="quartz")
    finally:
        C.BRK = keep
    W.fill(ex + 12, GY, ez + 24, ex + 14, GY + 3, ez + 24, 0)
    W.fill(ex + 12, GY, ez + 23, ex + 14, GY + 3, ez + 23, 0)
    for xx in range(ex - 1, ex + 26):
        W.set(xx, top + 2, ez - 1, CL.wall("quartz")); W.set(xx, top + 2, ez + 25, CL.wall("quartz"))
    for zz in range(ez - 1, ez + 26):
        W.set(ex - 1, top + 2, zz, CL.wall("quartz")); W.set(ex + 25, top + 2, zz, CL.wall("quartz")) if zz < ez + 8 or zz > ez + 16 else None
    sign(W, ex + 11, GY, ez + 28, ["ELYTRA LAUNCH", "wear elytra, run off the", "east deck edge", "(not needed for access)"], rot=0)
    S["elytra tower"] = (ex + 13, GY, ez + 27)
    # the camp gate at the north end of the avenue
    gz = 20
    for dx in (-20, 19):
        W.fill(CX + dx - 2, G, gz, CX + dx + 2, GY + 22, gz + 4, "minecraft:quartz_bricks")
    W.fill(CX - 22, GY + 23, gz - 1, CX + 21, GY + 26, gz + 5, "minecraft:smooth_quartz")
    sign(W, CX + 2, GY, gz + 8, ["CAMP HALF-BLOOD", "Greek temples - Mount Olympus", "", ""], rot=0)
    isle.reserve(0, 0, 0, 0)
    from . import hb_gaps as GP
    from .camp_temple import seated_statue as _ss
    PALG = dict(PAL)
    GP.temple_garden(isle, 590, 350, S, list(H.ORDER) + ["hestia", "hades"], PALG, _ss)
    GP.pegasus_landing(W, G, S); GP.ctf_midline(W, G, CX)


def save(isle, out):
    os.makedirs(out, exist_ok=True)
    from .hb_gaps import fix_stair_holes
    fix_stair_holes(isle.W)
    from .hb_light import lightfix
    lightfix(isle.W, log=lambda m: print("  [district] %s" % m, flush=True))
    path = os.path.join(out, "RIFTBREK_HALF_BLOODS_DISTRICT.litematic")
    bits, total = isle.W.save(path, "HALF-BLOODS DISTRICT", "RIFTBREK Design", "Mount Olympus 15 floors + 5 underground + hub + camp", region_name="Half-Bloods district")
    json.dump(dict(sites=isle.sites, doors=isle.doors), open(path.replace(".litematic", ".sites.json"), "w"))
    print("saved", path, "blocks", total, flush=True)


if __name__ == "__main__":
    save(build(), sys.argv[1])
