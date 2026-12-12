"""QUEEN'S CASTLE (spec section 02): 320 x 320, 10 aboveground floors (F1-F10) + 16 underground levels (B1-B16, 8 blocks each: stand y = 141 - 8 k), rooftop airship hangar + dock,
royal skybridge stub on F10 toward Birds F11, command-controlled security doors, emergency controls, functional End portal chamber (B12), Nether portal (B11).
usage: python -m riftbrek.vg_castle <outdir>      Status of every system: docs/vanguard/buildings/castle.md"""
import os, sys, math, json
import numpy as np
from .vg_common import *
from . import vg_common as V
from . import build_common as C
from .camp_temple import seated_statue, column
from .camp_build import PAL

GOLD, DARK = "minecraft:gold_block", "minecraft:black_concrete"
FRAME = "minecraft:polished_blackstone_bricks"


def hall_floor(b, y):
    """no-op marker: the shell slabs are the floors"""
    return y


def f1(b, y, k):
    W = b.W
    cx = b.cx
    # reception: desks + signs + banners in the public south half; the secured north half is behind the credential checkpoint wall
    zc = b.cz
    W.fill(b.ix0 + 1, y, zc, b.ix1 - 1, y + 9, zc, WHITE)                                                    # checkpoint wall across the hall
    W.fill(b.ix0 + 1, y + 10, zc, b.ix1 - 1, y + 11, zc, PURPLE)
    security_door(W, "member", cx - 6, y, zc, 12, "south")                                                   # credential checkpoint (command-controlled, 12 wide)
    # one-way emergency exit: an iron door with a button on the SECURED side only (players inside can always leave)
    ex = cx + 14
    W.fill(ex, y, zc, ex + 1, y + 2, zc, 0)
    door_block(W, ex, y, zc, "south", "iron"); W.set(ex + 1, y, zc, WHITE); W.set(ex + 1, y + 1, zc, WHITE)
    W.set(ex, y + 1, zc - 1, "minecraft:stone_button[face=wall,facing=north,powered=false]") if False else None
    W.set(ex - 1, y + 1, zc - 1, "minecraft:stone_button[face=floor,facing=north,powered=false]") if False else None
    W.set(ex, y + 2, zc - 1, "minecraft:polished_blackstone_button[face=wall,facing=north,powered=false]")        # inside (north) face of the iron door frame
    W.set(ex, y + 2, zc, "minecraft:polished_blackstone_bricks")
    sign(W, ex, y, zc - 3, ["EMERGENCY EXIT", "push the button", "(secured side)", ""], rot=8, color="red")
    for x in range(b.ix0 + 20, b.ix1 - 20, 16):
        W.fill(x, y, zc + 40, x + 6, y, zc + 40, "minecraft:quartz_block"); W.fill(x, y + 1, zc + 40, x + 6, y + 1, zc + 40, "minecraft:quartz_slab[type=bottom,waterlogged=false]")
        lectern(W, x + 3, y + 2, zc + 40)
    sign(W, cx, y, zc + 30, ["QUEEN'S CASTLE", "reception - credential desk", "checkpoint ahead", ""], rot=0)
    b.sites["F1 reception"] = (cx, y, zc + 24)
    b.sites["F1 secured side"] = (cx, y, zc - 10)
    b.sites["F1 stair A"] = (b.wells["A"][0] + 1, y, b.wells["A"][1] - 2)


def throne(W, cx, y, z):
    """the throne: seat + back + arms on a 3-step dais; the nave in front stays empty"""
    for kk in range(3):
        W.fill(cx - 14 + kk * 2, y + kk, z - 4, cx + 14 - kk * 2, y + kk, z + 12 - kk * 3, "minecraft:purple_concrete" if kk % 2 else "minecraft:quartz_block")
    for x in range(cx - 14, cx + 15):
        W.set(x, y, z + 13, stairs("quartz", "north"))
    ty = y + 3
    W.fill(cx - 3, ty, z - 2, cx + 3, ty + 14, z - 1, DARK)                                  # high back
    W.fill(cx - 3, ty + 15, z - 2, cx + 3, ty + 15, z - 1, GOLD)
    W.fill(cx - 4, ty, z, cx - 4, ty + 2, z + 3, DARK); W.fill(cx + 4, ty, z, cx + 4, ty + 2, z + 3, DARK)
    W.fill(cx - 3, ty, z, cx + 3, ty, z + 3, stairs("purple_concrete".replace("concrete", "x"), "north") if False else "minecraft:purple_concrete")
    W.fill(cx - 2, ty + 1, z, cx + 2, ty + 1, z + 2, "minecraft:purple_carpet")
    W.fill(cx - 1, ty + 16, z - 2, cx + 1, ty + 19, z - 2, "minecraft:amethyst_block")


def f2(b, y, k):
    W = b.W
    cx = b.cx
    z0 = b.iz0 + 6
    W.fill(cx - 8, y - 1, z0 + 10, cx + 8, y - 1, b.iz1 - 30, "minecraft:purple_concrete") if b.free(cx - 8, z0, 17, 5) else None     # aisle carpet strip
    throne(W, cx, y, z0)
    for x in range(b.ix0 + 12, b.ix1 - 10, 14):                                               # banners + columns along the SIDE walls only (never in the nave)
        for xx in (x if x < cx - 30 else None, x if x > cx + 30 else None):
            if xx is not None and b.free(xx, z0 + 30, 1, 100):
                for z in range(z0 + 30, b.iz1 - 40, 24):
                    column(W, xx, y, y + 11, z, "minecraft:quartz_pillar[axis=y]", "minecraft:smooth_quartz", "minecraft:chiseled_quartz_block", 3)
                    W.set(xx, y + 7, z + 2, "minecraft:purple_wall_banner[facing=south]") if False else None
    for side in (-1, 1):                                                                         # balconies along the side walls (reached by stairs from the floor)
        bx = b.ix0 + 2 if side < 0 else b.ix1 - 12
        W.fill(bx, y + 5, z0 + 20, bx + 9, y + 5, z0 + 120, "minecraft:polished_blackstone_bricks")
        W.fill(bx, y + 6, z0 + 20, bx + (9 if side < 0 else 0), y + 6, z0 + 120, "minecraft:quartz_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]") if False else None
        for z in range(z0 + 20, z0 + 121):
            W.set(bx + (9 if side < 0 else 0), y + 6, z, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
        for kk in range(5):                                                                       # balcony stairs: 5 steps rising toward the wall
            W.set(bx + (kk if side < 0 else 9 - kk), y + kk, z0 + 20 - 1 if False else z0 + 19, stairs("polished_blackstone_brick", "east" if side < 0 else "west"))
    sign(W, cx - 4, y, b.iz1 - 24, ["GRAND THRONE ROOM", "Queen wetygo.wav", "", ""], rot=0)
    b.sites["F2 nave"] = (cx, y, z0 + 40)
    b.sites["F2 throne front"] = (cx, y, z0 + 18)


def f3(b, y, k):
    W = b.W
    cx = b.cx
    room(W, cx - 70, y, b.iz0 + 20, 140, 60, 9, WHITE, "south", door_w=7)
    for x in range(cx - 66, cx + 66, 6):                                                          # armory racks: chests as lockers + display cases (glass + wool)
        chest(W, x, y, b.iz0 + 22); W.fill(x, y, b.iz0 + 58, x + 2, y + 2, b.iz0 + 58, "minecraft:tinted_glass")
    # kit distribution pad (standard Birds kit via the existing datapack function; the Queen's personal royal kit has no datapack function yet - requested in the doc)
    px, pz = cx, b.iz0 + 90
    W.set(px, y - 1, pz, "minecraft:purple_glazed_terracotta[facing=north]") if False else None
    C.cmdblock(W, px, y - 2, pz, "function riftbrek:kit/pad_birds")
    W.set(px, y - 1, pz, "minecraft:purple_glazed_terracotta[facing=north]")
    for dx, dz in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        W.set(px + dx, y - 1, pz + dz, "minecraft:crying_obsidian")
    sign(W, px, y, pz + 3, ["KIT PAD", "step on the pad", "10 min cooldown", ""], rot=0)
    b.sites["F3 kit pad"] = (px, y, pz + 2)
    b.sites["F3 armory"] = (cx, y, b.iz0 + 40)


def f4(b, y, k):
    W = b.W; cx = b.cx
    room(W, b.ix0 + 12, y, b.iz0 + 12, 70, 50, 9, WHITE, "east", door_w=5)                       # kitchen
    for x in range(b.ix0 + 16, b.ix0 + 78, 5):
        W.set(x, y, b.iz0 + 14, "minecraft:smoker[facing=south,lit=false]"); W.set(x + 1, y, b.iz0 + 14, "minecraft:furnace[facing=south,lit=false]"); barrel(W, x + 2, y, b.iz0 + 14)
    for x in range(b.ix0 + 20, b.ix0 + 70, 8):
        W.fill(x, y, b.iz0 + 30, x + 3, y, b.iz0 + 30, "minecraft:smooth_quartz"); W.set(x, y, b.iz0 + 32, stairs("quartz", "north"))
    for z in range(b.iz0 + 20, b.iz0 + 150, 18):                                                  # banquet tables
        if b.free(cx - 40, z, 80, 4):
            W.fill(cx - 40, y, z, cx + 40, y, z, "minecraft:dark_oak_planks"); W.fill(cx - 40, y, z - 1, cx + 40, y, z - 1, stairs("dark_oak", "south")); W.fill(cx - 40, y, z + 1, cx + 40, y, z + 1, stairs("dark_oak", "north"))
    W.fill(cx - 30, y, b.iz1 - 40, cx + 30, y + 2, b.iz1 - 30, "minecraft:purple_concrete")        # stage
    sign(W, cx, y + 3, b.iz1 - 29, ["ROYAL BANQUET HALL", "", "", ""], rot=0)
    b.sites["F4 banquet"] = (cx, y, b.iz0 + 140)


def f5(b, y, k):
    W = b.W
    for i in range(8):
        x = b.ix0 + 14 + (i % 4) * 70; z = b.iz0 + 14 + (i // 4) * 90
        if b.free(x, z, 40, 36):
            room(W, x, y, z, 40, 36, 9, WHITE, "south", door_w=5)
            bed(W, x + 3, y, z + 3, "south", "purple"); bed(W, x + 6, y, z + 3, "south", "purple"); chest(W, x + 36, y, z + 3)
            for xx in range(x + 8, x + 20): W.set(xx, y, z + 28, stairs("quartz", "north"))
            W.set(x + 28, y, z + 20, "minecraft:dark_oak_planks"); W.set(x + 28, y + 1, z + 20, "minecraft:white_carpet")
            sign(W, x + 20, y, z + 38, ["GUEST SUITE %d" % (i + 1), "", "", ""], rot=0)
            b.sites["F5 suite %d" % (i + 1)] = (x + 20, y, z + 33)


def f6(b, y, k):
    W = b.W; rng = b.rng
    x0, x1, z0, z1 = b.ix0 + 12, b.ix1 - 12, b.iz0 + 12, b.iz1 - 30
    for x in range(x0, x1, 2):
        for z in range(z0, z1, 2):
            if not b.free(x - 1, z - 1, 3, 3) or abs(x - b.cx) < 6:
                continue
            W.set(x, y - 1, z, "minecraft:grass_block[snowy=false]")
            if rng.random() < 0.45:
                W.set(x, y, z, "minecraft:" + ["poppy", "allium", "lilac", "azure_bluet", "cornflower", "oxeye_daisy", "peony"][int(rng.integers(7))] if True else "")
    for (px, pz) in ((b.cx - 60, b.cz - 20), (b.cx + 50, b.cz - 20), (b.cx - 60, b.cz + 60), (b.cx + 50, b.cz + 60)):     # fountains: sealed basins with a centre column
        W.fill(px - 1, y - 2, pz - 1, px + 10, y - 2, pz + 10, "minecraft:stone_bricks")
        W.fill(px - 1, y - 1, pz - 1, px + 10, y, pz + 10, "minecraft:quartz_bricks"); W.fill(px, y - 1, pz, px + 9, y - 1, pz + 9, "minecraft:water"); W.fill(px, y, pz, px + 9, y, pz + 9, 0)
        W.fill(px + 4, y - 1, pz + 4, px + 5, y + 6, pz + 5, "minecraft:quartz_pillar[axis=y]")
    for (tx, tz) in ((b.ix0 + 20, b.iz0 + 20), (b.ix1 - 20, b.iz0 + 20), (b.ix0 + 20, b.iz1 - 40), (b.ix1 - 20, b.iz1 - 40)):
        if b.free(tx - 3, tz - 3, 7, 7):
            W.set(tx, y - 1, tz, "minecraft:grass_block[snowy=false]")
            W.fill(tx, y, tz, tx, y + 5, tz, "minecraft:cherry_log[axis=y]")
            for dx in range(-3, 4):
                for dz in range(-3, 4):
                    if dx * dx + dz * dz <= 9: W.set(tx + dx, y + 6, tz + dz, "minecraft:cherry_leaves[distance=1,persistent=true,waterlogged=false]")
    b.sites["F6 gardens"] = (b.cx, y, b.cz + 10)


def f7(b, y, k):
    W = b.W; cx = b.cx
    cz = b.cz
    W.fill(cx - 22, y, cz - 8, cx + 22, y, cz + 8, "minecraft:dark_oak_planks")                         # council table
    for x in range(cx - 20, cx + 21, 4):
        W.set(x, y, cz - 10, stairs("quartz", "south")); W.set(x, y, cz + 10, stairs("quartz", "north"))
    for i in range(6):                                                                              # leadership offices along the north side
        x = b.ix0 + 14 + i * 50
        if b.free(x, b.iz0 + 14, 30, 24):
            room(W, x, y, b.iz0 + 14, 30, 24, 8, WHITE, "south", door_w=4)
            lectern(W, x + 4, y, b.iz0 + 18); W.set(x + 4, y, b.iz0 + 20, stairs("quartz", "north")); W.fill(x + 1, y, b.iz0 + 15, x + 28, y + 2, b.iz0 + 15, "minecraft:bookshelf")
            sign(W, x + 15, y, b.iz0 + 40, ["LEADERSHIP OFFICE %d" % (i + 1), "", "", ""], rot=0)
    for i in range(3):                                                                              # meeting rooms
        x = b.ix0 + 20 + i * 90
        if b.free(x, b.iz1 - 60, 40, 30):
            room(W, x, y, b.iz1 - 60, 40, 30, 8, WHITE, "north", door_w=4)
            W.fill(x + 8, y, b.iz1 - 48, x + 32, y, b.iz1 - 44, "minecraft:dark_oak_planks")
    b.sites["F7 council table"] = (cx, y, cz + 14)


def f8(b, y, k):
    W = b.W; cx = b.cx
    for z in range(b.iz0 + 14, b.iz1 - 40, 11):                                                    # shelf rows, 5-wide aisles, 9-wide centre nave kept free
        for (xa, xb) in ((b.ix0 + 10, cx - 12), (cx + 12, b.ix1 - 10)):
            if b.free(xa, z, xb - xa, 1):
                W.fill(xa, y, z, xb, y + 6, z, "minecraft:bookshelf")
    for i, x in enumerate(range(b.ix0 + 30, b.ix1 - 20, 28)):                                      # enchanting stations (table + 2-high shelf ring with air gap)
        z = b.iz1 - 30
        if b.free(x - 3, z - 3, 7, 7):
            W.set(x, y, z, "minecraft:enchanting_table")
            for dx in range(-2, 3):
                for dz in range(-2, 3):
                    if max(abs(dx), abs(dz)) == 2 and not (abs(dx) == 2 and abs(dz) == 2):
                        W.set(x + dx, y, z + dz, "minecraft:bookshelf"); W.set(x + dx, y + 1, z + dz, "minecraft:bookshelf")
    for x in range(b.ix0 + 12, b.ix1 - 10, 16):
        if b.free(x, b.iz0 + 8, 3, 3):
            lectern(W, x, y, b.iz0 + 8)
    b.sites["F8 library nave"] = (cx, y, b.cz)


def command_console(W, x, y, z, items, facing="south"):
    """row of buttons on impulse command blocks (the proven map-room pattern): button on the front face of each command block"""
    for i, (label, cmd) in enumerate(items):
        xx = x + i * 3
        W.set(xx, y, z, "minecraft:command_block[conditional=false,facing=up]")
        W.tile(xx, y, z, {"id": "minecraft:command_block", "Command": cmd, "auto": C.Byte(0), "TrackOutput": C.Byte(0), "powered": C.Byte(0), "conditionMet": C.Byte(0), "SuccessCount": 0,
                          "LastOutput": "", "UpdateLastExecution": C.Byte(1), "LastExecution": C.Long(0)})
        W.set(xx, y, z + 1, f"minecraft:polished_blackstone_button[face=wall,facing=south,powered=false]")
        W.set(xx, y + 1, z + 1, "minecraft:crimson_wall_sign[facing=south,waterlogged=false]")
        W.tile(xx, y + 1, z + 1, {"id": "minecraft:sign", "is_waxed": C.Byte(1), "front_text": {"has_glowing_text": C.Byte(1), "color": "red", "messages": [label, "press", "", ""]},
                                 "back_text": {"has_glowing_text": C.Byte(0), "color": "black", "messages": ["", "", "", ""]}})


def f9(b, y, k):
    W = b.W; cx = b.cx
    room(W, cx - 60, y, b.iz0 + 16, 120, 60, 9, WHITE, "south", door_w=7)
    for x in range(cx - 56, cx + 56, 12):                                                            # map wall: cartography tables + lecterns + a framed map area (wool pixel map)
        W.set(x, y, b.iz0 + 18, "minecraft:cartography_table"); lectern(W, x + 2, y, b.iz0 + 18)
    pic = b.rng.integers(0, 5, size=(8, 30))
    cols = ["green", "lime", "yellow", "blue", "cyan"]
    for dx in range(30):
        for dy in range(8):
            W.set(cx - 15 + dx, y + 2 + dy, b.iz0 + 76 - 1 - 1 if False else b.iz0 + 75, f"minecraft:{cols[pic[dy, dx]]}_concrete")
    for x in range(cx - 40, cx + 41, 8):                                                             # communications: note-less relay desks
        lectern(W, x, y, b.iz0 + 40); W.set(x, y, b.iz0 + 42, stairs("quartz", "north"))
    # EMERGENCY CONTROLS (existing datapack functions): lockdown on/off, ID checker, all alarms, reset
    command_console(W, cx - 6, y, b.iz0 + 62, [("LOCKDOWN", "function riftbrek:lockdown/console_on"), ("LIFT LOCK", "function riftbrek:lockdown/console_off"),
                                                ("ALARMS", "function riftbrek:alarm/all"), ("RESET", "function riftbrek:alarm/reset")])
    sign(W, cx - 6, y, b.iz0 + 58, ["EMERGENCY CONTROLS", "lockdown / alarms", "", ""], rot=0, color="red")
    b.sites["F9 command"] = (cx, y, b.iz0 + 50)
    b.sites["F9 emergency console"] = (cx - 6, y, b.iz0 + 66)


def f10(b, y, k):
    W = b.W; cx = b.cx
    room(W, cx - 50, y, b.iz0 + 20, 100, 70, 10, WHITE, "south", door_w=6)
    bed(W, cx - 30, y, b.iz0 + 24, "south", "purple"); bed(W, cx - 27, y, b.iz0 + 24, "south", "purple")
    for x in range(cx - 10, cx + 10): W.set(x, y, b.iz0 + 70, stairs("quartz", "north"))
    for x in range(cx + 20, cx + 46, 3): chest(W, x, y, b.iz0 + 22)                                  # dressing room
    for x in range(cx - 46, cx - 10, 6):
        W.fill(x, y, b.iz0 + 86, x + 2, y + 2, b.iz0 + 86, "minecraft:tinted_glass")                  # personal displays (glass cases)
    # balcony: a cantilevered deck on the south side with a railing (supported by the room slab + pillars to the floor below)
    W.fill(cx - 25, y - 1, b.iz1 + 1, cx + 25, y - 1, b.iz1 + 12, "minecraft:polished_blackstone_bricks")
    for x in range(cx - 25, cx + 26):
        W.set(x, y, b.iz1 + 12, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
    for z in range(b.iz1 + 1, b.iz1 + 13):
        for x in (cx - 25, cx + 25): W.set(x, y, z, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
    for xx in (cx - 24, cx + 24):
        W.fill(xx, y - 13, b.iz1 + 11, xx, y - 2, b.iz1 + 11, "minecraft:polished_blackstone_bricks")
    W.fill(cx - 3, y, b.z1 - 4, cx + 3, y + 3, b.z1, 0)                                            # balcony door (through the 3 thick outer wall)
    sign(W, cx, y, b.iz0 + 12, ["ROYAL PENTHOUSE", "Queen wetygo.wav", "", ""], rot=0)
    b.sites["F10 penthouse"] = (cx, y, b.iz0 + 60)
    b.sites["F10 balcony"] = (cx, y, b.iz1 + 6)
    # skybridge stub on the NORTH wall (toward Birds F11): a glass-roofed corridor from the north wall to the canvas edge at stand y = F10
    for z in range(0, b.z0 + b.T + 1):
        W.fill(cx - 3, y - 1, z, cx + 3, y - 1, z, "minecraft:polished_blackstone_bricks")
        for dx in (-3, 3):
            W.fill(cx + dx, y, z, cx + dx, y + 3, z, "minecraft:purple_stained_glass")
        W.fill(cx - 2, y + 4, z, cx + 2, y + 4, z, "minecraft:purple_stained_glass")
        W.fill(cx - 2, y, z, cx + 2, y + 3, z, 0)
        if z % 10 == 0: W.set(cx, y + 3, z, "minecraft:sea_lantern")
    W.fill(cx - 2, y, b.z0, cx + 2, y + 3, b.z0 + b.T, 0)
    W.fill(cx - 2, y, b.iz0, cx + 2, y + 3, b.iz0 + 20, 0)
    b.sites["skybridge stub"] = (cx, y, 3)


def roof(b):
    """rooftop airship hangar + docking platform above F10: an open-front hangar 120 x 70 (clear height 34) with a dock gantry; stairs from F10 via a roof stair house"""
    W = b.W; cx = b.cx
    y = b.top + 1
    W.fill(b.x0, y, b.z0, b.x1, y, b.z1, "minecraft:polished_blackstone_bricks")
    hx0, hx1, hz0, hz1 = cx - 60, cx + 59, b.iz0 + 40, b.iz0 + 110
    for yy in range(y + 1, y + 35):
        W.fill(hx0, yy, hz0, hx0, yy, hz1, "minecraft:black_concrete"); W.fill(hx1, yy, hz0, hx1, yy, hz1, "minecraft:black_concrete"); W.fill(hx0, yy, hz0, hx1, yy, hz0, "minecraft:black_concrete")
    W.fill(hx0, y + 35, hz0, hx1, y + 35, hz1, "minecraft:purple_concrete")
    for x in range(hx0 + 8, hx1 - 6, 16):
        for z in range(hz0 + 10, hz1 - 6, 16): W.set(x, y + 34, z, "minecraft:sea_lantern")
    W.fill(hx0 + 1, y + 1, hz1 - 1, hx1 - 1, y + 1, hz1 + 30, "minecraft:quartz_block")             # dock platform in front of the open south side
    for x in range(hx0 + 1, hx1):
        W.set(x, y + 2, hz1 + 30, "minecraft:quartz_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
    sign(W, cx, y + 2, hz1 + 10, ["ROYAL AIRSHIP DOCK", "the working royal blimp docks here", "(see doc: needs the fleet datapack entry)", ""], rot=0)
    # roof stair house: the stairwell A top is F10; a short flight from F10 up through the roof slab at the south-west corner
    wx, wz = b.wells["A"]
    for i in range(0, 13):
        W.fill(wx, b.fy(10) + i, wz + 12 + 0, wx + 1, b.fy(10) + i, wz + 12 + 0, 0) if False else None
    b.sites["roof dock"] = (cx, y + 2, hz1 + 15)


def roof_access(b):
    """ladder shaft from F10 to the roof in the NE corner (a real ladder with a block behind; the hatch is an open 1x1)"""
    W = b.W
    x, z = b.ix1 - 3, b.iz0 + 3
    y0 = b.fy(10)
    W.fill(x, y0, z, x, b.top + 1, z, 0)
    for yy in range(y0, b.top + 2):
        W.set(x, yy, z, "minecraft:ladder[facing=west,waterlogged=false]")
        W.set(x + 1, yy, z, "minecraft:white_concrete")
    b.sites["F10 roof ladder"] = (x, y0, z + 1)
    b.sites["roof ladder top"] = (x - 1, b.top + 2, z)


# ---------------------------------------------------------------------------------------- underground (stand y = 141 - 8 k, clear height 7)
def bfloor_rooms(b, y, k, label, rooms=6):
    """generic secured-level furniture: a labelled hall plus room blocks - used for levels that are mostly offices / stores"""
    W = b.W
    sign(W, b.cx, y, b.iz0 + 8, ["B%d" % k, label, "", ""], rot=0)


def b1(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B1 SECURITY & CREDENTIALS", "royal guard post", "", ""], rot=0)
    for i in range(6):                                                                              # holding / verification cells and desks
        x = b.ix0 + 20 + i * 45
        if b.free(x, b.iz0 + 20, 30, 20):
            room(W, x, y, b.iz0 + 20, 30, 20, 6, WHITE, "south", door_w=4)
            lectern(W, x + 4, y, b.iz0 + 24); W.set(x + 4, y, b.iz0 + 26, stairs("quartz", "north"))
    security_door(W, "royal", cx - 3, y, b.cz, 6, "south")                                           # command-controlled security door into the private levels' hall
    W.fill(b.ix0 + 1, y, b.cz, cx - 4, y + 5, b.cz, WHITE); W.fill(cx + 4, y, b.cz, b.ix1 - 1, y + 5, b.cz, WHITE)
    b.sites["B1 post"] = (cx, y, b.cz + 6)


def storage_rows(W, b, y, x0, x1, z0, z1, kind="chest"):
    for x in range(x0, x1, 3):
        for z in range(z0, z1, 4):
            if b.free(x, z, 2, 2):
                (chest if kind == "chest" else (lambda W_, x_, y_, z_: barrel(W_, x_, y_, z_)))(W, x, y, z) if kind == "chest" else barrel(W, x, y, z)


def b2(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B2 PERSONAL STORAGE", "intake and retrieval terminals", "(storage = model; see doc)", ""], rot=0)
    for x in range(cx - 60, cx + 61, 12):
        W.set(x, y, b.iz0 + 12, "minecraft:hopper[facing=down,enabled=true]") if False else None
        chest(W, x, y, b.iz0 + 12); lectern(W, x + 2, y, b.iz0 + 12)
    storage_rows(W, b, y, b.ix0 + 12, b.ix1 - 12, b.iz0 + 24, b.iz1 - 30)
    b.sites["B2 terminals"] = (cx, y, b.iz0 + 14)


def b3(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B3 ROYAL ITEM SORTING", "sorter bank (model)", "", ""], rot=0)
    for i, x in enumerate(range(b.ix0 + 20, b.ix1 - 20, 6)):                                         # chute with 8 filter-chest positions - MODEL (no tested filter logic)
        W.set(x, y, b.iz0 + 20, "minecraft:hopper[facing=south,enabled=true]"); chest(W, x, y, b.iz0 + 22)
    b.sites["B3 sorting"] = (cx, y, b.iz0 + 24)


def b4(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B4 BULK STORAGE", "double-chest bank (model)", "", ""], rot=0)
    storage_rows(W, b, y, b.ix0 + 8, b.ix1 - 8, b.iz0 + 16, b.iz1 - 30, "barrel")
    b.sites["B4 bulk"] = (cx, y, b.iz0 + 12)


def b5(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B5 SHULKER PROCESSING", "unload / load bench (model)", "", ""], rot=0)
    for x in range(b.ix0 + 20, b.ix1 - 20, 8):
        W.set(x, y, b.iz0 + 20, "minecraft:purple_shulker_box[facing=up]"); W.set(x, y, b.iz0 + 22, "minecraft:hopper[facing=down,enabled=true]") if False else None
        chest(W, x + 2, y, b.iz0 + 20)
    b.sites["B5 shulkers"] = (cx, y, b.iz0 + 16)


def b6(b, y, k):
    W = b.W; cx = b.cx
    room(W, cx - 40, y, b.iz0 + 30, 80, 60, 6, "minecraft:polished_blackstone_bricks", "south", door_w=6, lamp=True)
    security_door(W, "royal", cx - 3, y, b.iz0 + 90, 6, "south") if False else None
    for x in range(cx - 36, cx + 36, 4):
        chest(W, x, y, b.iz0 + 32); W.set(x, y, b.iz0 + 34, "minecraft:iron_block"); W.set(x + 1, y, b.iz0 + 34, "minecraft:gold_block"); W.set(x + 2, y, b.iz0 + 34, "minecraft:diamond_block")
    sign(W, cx, y, b.iz0 + 95, ["B6 ROYAL VAULT", "valuables", "", ""], rot=0)
    b.sites["B6 vault"] = (cx, y, b.iz0 + 60)


def b7(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B7 EQUIPMENT RESERVES", "enchanting + smithing", "", ""], rot=0)
    for x in range(b.ix0 + 30, b.ix1 - 20, 20):
        z = b.iz0 + 40
        if b.free(x - 3, z - 3, 7, 7):
            W.set(x, y, z, "minecraft:enchanting_table")
            for dx in range(-2, 3):
                for dz in range(-2, 3):
                    if max(abs(dx), abs(dz)) == 2 and not (abs(dx) == 2 and abs(dz) == 2):
                        W.set(x + dx, y, z + dz, "minecraft:bookshelf"); W.set(x + dx, y + 1, z + dz, "minecraft:bookshelf")
    for x in range(b.ix0 + 20, b.ix1 - 20, 6):
        W.set(x, y, b.iz0 + 80, "minecraft:smithing_table"); W.set(x + 1, y, b.iz0 + 80, "minecraft:anvil[facing=east]"); W.set(x + 2, y, b.iz0 + 80, "minecraft:grindstone[face=floor,facing=south]")
        chest(W, x + 3, y, b.iz0 + 80)
    b.sites["B7 enchanting"] = (cx, y, b.iz0 + 50)


def b8(b, y, k):
    """B8 smelting columns: chest -> hopper -> furnace <- hopper(fuel) ; furnace -> hopper -> chest.  Column 0 is the tested one (see doc)."""
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B8 SMELTING / BREWING", "furnace columns", "", ""], rot=0)
    for i in range(8):
        x = b.ix0 + 30 + i * 6; z = b.iz0 + 20
        chest(W, x, y + 3, z, "south")                                                              # input chest
        W.set(x, y + 2, z, "minecraft:hopper[facing=down,enabled=true]")
        W.set(x, y + 1, z, "minecraft:furnace[facing=south,lit=false]")
        W.set(x, y, z, "minecraft:hopper[facing=down,enabled=true]")
        W.set(x, y - 1, z, "minecraft:chest[facing=south,type=single,waterlogged=false]") if False else None
        chest(W, x + 1, y, z + 0) if False else None
        W.set(x + 1, y + 1, z, "minecraft:hopper[facing=west,enabled=true]"); chest(W, x + 2, y + 1, z, "west")                    # fuel chest feeding the furnace from the side
    for i in range(4):
        W.set(b.ix0 + 30 + i * 8, y, b.iz0 + 40, "minecraft:brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]")
        W.set(b.ix0 + 31 + i * 8, y, b.iz0 + 40, "minecraft:cauldron")
    b.sites["B8 smelters"] = (cx, y, b.iz0 + 30)


def b9(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B9 PRIVATE RAILWAY", "royal platform", "native stand y 69 (world 5)", ""], rot=0)
    x0, x1, z0, z1 = b.ix0 + 20, b.ix1 - 20, b.iz0 + 40, b.iz1 - 40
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
    W.fill(cx - 8, y, z0 + 2, cx + 8, y, z0 + 5, "minecraft:quartz_block")                          # platform
    b.sites["B9 platform"] = (cx, y + 1, z0 + 3)


def b10(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B10 PRIVATE ICE-BOAT TERMINAL", "blue-ice lane + dock", "", ""], rot=0)
    for z in range(b.iz0 + 40, b.iz1 - 40):
        for x in range(cx - 1, cx + 2):
            W.set(x, y - 1, z, "minecraft:blue_ice")
        for x in (cx - 3, cx + 3):
            W.fill(x, y - 1, z, x, y + 1, z, "minecraft:polished_blackstone_bricks")
    W.fill(cx + 4, y, b.iz0 + 44, cx + 12, y, b.iz0 + 48, "minecraft:quartz_block")
    W.set(cx + 6, y + 1, b.iz0 + 45, "minecraft:oak_boat") if False else None
    b.sites["B10 dock"] = (cx + 6, y + 1, b.iz0 + 46)


def portals(b, y, k):
    """B11 private Nether portal (obsidian frame 4 x 5, nether_portal blocks placed directly) and shared hall"""
    W = b.W; cx = b.cx
    px, pz = cx - 40, b.cz
    for dx in range(0, 4):
        for dy in range(0, 5):
            edge = dx in (0, 3) or dy in (0, 4)
            W.set(px + dx, y + dy, pz, "minecraft:obsidian" if edge else "minecraft:nether_portal[axis=x]")
    W.fill(px - 3, y - 1, pz - 3, px + 7, y - 1, pz + 3, "minecraft:polished_blackstone_bricks")
    sign(W, px + 1, y, pz - 3, ["PRIVATE NETHER PORTAL", "links by x/z / 8", "", ""], rot=8)
    b.sites["B11 nether portal"] = (px + 1, y, pz - 2)


def end_portal(b, y, k):
    """B12 END PORTAL CHAMBER: 12 end_portal_frame blocks (facing inward, eye=true) round a 3x3 `end_portal` plane, placed with the owner's admin placement (survival cannot craft frames)"""
    W = b.W; cx = b.cx
    px, pz = cx + 20, b.cz
    W.fill(px - 6, y - 1, pz - 6, px + 6, y - 1, pz + 6, "minecraft:polished_blackstone_bricks")
    W.fill(px - 6, y, pz - 6, px + 6, y + 5, pz + 6, 0)
    for i in (-1, 0, 1):
        W.set(px + i, y - 1, pz - 2, "minecraft:end_portal_frame[eye=true,facing=south]"); W.set(px + i, y - 1, pz + 2, "minecraft:end_portal_frame[eye=true,facing=north]")
        W.set(px - 2, y - 1, pz + i, "minecraft:end_portal_frame[eye=true,facing=east]"); W.set(px + 2, y - 1, pz + i, "minecraft:end_portal_frame[eye=true,facing=west]")
    for dx in (-1, 0, 1):
        for dz in (-1, 0, 1):
            W.set(px + dx, y - 1, pz + dz, "minecraft:end_portal")
    for (dx, dz) in ((-3, -3), (3, -3), (-3, 3), (3, 3)):
        W.fill(px + dx, y, pz + dz, px + dx, y + 3, pz + dz, "minecraft:obsidian"); W.set(px + dx, y + 4, pz + dz, "minecraft:end_rod[facing=up]")
    sign(W, px, y, pz - 5, ["END PORTAL", "royal chamber", "admin-placed (frames+eyes)", ""], rot=8)
    b.sites["B12 end portal"] = (px, y, pz - 4)


def b13(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B13 ROYAL TUNNELS", "pedestrian tunnels to the", "Birds / Nexus / Archivist cells", ""], rot=0)
    # tunnel stubs (pedestrian, 5 wide 4 high, lit) from the level to the canvas edges N / S / E / W at stand y
    for side in ("north", "south", "east", "west"):
        if side in ("north", "south"):
            zr = range(0, b.z0 + 4) if side == "north" else range(b.z1 - 3, b.sz)
            for z in zr:
                for x in range(cx - 2, cx + 3):
                    for yy in range(y, y + 4): W.set(x, yy, z, 0)
                    W.set(x, y - 1, z, "minecraft:polished_blackstone_bricks"); W.set(x, y + 4, z, "minecraft:polished_blackstone_bricks")
                for x in (cx - 3, cx + 3): W.fill(x, y - 1, z, x, y + 4, z, "minecraft:polished_blackstone_bricks")
                if z % 10 == 0: W.set(cx, y + 3, z, LAMP)
        else:
            xr = range(0, b.x0 + 4) if side == "west" else range(b.x1 - 3, b.sx)
            for x in xr:
                for z in range(b.cz - 2, b.cz + 3):
                    for yy in range(y, y + 4): W.set(x, yy, z, 0)
                    W.set(x, y - 1, z, "minecraft:polished_blackstone_bricks"); W.set(x, y + 4, z, "minecraft:polished_blackstone_bricks")
                for z in (b.cz - 3, b.cz + 3): W.fill(x, y - 1, z, x, y + 4, z, "minecraft:polished_blackstone_bricks")
                if x % 10 == 0: W.set(x, y + 3, b.cz, LAMP)
    b.sites["B13 tunnel south"] = (cx, y, b.sz - 4)


def b14(b, y, k):
    W = b.W; cx = b.cx
    room(W, cx - 40, y, b.iz0 + 30, 80, 40, 6, WHITE, "south", door_w=5)
    command_console(W, cx - 6, y, b.iz0 + 32, [("LOCKDOWN", "function riftbrek:lockdown/console_on"), ("LIFT LOCK", "function riftbrek:lockdown/console_off"),
                                                 ("ALARMS", "function riftbrek:alarm/all"), ("RESET", "function riftbrek:alarm/reset")])
    sign(W, cx, y, b.iz0 + 8, ["B14 EMERGENCY OPERATIONS", "backup lockdown console", "", ""], rot=0, color="red")
    b.sites["B14 emergency ops"] = (cx, y, b.iz0 + 50)


def b15(b, y, k):
    W = b.W; cx = b.cx
    sign(W, cx, y, b.iz0 + 8, ["B15 BACKUP STORAGE", "", "", ""], rot=0)
    storage_rows(W, b, y, b.ix0 + 8, b.ix1 - 8, b.iz0 + 16, b.iz1 - 30)
    b.sites["B15 backup"] = (cx, y, b.iz0 + 12)


def b16(b, y, k):
    W = b.W; cx = b.cx
    room(W, cx - 30, y, b.iz0 + 30, 60, 40, 6, WHITE, "south", door_w=5)
    for x in range(cx - 26, cx + 26, 6):
        bed(W, x, y, b.iz0 + 32, "south", "purple"); chest(W, x + 2, y, b.iz0 + 32)
    sign(W, cx, y, b.iz0 + 8, ["B16 ROYAL SANCTUARY", "emergency exit: stairs C", "to the surface (no permission)", ""], rot=0)
    b.sites["B16 sanctuary"] = (cx, y, b.iz0 + 50)
    b.sites["B16 stair C"] = (b.wells["C"][0] + 1, y, b.wells["C"][1] - 2)


def build(out):
    b = Building("castle", seed=77)
    b.terrain(); b.shell(); b.facade(entrance_w=16)
    above = {1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6, 7: f7, 8: f8, 9: f9, 10: f10}
    below = {1: b1, 2: b2, 3: b3, 4: b4, 5: b5, 6: b6, 7: b7, 8: b8, 9: b9, 10: b10, 11: portals, 12: end_portal, 13: b13, 14: b14, 15: b15, 16: b16}
    b.floors(above, below)
    roof(b); roof_access(b)
    for k in range(1, 11):
        b.sites["F%d stair" % k] = (b.wells["A"][0] + 1, b.fy(k), b.wells["A"][1] - 2)
    for k in range(1, 17):
        b.sites["B%d stair C" % k] = (b.wells["C"][0] + 1, b.by(k), b.wells["C"][1] - 2)
    return b.save(out)


if __name__ == "__main__":
    build(sys.argv[1])
