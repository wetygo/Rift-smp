"""RIFTBREK Vanguard - ABSTRACTERS (A.B.S.T.R.A.C.T.E.R.S., spec section 05): fortified Minecraft PvP academy.
256 x 256 footprint (canvas 320 x 384 x 320), 10 floors above ground (F1..F10, FH 13) + 5 below (B1..B5, BFH 10), all coordinates are canvas coordinates
(world x = ox + x, z = oz + z, y = local - 64; origin from vg_common.origin('abstracters') = (8320, 14432)).

REAL machines in this file (everything else is furniture / static model, the doc says so):
  * arena reset  - six bounded arena regions, each with a sealed replica ("hidden backup") in the B5 vaults directly beneath the same x/z columns; resets are
                   `clone <backup> <arena> replace` (<= 32768 blocks per clone) wrapped in datapack functions arena/reset_<n> (+ arena/backup_<n>), and a button +
                   command-block reset station in B1.   functions are generated into <out>/datapack_functions/ for the lead.
  * hidden piston door - F10 commander suite, 1x2 sticky-piston door behind a bookshelf wall, lever hidden in a bookshelf recess (both sides).
  * redstone lighting  - F1 reception hall, suspended ceiling of redstone lamps fed by dust + repeaters from a lever under the ceiling.
  * kit distribution   - B2, four kit bays: button -> 9 droppers -> hopper line -> chest.
  * equipment storage  - B3, intake chute -> hopper conveyor -> bank chests -> overflow chest (+ storage racks).
  * rail + ice terminal- B4 (transit y=101).      * airship dock - roof berth (static structure; no airship is built)
"""
import os, sys, json
import numpy as np
from . import vg_common as V
from . import build_common as C
from .nbt import Byte, Long

KEY = "abstracters"
BR, DT = C.BRK, C.DT
PB = "minecraft:polished_blackstone"
BKC, WHC, PUC = V.BLACK, V.WHITE, V.PURPLE
PT = "minecraft:purple_terracotta"
QB, SQ = "minecraft:quartz_block", "minecraft:smooth_quartz"
OB, AME, CAL = "minecraft:obsidian", "minecraft:amethyst_block", "minecraft:calcite"
GLASS, TG, PG = "minecraft:glass", "minecraft:tinted_glass", "minecraft:purple_stained_glass"
SEA = "minecraft:sea_lantern"
BCH = "minecraft:chiseled_polished_blackstone"
BKS = "minecraft:bookshelf"
AIR = 0
ARENAS = []          # filled by register_arena()
FN = {}              # datapack function name -> text
NOTES = {}


# ------------------------------------------------------------------------------------------------ block-state helpers
def st(kind, facing, half="bottom"):
    return f"minecraft:{kind}_stairs[facing={facing},half={half},shape=straight,waterlogged=false]"


def slab(kind, t="bottom"):
    return f"minecraft:{kind}_slab[type={t},waterlogged=false]"


def dust(n="none", e="none", s="none", w="none"):
    return f"minecraft:redstone_wire[north={n},east={e},south={s},west={w},power=0]"


def repeater(facing, delay=1):
    return f"minecraft:repeater[delay={delay},facing={facing},locked=false,powered=false]"


def lever(face, facing):
    return f"minecraft:lever[face={face},facing={facing},powered=false]"


def button(kind, face, facing):
    return f"minecraft:{kind}_button[face={face},facing={facing},powered=false]"


def cmd_impulse(W, x, y, z, command):
    W.set(x, y, z, "minecraft:command_block[conditional=false,facing=up]")
    W.tile(x, y, z, {"id": "minecraft:command_block", "Command": command, "auto": Byte(0), "TrackOutput": Byte(0), "powered": Byte(0), "conditionMet": Byte(0),
                     "SuccessCount": 0, "LastOutput": "", "UpdateLastExecution": Byte(1), "LastExecution": Long(0)})


def dropper(W, x, y, z, facing, items):
    W.set(x, y, z, f"minecraft:dropper[facing={facing},triggered=false]")
    W.tile(x, y, z, {"id": "minecraft:dropper", "Items": [{"Slot": Byte(i), "id": nm, "count": c} for i, (nm, c) in enumerate(items)]})


def sign(W, x, y, z, lines, rot=0, wall=None):
    C.sign(W, x, y, z, lines, rot=rot, wall=wall, wood="crimson", color="purple")


def box(W, x0, y0, z0, x1, y1, z1, m):
    W.fill(x0, y0, z0, x1, y1, z0, m); W.fill(x0, y0, z1, x1, y1, z1, m); W.fill(x0, y0, z0, x0, y1, z1, m); W.fill(x1, y0, z0, x1, y1, z1, m)


def floor_lights(b, x0, z0, x1, z1, y, step=8, off=3):
    """sea lanterns embedded flush in the floor row (y-1): every cell of the room is within 8 blocks of a source (light >= 7), so nothing is dark enough to spawn mobs"""
    W = b.W
    for x in range(x0 + off, x1 + 1, step):
        for z in range(z0 + off, z1 + 1, step):
            if b.free(x, z, 1, 1):
                W.set(x, y - 1, z, SEA)


def room(b, name, x, y, z, w, d, h, door="south", wall_m=BR, door_w=3, site=True, sign_lines=None):
    V.room(b.W, x, y, z, w, d, h, wall_m=wall_m, door=door, lamp=True, door_w=door_w)
    if site:
        cx, cz = x + w // 2, z + d // 2
        px, pz = {"south": (cx, z + d - 1), "north": (cx, z), "east": (x + w - 1, cz), "west": (x, cz)}[door]
        b.sites[name] = (px, y, pz)
    if sign_lines:
        gx, gz, face = {"south": (x + w // 2 + 3, z + d, "south"), "north": (x + w // 2 + 3, z - 1, "north"), "east": (x + w, z + d // 2 + 3, "east"), "west": (x - 1, z + d // 2 + 3, "west")}[door]
        ox_, oz_ = {"south": (0, 1), "north": (0, -1), "east": (1, 0), "west": (-1, 0)}[door]
        sign(b.W, gx + ox_, y + 1, gz + oz_, sign_lines, wall=face)


def pillar(W, x, y, z, w, h, m, cap=None):
    W.fill(x, y, z, x + w - 1, y + h - 1, z + w - 1, m)
    if cap:
        W.fill(x, y + h, z, x + w - 1, y + h, z + w - 1, cap)


def checker_floor(W, x0, z0, x1, z1, y, a=BKC, b_=WHC, tile=4, edge=PUC):
    for z in range(z0, z1 + 1):
        for x in range(x0, x1 + 1):
            if edge and (x in (x0, x1) or z in (z0, z1)):
                W.set(x, y, z, edge)
            else:
                W.set(x, y, z, a if ((x - x0) // tile + (z - z0) // tile) % 2 == 0 else b_)


def register_arena(b, n, name, floor, x0, z0, x1, z1, ya):
    """declare arena n: region x0..x1, z0..z1, layers ya-1 .. ya+7 (9 layers). Replica is copied into B5 by b5()."""
    ARENAS.append(dict(n=n, name=name, floor=floor, x0=x0, z0=z0, x1=x1, z1=z1, ya=ya))


# ================================================================================================ ABOVE GROUND
def f1(b, Y, k):
    """F1 main tournament arena + reception.  Arena region 1 (64 x 64) sits under an open atrium that F2's spectator stands overlook."""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    # ---- main tournament arena (region 1): x128..191, z90..153
    ax0, az0, ax1, az1 = 128, 90, 191, 153
    checker_floor(W, ax0, az0, ax1, az1, Y - 1)
    W.fill(152, Y, 114, 167, Y, 129, PUC)                                         # central dais
    for (px, pz) in ((153, 115), (165, 115), (153, 127), (165, 127)):
        pillar(W, px, Y + 1, pz, 2, 6, OB, cap=AME)
    for (cx_, cz_, ln, ax_) in ((136, 100, 9, "x"), (174, 100, 9, "x"), (136, 143, 9, "x"), (174, 143, 9, "x"), (134, 120, 9, "z"), (187, 120, 9, "z"), (144, 112, 5, "z"), (177, 112, 5, "z"),
                               (144, 128, 5, "z"), (177, 128, 5, "z"), (152, 100, 7, "x"), (152, 143, 7, "x")):
        if ax_ == "x":
            W.fill(cx_, Y, cz_, cx_ + ln - 1, Y + 2, cz_ + 1, BKC)
        else:
            W.fill(cx_, Y, cz_, cx_ + 1, Y + 2, cz_ + ln - 1, BKC)
    for (px, pz) in ((131, 93), (187, 93), (131, 149), (187, 149), (159, 94), (159, 148)):
        pillar(W, px, Y, pz, 2, 4, QB, cap=PUC)
    # barrier ring around the arena + gates (south x156..163, west/east z118..125)
    ring = (ax0 - 1, az0 - 1, ax1 + 1, az1 + 1)
    for y in range(Y, Y + 5):
        box(W, ring[0], y, ring[1], ring[2], y, ring[3], PG if y > Y else BR)
    for y in range(Y, Y + 5):
        W.fill(156, y, ring[3], 163, y, ring[3], 0); W.fill(ring[0], y, 118, ring[0], y, 125, 0); W.fill(ring[2], y, 118, ring[2], y, 125, 0)
    W.fill(ring[0], Y + 5, ring[1], ring[2], Y + 5, ring[1], PUC); W.fill(ring[0], Y + 5, ring[3], ring[2], Y + 5, ring[3], PUC)
    W.fill(ring[0], Y + 5, ring[1], ring[0], Y + 5, ring[3], PUC); W.fill(ring[2], Y + 5, ring[1], ring[2], Y + 5, ring[3], PUC)
    for x in (156, 163):
        W.fill(x, Y, ring[3], x, Y + 5, ring[3], BCH)
    sign(W, 164, Y + 1, ring[3] + 1, ["MAIN TOURNAMENT", "ARENA  (reset 1)", "64 x 64", "referees: B1"], rot=8)
    # F2's floor (this room's roof) is cut open over the atrium; glass-fronted stands above
    W.fill(120, Y + 12, 82, 199, Y + 12, 161, 0)
    W.fill(120, Y - 1, 82, 199, Y - 1, 161, DT)
    for z in range(82, 162):
        for x in range(120, 200):
            if not (ax0 - 1 <= x <= ax1 + 1 and az0 - 1 <= z <= az1 + 1) and (x + z) % 3 == 0 and (x % 3 == 0):
                pass
    floor_lights(b, 120, 82, 199, 161, Y, 8, 0)
    register_arena(b, 1, "Main tournament arena", 1, ax0, az0, ax1, az1, Y)
    b.sites["F1 arena gate"] = (159, Y, ring[3] + 3)
    b.sites["F1 arena inside"] = (159, Y, 140)
    # ---- reception hall (lighting-circuit hall) x100..219 z262..283
    hx0, hx1, hz0, hz1 = 100, 219, 262, 283
    cy = Y + 6                                               # suspended ceiling layer
    W.fill(hx0 - 1, Y, hz0 - 1, hx1 + 1, cy + 2, hz0 - 1, WHC)           # north wall
    W.fill(hx0 - 1, Y, hz0 - 1, hx0 - 1, cy + 2, hz1, WHC); W.fill(hx1 + 1, Y, hz0 - 1, hx1 + 1, cy + 2, hz1, WHC)
    for yy in range(Y, Y + 5):
        W.fill(hx0 - 1, yy, 266, hx0 - 1, yy, 270, 0); W.fill(hx1 + 1, yy, 266, hx1 + 1, yy, 270, 0)     # side gates (to stair lobbies)
        W.fill(156, yy, hz0 - 1, 163, yy, hz0 - 1, 0)                                                    # north gate to the arena concourse
    W.fill(hx0, cy, hz0, hx1, cy, hz1, BR)                                       # ceiling layer
    W.fill(hx0, cy + 1, hz0, hx1, cy + 1, hz1, 0)                                # plenum
    W.fill(hx0, cy + 2, hz0, hx1, cy + 2, hz1, PUC)                              # plenum cover
    W.fill(hx0 - 1, cy + 1, hz0 - 1, hx1 + 1, cy + 1, hz0 - 1, WHC)
    rows = (266, 272, 278)
    for z in rows:
        for x in range(104, 217, 4):
            W.set(x, cy, z, "minecraft:redstone_lamp[lit=false]")
        for x in range(103, 218):
            if (x - 103) % 14 == 0:
                W.set(x, cy + 1, z, repeater("east"))
            else:
                W.set(x, cy + 1, z, dust(e="side", w="side") if x < 217 else dust(w="side"))
        W.set(102, cy + 1, z, dust(e="side", n="side" if z > 266 else "none", s="side" if z < 278 else "none"))
    for z in range(267, 278):
        if z not in rows:
            W.set(102, cy + 1, z, dust(n="side", s="side"))
    W.set(102, cy + 1, 272, dust(n="side", s="side", e="side"))
    W.set(102, cy, 272, PB)                                                     # ceiling block the lever powers
    W.set(102, cy - 1, 272, lever("ceiling", "east"))
    sign(W, 104, Y + 1, 271, ["RECEPTION LIGHTS", "lever on the ceiling", "(redstone lamps)"], wall="west") if False else None
    sign(W, 103, Y + 2, hz0, ["HALL LIGHTING", "lever overhead,", "west end", "(redstone lamps)"], wall="south")
    # hall ground lighting so it is never dark with the lamps off
    floor_lights(b, hx0, hz0, hx1, hz1, Y, 8, 2)
    # furnishings: reception desk wings, trophy plinths, banners, benches
    for (xa, xb) in ((136, 149), (170, 183)):
        W.fill(xa, Y, 274, xb, Y, 275, QB); W.fill(xa, Y + 1, 274, xb, Y + 1, 274, slab("quartz", "top")); W.fill(xa, Y + 1, 275, xb, Y + 1, 275, QB)
        for x in range(xa + 1, xb, 3):
            W.set(x, Y + 2, 275, "minecraft:purple_banner[rotation=0]") if False else None
    for i, xx in enumerate(range(108, 134, 6)):
        W.fill(xx, Y, 276, xx + 1, Y, 277, BR); W.set(xx, Y + 1, 276, "minecraft:gold_block"); W.set(xx + 1, Y + 1, 276, "minecraft:diamond_block")
        sign(W, xx, Y + 1, 278, ["CHAMPION", "SEASON %d" % (i + 1)], rot=8)
    for i, xx in enumerate(range(188, 214, 6)):
        W.fill(xx, Y, 276, xx + 1, Y, 277, BR); W.set(xx, Y + 1, 276, "minecraft:netherite_block"); W.set(xx + 1, Y + 1, 276, "minecraft:amethyst_block")
        sign(W, xx, Y + 1, 278, ["RUNNER-UP", "SEASON %d" % (i + 1)], rot=8)
    for x in range(110, 215, 12):
        if not (150 <= x <= 170):
            W.set(x, Y, 264, st("quartz", "south")); W.set(x + 1, Y, 264, st("quartz", "south"))
    sign(W, 147, Y + 1, 280, ["ABSTRACTERS", "A.B.S.T.R.A.C.T.E.R.S."], rot=8) if False else None
    sign(W, 150, Y + 1, 281, ["WELCOME TO", "ABSTRACTERS", "Minecraft PvP Academy"], rot=8)
    b.sites["F1 reception"] = (160, Y, 270)
    b.sites["F1 reception lever"] = (102, Y, 272)
    b.sites["F1 lighting hall"] = (110, Y, 270)
    # ---- west wing: Hall of Champions, locker rooms; east wing: medical, referees, weapons check
    room(b, "F1 locker room west", 48, Y, 190, 30, 24, 6, door="east", sign_lines=["LOCKER ROOM", "WEST TEAM"])
    room(b, "F1 locker room east", 242, Y, 190, 28, 24, 6, door="west", sign_lines=["LOCKER ROOM", "EAST TEAM"])
    for (x0_, x1_) in ((50, 76), (244, 268)):
        for x in range(x0_, x1_, 5):
            W.fill(x, Y, 192, x + 2, Y + 1, 192, "minecraft:iron_bars") if False else None
            C.chest(W, x, Y, 192, "south"); W.set(x + 1, Y, 192, st("quartz", "south"))
    room(b, "F1 medical bay", 48, Y, 232, 28, 20, 6, door="east", sign_lines=["MEDICAL", "BAY"])
    for x in range(50, 74, 6):
        V.bed(W, x, Y, 234, "south", "white")
    W.set(74, Y, 240, "minecraft:cauldron"); W.set(74, Y, 242, "minecraft:brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]")
    room(b, "F1 referee office", 242, Y, 232, 28, 20, 6, door="west", sign_lines=["REFEREES", "OFFICE"])
    for x in range(246, 266, 5):
        W.fill(x, Y, 236, x + 2, Y, 237, BR); W.set(x + 1, Y + 1, 236, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    room(b, "F1 trophy hall", 48, Y, 60, 60, 40, 8, door="south", sign_lines=["HALL OF", "CHAMPIONS"])
    for i, x in enumerate(range(52, 104, 8)):
        W.fill(x, Y, 64, x + 2, Y, 66, QB); W.set(x + 1, Y + 1, 65, "minecraft:gold_block" if i % 2 == 0 else "minecraft:diamond_block")
        W.set(x + 1, Y + 2, 65, "minecraft:end_rod[facing=up]")
    room(b, "F1 weapons check", 242, Y, 60, 30, 30, 6, door="west", sign_lines=["WEAPONS", "CHECK"])
    for x in range(246, 268, 4):
        W.set(x, Y, 64, "minecraft:grindstone[face=floor,facing=north]"); W.set(x + 1, Y, 64, "minecraft:smithing_table")
    # concourse benches / banners
    for x in range(52, 272, 14):
        if not (95 <= x <= 225):
            W.set(x, Y, 256, st("quartz", "north")); W.set(x + 1, Y, 256, st("quartz", "north"))
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)


def f2(b, Y, k):
    """F2 spectator stands: tiered, glass-fronted stands around the atrium over the F1 main arena"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    # glass-front wall on the rim of the atrium hole (x120..199, z82..161) 4 high
    for y in range(Y, Y + 5):
        box(W, 120, y, 82, 199, y, 161, PG)
    W.fill(120, Y + 5, 82, 199, Y + 5, 82, BCH); W.fill(120, Y + 5, 161, 199, Y + 5, 161, BCH)
    W.fill(120, Y + 5, 82, 120, Y + 5, 161, BCH); W.fill(199, Y + 5, 82, 199, Y + 5, 161, BCH)
    # tiers: three rows (rise 1) on every side, stairs facing the arena
    def tiers(side):
        for r in range(3):
            if side == "w":
                x = 119 - r; W.fill(x, Y, 82 - 3 + 0, x, Y + r, 161 + 3, BR) if False else None
            pass
    for r in range(3):
        # west / east: x decreasing / increasing away from the rim, rows span z 79..164
        for (x, face) in ((119 - r, "east"), (200 + r, "west")):
            for z in range(79, 165):
                if r > 0:
                    W.fill(x, Y, z, x, Y + r - 1, z, BR)
                W.set(x, Y + r, z, st("quartz", face))
        for (z, face) in ((81 - r, "south"), (162 + r, "north")):
            for x in range(120, 200):
                if r > 0:
                    W.fill(x, Y, z, x, Y + r - 1, z, BR)
                W.set(x, Y + r, z, st("quartz", face))
    # walkway behind the tiers + purple back wall panels; commentary booth
    for x in range(100, 220, 10):
        pillar(W, x, Y, 70, 1, 6, BR); pillar(W, x, Y, 172, 1, 6, BR)
    sign(W, 124, Y + 1, 76, ["SPECTATOR STANDS", "main arena (F1)", "glass-fronted"], rot=8)
    room(b, "F2 commentary booth", 150, Y, 52, 20, 12, 6, door="south", sign_lines=["COMMENTARY", "BOOTH"])
    for x in range(152, 168, 3):
        W.fill(x, Y, 55, x + 1, Y, 55, QB); W.set(x, Y + 1, 55, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    # lounges
    room(b, "F2 spectator lounge west", 48, Y, 100, 50, 40, 7, door="east", sign_lines=["SPECTATOR", "LOUNGE W"])
    room(b, "F2 spectator lounge east", 222, Y, 100, 48, 40, 7, door="west", sign_lines=["SPECTATOR", "LOUNGE E"])
    for (x0_, x1_, fc) in ((50, 94, "south"), (224, 266, "south")):
        for x in range(x0_, x1_, 5):
            W.set(x, Y, 102, st("purple_stained" if False else "quartz", fc)); W.set(x + 1, Y, 102, st("quartz", fc))
            W.set(x, Y, 138, "minecraft:purple_carpet")
    room(b, "F2 snack bar", 48, Y, 180, 40, 24, 6, door="east", sign_lines=["SNACK", "BAR"])
    W.fill(52, Y, 184, 80, Y, 185, QB)
    for x in range(54, 80, 4):
        C.chest(W, x, Y, 183, "south"); W.set(x + 1, Y, 183, "minecraft:barrel[facing=up,open=false]")
    room(b, "F2 stands west wing", 100, Y, 180, 110, 40, 6, door="south", sign_lines=["STANDS", "CONCOURSE"])
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F2 stands"] = (119, Y, 100)
    b.sites["F2 stands rim"] = (121, Y, 120)
    b.sites["F2 stands north"] = (160, Y, 79)
    # open the hall between stairs and stands: stands row top at Y+2 (headroom ok to Y+11)


def f3(b, Y, k):
    """F3 obstacle course: three parallel timed lanes: hurdles, platform hops at Y+4, wall climb on ladders, balance beam, drop gate"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    for lane, lx in enumerate((60, 118, 176)):
        # lane floor stripe
        W.fill(lx, Y - 1, 50, lx + 15, Y - 1, 240, BKC if lane % 2 == 0 else PUC)
        for z in range(50, 241, 2):
            W.set(lx, Y - 1, z, PT)
        # start gate (south z240)
        W.fill(lx, Y, 242, lx, Y + 4, 242, BCH); W.fill(lx + 15, Y, 242, lx + 15, Y + 4, 242, BCH); W.fill(lx, Y + 5, 242, lx + 15, Y + 5, 242, PUC)
        sign(W, lx + 3, Y + 1, 244, ["LANE %d" % (lane + 1), "START"], rot=8)
        # side rails (glass pane walls 3 high) to keep lanes separate, open at the ends
        for y in range(Y, Y + 3):
            W.fill(lx - 1, y, 52, lx - 1, y, 238, "minecraft:purple_stained_glass_pane[east=false,north=true,south=true,waterlogged=false,west=false]") if False else W.fill(lx - 1, y, 52, lx - 1, y, 238, PG)
        # 1. hurdles z 230..204  (1 high steps with 2-wide gap)
        for z in range(232, 205, -5):
            W.fill(lx + 1, Y, z, lx + 14, Y, z, BR)
        # 2. platform hops: 2x2 platforms at height Y+4, gaps of 2 (jumpable); entry ladder from the lane, descent stairs at the end
        for i in range(8):
            z = 196 - i * 6
            W.fill(lx + 6, Y + 3, z, lx + 8, Y + 3, z + 1, BKC if i % 2 == 0 else PUC)
        # approach ladder at z200 (block behind) and a platform
        W.fill(lx + 5, Y, 199, lx + 5, Y + 3, 199, BR)
        for y in range(Y, Y + 4):
            W.set(lx + 6, y, 199, "minecraft:ladder[facing=south,waterlogged=false]") if False else None
        for y in range(Y, Y + 4):
            W.set(lx + 6, y, 201, "minecraft:ladder[facing=north,waterlogged=false]")
        W.fill(lx + 5, Y, 202, lx + 7, Y + 3, 202, BR) if False else None
        W.fill(lx + 5, Y, 202, lx + 8, Y + 3, 202, BR)
        W.fill(lx + 6, Y + 3, 199, lx + 8, Y + 3, 200, BKC)
        # descent: stairs from last platform (z 196-7*6 = 154) down toward -z
        for i in range(3):
            W.set(lx + 7, Y + 2 - i, 150 - i, st("quartz", "north")); W.fill(lx + 7, Y, 150 - i, lx + 7, Y + 1 - i, 150 - i, BR) if (Y + 1 - i >= Y) else None
        # 3. wall climb at z 130: 7 high wall with a ladder on the south face, stairs down on the north
        W.fill(lx + 1, Y, 130, lx + 14, Y + 6, 131, BKC)
        for y in range(Y, Y + 7):
            W.set(lx + 3, y, 129, "minecraft:ladder[facing=south,waterlogged=false]")
        W.fill(lx + 3, Y + 7, 130, lx + 3, Y + 7, 131, slab("polished_blackstone_brick", "bottom")) if False else None
        W.fill(lx + 1, Y + 7, 130, lx + 14, Y + 7, 131, PUC)
        for i in range(7):
            W.set(lx + 10, Y + 6 - i, 132 + i, st("quartz", "south")); W.fill(lx + 10, Y, 132 + i, lx + 10, Y + 5 - i, 132 + i, BR) if 5 - i >= 0 else None
        # 4. balance beam at Y+4 (slabs 1 wide, 14 long) between two posts
        W.fill(lx + 7, Y, 110, lx + 7, Y + 3, 110, BR); W.fill(lx + 7, Y, 94, lx + 7, Y + 3, 94, BR)
        for z in range(95, 110):
            W.set(lx + 7, Y + 3, z, slab("polished_blackstone_brick", "top")) if False else W.set(lx + 7, Y + 3, z, PUC)
        W.fill(lx + 7, Y + 3, 94, lx + 7, Y + 3, 94, BKC)
        # ladders up to beam start and stairs off at end
        for y in range(Y, Y + 3):
            W.set(lx + 6, y, 110, "minecraft:ladder[facing=west,waterlogged=false]") if False else None
        for i in range(3):
            W.set(lx + 7, Y + i, 111 + (2 - i) + 0, st("quartz", "north")) if False else None
        W.set(lx + 7, Y, 111, st("quartz", "north")) if False else None
        # beam access: stair blocks at south end, steps up to the beam top
        W.set(lx + 7, Y, 113, st("quartz", "north")); W.set(lx + 7, Y + 1, 112, st("quartz", "north")); W.fill(lx + 7, Y, 112, lx + 7, Y, 112, BR)
        W.set(lx + 7, Y + 2, 111, st("quartz", "north")); W.fill(lx + 7, Y, 111, lx + 7, Y + 1, 111, BR)
        W.set(lx + 7, Y + 2, 110, BR) if False else None
        W.fill(lx + 7, Y + 2, 110, lx + 7, Y + 2, 110, BR)
        # step down at the north end of the beam
        W.set(lx + 7, Y + 2, 93, st("quartz", "north")); W.fill(lx + 7, Y, 93, lx + 7, Y + 1, 93, BR)
        W.set(lx + 7, Y + 1, 92, st("quartz", "north")); W.fill(lx + 7, Y, 92, lx + 7, Y, 92, BR)
        W.set(lx + 7, Y, 91, st("quartz", "north")) if False else None
        # 5. finish gate (z 60)
        W.fill(lx, Y, 60, lx, Y + 4, 60, BCH); W.fill(lx + 15, Y, 60, lx + 15, Y + 4, 60, BCH); W.fill(lx, Y + 5, 60, lx + 15, Y + 5, 60, PUC)
        W.fill(lx + 1, Y + 4, 60, lx + 14, Y + 4, 60, "minecraft:white_concrete") if False else None
        sign(W, lx + 3, Y + 1, 58, ["FINISH", "LANE %d" % (lane + 1)], rot=0)
        b.sites["F3 lane %d start" % (lane + 1)] = (lx + 8, Y, 240)
        b.sites["F3 lane %d finish" % (lane + 1)] = (lx + 8, Y, 56)
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F3 course"] = (190, Y, 250)
    # coaches' shelter
    room(b, "F3 coaches room", 236, Y, 60, 30, 24, 6, door="west", sign_lines=["COACHES", "ROOM"])
    sign(W, 90, Y + 1, 250, ["OBSTACLE COURSE", "3 lanes: hurdles,", "hops, wall, beam"], rot=8)


def f4(b, Y, k):
    """F4 general PvP arenas: arena A (region 2) and arena B (region 3), 32 x 32 each, plus duel pods"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    for (n, name, ax0, az0, tag) in ((2, "General arena A", 56, 100, "A"), (3, "General arena B", 232, 100, "B")):
        ax1, az1 = ax0 + 31, az0 + 31
        checker_floor(W, ax0, az0, ax1, az1, Y - 1, a=BKC, b_=PUC, tile=4, edge=WHC)
        for (dx, dz) in ((6, 6), (24, 6), (6, 24), (24, 24)):
            pillar(W, ax0 + dx, Y, az0 + dz, 2, 5, OB if tag == "A" else BR, cap=AME)
        W.fill(ax0 + 12, Y, az0 + 15, ax0 + 19, Y + 2, az0 + 16, BKC)
        W.fill(ax0 + 15, Y, az0 + 8, ax0 + 16, Y + 2, az0 + 12, WHC); W.fill(ax0 + 15, Y, az0 + 19, ax0 + 16, Y + 2, az0 + 23, WHC)
        W.fill(ax0 + 13, Y, az0 + 13, ax0 + 18, Y, az0 + 18, PT)
        for y in range(Y, Y + 6):
            box(W, ax0 - 1, y, az0 - 1, ax1 + 1, y, az1 + 1, PG if y > Y else BR)
        for y in range(Y, Y + 4):
            W.fill(ax0 + 14, y, az1 + 1, ax0 + 17, y, az1 + 1, 0)                # gate south
            W.fill(ax0 - 1 if tag == "B" else ax1 + 1, y, az0 + 14, ax0 - 1 if tag == "B" else ax1 + 1, y, az0 + 17, 0)   # gate toward the middle
        box(W, ax0 - 1, Y + 6, az0 - 1, ax1 + 1, Y + 6, az1 + 1, PUC)
        sign(W, ax0 + 18, Y + 1, az1 + 3, ["GENERAL PVP", "ARENA %s (reset %d)" % (tag, n)], rot=8)
        register_arena(b, n, name, 4, ax0, az0, ax1, az1, Y)
        b.sites["F4 arena %s gate" % tag] = (ax0 + 15, Y, az1 + 3)
        b.sites["F4 arena %s inside" % tag] = (ax0 + 15, Y, az1 - 3)
    # duel pods: 12 pods of 10 x 10 (not on the reset system)
    for i in range(6):
        for j in range(2):
            x = 110 + i * 16 if False else 104 + i * 18
            z = 60 + j * 0
    for i in range(6):
        x = 104 + i * 18
        room(b, "F4 duel pod %d" % (i + 1), x, Y, 60, 14, 14, 7, door="south", site=(i == 0), sign_lines=["DUEL POD", "%d" % (i + 1)] if i < 2 else None)
        room(b, "F4 duel pod %d" % (i + 7), x, Y, 150, 14, 14, 7, door="north", site=(i == 0))
    room(b, "F4 match control", 130, Y, 205, 60, 24, 7, door="south", sign_lines=["MATCH", "CONTROL"])
    for x in range(134, 186, 6):
        W.fill(x, Y, 208, x + 2, Y, 208, QB); W.set(x + 1, Y + 1, 208, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F4 concourse"] = (160, Y, 235)


def f5(b, Y, k):
    """F5 crystal PvP arena (region 4) 48 x 48. Obsidian pillars (no bedrock). End crystals are ENTITIES: pedestal tops are marked (end_rod + sign), datapack summons them."""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    ax0, az0, ax1, az1 = 56, 150, 103, 197
    checker_floor(W, ax0, az0, ax1, az1, Y - 1, a=BKC, b_=PT, tile=6, edge=WHC)
    peds = []
    hs = [3, 5, 4, 6, 3, 5, 6, 4, 5, 3, 6, 4]
    n = 0
    for i, gx in enumerate(range(ax0 + 6, ax1 - 4, 8)):
        for j, gz in enumerate(range(az0 + 6, az1 - 4, 8)):
            h = hs[(i * 3 + j) % len(hs)] + (1 if (i + j) % 2 else 0)
            pillar(W, gx, Y, gz, 2, h, OB)
            # pedestal on top: obsidian block carrying an end crystal (entity) - marker end_rod beside
            W.set(gx, Y + h, gz, OB)
            peds.append((gx, Y + h + 1, gz))
            n += 1
    # floor pedestals at the four spawn corners
    for (px, pz) in ((ax0 + 2, az0 + 2), (ax1 - 2, az0 + 2), (ax0 + 2, az1 - 2), (ax1 - 2, az1 - 2)):
        W.set(px, Y - 1, pz, OB); peds.append((px, Y, pz))
    NOTES["crystal_pedestals"] = peds
    for y in range(Y, Y + 8):
        box(W, ax0 - 1, y, az0 - 1, ax1 + 1, y, az1 + 1, PG if y > Y else BR)
    for y in range(Y, Y + 5):
        W.fill(ax0 + 22, y, az1 + 1, ax0 + 25, y, az1 + 1, 0)
        W.fill(ax1 + 1, y, az0 + 22, ax1 + 1, y, az0 + 25, 0)
    box(W, ax0 - 1, Y + 8, az0 - 1, ax1 + 1, Y + 8, az1 + 1, PUC)
    sign(W, ax0 + 27, Y + 1, az1 + 3, ["CRYSTAL PVP", "ARENA (reset 4)", "end crystals are", "summoned by datapack"], rot=8)
    register_arena(b, 4, "Crystal PvP arena", 5, ax0, az0, ax1, az1, Y)
    b.sites["F5 arena gate"] = (ax0 + 23, Y, az1 + 3)
    b.sites["F5 arena inside"] = (ax0 + 23, Y, az1 - 3)
    room(b, "F5 crystal briefing", 150, Y, 160, 50, 30, 7, door="south", sign_lines=["CRYSTAL", "BRIEFING"])
    for x in range(154, 196, 8):
        W.fill(x, Y, 164, x + 2, Y, 164, QB); W.set(x + 1, Y + 1, 164, OB)
    room(b, "F5 supply room", 150, Y, 100, 50, 24, 7, door="south", sign_lines=["CRYSTAL", "SUPPLY"])
    for x in range(154, 196, 5):
        C.chest(W, x, Y, 102, "south", items=[("minecraft:end_crystal", 16), ("minecraft:obsidian", 32), ("minecraft:totem_of_undying", 4)])
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F5 concourse"] = (160, Y, 235)


def f6(b, Y, k):
    """F6 mace PvP arena (region 5) 48 x 48: tall step-towers for smash attacks, landing pads, cover"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    ax0, az0, ax1, az1 = 216, 150, 263, 197
    checker_floor(W, ax0, az0, ax1, az1, Y - 1, a=BKC, b_=WHC, tile=6, edge=PUC)
    for (tx, tz) in ((ax0 + 6, az0 + 6), (ax1 - 10, az0 + 6), (ax0 + 6, az1 - 10), (ax1 - 10, az1 - 10), (ax0 + 20, az0 + 20)):
        W.fill(tx, Y, tz, tx + 3, Y + 7, tz + 3, BR)
        W.fill(tx - 1, Y + 7, tz - 1, tx + 4, Y + 7, tz + 4, PUC)
        for i in range(7):                                                 # stair run on the south side
            W.set(tx + 1, Y + i, tz + 4 + (6 - i), st("quartz", "north")); W.fill(tx + 1, Y, tz + 4 + (6 - i), tx + 1, Y + i - 1, tz + 4 + (6 - i), BR) if i > 0 else None
        W.fill(tx + 1, Y + 7, tz + 4, tx + 1, Y + 7, tz + 4, PUC)
        for dx in (-1, 4):
            for dz in (-1, 4):
                W.set(tx + dx, Y + 8, tz + dz, "minecraft:polished_blackstone_brick_wall[up=true,north=false,south=false,east=false,west=false,waterlogged=false]") if False else None
    for (cx_, cz_) in ((ax0 + 14, az0 + 3), (ax0 + 28, az0 + 3), (ax0 + 14, az1 - 3), (ax0 + 28, az1 - 3), (ax0 + 3, az0 + 24), (ax1 - 3, az0 + 24)):
        W.fill(cx_, Y, cz_, cx_ + 1, Y + 1, cz_ + 1, "minecraft:hay_block[axis=y]")           # landing bales
    for (cx_, cz_) in ((ax0 + 12, az0 + 12), (ax0 + 33, az0 + 12), (ax0 + 12, az0 + 33), (ax0 + 33, az0 + 33)):
        W.fill(cx_, Y, cz_, cx_ + 2, Y + 2, cz_, BKC)
    for y in range(Y, Y + 11):
        box(W, ax0 - 1, y, az0 - 1, ax1 + 1, y, az1 + 1, PG if y > Y else BR)
    for y in range(Y, Y + 5):
        W.fill(ax0 + 22, y, az1 + 1, ax0 + 25, y, az1 + 1, 0)
        W.fill(ax0 - 1, y, az0 + 22, ax0 - 1, y, az0 + 25, 0)
    box(W, ax0 - 1, Y + 11, az0 - 1, ax1 + 1, Y + 11, az1 + 1, PUC)
    sign(W, ax0 + 27, Y + 1, az1 + 3, ["MACE ARENA", "(reset 5)", "towers 8 high"], rot=8)
    register_arena(b, 5, "Mace arena", 6, ax0, az0, ax1, az1, Y)
    b.sites["F6 arena gate"] = (ax0 + 23, Y, az1 + 3)
    b.sites["F6 arena inside"] = (ax0 + 23, Y, az1 - 3)
    room(b, "F6 mace armory", 100, Y, 150, 60, 30, 7, door="south", sign_lines=["MACE", "ARMORY"])
    for x in range(104, 156, 6):
        C.chest(W, x, Y, 152, "south", items=[("minecraft:mace", 1), ("minecraft:wind_charge", 64), ("minecraft:elytra", 1)])
    room(b, "F6 mace lecture hall", 100, Y, 100, 60, 30, 7, door="south", sign_lines=["MACE", "LECTURES"])
    for z in range(104, 124, 4):
        for x in range(106, 154, 3):
            W.set(x, Y, z, st("quartz", "north"))
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F6 concourse"] = (160, Y, 235)


def f7(b, Y, k):
    """F7 archery range: 12 lanes (4 wide) shooting north at real `target` blocks (bank = region 6, 48 x 16), three firing lines"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    lx0, lx1 = 112, 159
    rz0, rz1 = 44, 59                                           # target field (region 6)
    W.fill(lx0, Y - 1, rz0, lx1, Y - 1, 150, BKC)
    for z in range(rz0, 151, 4):
        W.fill(lx0, Y - 1, z, lx1, Y - 1, z, PT)
    for lane in range(12):
        xc = lx0 + lane * 4 + 1
        zt = 46 + (lane % 3) * 5                                  # staggered distances so no lane is shadowed
        for dy in (1, 2):
            W.set(xc, Y + dy, zt, "minecraft:target")
            W.set(xc + 1, Y + dy, zt, "minecraft:target")
        W.fill(xc, Y, zt, xc + 1, Y, zt, "minecraft:hay_block[axis=y]")
        W.fill(xc, Y + 3, zt, xc + 1, Y + 3, zt, "minecraft:purple_wool") if False else None
    W.fill(lx0, Y, rz0 - 1, lx1, Y + 5, rz0 - 1, PUC)           # backstop
    W.fill(lx0, Y, rz0 - 2, lx1, Y + 5, rz0 - 2, BR)
    for lane in range(13):                                      # lane dividers (glass), rz1+1 .. 148
        x = lx0 + lane * 4 - (1 if lane == 12 else 0)
        for y in range(Y, Y + 2):
            W.fill(min(x, lx1 + 1), y, rz0, min(x, lx1 + 1), y, 148, PG)
    for line_z, lbl in ((112, "20 m"), (132, "40 m"), (148, "60 m")):
        W.fill(lx0, Y - 1, line_z, lx1, Y - 1, line_z, WHC)
        for lane in range(12):
            sign(W, lx0 + lane * 4 + 2, Y, line_z + 1, ["LANE %d" % (lane + 1), lbl], rot=0) if line_z == 148 else None
    # shooting booths
    for lane in range(12):
        xb = lx0 + lane * 4
        W.fill(xb + 1, Y, 152, xb + 2, Y, 152, QB); W.set(xb + 1, Y + 1, 152, "minecraft:lectern[facing=north,has_book=false,powered=false]")
    # equipment hut + range office
    room(b, "F7 range office", 190, Y, 140, 40, 24, 7, door="west", sign_lines=["RANGE", "OFFICE"])
    for x in range(194, 226, 5):
        C.chest(W, x, Y, 142, "south", items=[("minecraft:bow", 1), ("minecraft:arrow", 64), ("minecraft:crossbow", 1), ("minecraft:spectral_arrow", 32)])
    room(b, "F7 archery classroom", 48, Y, 140, 50, 30, 7, door="east", sign_lines=["ARCHERY", "CLASSROOM"])
    for z in range(144, 164, 4):
        for x in range(52, 90, 3):
            W.set(x, Y, z, st("quartz", "east"))
    sign(W, 118, Y + 1, 150, ["ARCHERY RANGE", "12 lanes, real target", "blocks (reset 6)"], rot=8)
    # firing positions can also be reached from the stands: open concourse
    register_arena(b, 6, "Archery target field", 7, lx0, rz0, lx1, rz1, Y)
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F7 firing line"] = (lx0 + 2, Y, 150)
    b.sites["F7 range"] = (lx0 + 2, Y, 120)
    b.sites["F7 concourse"] = (160, Y, 235)


def f8(b, Y, k):
    """F8 armory: weapon racks (real chests with items), grindstones, anvils, smithing tables, repair bay"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    cats = [("SWORDS", [("minecraft:diamond_sword", 1), ("minecraft:netherite_sword", 1), ("minecraft:iron_sword", 1)]),
            ("AXES / MACES", [("minecraft:diamond_axe", 1), ("minecraft:netherite_axe", 1), ("minecraft:mace", 1)]),
            ("BOWS", [("minecraft:bow", 1), ("minecraft:crossbow", 1), ("minecraft:arrow", 64), ("minecraft:spectral_arrow", 64)]),
            ("ARMOR", [("minecraft:diamond_helmet", 1), ("minecraft:diamond_chestplate", 1), ("minecraft:diamond_leggings", 1), ("minecraft:diamond_boots", 1)]),
            ("SHIELDS", [("minecraft:shield", 1), ("minecraft:totem_of_undying", 1)]),
            ("SUPPLIES", [("minecraft:golden_apple", 16), ("minecraft:cooked_beef", 64), ("minecraft:ender_pearl", 16), ("minecraft:potion", 1)])]
    for i, (nm, items) in enumerate(cats):
        z = 46 + i * 24
        room(b, "F8 %s bay" % nm.lower(), 52, Y, z, 150, 16, 7, door="south", site=True, sign_lines=[nm, "ARMORY"])
        for x in range(56, 200, 4):
            C.chest(W, x, Y, z + 1, "south", items=items * 3 if len(items) < 6 else items)
            W.set(x + 1, Y, z + 1, "minecraft:barrel[facing=up,open=false]")
            W.fill(x, Y + 1, z + 1, x + 1, Y + 1, z + 1, 0)
        for x in range(56, 200, 12):
            W.set(x + 2, Y, z + 8, "minecraft:grindstone[face=floor,facing=north]") if i % 2 == 0 else W.set(x + 2, Y, z + 8, "minecraft:smithing_table")
    room(b, "F8 repair bay", 215, Y, 46, 55, 40, 7, door="west", sign_lines=["REPAIR", "BAY"])
    for x in range(219, 266, 6):
        W.set(x, Y, 50, "minecraft:anvil[facing=east]"); W.set(x + 1, Y, 50, "minecraft:grindstone[face=floor,facing=north]")
        W.set(x, Y, 54, "minecraft:smithing_table"); W.set(x + 1, Y, 54, "minecraft:enchanting_table")
        W.set(x, Y, 58, "minecraft:stonecutter[facing=north]"); W.set(x + 1, Y, 58, "minecraft:loom[facing=north]")
    room(b, "F8 armorer office", 215, Y, 100, 55, 30, 7, door="west", sign_lines=["ARMORER", "OFFICE"])
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F8 concourse"] = (160, Y, 235)
    b.sites["F8 armory"] = (130, Y, 60)


def f9(b, Y, k):
    """F9 member barracks: 3 pair-blocks of 19 four-bed rooms, mess hall, gym, commons"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    cols = ["purple", "white", "black"]
    n = 0
    for pair, a in enumerate((44, 72, 100)):
        for i in range(19):
            x = 52 + 11 * i
            for (z, door) in ((a, "south"), (a + 14, "north")):
                V.room(W, x, Y, z, 10, 9, 6, wall_m=BR, door=door, lamp=True, door_w=2)
                zz = z if door == "south" else z + 8
                for bx in (x + 1, x + 3, x + 5, x + 7):
                    # beds against the far wall, head toward the wall
                    if door == "south":
                        V.bed(W, bx, Y, z, "south", cols[(bx + z) % 3])
                    else:
                        V.bed(W, bx, Y, z + 8, "north", cols[(bx + z) % 3])
                    n += 1
                cz = z + 4
                C.chest(W, x + 8, Y, cz, "west"); W.set(x + 8, Y, cz + 1, "minecraft:barrel[facing=up,open=false]")
        b.sites["F9 barracks corridor %d" % (pair + 1)] = (160, Y, a + 11)
    b.notes.append("F9: %d beds in %d rooms" % (n, n // 4))
    # mess hall, gym, commons (south of the dorm blocks)
    room(b, "F9 mess hall", 52, Y, 150, 80, 40, 8, door="east", sign_lines=["MESS", "HALL"])
    for z in range(154, 186, 6):
        for x in range(56, 126, 8):
            W.fill(x, Y, z, x + 3, Y, z, QB); W.set(x, Y, z - 1, st("quartz", "south")); W.set(x + 3, Y, z + 1, st("quartz", "north"))
    for x in range(56, 126, 6):
        W.set(x, Y, 191, "minecraft:smoker[facing=south,lit=false]") if False else None
    W.set(60, Y, 188, "minecraft:smoker[facing=south,lit=false]"); W.set(62, Y, 188, "minecraft:furnace[facing=south,lit=false]"); W.set(64, Y, 188, "minecraft:blast_furnace[facing=south,lit=false]")
    room(b, "F9 gym", 150, Y, 150, 60, 40, 8, door="west", sign_lines=["TRAINING", "GYM"])
    for x in range(156, 204, 8):
        W.fill(x, Y, 156, x + 2, Y, 156, BR); W.set(x + 1, Y + 1, 156, "minecraft:iron_block"); W.set(x, Y, 170, "minecraft:target"); W.set(x + 1, Y, 170, "minecraft:hay_block[axis=y]")
    room(b, "F9 commons", 215, Y, 150, 50, 40, 7, door="west", sign_lines=["MEMBER", "COMMONS"])
    for x in range(220, 260, 7):
        W.fill(x, Y, 158, x + 2, Y, 158, QB); W.set(x + 1, Y + 1, 158, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F9 concourse"] = (160, Y, 235)
    b.sites["F9 barracks"] = (160, Y, 55)


def f10(b, Y, k):
    """F10 commander's suite (+ hidden piston door to the war-room vault), briefing deck, roof stairs and airship dock approach"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    # ---- suite: x90..229, z170..250 interior; walls x89, x230, z169, z251
    sx0, sx1, sz0, sz1 = 90, 229, 170, 250
    W.fill(sx0 - 1, Y, sz0 - 1, sx1 + 1, Y + 8, sz0 - 1, BR); W.fill(sx0 - 1, Y, sz1 + 1, sx1 + 1, Y + 8, sz1 + 1, BR)
    W.fill(sx0 - 1, Y, sz0 - 1, sx0 - 1, Y + 8, sz1 + 1, BR); W.fill(sx1 + 1, Y, sz0 - 1, sx1 + 1, Y + 8, sz1 + 1, BR)
    W.fill(sx0, Y + 8, sz0, sx1, Y + 8, sz1, BR)
    for y in range(Y, Y + 4):
        W.fill(154, y, sz1 + 1, 165, y, sz1 + 1, 0)                        # grand south entrance (12 wide)
    for x in range(154, 166):
        W.set(x, Y + 4, sz1 + 1, PUC)
    sign(W, 167, Y + 1, sz1 + 2, ["HIGH COMMANDER", "SUITE"], wall="south")
    W.fill(sx0, Y - 1, sz0, sx1, Y - 1, sz1, "minecraft:polished_deepslate")
    # rooms inside the suite (partition walls 1 thick with 3-wide doors)
    def wall_x(x, z0_, z1_, gaps=()):
        W.fill(x, Y, z0_, x, Y + 7, z1_, BR)
        for (g0, g1) in gaps:
            W.fill(x, Y, g0, x, Y + 2, g1, 0)
    def wall_z(z, x0_, x1_, gaps=()):
        W.fill(x0_, Y, z, x1_, Y + 7, z, BR)
        for (g0, g1) in gaps:
            W.fill(g0, Y, z, g1, Y + 2, z, 0)
    # the hidden-door wall: z=205..207 (3 thick) across x90..229; north side (z170..204) rooms, south (z208..250) lounge/office
    HZ = 207
    for z in (HZ - 1, HZ, HZ + 1):
        W.fill(sx0, Y, z, sx1, Y + 7, z, BR)
    for y in range(Y, Y + 6):
        W.fill(128, y, HZ + 1, 200, y, HZ + 1, BKS)                         # bookshelf face on the lounge side
    W.fill(128, Y + 6, HZ + 1, 200, Y + 6, HZ + 1, BCH)
    # ordinary doors through the hidden-door wall (so the suite is walkable): west x96..98 and east x221..223
    for xg in ((96, 98), (221, 223)):
        for z in (HZ - 1, HZ, HZ + 1):
            W.fill(xg[0], Y, z, xg[1], Y + 2, z, 0)
    # --- HIDDEN PISTON DOOR (west->east mechanism along x at z=HZ, door column x=160, front (lounge) side +z)
    X0 = 160
    for y in (Y, Y + 1):
        W.set(X0, y, HZ, BKS)                                              # plug (2 blocks, movable bookshelves)
        W.set(X0, y, HZ + 1, 0)                                            # front niche (1 deep) - looks like a shelf alcove
        W.set(X0, y, HZ - 1, 0)                                            # back passage
        W.set(X0 + 1, y, HZ, "minecraft:piston_head[facing=west,short=false,type=sticky]")
        W.set(X0 + 2, y, HZ, "minecraft:sticky_piston[extended=true,facing=west]")
    W.set(X0 + 3, Y, HZ, PB); W.set(X0 + 3, Y + 1, HZ, dust(e="side"))
    W.set(X0 + 4, Y, HZ, PB); W.set(X0 + 4, Y + 1, HZ, dust(e="side", w="side"))
    W.set(X0 + 5, Y, HZ, PB); W.set(X0 + 5, Y + 1, HZ, "minecraft:redstone_wall_torch[facing=west,lit=true]")
    W.set(X0 + 6, Y, HZ, PB); W.set(X0 + 6, Y + 1, HZ, BKS)                 # S = bookshelf the levers power
    W.set(X0 + 6, Y + 1, HZ + 1, lever("wall", "south"))                    # front lever, in a one-cell recess of the bookshelf face
    W.set(X0 + 6, Y + 1, HZ - 1, lever("wall", "north"))                    # back lever (inside the vault)
    b.sites["F10 hidden door front"] = (X0, Y, HZ + 3)
    b.sites["F10 hidden lever front"] = (X0 + 6, Y, HZ + 2)
    sign(W, X0 + 3, Y + 1, HZ + 2, ["WAR ROOM", "ARCHIVE (restricted)"], rot=8) if False else None
    # vault (war-room armory) behind the wall: x140..189, z171..203
    vx0, vx1, vz0, vz1 = 140, 189, 171, 203
    box(W, vx0 - 1, Y, vz0 - 1, vx1 + 1, Y + 7, vz1 + 1, BR) if False else None
    W.fill(vx0 - 1, Y, vz0 - 1, vx1 + 1, Y + 7, vz0 - 1, BR)
    W.fill(vx0 - 1, Y, vz0 - 1, vx0 - 1, Y + 7, HZ - 2, BR); W.fill(vx1 + 1, Y, vz0 - 1, vx1 + 1, Y + 7, HZ - 2, BR)
    W.fill(vx0, Y + 8, vz0, vx1, Y + 8, vz1, BR) if False else None
    for z in range(vz0, vz1 + 1, 6):
        for x in range(vx0 + 2, vx1, 6):
            W.set(x, Y + 7, z, SEA)
    W.fill(vx0, Y + 7, vz0, vx1, Y + 7, vz1, BR)
    for x in range(vx0 + 2, vx1, 6):
        for z in range(vz0 + 1, vz1, 6):
            W.set(x, Y + 6, z, SEA)
    W.fill(145, Y + 3, 172, 147, Y + 3, 172, "minecraft:end_rod[facing=south]") if False else None
    for x in range(144, 186, 4):
        C.chest(W, x, Y, 172, "south", items=[("minecraft:netherite_sword", 1), ("minecraft:netherite_chestplate", 1), ("minecraft:golden_apple", 8), ("minecraft:ender_pearl", 16)])
    sign(W, 164, Y + 1, 190, ["COMMANDER'S", "RESERVE", "(hidden door)"], rot=8)
    # --- visible suite rooms (office, bedroom, lounge, bath, war room)
    # office (x92..127, z171..203) with desk
    W.fill(sx0, Y, 171, 127, Y, 171, 0)
    wall_x(128, 170, 204, gaps=((186, 190),))
    W.fill(94, Y, 176, 104, Y, 177, "minecraft:dark_oak_planks") if False else None
    W.fill(94, Y, 176, 104, Y, 177, BKC); W.fill(94, Y + 1, 176, 104, Y + 1, 176, slab("quartz", "bottom"))
    C.chest(W, 95, Y + 1, 177, "south"); W.set(103, Y + 1, 177, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    W.set(99, Y, 180, st("quartz", "north"))
    for x in range(93, 126, 4):
        W.fill(x, Y, 200, x, Y + 3, 200, BKS)
    W.fill(112, Y, 190, 118, Y, 195, "minecraft:purple_carpet") if False else None
    # bedroom east (x190..227, z171..203)
    wall_x(188, 170, 204, gaps=((186, 190),))
    V.bed(W, 205, Y, 174, "south", "purple"); V.bed(W, 208, Y, 174, "south", "white")
    C.chest(W, 203, Y, 175, "south"); C.chest(W, 211, Y, 175, "south")
    for x in range(194, 226, 6):
        W.set(x, Y, 200, "minecraft:purple_carpet")
    W.fill(213, Y, 190, 224, Y, 192, "minecraft:purple_carpet")
    # lounge / war-room south of the hidden-door wall (z208..250)
    W.fill(110, Y, 232, 125, Y, 232, QB) if False else None
    for (x0_, z0_) in ((110, 216), (180, 216)):
        W.fill(x0_, Y, z0_, x0_ + 15, Y, z0_ + 6, "minecraft:purple_carpet")
        for dx in (0, 5, 10):
            W.set(x0_ + dx, Y, z0_ - 1, st("quartz", "south")); W.set(x0_ + dx, Y, z0_ + 7, st("quartz", "north"))
    # war table: map-like mosaic with lecterns, command blocks absent (static)
    W.fill(140, Y, 225, 180, Y, 240, "minecraft:cartography_table") if False else None
    W.fill(142, Y, 224, 178, Y, 240, BKC)
    for x in range(142, 179):
        for z in range(224, 241):
            if (x + z) % 7 == 0:
                W.set(x, Y, z, PUC)
    W.fill(142, Y + 1, 224, 178, Y + 1, 224, slab("polished_blackstone_brick", "bottom")) if False else None
    for x in range(146, 176, 6):
        W.set(x, Y + 1, 222, "minecraft:lectern[facing=south,has_book=false,powered=false]")
        W.set(x, Y + 1, 242, "minecraft:lectern[facing=north,has_book=false,powered=false]")
    W.set(160, Y + 1, 232, "minecraft:end_rod[facing=up]")
    # lamps in suite
    for x in range(sx0 + 4, sx1, 8):
        for z in range(sz0 + 4, sz1, 8):
            W.set(x, Y + 7, z, SEA)
    # --- command deck north: briefing theatre
    for r, z in enumerate(range(50, 100, 4)):
        for x in range(70, 250, 2):
            W.set(x, Y + (r // 3), z, st("quartz", "south")) if (r % 3 == 0 and x % 4 == 0) else None
    W.fill(72, Y, 40, 248, Y, 44, PUC)
    W.fill(72, Y + 1, 40, 248, Y + 3, 40, PG) if False else None
    sign(W, 158, Y + 1, 46, ["COMMAND DECK", "briefing theatre"], rot=8)
    room(b, "F10 briefing room", 70, Y, 55, 90, 36, 8, door="south", sign_lines=["BRIEFING", "ROOM"])
    for z in range(59, 86, 5):
        for x in range(76, 156, 4):
            W.set(x, Y, z, st("quartz", "north"))
    room(b, "F10 officers mess", 170, Y, 55, 80, 36, 8, door="south", sign_lines=["OFFICERS", "MESS"])
    for z in range(60, 86, 8):
        for x in range(176, 245, 8):
            W.fill(x, Y, z, x + 3, Y, z + 1, QB)
    # --- roof stairs (F10 -> roof) at (250,60) : uses the framework stairwell
    C.stairwell(W, 252, 120, Y, 2, V.FH, material="quartz")
    b.sites["F10 roof stairs"] = (252, Y, 119)
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["F10 suite door"] = (160, Y, sz1 + 3)
    b.sites["F10 suite lounge"] = (160, Y, 212)
    b.sites["F10 suite office"] = (110, Y, 185)
    b.sites["F10 suite bedroom"] = (205, Y, 185)
    b.sites["F10 concourse"] = (160, Y, 262)


def roof(b):
    """roof deck (y 271): parapet, lights, roof stairs landing and the airship dock berth (static docking structure - NO airship is built)."""
    W = b.W
    top = b.top                                                                 # roof slab layer y
    Y = top + 1
    W.fill(b.x0, Y, b.z0, b.x1, Y + 1, b.z0, BR); W.fill(b.x0, Y, b.z1, b.x1, Y + 1, b.z1, BR)
    W.fill(b.x0, Y, b.z0, b.x0, Y + 1, b.z1, BR); W.fill(b.x1, Y, b.z0, b.x1, Y + 1, b.z1, BR)
    for x in range(b.x0, b.x1 + 1, 4):
        W.set(x, Y + 2, b.z0, BR); W.set(x, Y + 2, b.z1, BR)
    for z in range(b.z0, b.z1 + 1, 4):
        W.set(b.x0, Y + 2, z, BR); W.set(b.x1, Y + 2, z, BR)
    for x in range(b.x0 + 8, b.x1, 16):
        for z in range(b.z0 + 8, b.z1, 16):
            if abs(x - 252) > 12 or abs(z - 125) > 14:
                W.set(x, top, z, SEA)
    for x in range(40, 280, 8):
        W.set(x, Y, 60, "minecraft:purple_carpet") if False else None
    # docking berth on the east side: gangway deck x288..312, z150..160 at y=top, pylons to the ground, mooring mast
    dx0, dx1, dz0, dz1 = 288, 312, 148, 162
    W.fill(b.x1 + 1, top, dz0, dx1, top, dz1, PUC)                              # deck (y 270 = roof level)
    W.fill(b.x1 - 3, Y, dz0, b.x1, Y + 1, dz1, 0) if False else None
    for y in range(Y, Y + 3):
        W.fill(b.x1, y, dz0 + 4, b.x1, y, dz1 - 4, 0)                             # gap in the parapet = gangway door
    for (px, pz) in ((292, dz0), (292, dz1 - 2), (308, dz0), (308, dz1 - 2)):
        W.fill(px, 141, pz, px + 1, top - 1, pz + 1, BR)                         # pylons from the ground up
    W.fill(b.x1 + 1, Y, dz0, dx1, Y + 1, dz0, BR); W.fill(b.x1 + 1, Y, dz1, dx1, Y + 1, dz1, BR)
    W.fill(dx1, Y, dz0, dx1, Y + 1, dz1, 0)
    # berth lights, bollards, guide lines
    for x in range(b.x1 + 2, dx1 + 1, 4):
        W.set(x, top, dz0 + 1, SEA); W.set(x, top, dz1 - 1, SEA)
        W.set(x, Y, dz0 + 1, "minecraft:end_rod[facing=up]"); W.set(x, Y, dz1 - 1, "minecraft:end_rod[facing=up]")
    for z in range(dz0 + 2, dz1 - 1, 2):
        W.set(dx1 - 1, top, z, WHC)
    # mooring mast at the end (blackstone mast, crying obsidian beacon)
    mx, mz = dx1 - 2, (dz0 + dz1) // 2
    W.fill(mx, Y, mz, mx + 1, Y + 24, mz + 1, BR)
    for y in range(Y + 4, Y + 25, 4):
        W.set(mx - 1, y, mz, "minecraft:end_rod[facing=west]"); W.set(mx + 2, y, mz, "minecraft:end_rod[facing=east]")
    W.fill(mx, Y + 25, mz, mx + 1, Y + 25, mz + 1, "minecraft:crying_obsidian")
    sign(W, b.x1 + 4, Y, (dz0 + dz1) // 2 - 1, ["AIRSHIP DOCK", "berth 1", "static structure,", "no airship built"], rot=12)
    b.sites["roof deck"] = (252, Y, 119)
    b.sites["airship dock berth"] = (300, Y, 155)
    b.sites["roof stairs landing"] = (254, Y, 118)


# ================================================================================================ UNDERGROUND
def b1(b, Y, k):
    """B1 automatic arena reset systems: control room with one button + command block station per arena, reset-all, status panels"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    cx0, cz0, cw, cd = 56, 100, 110, 40
    room(b, "B1 reset control room", cx0, Y, cz0, cw, cd, 8, door="south", sign_lines=["ARENA RESET", "CONTROL"])
    # stations along the north wall (z=cz0): command block with the button on its south face
    W.set(cx0 + 2, Y + 3, cz0 + 1, "minecraft:purple_stained_glass") if False else None
    for i, a in enumerate(sorted(ARENAS, key=lambda a: a["n"])):
        x = cx0 + 6 + i * 16
        z = cz0 + 1
        W.fill(x - 1, Y, z, x + 2, Y + 3, z + 0, BKC)
        cmd_impulse(W, x, Y + 1, z, "execute as @p[tag=abs_ref,distance=..12] run function riftbrek:arena/reset_%d" % a["n"])
        W.set(x, Y + 1, z + 1, button("stone", "wall", "south"))
        W.set(x, Y, z, PUC) if False else None
        sign(W, x + 1, Y + 1, z + 1, ["RESET %d" % a["n"], a["name"][:14], "floor F%d" % a["floor"]], wall="south")
        W.set(x + 1, Y + 2, z, SEA) if False else None
        b.sites["B1 reset station %d" % a["n"]] = (x, Y, z + 2)
        b.sites["B1 reset button %d" % a["n"]] = (x, Y + 1, z + 1)
        W.fill(x, Y + 2, z, x, Y + 2, z, BCH)
    # reset-all (impulse chain not needed: one command block calls the aggregate function)
    xa = cx0 + 6 + 6 * 16
    W.fill(xa - 1, Y, cz0 + 1, xa + 2, Y + 3, cz0 + 1, BKC)
    cmd_impulse(W, xa, Y + 1, cz0 + 1, "execute as @p[tag=abs_ref,distance=..12] run function riftbrek:arena/reset_all")
    W.set(xa, Y + 1, cz0 + 2, button("polished_blackstone", "wall", "south"))
    sign(W, xa + 1, Y + 1, cz0 + 2, ["RESET ALL", "(all 6 arenas)"], wall="south")
    b.sites["B1 reset all station"] = (xa, Y, cz0 + 3)
    W.fill(cx0 + 4, Y, cz0 + 10, cx0 + cw - 5, Y, cz0 + 10, PUC)
    # arena table: signs listing region, backup, command
    for i, a in enumerate(sorted(ARENAS, key=lambda a: a["n"])):
        x = cx0 + 6 + i * 16
        W.fill(x - 1, Y, cz0 + 20, x + 2, Y, cz0 + 21, QB)
        sign(W, x, Y + 1, cz0 + 21, ["ARENA %d" % a["n"], a["name"][:15], "%dx%d" % (a["x1"] - a["x0"] + 1, a["z1"] - a["z0"] + 1), "backup: B5 vault"], rot=0)
    sign(W, cx0 + 4, Y + 1, cz0 + cd - 3, ["REFEREE TAG", "/tag <name> add abs_ref", "buttons only act when", "a tagged referee is near"], rot=8)
    room(b, "B1 reset logic annex", 180, Y, 100, 50, 40, 8, door="west", sign_lines=["RESET", "ANNEX"])
    W.fill(184, Y, 104, 224, Y, 110, BKC)
    for x in range(186, 222, 4):
        W.set(x, Y + 1, 106, "minecraft:redstone_lamp[lit=false]"); W.set(x, Y + 1, 108, "minecraft:target")
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["B1 hall"] = (150, Y, 160)


def b2(b, Y, k):
    """B2 kit distribution: four kit bays; button -> 9 droppers -> hopper line -> kit chest (real vanilla redstone, tested live)"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    kits = {
        "STANDARD": [("minecraft:diamond_sword", 1), ("minecraft:shield", 1), ("minecraft:bow", 1), ("minecraft:arrow", 64), ("minecraft:diamond_helmet", 1),
                     ("minecraft:diamond_chestplate", 1), ("minecraft:diamond_leggings", 1), ("minecraft:diamond_boots", 1), ("minecraft:golden_apple", 8)],
        "ARCHER": [("minecraft:bow", 1), ("minecraft:crossbow", 1), ("minecraft:arrow", 64), ("minecraft:spectral_arrow", 64), ("minecraft:iron_helmet", 1),
                   ("minecraft:iron_chestplate", 1), ("minecraft:iron_leggings", 1), ("minecraft:iron_boots", 1), ("minecraft:cooked_beef", 32)],
        "MACE": [("minecraft:mace", 1), ("minecraft:shield", 1), ("minecraft:wind_charge", 32), ("minecraft:elytra", 1), ("minecraft:iron_helmet", 1),
                 ("minecraft:iron_chestplate", 1), ("minecraft:iron_leggings", 1), ("minecraft:iron_boots", 1), ("minecraft:golden_apple", 4)],
        "CRYSTAL": [("minecraft:netherite_sword", 1), ("minecraft:end_crystal", 16), ("minecraft:obsidian", 32), ("minecraft:totem_of_undying", 2), ("minecraft:netherite_helmet", 1),
                    ("minecraft:netherite_chestplate", 1), ("minecraft:netherite_leggings", 1), ("minecraft:netherite_boots", 1), ("minecraft:ender_pearl", 8)],
    }
    room(b, "B2 kit hall", 60, Y, 60, 150, 70, 8, door="south", sign_lines=["KIT", "DISTRIBUTION"])
    for i, (nm, items) in enumerate(kits.items()):
        z = 70 + i * 14
        x = 70
        for j in range(9):                                                      # hopper conveyor flowing east into the kit chest
            C.hopper(W, x + j, Y + 1, z, "east")
            W.set(x + j, Y, z, BKC)
            dropper(W, x + j, Y + 1, z + 1, "north", [items[j]] * (9 if items[j][1] > 1 else 9))
            W.set(x + j, Y, z + 1, BKC)
            W.set(x + j, Y + 2, z + 1, dust(e="side", w="side") if 0 < j < 8 else (dust(e="side") if j == 0 else dust(w="side")))
        W.set(x - 1, Y + 2, z + 1, PB)                                           # block the button powers
        W.set(x - 1, Y + 1, z + 1, PB)
        W.set(x - 2, Y + 2, z + 1, button("stone", "wall", "west")) if False else None
        W.set(x - 1, Y + 3, z + 1, PB) if False else None
        W.set(x - 2, Y + 2, z + 1, button("stone", "wall", "west"))
        W.set(x - 1, Y + 1, z, BKC)
        W.set(x + 9, Y + 1, z, "minecraft:chest[facing=west,type=single,waterlogged=false]")
        W.set(x + 9, Y, z, BKC)
        # walls around the bay (open south, so players reach the chest at x+9)
        W.fill(x - 2, Y, z + 2, x + 10, Y + 3, z + 2, BR) if False else None
        sign(W, x + 10, Y + 1, z, ["%s KIT" % nm, "press button", "west end, take", "kit from chest"], wall="east")
        W.set(x + 10, Y, z, BKC) if False else None
        b.sites["B2 %s kit chest" % nm.lower()] = (x + 9, Y, z - 1)
        b.sites["B2 %s kit button" % nm.lower()] = (x - 3, Y, z + 1)
        W.fill(x - 2, Y, z - 1, x + 10, Y, z - 1, PUC)
        W.fill(x - 2, Y - 0, z + 2, x + 10, Y + 2, z + 2, BR)
        W.fill(x + 10, Y, z, x + 10, Y + 0, z, BR)
        W.fill(x - 2, Y + 3, z, x + 10, Y + 3, z + 2, BR)
        W.set(x + 10, Y + 1, z - 1, 0)
    sign(W, 64, Y + 1, 128, ["KIT DISTRIBUTION", "datapack: riftbrek:kit/abs_<kit>", "(give fallback)"], rot=8)
    room(b, "B2 kit staging", 60, Y, 150, 60, 40, 8, door="east", sign_lines=["KIT", "STAGING"])
    for x in range(64, 116, 5):
        C.chest(W, x, Y, 152, "south")
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["B2 kit hall"] = (140, Y, 120)


def b3(b, Y, k):
    """B3 equipment storage: bulk racks (real chests), intake chute -> hopper conveyor -> bank chests -> overflow chest"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    room(b, "B3 storage hall", 60, Y, 60, 160, 90, 8, door="south", sign_lines=["EQUIPMENT", "STORAGE"])
    for r in range(5):
        z = 66 + r * 16
        for x in range(66, 214, 3):
            C.chest(W, x, Y, z, "south")
            W.set(x, Y + 1, z, "minecraft:barrel[facing=up,open=false]") if (x // 3) % 2 == 0 else None
            C.chest(W, x, Y, z + 3, "north")
        W.fill(66, Y, z + 1, 212, Y, z + 2, PUC) if False else None
    # intake -> conveyor -> bank -> overflow : intake chest at x70, hopper line east along z=140 (y+1), bank hoppers feed chests below... simple cascade
    z = 150 - 4
    ix = 70
    C.chest(W, ix, Y + 2, z, "east")                       # intake chest (put returned gear here)
    W.set(ix, Y + 1, z, BKC); W.set(ix, Y, z, BKC)
    for j in range(1, 13):
        C.hopper(W, ix + j, Y + 2, z, "east")
        W.set(ix + j, Y + 1, z, BKC); W.set(ix + j, Y, z, BKC)
    C.chest(W, ix + 13, Y + 2, z, "west")                  # overflow / end chest
    W.set(ix + 13, Y + 1, z, BKC); W.set(ix + 13, Y, z, BKC)
    W.fill(ix - 1, Y, z - 1, ix + 14, Y, z - 1, PUC) if False else None
    sign(W, ix, Y + 3, z + 1, ["RETURN CHUTE", "intake -> conveyor", "-> end chest"], rot=8) if False else sign(W, ix + 6, Y + 3, z + 1, ["RETURN CHUTE", "intake > hoppers", "> end chest"], wall="south")
    b.sites["B3 intake chest"] = (ix, Y, z + 2)
    b.sites["B3 end chest"] = (ix + 13, Y, z + 2)
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["B3 hall"] = (140, Y, 160)


def b4(b, Y, k):
    """B4 railway + ice-boat terminal on the shared transit level (stand y = 101)"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    cx = b.cx
    rx, ix_ = cx + 4 - 8, cx + 4                          # rail lane x = cx-4 = 156 ; ice lane x = cx+4 = 164
    rx = cx - 4
    ez = b.cz - 4
    for z in range(36, 284):
        pw = (z % 3 == 0)
        W.set(rx, Y - 1, z, "minecraft:redstone_block" if pw else BR)
        W.set(rx, Y, z, f"minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]" if pw else "minecraft:rail[shape=north_south,waterlogged=false]")
        for d in (-1, 0, 1):
            W.set(ix_ + d, Y - 1, z, "minecraft:blue_ice")
    # E-W branches ending at the platform
    for x in range(36, 147):
        pw = (x % 3 == 0)
        W.set(x, Y - 1, ez, "minecraft:redstone_block" if pw else BR)
        W.set(x, Y, ez, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if pw else "minecraft:rail[shape=east_west,waterlogged=false]")
    W.set(147, Y, ez, BR); W.set(147, Y + 1, ez, "minecraft:purple_stained_glass_pane[east=false,north=false,south=false,waterlogged=false,west=false]") if False else None
    for x in range(171, 284):
        pw = (x % 3 == 0)
        W.set(x, Y - 1, ez, "minecraft:redstone_block" if pw else BR)
        W.set(x, Y, ez, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if pw else "minecraft:rail[shape=east_west,waterlogged=false]")
    W.set(170, Y, ez, BR)
    for x in range(36, 284):
        for d in (-1, 0, 1):
            W.set(x, Y - 1, ez + 8 + d, "minecraft:blue_ice")
    # platforms + terminal furniture
    W.fill(rx + 2, Y, 130, rx + 3, Y, 190, QB) if False else None
    for z in range(128, 193):
        W.set(rx - 2, Y, z, slab("quartz", "bottom")) if False else None
        W.set(rx + 1, Y, z, slab("quartz", "bottom")); W.set(rx - 1, Y, z, slab("quartz", "bottom"))
        W.set(rx + 1, Y - 1, z, QB); W.set(rx - 1, Y - 1, z, QB)
    for z in range(130, 190, 8):
        W.set(rx + 2, Y, z, st("quartz", "west")); W.set(rx - 2, Y, z, st("quartz", "east"))
    for z in range(128, 193, 8):
        W.set(rx + 1, Y + 1, z, "minecraft:lantern[hanging=false]") if False else W.set(rx + 1, Y + 1, z, "minecraft:end_rod[facing=up]")
    sign(W, rx + 2, Y + 1, 150, ["ABSTRACTERS", "RAIL TERMINAL", "(transit y=101)"], wall="east") if False else sign(W, rx - 3, Y + 1, 150, ["ABSTRACTERS", "RAIL TERMINAL", "y = 101"], rot=4)
    sign(W, ix_ + 3, Y + 1, 150, ["ICE-BOAT", "DOCK", "blue ice lane"], rot=12)
    sign(W, 150, Y + 1, ez + 2, ["WEST LINE", "ends here"], rot=12)
    sign(W, 168, Y + 1, ez + 2, ["EAST LINE", "ends here"], rot=4)
    b.sites["B4 rail platform"] = (rx + 1, Y, 150)
    b.sites["B4 ice dock"] = (ix_ + 3, Y, 150)
    b.sites["B4 terminal"] = (rx + 3, Y, 160)
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    room(b, "B4 station office", 190, Y, 190, 40, 30, 7, door="west", sign_lines=["STATION", "OFFICE"])
    room(b, "B4 waiting hall", 100, Y, 190, 40, 30, 7, door="east", sign_lines=["WAITING", "HALL"])
    for x in range(104, 136, 4):
        W.set(x, Y, 194, st("quartz", "south"))


def b5(b, Y, k):
    """B5 backup arenas: one sealed replica vault under each arena (same x/z columns, layers y 90..98), plus maintenance halls"""
    W = b.W
    W.fill(35, Y - 1, 35, 284, Y - 1, 284, DT)
    NOTES["vaults"] = []
    for a in sorted(ARENAS, key=lambda a: a["n"]):
        x0, z0, x1, z1, ya = a["x0"], a["z0"], a["x1"], a["z1"], a["ya"]
        W.a[Y - 1:Y + 8, z0:z1 + 1, x0:x1 + 1] = W.a[ya - 1:ya + 8, z0:z1 + 1, x0:x1 + 1]
        for y in range(Y - 1, Y + 8):
            pass
        # vault ring + roof
        for y in range(Y, Y + 9):
            box(W, x0 - 1, y, z0 - 1, x1 + 1, y, z1 + 1, BR)
        W.fill(x0 - 1, Y + 8, z0 - 1, x1 + 1, Y + 8, z1 + 1, BR)
        for y in range(Y, Y + 3):
            W.fill((x0 + x1) // 2 - 1, y, z1 + 1, (x0 + x1) // 2 + 1, y, z1 + 1, 0)      # maintenance door (3 wide)
        W.set((x0 + x1) // 2 - 1, Y - 1, z1 + 1, DT) if False else None
        W.fill(x0, Y + 7, z0, x1, Y + 7, z1, W.a[Y + 7, z0:z1 + 1, x0:x1 + 1]) if False else None
        sign(W, (x0 + x1) // 2 + 2, Y + 1, z1 + 3, ["VAULT %d" % a["n"], "backup of", a["name"][:14], "F%d arena" % a["floor"]], rot=8)
        b.sites["B5 vault %d door" % a["n"]] = ((x0 + x1) // 2, Y, z1 + 3)
        NOTES["vaults"].append(a)
        # vault interior must be lit and enterable: the copied floor row (y=Y-1) carries the arena's embedded lanterns; add a ceiling-less safety light
        W.set((x0 + x1) // 2, Y, z1, SEA) if False else None
    # maintenance halls
    room(b, "B5 maintenance workshop", 60, Y, 215, 90, 40, 8, door="north", sign_lines=["MAINTENANCE", "WORKSHOP"])
    for x in range(64, 144, 8):
        W.set(x, Y, 219, "minecraft:anvil[facing=east]"); W.set(x + 1, Y, 219, "minecraft:smithing_table"); W.set(x + 2, Y, 219, "minecraft:grindstone[face=floor,facing=north]")
        C.chest(W, x, Y, 250, "north", items=[("minecraft:iron_block", 16), ("minecraft:redstone", 64), ("minecraft:obsidian", 16)])
    room(b, "B5 arena engineers", 170, Y, 215, 90, 40, 8, door="north", sign_lines=["ARENA", "ENGINEERS"])
    for x in range(174, 254, 8):
        W.fill(x, Y, 220, x + 2, Y, 221, QB); W.set(x + 1, Y + 1, 220, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    sign(W, 162, Y + 1, 205, ["BACKUP VAULTS", "are replicas of the", "arenas above them"], rot=8)
    floor_lights(b, 48, 38, 271, 258, Y, 8, 3)
    b.sites["B5 hall"] = (160, Y, 210)


# ================================================================================================ datapack function text
def make_functions(b):
    fns = {}
    arenas = sorted(ARENAS, key=lambda a: a["n"])
    for a in arenas:
        wx0, wz0 = b.ox + a["x0"], b.oz + a["z0"]
        wx1, wz1 = b.ox + a["x1"], b.oz + a["z1"]
        ay0, ay1 = a["ya"] - 1 - 64, a["ya"] + 7 - 64
        by0, by1 = 90 - 64, 98 - 64
        w, d = a["x1"] - a["x0"] + 1, a["z1"] - a["z0"] + 1
        vol = w * d * 9
        parts = []
        if vol > 32768:                                                 # split on x into halves (each <= 32768)
            m = a["x0"] + w // 2 - 1
            parts = [(a["x0"], m), (m + 1, a["x1"])]
        else:
            parts = [(a["x0"], a["x1"])]
        guard = f'execute if entity @a[x={wx0 - 1},y={ay0 - 1},z={wz0 - 1},dx={w + 1},dy=12,dz={d + 1}] run return run tellraw @s {{"text":"Arena {a["n"]} reset refused: players are inside the arena region","color":"red"}}'
        perm = 'execute unless entity @s[tag=abs_ref] run return fail'
        rst = [f"# Abstracters arena {a['n']} - {a['name']} (floor F{a['floor']}) - region x{wx0}..{wx1} y{ay0}..{ay1} z{wz0}..{wz1}, backup vault y{by0}..{by1} (B5)",
               "# permission: executor must carry tag abs_ref; refuses while any player stands in the region; bounded clone only (<= 32768 blocks per command)", perm, guard]
        bck = [f"# Abstracters arena {a['n']} BACKUP REFRESH (arena -> vault). Run only after a deliberate arena rebuild.", perm, guard.replace("reset refused", "backup refused")]
        for (xa, xb) in parts:
            wa, wb = b.ox + xa, b.ox + xb
            rst.append(f"clone {wa} {by0} {wz0} {wb} {by1} {wz1} {wa} {ay0} {wz0} replace")
            bck.append(f"clone {wa} {ay0} {wz0} {wb} {ay1} {wz1} {wa} {by0} {wz0} replace")
        rst.append(f'tellraw @s {{"text":"Arena {a["n"]} ({a["name"]}) restored from backup","color":"green"}}')
        bck.append(f'tellraw @s {{"text":"Arena {a["n"]} backup refreshed","color":"green"}}')
        fns["arena/reset_%d" % a["n"]] = "\n".join(rst) + "\n"
        fns["arena/backup_%d" % a["n"]] = "\n".join(bck) + "\n"
    fns["arena/reset_all"] = "# resets every Abstracters arena; each sub-function re-checks tag and occupancy\n" + "\n".join("function riftbrek:arena/reset_%d" % a["n"] for a in arenas) + "\n"
    fns["arena/forceload"] = ("# keeps the arena columns loaded so clone can reach arena + vault (they share x/z columns)\n" +
                              "\n".join("forceload add %d %d %d %d" % (b.ox + a["x0"], b.oz + a["z0"], b.ox + a["x1"], b.oz + a["z1"]) for a in arenas) + "\n")
    fns["arena/crystals_4"] = ("# F5 crystal arena: summon the end crystals on the marked obsidian pedestals (entities cannot be stored in the litematic)\n" +
                               "\n".join('summon minecraft:end_crystal %d.5 %d %d.5 {ShowBottom:0b}' % (b.ox + x, y - 64, b.oz + z) for (x, y, z) in NOTES.get("crystal_pedestals", [])) + "\n")
    return fns


def build(out_dir, seed=1):
    ARENAS.clear(); FN.clear(); NOTES.clear()
    b = V.Building(KEY, seed)
    b.terrain(); b.shell(); b.facade()
    b.floors({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6, 7: f7, 8: f8, 9: f9, 10: f10})
    # below-ground functions run after the above ones (arena registry complete); B1 needs the registry, B5 needs the built arenas
    b.floors(None, {2: b2, 3: b3, 4: b4, 5: b5, 1: b1})
    roof(b)
    b.transit_stubs()
    b.sites["F1 entrance hall"] = (160, V.GY, 275)
    # stair wells: sites at the first step of each flight
    for n_, (wx, wz) in b.wells.items():
        b.sites["stair %s F1" % n_] = (wx + 1, V.GY, wz - 1)
    b.sites["stair C B-levels"] = (b.wells["C"][0] + 1, b.by(1), b.wells["C"][1] - 1)
    os.makedirs(out_dir, exist_ok=True)
    path = b.save(out_dir)
    fns = make_functions(b)
    fdir = os.path.join(out_dir, "datapack_functions")
    for name, text in fns.items():
        p = os.path.join(fdir, name + ".mcfunction")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w").write(text)
    json.dump(dict(arenas=ARENAS, origin=[b.ox, b.oz], crystal_pedestals=NOTES.get("crystal_pedestals", [])), open(os.path.join(out_dir, "arenas.json"), "w"), indent=1)
    return path


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "out")
