"""THE BIGGEST BIRDS (B.I.R.D.S.) - Vanguard headquarters, spec section 03.  224 x 224, 11 floors above (F1..F11) + 5 below (B1..B5), canvas 288 x 384 x 288.
Built with vg_common.Building.  Generic mechanics only (hopper-filter sorter, sticky-piston door, dust lighting); inspired by public redstone technique, not a copy of any creator's design.
usage: PYTHONPATH=tools python3 -m riftbrek.vg_birds <outdir>"""
import os, sys
from . import vg_common as V
from . import build_common as C
from .nbt import Byte

PU, BK, WH = V.PURPLE, V.BLACK, V.WHITE
BRK = "minecraft:polished_blackstone_bricks"
QZ, SQ = "minecraft:quartz_block", "minecraft:smooth_quartz"
LAMP, RL = V.LAMP, "minecraft:redstone_lamp"
COLS = [(35, 68), (76, 104), (112, 140), (148, 176), (184, 212), (220, 252)]
HALL = (112, 112, 176, 176)
FACTIONS = ["unstables", "abstracters", "veil", "archivist", "wildcards", "half-bloods", "nexus"]
STAND = {}


def cellr(c, r):
    return (COLS[c][0], COLS[r][0], COLS[c][1], COLS[r][1])


def hopper(W, x, y, z, f="down", en=True, items=None):
    W.set(x, y, z, "minecraft:hopper[facing=%s,enabled=%s]" % (f, "true" if en else "false"))
    if items:
        W.tile(x, y, z, {"id": "minecraft:hopper", "Items": [{"Slot": Byte(i), "id": n, "count": c} for i, (n, c) in enumerate(items)]})


def container(W, kind, x, y, z, items, face="north"):
    if kind == "chest":
        W.set(x, y, z, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % face)
    else:
        W.set(x, y, z, "minecraft:dispenser[facing=%s,triggered=false]" % face)
    if items:
        W.tile(x, y, z, {"id": "minecraft:" + kind, "Items": [{"Slot": Byte(i), "id": n, "count": c} for i, (n, c) in enumerate(items)]})


def wall(W, x0, z0, x1, z1, y, h, m=WH):
    W.fill(x0, y, z0, x1, y + h - 1, z1, m)


def rbox(W, r, y, h, doors=(), m=WH, ceil=True, dw=3, dh=3):
    """walled room, outer rect r (walls on the perimeter), interior air, ceiling at y+h, doorways (dw wide, dh high) at the middle of the given sides n/s/e/w"""
    x0, z0, x1, z1 = r
    W = _W
    W.fill(x0, y, z0, x1, y + h - 1, z1, m)
    W.fill(x0 + 1, y, z0 + 1, x1 - 1, y + h - 1, z1 - 1, 0)
    if ceil:
        W.fill(x0, y + h, z0, x1, y + h, z1, m)
        for lx in range(x0 + 4, x1 - 2, 7):
            for lz in range(z0 + 4, z1 - 2, 7):
                W.set(lx, y + h, lz, LAMP)
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    for d in doors:
        if d == "n": W.fill(mx - dw // 2, y, z0, mx + dw // 2, y + dh - 1, z0, 0)
        if d == "s": W.fill(mx - dw // 2, y, z1, mx + dw // 2, y + dh - 1, z1, 0)
        if d == "w": W.fill(x0, y, mz - dw // 2, x0, y + dh - 1, mz + dw // 2, 0)
        if d == "e": W.fill(x1, y, mz - dw // 2, x1, y + dh - 1, mz + dw // 2, 0)


def bedp(x, y, z, facing, col="purple"):
    V.bed(_W, x, y, z, facing, col)


# ---------------------------------------------------------------------------------- pod furnishers: (interior box, y, side the doorway is on)
def pod_bed(W, box, y, door):
    x0, z0, x1, z1 = box
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    if door == "e":
        V.bed(W, x0 + 1, y, mz, "west", "purple"); V.chest(W, x0, y, z1, "east")
    else:
        V.bed(W, x1 - 1, y, mz, "east", "purple"); V.chest(W, x1, y, z1, "west")
    V.lectern(W, mx, y, z0, "south")
    W.set(mx, y, z1, "minecraft:purple_carpet")


def pod_bunk(W, box, y, door):
    x0, z0, x1, z1 = box
    for i, z in enumerate((z0, z0 + 2, z1 - 2, z1)):
        col = "black" if i % 2 else "white"
        if door == "e":
            V.bed(W, x0 + 1, y, z, "west", col)
        else:
            V.bed(W, x1 - 1, y, z, "east", col)
    V.chest(W, (x0 + x1) // 2, y, z0, "south")
    V.chest(W, (x0 + x1) // 2 + 1, y, z0, "south")


def pod_office(W, box, y, door):
    x0, z0, x1, z1 = box
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    W.fill(mx - 2, y, mz, mx + 2, y, mz, BRK)
    V.lectern(W, mx, y + 1, mz, "south")
    W.set(mx, y, mz + 2, V.stairs("quartz", "north"))
    for z in range(z0, z1 + 1, 2):
        xx = x0 if door == "e" else x1
        W.set(xx, y, z, "minecraft:bookshelf"); W.set(xx, y + 1, z, "minecraft:bookshelf")
    V.chest(W, x1 if door == "e" else x0, y, z0, "south")


def pod_lounge(W, box, y, door):
    x0, z0, x1, z1 = box
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    W.fill(mx - 3, y, mz - 2, mx + 3, y, mz + 2, "minecraft:purple_carpet")
    for dx in (-2, 2):
        W.set(mx + dx, y, mz - 3, V.stairs("quartz", "south")); W.set(mx + dx, y, mz + 3, V.stairs("quartz", "north"))
    W.set(mx, y, mz, BRK); W.set(mx, y + 1, mz, "minecraft:white_carpet")


def pod_locker(W, box, y, door):
    x0, z0, x1, z1 = box
    for x in range(x0, x1 + 1, 2):
        for z in (z0, z1):
            W.set(x, y, z, "minecraft:barrel[facing=up,open=false]"); W.set(x, y + 1, z, "minecraft:barrel[facing=up,open=false]")
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    W.set(mx, y, mz, "minecraft:anvil[facing=east]"); W.set(mx - 2, y, mz, "minecraft:smithing_table"); W.set(mx + 2, y, mz, "minecraft:grindstone[face=floor,facing=north]")


def pod_archive(W, box, y, door):
    x0, z0, x1, z1 = box
    for x in range(x0, x1 + 1):
        if (x - x0) % 3 == 2: continue
        for z in (z0, z0 + 1, z1, z1 - 1):
            for yy in range(y, y + 3):
                W.set(x, yy, z, "minecraft:bookshelf")
    V.lectern(W, (x0 + x1) // 2, y, (z0 + z1) // 2, "south")


POD = {"bed": pod_bed, "bunk": pod_bunk, "office": pod_office, "lounge": pod_lounge, "locker": pod_locker, "archive": pod_archive}


def cell_pods(r, y, h, kind, door):
    """a cell: outer wall, 3-wide cross corridor, four pods (each with its own doorway on the corridor) and one cell doorway on side `door`"""
    W = _W
    x0, z0, x1, z1 = r
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    rbox(W, r, y, h, doors=(door,), m=WH)
    pods = [((x0, z0, mx - 2, mz - 2), "e"), ((mx + 2, z0, x1, mz - 2), "w"), ((x0, mz + 2, mx - 2, z1), "e"), ((mx + 2, mz + 2, x1, z1), "w")]
    for (px0, pz0, px1, pz1), d in pods:
        xw = px1 if d == "e" else px0
        W.fill(xw, y, pz0, xw, y + h - 1, pz1, WH)
        zz = pz1 if pz0 < mz else pz0
        W.fill(px0, y, zz, px1, y + h - 1, zz, WH)
        ci = (pz0 + pz1) // 2
        W.fill(xw, y, ci, xw, y + 2, ci + 1, 0)
        ib = (px0 + 1, pz0 + 1, px1 - 1, pz1 - 1)
        POD[kind](W, ib, y, d)
        W.set((px0 + px1) // 2, y + h, (pz0 + pz1) // 2, LAMP)
    for lx in range(mx - 1, mx + 2, 2):
        W.set(lx, y + h, mz, LAMP)


def free_cell(b, c, r):
    x0, z0, x1, z1 = cellr(c, r)
    return b.free(x0, z0, x1 - x0 + 1, z1 - z0 + 1)


def fill_cells(b, y, h, kinds, skip=(), special=None):
    """kinds: dict (c,r)->kind or a single kind; the central 2x2 cells are the hall and never built here"""
    for c in range(6):
        for r in range(6):
            if (c in (2, 3) and r in (2, 3)) or (c, r) in skip or (special and (c, r) in special):
                continue
            k = kinds.get((c, r)) if isinstance(kinds, dict) else kinds
            if not k or not free_cell(b, c, r):
                continue
            if c in (2, 3): d = "s" if r < 2 else "n"
            else: d = "e" if c < 2 else "w"
            cell_pods(cellr(c, r), y, h, k, d)


def floor_lamps(b, y):
    for x in range(b.ix0 + 4, b.ix1, 8):
        for z in range(b.iz0 + 4, b.iz1, 8):
            if b.free(x, z, 1, 1):
                _W.set(x, y - 1, z, LAMP)


def hall(W, y, h, name_sign=None, doors="nsew"):
    r = HALL
    W.fill(r[0], y, r[1], r[2], y + h - 1, r[3], WH)
    W.fill(r[0] + 1, y, r[1] + 1, r[2] - 1, y + h - 1, r[3] - 1, 0)
    for d in doors:
        if d == "n": W.fill(141, y, r[1], 147, y + 4, r[1], 0)
        if d == "s": W.fill(141, y, r[3], 147, y + 4, r[3], 0)
        if d == "w": W.fill(r[0], y, 141, r[0], y + 4, 147, 0)
        if d == "e": W.fill(r[2], y, 141, r[2], y + 4, 147, 0)
    W.fill(113, y + h - 2, 113, 175, y + h - 2, 175, "minecraft:air") if False else None
    for x in range(118, 175, 8):
        for z in range(118, 175, 8):
            W.set(x, y + h - 1, z, LAMP)


def aisle_carpet(W, y):
    W.fill(143, y, 113, 145, y, 175, "minecraft:purple_carpet")


# ------------------------------------------------------------------------------------------------ the systems
BL = "minecraft:polished_blackstone"
DUST = "minecraft:redstone_wire[east=%s,north=%s,south=%s,west=%s,power=%d]"


def sorter(b, S):
    """B2: eight-lane hopper-filter sorter.  Row of hoppers (all facing east) at S+2 carries items; under each lane's row hopper sits the filter hopper F (filter item + 4 unstackable
    blockers, facing a solid block so it never ejects) which is the only hopper that accepts that item.  The hopper D under F pulls the surplus into the lane chest; D is locked by a
    repeater until F holds >= 19 of the item (comparators K, K0, K2 form an inverter chain, repeater, dust, repeater).  Unmatched items reach the overflow chest."""
    W = b.W
    X0, Z = 116, 138
    items = ["minecraft:cobblestone", "minecraft:dirt", "minecraft:sand", "minecraft:iron_ingot", "minecraft:redstone", "minecraft:coal", "minecraft:oak_log", "minecraft:wheat_seeds"]
    hoe = ("minecraft:wooden_hoe", 1)
    W.fill(X0 - 3, S, Z - 4, X0 + 49, S + 8, Z + 6, 0)
    for i, it in enumerate(items):
        L = X0 + 6 * i
        pat = [(it, 1), hoe, hoe, hoe, hoe]
        hopper(W, L, S + 1, Z, "south", True, pat)                       # F
        W.set(L, S + 1, Z + 1, BL)
        hopper(W, L, S, Z, "south", False)                               # D (locked in the steady state)
        V.chest(W, L, S, Z + 1, "north")
        W.set(L, S, Z - 1, BL)
        W.set(L, S + 1, Z - 1, "minecraft:comparator[facing=south,mode=subtract,powered=false]")      # K: rear = F (south), output north into P
        W.tile(L, S + 1, Z - 1, {"id": "minecraft:comparator", "OutputSignal": 0})
        W.set(L, S, Z - 2, BL); W.set(L + 1, S, Z - 2, BL); W.set(L - 1, S, Z - 2, BL)
        W.set(L, S + 1, Z - 2, "minecraft:comparator[facing=east,mode=subtract,powered=true]")      # K2 = R2 (1) - K  -> inverter without a torch (no torch burn-out at high item rates)
        W.tile(L, S + 1, Z - 2, {"id": "minecraft:comparator", "OutputSignal": 1})
        hopper(W, L + 1, S + 1, Z - 2, "down", True, [("minecraft:dirt", 1)])                      # R2: reference holding a single item = signal 1
        W.set(L - 1, S + 1, Z - 2, "minecraft:repeater[delay=1,facing=east,locked=false,powered=true]")   # Rb: boolean boost into the dust line
        W.set(L + 1, S, Z - 1, BL)
        W.set(L + 1, S + 1, Z - 1, "minecraft:comparator[facing=east,mode=compare,powered=true]")     # K0: rear = R (east), output west into K's side
        W.tile(L + 1, S + 1, Z - 1, {"id": "minecraft:comparator", "OutputSignal": 12})
        W.set(L + 2, S, Z - 1, BL)
        hopper(W, L + 2, S + 1, Z - 1, "down", True, pat)                # R reference
        W.set(L - 2, S, Z - 2, BL); W.set(L - 2, S, Z - 1, BL)
        W.set(L - 2, S + 1, Z - 2, DUST % ("side", "none", "side", "none", 15))      # U (repeater east, U2 south)
        W.set(L - 2, S + 1, Z - 1, DUST % ("none", "side", "side", "none", 14))      # U2
        W.set(L - 2, S, Z, DUST % ("side", "up", "none", "none", 13))                # V (descends from U2; repeater east)
        W.set(L - 1, S, Z, "minecraft:repeater[delay=1,facing=west,locked=false,powered=true]")
        W.set(L - 1, S + 1, Z, BL)
        for x in range(L + 1, L + 6):
            if x != L + 4:
                W.set(x, S + 1, Z, BL)
        C.sign(W, L, S, Z + 3, [it.split(":")[1].replace("_", " ").upper(), "lane %d" % (i + 1), "", ""], rot=8)
    XE = X0 + 47
    for x in range(X0 - 1, XE + 1):
        hopper(W, x, S + 2, Z, "east", True)
    V.chest(W, XE + 1, S + 2, Z, "west"); W.set(XE + 1, S + 1, Z, BL)    # overflow chest
    V.chest(W, X0 - 1, S + 3, Z, "south")                                # intake chest above the first hopper
    W.set(X0 - 1, S + 2, Z + 1, BL); W.set(X0 - 1, S + 1, Z + 1, BL)
    W.set(X0 - 1, S + 2, Z + 2, "minecraft:lever[face=wall,facing=south,powered=false]")      # SHUTDOWN: powers the block that locks the intake hopper
    W.set(X0 - 1, S + 2, Z - 1, BL)
    C.sign(W, X0 + 2, S, Z + 6, ["AUTOMATIC SORTER", "8 lanes + overflow", "lever W end = OFF", "model beyond core"], rot=8)
    b.sites["B2 sorter intake"] = (X0 - 1, S, Z + 4)
    b.sites["B2 sorter overflow"] = (XE + 1, S, Z + 4)
    b.sites["B2 sorter lane1"] = (X0, S, Z + 4)
    b.notes.append("B2 sorter core: x %d..%d, z %d..%d, y %d..%d (canvas); lane i origin x = %d + 6i, row z = %d, floor y = %d" % (X0 - 2, XE + 1, Z - 2, Z + 2, S, S + 3, X0, Z, S))
    return dict(X0=X0, Z=Z, S=S, XE=XE, items=items)


def hidden_door_vault(b, y, X, Zm):
    """1-wide x 2-high bookcase door through a 3-layer wall running along X (layers n=Zm-1 inside, m=Zm, o=Zm+1 outside).  Sticky pistons west of the door pull the two bookshelves away.
    Closed = pistons extended = powered by a redstone torch (+ block above it); the lever (outside, behind a trapdoor flap; inside, plain) powers the torch's base block -> torch off -> open."""
    W = b.W
    n_, m, o = Zm - 1, Zm, Zm + 1
    W.fill(X - 8, y, n_, X + 8, y + 4, o, BRK)
    W.fill(X, y, n_, X, y + 2, o, 0)
    W.set(X, y, m, "minecraft:bookshelf"); W.set(X, y + 1, m, "minecraft:bookshelf"); W.set(X, y + 2, m, BRK)
    for dy in (0, 1):
        W.set(X - 1, y + dy, m, "minecraft:piston_head[facing=east,short=false,type=sticky]")
        W.set(X - 2, y + dy, m, "minecraft:sticky_piston[extended=true,facing=east]")
    W.set(X - 3, y, m, "minecraft:redstone_wall_torch[facing=east,lit=true]")
    W.set(X - 3, y + 1, m, BRK)
    W.set(X - 4, y, m, BRK); W.set(X - 4, y + 1, m, BRK)
    W.set(X - 4, y, o, "minecraft:lever[face=wall,facing=south,powered=false]")
    W.set(X - 4, y, o + 1, "minecraft:spruce_trapdoor[facing=south,half=bottom,open=true,powered=false,waterlogged=false]")
    W.set(X - 4, y, n_, "minecraft:lever[face=wall,facing=north,powered=false]")
    # camouflage: decorative (unpowered, retracted) pistons along the wall
    for dx in (4, 6, 8):
        W.set(X + dx, y + 1, o, "minecraft:sticky_piston[extended=false,facing=south]")
    b.sites["F11 hidden door front"] = (X, y, o + 2)
    b.sites["F11 hidden door flap"] = (X - 4, y, o + 3)
    b.notes.append("hidden door (canvas): bookshelves (%d,%d..%d,%d); sticky pistons (%d,%d..%d,%d); torch (%d,%d,%d); outside lever (%d,%d,%d) behind trapdoor (%d,%d,%d); inside lever (%d,%d,%d)" %
                   (X, y, y + 1, m, X - 2, y, y + 1, m, X - 3, y, m, X - 4, y, o, X - 4, y, o + 1, X - 4, y, n_))


def lighting(b, y, z0=114, z1=174):
    """concealed redstone lighting of the F9 chamber: the two long hall walls are 2 thick; redstone lamps (y+2) in the inner layer (visible, flush), a dust line (y+3) in the outer layer
    over stone, a repeater every 13th cell, one lever per wall at the south end (powers the inner wall block next to the first dust cell)."""
    W = b.W
    for (xo, xl, lvx, lface) in ((111, 112, 113, "east"), (177, 176, 175, "west")):
        W.fill(xo, y, z0 - 2, xo, y + 6, z1 + 2, BRK)
        W.fill(xl, y, z0 - 2, xl, y + 6, z1 + 2, WH)
        for z in range(z0, z1 + 1):
            W.set(xl, y + 2, z, RL + "[lit=false]")
            W.set(xo, y + 2, z, BRK)
        n = 0
        for z in range(z1, z0 - 1, -1):
            n += 1
            if n % 13 == 0:
                W.set(xo, y + 3, z, "minecraft:repeater[delay=1,facing=south,locked=false,powered=false]")
            else:
                W.set(xo, y + 3, z, DUST % ("none", "side", "side", "none", 0))
        W.set(lvx, y + 3, z1, "minecraft:lever[face=wall,facing=%s,powered=false]" % lface)
    b.sites["F9 lighting switch west"] = (114, y, z1)
    b.sites["F9 lighting switch east"] = (174, y, z1)
    b.notes.append("lighting (canvas): lamps x=112 and 176 at y+2, dust x=111 and 177 at y+3, levers (113,y+3,%d) and (175,y+3,%d)" % (z1, z1))


# ------------------------------------------------------------------------------------------------ floors
def F1(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    cx, cz = 144, 144                                                   # monument: a stylised great bird on a stepped plinth
    W.fill(cx - 6, y, cz - 6, cx + 6, y, cz + 6, BK)
    W.fill(cx - 5, y + 1, cz - 5, cx + 5, y + 1, cz + 5, QZ)
    W.fill(cx - 3, y + 2, cz - 3, cx + 3, y + 2, cz + 3, PU)
    W.fill(cx - 1, y + 3, cz - 1, cx + 1, y + 9, cz + 1, WH)
    W.set(cx, y + 10, cz, BK); W.set(cx, y + 10, cz + 1, "minecraft:amethyst_block")
    for s in (-1, 1):
        for i in range(1, 9):
            W.fill(cx + s * (1 + i), y + 4 + i // 2, cz - 1, cx + s * (1 + i), y + 5 + i // 2, cz + 1, WH if i % 2 else BK)
            W.set(cx + s * (1 + i), y + 6 + i // 2, cz, PU)
    C.sign(W, cx + 8, y + 2, cz + 7, ["THE BIGGEST BIRDS", "B.I.R.D.S.", "Bureau of Imperial Rule,", "Diplomacy, Sovereignty"], rot=0)
    for x in (122, 130, 158, 166):
        W.fill(x, y, 166, x + 4, y, 166, BRK)
        V.lectern(W, x + 2, y + 1, 166, "south")
    C.sign(W, 125, y, 168, ["RECEPTION", "visitors register", "here", ""], rot=0)
    V.security_door(W, "birds", 141, y, 236, 6, "south")
    b.sites["F1 checkpoint"] = (144, y, 240)
    b.sites["F1 monument"] = (144, y, 156)
    b.sites["F1 reception"] = (126, y, 169)
    fill_cells(b, y, 7, "office", skip=((0, 0), (0, 5), (5, 5)))
    b.sites["F1"] = (144, y, 200)


def F2(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    for z in range(130, 170, 3):
        for x in range(120, 141):
            if x % 5: W.set(x, y, z, V.stairs("quartz", "north"))
        for x in range(148, 169):
            if x % 5: W.set(x, y, z, V.stairs("quartz", "north"))
    W.fill(125, y, 115, 163, y, 123, BRK)
    W.fill(125, y + 1, 115, 163, y + 1, 121, PU)
    W.fill(137, y + 2, 117, 151, y + 2, 119, QZ)
    V.lectern(W, 144, y + 3, 118, "south")
    for x in (120, 168):
        for z in (127, 140, 153):
            W.fill(x, y, z, x, y + 8, z, BK); W.set(x, y + 9, z, LAMP)
    C.sign(W, 144, y, 126, ["CEREMONIAL HALL", "state meetings", "and ceremonies", ""], rot=0)
    b.sites["F2 dais front"] = (144, y, 125)
    fill_cells(b, y, 7, {(c, r): ("locker" if (c + r) % 2 else "lounge") for c in range(6) for r in range(6)}, skip=((0, 5), (5, 5)))
    b.sites["F2"] = (144, y, 200)


def F3(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    for x in range(120, 140, 12):
        pass
    for x in (118, 128, 152, 162):
        W.fill(x, y, 130, x + 6, y, 132, "minecraft:polished_blackstone_slab[type=top,waterlogged=false]")
        W.set(x, y, 130, BRK); W.set(x + 6, y, 132, BRK)
        for xx in range(x + 1, x + 6):
            W.set(xx, y, 129, V.stairs("quartz", "south")); W.set(xx, y, 133, V.stairs("quartz", "north"))
    C.sign(W, 144, y, 160, ["MEMBER COMMONS", "dining and lounge", "bedrooms in the wings", ""], rot=0)
    fill_cells(b, y, 7, "bed", skip=((0, 5), (5, 5)))
    b.sites["F3"] = (144, y, 200)


def F4(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    for x in range(120, 169, 6):
        if abs(x - 144) < 4: continue
        W.set(x, y, 120, "minecraft:target"); W.set(x, y, 121, BK)
    for x in range(122, 168, 5):
        if abs(x - 144) < 4: continue
        W.set(x, y, 168, "minecraft:blast_furnace[facing=north,lit=false]"); W.set(x + 1, y, 168, "minecraft:smoker[facing=north,lit=false]")
    C.sign(W, 144, y, 160, ["GUARD HALL", "mess and drill floor", "royal guard quarters", ""], rot=0)
    fill_cells(b, y, 7, "bunk", skip=((0, 5), (5, 5)))
    b.sites["F4"] = (144, y, 200)


def F5(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    for x in range(120, 170, 4):
        if abs(x - 144) < 4: continue
        for z in (160, 170):
            W.set(x, y, z, "minecraft:barrel[facing=up,open=false]"); W.set(x, y + 1, z, "minecraft:polished_blackstone_slab[type=bottom,waterlogged=false]")
    # kit tray: nine droppers (one item type each; droppers insert into the hopper, dispensers would drop on the floor) -> hopper row -> tray chest; stone button + dust bus; datapack pad (command block calls the existing function)
    KX, KZ = 125, 116
    W.fill(KX - 1, y, KZ - 1, KX + 11, y, KZ + 2, QZ)
    kit = [("minecraft:shield", 1, "purple"), ("minecraft:iron_helmet", 1, None), ("minecraft:iron_chestplate", 1, None), ("minecraft:iron_leggings", 1, None),
           ("minecraft:iron_boots", 1, None), ("minecraft:iron_sword", 1, None), ("minecraft:bow", 1, None), ("minecraft:arrow", 16, None), ("minecraft:cooked_beef", 16, None)]
    for i, (it, n, col) in enumerate(kit):
        x = KX + i
        items = []
        for s in range(9):
            e = {"Slot": Byte(s), "id": it, "count": n}
            if col: e["components"] = {"minecraft:base_color": col}
            items.append(e)
        W.set(x, y + 1, KZ, "minecraft:dropper[facing=south,triggered=false]")
        W.tile(x, y + 1, KZ, {"id": "minecraft:dropper", "Items": items})
        W.set(x, y + 1, KZ + 1, "minecraft:hopper[facing=east,enabled=true]" if i < 8 else "minecraft:hopper[facing=south,enabled=true]")
        W.set(x, y + 2, KZ, DUST % ("side" if i < 8 else "none", "none", "none", "side", 0))
    W.set(KX + 8, y + 2, KZ, DUST % ("none", "none", "none", "side", 0))
    W.set(KX - 1, y + 1, KZ, BRK)
    W.set(KX - 1, y + 2, KZ, DUST % ("side", "none", "none", "none", 0))
    W.set(KX - 1, y + 1, KZ + 1, "minecraft:stone_button[face=wall,facing=south,powered=false]")
    W.set(KX + 8, y + 1, KZ + 2, "minecraft:chest[facing=south,type=single,waterlogged=false]")
    W.set(KX + 12, y - 1, KZ + 4, "minecraft:repeating_command_block[conditional=false,facing=up]")
    C.cmdblock(W, KX + 12, y - 1, KZ + 4, "function riftbrek:kit/pad_birds", kind="repeating")
    W.set(KX + 12, y, KZ + 4, "minecraft:light_weighted_pressure_plate[power=0]")
    C.sign(W, KX + 4, y, KZ + 4, ["KIT TRAY", "button = one of each", "gold plate = datapack", "kit (credential)"], rot=0)
    b.sites["F5 kit tray"] = (KX + 8, y, KZ + 3)
    b.sites["F5 kit button"] = (KX - 1, y, KZ + 3)
    b.sites["F5 kit pad"] = (KX + 12, y, KZ + 5)
    fill_cells(b, y, 7, "locker", skip=((0, 5), (5, 5)))
    b.sites["F5"] = (144, y, 200)


def F6(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    for x in range(118, 171, 6):
        for z in range(122, 170, 2):
            if abs(x - 144) < 5: continue
            for yy in range(y, y + 4):
                W.set(x, yy, z, "minecraft:bookshelf")
    C.sign(W, 144, y, 168, ["ROYAL ADMINISTRATION", "records hall", "", ""], rot=0)
    fill_cells(b, y, 7, "office", skip=((0, 5), (5, 5)))
    b.sites["F6"] = (144, y, 200)


def F7(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    C.sign(W, 144, y, 160, ["EMBASSY ROW", "seven faction embassies", "", ""], rot=0)
    emb = [(1, 0), (4, 0), (1, 1), (4, 1), (1, 4), (4, 4), (0, 3)]
    fill_cells(b, y, 7, "office", skip=((0, 5), (5, 5)), special=set(emb))
    for (c, r), fac in zip(emb, FACTIONS):
        rr = cellr(c, r)
        rbox(W, rr, y, 8, doors=("e" if c < 2 else "w",))
        x0, z0, x1, z1 = rr
        mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
        W.fill(mx - 5, y, mz - 5, mx + 5, y, mz + 5, "minecraft:purple_carpet")
        W.fill(mx - 2, y, mz - 1, mx + 2, y, mz - 1, BRK)
        V.lectern(W, mx, y + 1, mz - 1, "south")
        for dx in (-4, 4):
            W.set(mx + dx, y, mz + 3, V.stairs("quartz", "north")); W.set(mx + dx, y, mz - 4, V.stairs("quartz", "south"))
        W.set(mx, y, z1 - 1, "minecraft:white_banner[rotation=0]")
        C.sign(W, mx + 3, y, mz + 3, ["EMBASSY OF", fac.upper(), "faction delegation", ""], rot=0)
        b.sites["F7 embassy " + fac] = (mx, y, mz + 4)
    b.sites["F7"] = (144, y, 200)


def F8(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    W.fill(128, y, 135, 160, y, 145, "minecraft:polished_blackstone_slab[type=top,waterlogged=false]")
    for x in range(129, 160, 3):
        if abs(x - 144) < 3: continue
        V.lectern(W, x, y + 1, 135, "south"); V.lectern(W, x, y + 1, 145, "north")
        W.set(x, y, 133, V.stairs("quartz", "north")); W.set(x, y, 147, V.stairs("quartz", "south"))
    C.sign(W, 144, y, 128, ["DIPLOMATIC HALL", "negotiations", "", ""], rot=0)
    tr = cellr(4, 4)
    rbox(W, tr, y, 8, doors=("w",))
    x0, z0, x1, z1 = tr
    mx, mz = (x0 + x1) // 2, (z0 + z1) // 2
    W.fill(mx - 3, y, mz - 1, mx + 3, y, mz + 1, BRK); V.lectern(W, mx, y + 1, mz, "south")
    for i in range(5):
        V.chest(W, x0 + 2 + i * 2, y, z1 - 1, "north")
    C.sign(W, mx, y, mz + 3, ["TREATY ROOM", "signed treaties", "vault chests", ""], rot=0)
    b.sites["F8 treaty room"] = (mx, y, mz + 4)
    fill_cells(b, y, 7, "lounge", skip=((0, 5), (5, 5)), special={(4, 4)})
    b.sites["F8"] = (144, y, 200)


def F9(b, y, k):
    import math
    W = b.W
    hall(W, y, 12, doors="ns")
    cx, cz = 144, 150
    for t in range(5):
        r0 = 12 + t * 3
        for ang in range(0, 181, 2):
            a = math.radians(ang)
            xx, zz = int(round(cx + r0 * math.cos(a))), int(round(cz + r0 * math.sin(a)))
            if 114 < xx < 174 and 114 < zz < 174 and abs(xx - 144) > 3:
                W.set(xx, y + t, zz, V.stairs("quartz", "north"))
                for yy in range(y, y + t):
                    W.set(xx, yy, zz, BRK)
    W.fill(cx - 3, y, cz - 3, cx + 3, y, cz + 3, PU)
    V.lectern(W, cx, y + 1, cz, "south")
    W.fill(138, y, 118, 150, y, 122, BRK); W.fill(140, y + 1, 119, 148, y + 1, 121, PU)
    C.sign(W, 144, y, 126, ["GOVERNMENT CHAMBER", "Vanguard assembly", "lighting levers at", "the south ends of both walls"], rot=0)
    lighting(b, y)
    fill_cells(b, y, 7, "office", skip=((0, 5), (5, 5)))
    b.sites["F9 chamber"] = (144, y, 128)
    b.sites["F9"] = (144, y, 200)


def F10(b, y, k):
    W = b.W
    hall(W, y, 12)
    aisle_carpet(W, y)
    W.fill(130, y, 130, 158, y, 140, "minecraft:polished_blackstone_slab[type=top,waterlogged=false]")
    for x in range(131, 158, 4):
        if abs(x - 144) < 3: continue
        W.set(x, y, 128, V.stairs("quartz", "north")); W.set(x, y, 142, V.stairs("quartz", "south"))
    C.sign(W, 144, y, 160, ["EXECUTIVE OFFICES", "royal leadership", "boardroom", ""], rot=0)
    fill_cells(b, y, 7, "office", skip=((0, 5), (5, 5)))
    b.sites["F10"] = (144, y, 200)


def F11(b, y, k):
    """Queen's exclusive floor: lounge (hall), office, bedroom suite, vault with a hidden bookcase door, skybridge corridor through the south wall to the canvas edge (flat at F11 stand y; the lead's connector continues), roof-access stair."""
    W = b.W
    hall(W, y, 12, doors="ns")
    aisle_carpet(W, y)
    cx = 144
    for dx in (-8, 8):
        for dz in (-6, 0, 6):
            W.set(cx + dx, y, 150 + dz, V.stairs("quartz", "east" if dx < 0 else "west"))
    W.fill(cx - 3, y, 130, cx + 3, y, 132, "minecraft:polished_blackstone_slab[type=top,waterlogged=false]")
    C.sign(W, cx, y, 124, ["ROYAL LOUNGE", "Queen wetygo.wav", "private floor", ""], rot=0)
    for (xa, xb) in ((35, 68), (220, 252)):                              # the two stair lobbies are gated with iron doors
        W.fill(xa, y, 220, xb, y + 4, 220, WH)
        xs = xb if xa == 35 else xa
        W.fill(xs, y, 220, xs, y + 4, 252, WH)
        gx = (xa + xb) // 2
        V.door_block(W, gx, y, 220, "south", "right" if False else "left") if False else None
        V.door_block(W, gx, y, 220, "south"); V.door_block(W, gx + 1, y, 220, "south")
        C.sign(W, gx + 3, y, 222, ["QUEEN'S FLOOR", "authorised only", "", ""], rot=0)
    c11 = cellr(1, 1)
    rbox(W, c11, y, 8, doors=("e",))
    pod_office(W, (c11[0] + 3, c11[1] + 3, c11[2] - 3, c11[3] - 3), y, "e")
    C.sign(W, c11[2] - 2, y, c11[3] - 3, ["ROYAL OFFICE", "", "", ""], rot=0)
    c14 = cellr(1, 4)
    rbox(W, c14, y, 8, doors=("e",))
    x0, z0, x1, z1 = c14
    for i in range(3):
        V.bed(W, x0 + 3 + i * 4, y, z0 + 2, "south", "purple")
    V.chest(W, x0 + 2, y, z1 - 1, "north"); V.lectern(W, x1 - 2, y, z1 - 1, "north")
    C.sign(W, x0 + 12, y, z1 - 3, ["ROYAL SUITE", "private bedroom", "", ""], rot=0)
    vr = cellr(4, 1)                                                     # vault: cell (4,1), hidden door in its south wall
    W.fill(vr[0], y, vr[1], vr[2], y + 7, vr[3], WH)
    W.fill(vr[0] + 1, y, vr[1] + 1, vr[2] - 1, y + 6, vr[3] - 3, 0)
    W.fill(vr[0], y + 8, vr[1], vr[2], y + 8, vr[3], WH)
    for lx in range(vr[0] + 4, vr[2] - 2, 7):
        for lz in range(vr[1] + 4, vr[3] - 4, 7):
            W.set(lx, y + 7, lz, LAMP)
    hidden_door_vault(b, y, 198, 104)
    for i in range(6):
        V.chest(W, 192 + i * 3, y, 80, "south")
    V.chest(W, 192, y, 90, "north")
    W.set(200, y, 96, "minecraft:ender_chest[facing=south,waterlogged=false]")
    C.sign(W, 198, y, 92, ["ROYAL VAULT", "Queen only", "", ""], rot=0)
    fill_cells(b, y, 7, "lounge", skip=((0, 5), (5, 5), (1, 1), (1, 4), (4, 1), (4, 2)))
    z1 = b.z1                                                            # skybridge
    for x in range(141, 148):
        W.fill(x, y, z1 - 2, x, y + 4, z1, 0)
    V.security_door(W, "royal", 141, y, 220, 6, "south")
    for z in range(z1 + 1, b.sz):
        for x in range(cx - 3, cx + 4):
            W.set(x, y - 1, z, BRK)
            for yy in range(y, y + 4):
                W.set(x, yy, z, 0)
            W.set(x, y + 4, z, "minecraft:purple_stained_glass")
        for x in (cx - 4, cx + 4):
            for yy in range(y - 1, y + 5):
                W.set(x, yy, z, "minecraft:purple_stained_glass" if yy > y - 1 else BRK)
        if z % 12 == 0:
            W.set(cx, y + 3, z, LAMP)
    for z in range(z1 + 8, b.sz - 4, 8):
        for x in (cx - 4, cx + 4):
            for yy in range(V.G + 1, y - 1):
                W.set(x, yy, z, BRK)
    C.sign(W, cx + 2, y, z1 + 4, ["ROYAL SKYBRIDGE", "to the Queen's Castle F10", "(private)", ""], rot=0)
    b.sites["F11 skybridge end"] = (cx, y, b.sz - 2)
    b.sites["F11 royal gate"] = (cx, y, 224)
    b.notes.append("skybridge end: canvas (%d,%d,%d) = world (%d,%d,%d); flat at F11 stand, 7 wide (x %d..%d), glass roof y+4" % (cx, y, b.sz - 1, b.ox + cx, y - 64, b.oz + b.sz - 1, b.ox + cx - 3, b.ox + cx + 3))
    wx, wz = 190, 118
    C.stairwell(W, wx, wz, y, 2, 13, material="quartz")
    b.sites["F11 roof stair"] = (wx + 1, y, wz - 2)
    b.sites["F11"] = (cx, y, 200)


# ------------------------------------------------------------------------------------------------ underground
CENTRE_CROSS = tuple((c, r) for c in range(6) for r in range(6) if c in (2, 3) or r in (2, 3))


def B1(b, y, k):
    W = b.W
    hall(W, y, 9)
    for x in range(120, 169, 8):
        if abs(x - 144) < 5: continue
        W.fill(x, y, 125, x + 3, y, 127, BRK); V.lectern(W, x + 1, y + 1, 126, "south")
    V.security_door(W, "birds", 141, y, 100, 6, "south")
    C.sign(W, 144, y, 120, ["CREDENTIAL VERIFICATION", "present your book", "(server-side check)", ""], rot=0)
    fill_cells(b, y, 6, "locker", skip=((0, 0),))
    b.sites["B1"] = (144, y, 200)
    b.sites["B1 checkpoint"] = (144, y, 105)


def B2(b, y, k):
    hall(b.W, y, 9)
    b.sorter_info = sorter(b, y)
    fill_cells(b, y, 6, "archive", skip=((0, 0),))
    b.sites["B2"] = (144, y, 200)


def B3(b, y, k):
    W = b.W
    hall(W, y, 9)
    for x in range(118, 171, 3):
        for z in range(120, 170, 6):
            if abs(x - 144) < 4: continue
            W.set(x, y, z, "minecraft:barrel[facing=up,open=false]"); W.set(x, y + 1, z, "minecraft:barrel[facing=up,open=false]")
            W.set(x, y, z + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]")
    for x in range(119, 130, 2):
        W.set(x, y, 118, "minecraft:purple_shulker_box[facing=up]")
    C.sign(W, 144, y, 123, ["BULK + SHULKER", "storage model", "(not automated)", ""], rot=0)
    fill_cells(b, y, 6, "locker", skip=((0, 0),))
    b.sites["B3"] = (144, y, 200)


def B4(b, y, k):
    W = b.W
    cx = 144
    W.fill(112, y, 112, 176, y + 8, 176, 0)
    for z in list(range(b.z0 + b.T, 112)) + list(range(177, b.z1 - b.T + 1)):
        for lane, off in (("rail", -4), ("ice", 4)):
            b._stub_cell(cx + off, y, z, lane, "north_south", z)
    for x in list(range(b.x0 + b.T, 112)) + list(range(177, b.x1 - b.T + 1)):
        for lane, off in (("rail", -4), ("ice", 4)):
            b._stub_cell(x, y, b.cz + off, lane, "east_west", x)
    W.fill(112, y - 1, 112, 176, y - 1, 176, SQ)
    for z in range(112, 177):
        W.set(cx - 4, y - 1, z, "minecraft:redstone_block" if z % 3 == 0 else "minecraft:stone_bricks")
        W.set(cx - 4, y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]" if z % 3 == 0 else "minecraft:rail[shape=north_south,waterlogged=false]")
        for d in (-1, 0, 1):
            W.set(cx + 4 + d, y - 1, z, "minecraft:blue_ice")
    W.fill(cx - 2, y - 1, 112, cx + 2, y - 1, 176, BRK)
    for z in range(118, 171, 12):
        W.set(cx - 1, y, z, V.stairs("quartz", "east")); W.set(cx + 1, y, z, V.stairs("quartz", "west"))
    for z in range(116, 173, 8):
        W.set(cx - 4, y + 6, z, LAMP); W.set(cx + 4, y + 6, z, LAMP)
        W.set(cx - 4, y + 7, z, BRK); W.set(cx + 4, y + 7, z, BRK)
    for xx in (112, 176):
        for dz in (-4, 4):
            W.set(xx, y, b.cz + dz, BRK) if False else None
    C.sign(W, cx, y, 120, ["BIRDS STATION", "rail lane W | ice lane E", "transit level y 101", "N: Unstables  S: Castle"], rot=0)
    fill_cells(b, y, 6, "lounge", skip=((0, 0),) + CENTRE_CROSS)
    b.sites["B4"] = (cx + 1, y, 130)
    b.sites["B4 platform"] = (cx, y, 150)


def B5(b, y, k):
    W = b.W
    cx, cz = 144, 144
    W.fill(cx - 12, y, cz - 12, cx + 12, y + 5, cz + 12, 0)
    def tunnel(ax, lo, hi):
        for t in range(lo, hi + 1):
            for d in (-2, -1, 0, 1, 2):
                xx, zz = (cx + d, t) if ax == "z" else (t, cz + d)
                for yy in range(y, y + 5):
                    W.set(xx, yy, zz, 0)
                W.set(xx, y - 1, zz, BRK); W.set(xx, y + 5, zz, BRK)
            for d in (-3, 3):
                xx, zz = (cx + d, t) if ax == "z" else (t, cz + d)
                for yy in range(y - 1, y + 6):
                    W.set(xx, yy, zz, BRK)
            if t % 10 == 0:
                xx, zz = (cx, t) if ax == "z" else (t, cz)
                W.set(xx, y + 4, zz, LAMP)
    tunnel("z", 0, cz - 13); tunnel("z", cz + 13, b.sz - 1); tunnel("x", 0, cx - 13); tunnel("x", cx + 13, b.sx - 1)
    W.fill(cx - 12, y + 6, cz - 12, cx + 12, y + 6, cz + 12, BRK)
    for z in range(cz - 12, cz + 13, 6):
        W.set(cx - 12, y + 5, z, LAMP); W.set(cx + 12, y + 5, z, LAMP)
    for lx in range(cx - 12, cx + 13, 6):
        W.set(lx, y + 5, cz - 12, LAMP); W.set(lx, y + 5, cz + 12, LAMP)
    C.sign(W, cx, y, cz + 6, ["ROYAL TUNNELS", "south: Queen's Castle", "N / E / W reserved", ""], rot=0)
    C.sign(W, cx + 2, y, b.sz - 6, ["TO THE CASTLE", "private royal tunnel", "", ""], rot=0)
    fill_cells(b, y, 6, "locker", skip=((0, 0),) + CENTRE_CROSS)
    b.sites["B5"] = (cx, y, cz + 8)
    b.sites["B5 tunnel south"] = (cx, y, b.sz - 3)


def dock(b):
    """rooftop airship dock (a static platform with mast and sign; the working blimp is the lead's)"""
    W = b.W
    y = b.fy(11) + 13
    W.fill(60, y - 1, 60, 228, y - 1, 150, BK)
    for x in range(60, 229, 8):
        W.fill(x, y - 1, 60, x, y - 1, 150, WH)
    W.fill(144, y, 105, 144, y + 12, 105, BRK); W.set(144, y + 13, 105, "minecraft:end_rod[facing=up]")
    for x in (100, 188):
        for z in (80, 130):
            W.fill(x, y, z, x, y + 3, z, BRK); W.set(x, y + 4, z, LAMP)
    C.sign(W, 132, y, 125, ["AIRSHIP DOCK", "mooring platform", "blimp: lead's build", "(static dock)"], rot=0)
    b.sites["roof dock"] = (144, y, 120)
    b.sites["roof dock sign"] = (132, y, 127)


def build(out_dir):
    global _W
    b = V.Building("birds")
    _W = b.W
    b.terrain(); b.shell(); b.facade()
    for k in range(1, 12):
        floor_lamps(b, b.fy(k))
    for k in range(1, 6):
        floor_lamps(b, b.by(k))
    dock(b)
    b.floors({1: F1, 2: F2, 3: F3, 4: F4, 5: F5, 6: F6, 7: F7, 8: F8, 9: F9, 10: F10, 11: F11}, {1: B1, 2: B2, 3: B3, 4: B4, 5: B5})
    b.transit_stubs(level=4)
    b.sites["transit stub south"] = (b.cx - 4, V.TRANSIT_Y, b.sz - 4)
    return b.save(out_dir)


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "/tmp/vg_birds")
