"""RIFTBREK VANGUARD - THE NEXUS (N.E.X.U.S., spec section 11): 256 x 256, F1-F10 above ground, B1-B10 below, cyberpunk celestial spire, eight departments,
roof Aether airship terminal (hangar + Airlander-10 docking gantry, static), F8 floating decks.
usage: PYTHONPATH=tools python3 -m riftbrek.vg_nexus <outdir>        status of every system: docs/vanguard/buildings/nexus.md

Local frame: canvas origin world (7808, 14944); local y = world y + 64.  F1 stands on 141, Fk on 141+13(k-1); Bk on 141-10k (B1 131 ... B10 41).
Real (live-tested, see the doc) mechanics: hidden 2x2 piston door (F10), redstone lamp lighting circuit (F9), command-controlled credential doors (F3, existing datapack
tiers), dispenser kit pad (F1), B4 hopper-bin sorter with overflow riser to B5, B5 comparator status board, B7 isolation lock, B4->B1 powered-rail ramp + pedestrian stair.
Everything else is built-only (static) and labelled so.  Standard vanilla techniques; inspired by common public ones, not a copy of any creator's design."""
import os, sys, math
import numpy as np
from . import vg_common as V
from .vg_common import Building, room, sign, door_block, security_door, LAMP, WHITE, PURPLE, BLACK
from . import build_common as C
from .nbt import Byte, Long

KEY = "nexus"
M = lambda n: "minecraft:" + n
QZ, PBB, SQ, DT = M("quartz_block"), M("polished_blackstone_bricks"), M("smooth_quartz"), M("deepslate_tiles")
WC, PC, BC, PT = M("white_concrete"), M("purple_concrete"), M("black_concrete"), M("purple_terracotta")
TG, AME, OBS = M("tinted_glass"), M("amethyst_block"), M("obsidian")
FH = V.FH
AIR = 0
G = {}                                    # machine coordinates, for the doc and the live test (written to <outdir>/nexus_coords.json)


def slab(m, t="bottom"):
    return "minecraft:%s_slab[type=%s,waterlogged=false]" % (m, t)


def cont(W, x, y, z, kind, items=None, facing=None):
    if kind == "chest":
        W.set(x, y, z, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % (facing or "south"))
    elif kind == "barrel":
        W.set(x, y, z, "minecraft:barrel[facing=up,open=false]")
    elif kind in ("dispenser", "dropper"):
        W.set(x, y, z, "minecraft:%s[facing=%s,triggered=false]" % (kind, facing or "south"))
    elif kind == "hopper":
        W.set(x, y, z, "minecraft:hopper[enabled=true,facing=%s]" % (facing or "down"))
    if items:
        W.tile(x, y, z, {"id": M(kind), "Items": [{"Slot": Byte(s), "id": it, "count": c} for s, (it, c) in items.items()]})


def wire(W, cells, power=None, extra=None):
    D = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
    opp = {"north": "south", "south": "north", "west": "east", "east": "west"}
    cells = set(cells); power = power or {}; extra = extra or {}
    for (x, y, z) in cells:
        con = {}
        for d, (dx, dz) in D.items():
            if (x + dx, y, z + dz) in cells or (x + dx, y - 1, z + dz) in cells:
                con[d] = "side"
            elif (x + dx, y + 1, z + dz) in cells:
                con[d] = "up"
            elif d in extra.get((x, y, z), ()):
                con[d] = "side"
            else:
                con[d] = "none"
        n = [d for d in D if con[d] != "none"]
        if len(n) == 1:
            con[opp[n[0]]] = "side"
        W.set(x, y, z, "minecraft:redstone_wire[east=%s,north=%s,power=%d,south=%s,west=%s]" % (con["east"], con["north"], power.get((x, y, z), 0), con["south"], con["west"]))


def wsign(W, x, y, z, lines, facing, color="purple"):
    C.sign(W, x, y, z, lines, wall=facing, color=color)


def doorway_sign(b, x, y, z, w, d, door, lines):
    W = b.W
    xc, zc = x + w // 2, z + d // 2
    if door == "south":
        C.sign(W, xc, y + 3, z + d + 1, lines, wall="south")
    elif door == "north":
        C.sign(W, xc, y + 3, z - 2, lines, wall="north")
    elif door == "east":
        C.sign(W, x + w + 1, y + 3, zc, lines, wall="east")
    elif door == "west":
        C.sign(W, x - 2, y + 3, zc, lines, wall="west")


BLK = {"craft": "crafting_table", "cart": "cartography_table", "smith": "smithing_table", "fletch": "fletching_table", "book": "bookshelf", "ench": "enchanting_table",
       "anvil": "anvil[facing=north]", "loom": "loom[facing=south]", "grind": "grindstone[face=floor,facing=north]", "lode": "lodestone", "barrel": "barrel[facing=up,open=false]",
       "chest": "chest[facing=south,type=single,waterlogged=false]", "lect": "lectern[facing=south,has_book=false,powered=false]", "furn": "blast_furnace[facing=south,lit=false]",
       "gold": "gold_block", "iron": "iron_block", "dia": "diamond_block", "lamp": "sea_lantern", "comp": "composter[level=0]", "brew": "brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]",
       "stone": "stonecutter[facing=south]", "bell": "bell[attachment=floor,facing=north,powered=false]", "jukebox": "jukebox[has_record=false]", "note": "note_block[instrument=harp,note=0,powered=false]"}


def furn(b, Y, x, z, w, d, door, items, desk=True):
    """functional blocks along the wall opposite the door + a slab desk with chairs"""
    W = b.W
    ids = [M(BLK.get(i, i)) for i in items]
    if door in ("east", "west"):
        bx = x if door == "east" else x + w - 1
        n = len(ids)
        for i, blk in enumerate(ids):
            zz = z + 2 + i * max(2, (d - 4) // max(n, 1))
            if zz < z + d - 1:
                W.set(bx, Y, zz, blk)
        if desk and w > 8:
            dx = x + w // 2
            W.fill(dx, Y, z + 3, dx, Y, z + d - 4, slab("polished_blackstone"))
            for zz in range(z + 4, z + d - 4, 3):
                W.set(dx - 1, Y, zz, V.stairs("quartz", "east")); W.set(dx + 1, Y, zz, V.stairs("quartz", "west"))
    else:
        bz = z if door == "south" else z + d - 1
        n = len(ids)
        for i, blk in enumerate(ids):
            xx = x + 2 + i * max(2, (w - 4) // max(n, 1))
            if xx < x + w - 1:
                W.set(xx, Y, bz, blk)
        if desk and d > 8:
            dz = z + d // 2
            W.fill(x + 3, Y, dz, x + w - 4, Y, dz, slab("polished_blackstone"))
            for xx in range(x + 4, x + w - 4, 3):
                W.set(xx, Y, dz - 1, V.stairs("quartz", "south")); W.set(xx, Y, dz + 1, V.stairs("quartz", "north"))


def rm(b, Y, x, z, w, d, name, door, items=(), h=8, wall=WC, lines=None, desk=True):
    room(b.W, x, Y, z, w, d, h, wall_m=wall, door=door, door_w=3)
    doorway_sign(b, x, Y, z, w, d, door, lines or [name[:15], "", "", ""])
    xc, zc = x + w // 2, z + d // 2
    b.sites[name] = {"south": (xc, Y, z + d - 1), "north": (xc, Y, z), "east": (x + w - 1, Y, zc), "west": (x, Y, zc)}[door]
    furn(b, Y, x, z, w, d, door, items, desk)


COLS = {"L": (70, 28, "east"), "R": (222, 28, "west")}
ROWS = {0: 90, 1: 140, 2: 190}


def grid(b, Y, specs):
    """specs: {(col,row): (name, items, lines)}; rooms 28 x 36, doors facing the central aisle"""
    for (c, r), (name, items, lines) in specs.items():
        x, w, door = COLS[c]
        rm(b, Y, x, ROWS[r], w, 36, name, door, items, lines=lines)


def banner(b, Y, text, sub, x=160, z=268):
    """department area banner: glowing floor inlay + pillars with signs"""
    W = b.W
    W.fill(x - 14, Y - 1, z, x + 14, Y - 1, z + 3, PC)
    W.fill(x - 14, Y - 1, z + 1, x + 14, Y - 1, z + 2, BC)
    for sx in (x - 14, x + 14):
        W.fill(sx, Y, z, sx, Y + 5, z, PBB); W.set(sx, Y + 6, z, M("sea_lantern"))
        wsign(W, sx, Y + 3, z + 1, [text, sub, "", ""], "south")


def lattice(b, y, h, step=10):
    """underground ceiling lamps (sea lanterns) over the whole interior wherever the cell is free"""
    W = b.W
    for x in range(b.ix0 + 4, b.ix1 - 2, step):
        for z in range(b.iz0 + 4, b.iz1 - 2, step):
            if W.a[y + h - 1, z, x] == 0:
                W.set(x, y + h - 1, z, LAMP)


def command_console(W, x, y, z, items):
    for i, (label, cmd) in enumerate(items):
        xx = x + i * 3
        W.set(xx, y, z, "minecraft:command_block[conditional=false,facing=up]")
        W.tile(xx, y, z, {"id": "minecraft:command_block", "Command": cmd, "auto": Byte(0), "TrackOutput": Byte(0), "powered": Byte(0), "conditionMet": Byte(0), "SuccessCount": 0,
                          "LastOutput": "", "UpdateLastExecution": Byte(1), "LastExecution": Long(0)})
        W.set(xx, y, z + 1, "minecraft:polished_blackstone_button[face=wall,facing=south,powered=false]")
        W.set(xx, y + 1, z + 1, "minecraft:crimson_wall_sign[facing=south,waterlogged=false]")
        W.tile(xx, y + 1, z + 1, {"id": "minecraft:sign", "is_waxed": Byte(1), "front_text": {"has_glowing_text": Byte(1), "color": "red", "messages": [label, "press", "", ""]},
                                  "back_text": {"has_glowing_text": Byte(0), "color": "black", "messages": ["", "", "", ""]}})


# ============================================================================================ MACHINES
def hidden_door(b, y, a=140, Z=124):
    """F10: wall plane z=Z between the director's suite (south, front plane z=Z+1) and a secret study (north).  Door blocks x=a,a+1 / y,y+1 in plane Z; sticky pistons at a-2 and a+3
    (both rows) hold the door blocks in the doorway while POWERED (closed = powered).  A hidden lever on block K flips a torch inverter: lever ON -> torch OFF -> pistons retract and
    pull the door blocks aside -> OPEN.  Bus dust at z=Z-2, S blocks at z=Z-1 carry the upper dust (steps up) so both piston rows are powered.  Shipped CLOSED."""
    W = b.W; Y = y
    W.fill(a - 12, Y, Z + 1, a + 14, Y + 6, Z + 1, QZ)                    # front plane (suite side)
    W.fill(a - 12, Y + 6, Z + 1, a + 14, Y + 6, Z + 1, PC)
    room(W, a - 8, Y, Z - 11, 21, 11, 7, wall_m=WC, door=None, lamp=True)  # secret study; its south wall is the wall plane
    for ax in (a, a - 8):
        W.fill(ax, Y, Z + 1, ax + 1, Y + 1, Z + 1, AIR)                   # 2 x 2 alcoves in the front plane
    W.set(a - 8, Y, Z + 1, M("amethyst_cluster[facing=up,waterlogged=false]")); W.set(a - 7, Y + 1, Z + 1, M("lantern[hanging=false]"))
    pl, pr = a - 2, a + 3
    for px, face in ((pl, "east"), (pr, "west")):
        for yy in (Y, Y + 1):
            W.set(px, yy, Z, "minecraft:sticky_piston[extended=true,facing=%s]" % face)
    for yy in (Y, Y + 1):
        W.set(a - 1, yy, Z, "minecraft:piston_head[facing=east,short=false,type=sticky]")
        W.set(a + 2, yy, Z, "minecraft:piston_head[facing=west,short=false,type=sticky]")
        W.set(a, yy, Z, WC); W.set(a + 1, yy, Z, WC)
    cells, pw = set(), {}
    for px in (pl, pr):
        W.set(px, Y, Z - 1, M("stone_bricks"))
        cells |= {(px, Y + 1, Z - 1)}
    kx = a + 6
    cells |= {(x, Y, Z - 2) for x in range(pl, kx + 1)}
    for c in cells:
        pw[c] = 15
    W.set(kx, Y, Z, M("stone_bricks"))
    W.set(kx, Y, Z - 1, "minecraft:redstone_wall_torch[facing=north,lit=true]")
    wire(W, cells, pw, extra={(kx, Y, Z - 2): ("south",)})
    W.fill(kx - 5, Y, Z + 2, kx + 5, Y + 4, Z + 2, M("bookshelf"))        # hidden lever: 1-cell hole at floor level in a 2-thick bookshelf wall
    W.fill(kx - 5, Y + 1, Z + 1, kx + 5, Y + 4, Z + 1, M("bookshelf"))
    for xx in list(range(kx - 5, kx)) + list(range(kx + 1, kx + 6)):
        W.set(xx, Y, Z + 1, M("bookshelf"))
    W.set(kx, Y, Z + 2, AIR)
    W.set(kx, Y, Z + 1, "minecraft:lever[face=wall,facing=south,powered=false]")
    G["hidden_door"] = dict(a=a, Z=Z, y=Y, lever=[kx, Y, Z + 1], K=[kx, Y, Z], torch=[kx, Y, Z - 1],
                            door_cells=[[a, Y, Z], [a + 1, Y, Z], [a, Y + 1, Z], [a + 1, Y + 1, Z]], study=[a + 2, Y, Z - 6], alcove=[a, Y, Z + 3])
    b.sites["hidden door alcove (suite side)"] = (a, Y, Z + 3)
    for i, xx in enumerate(range(a - 5, a + 11, 4)):
        W.set(xx, Y, Z - 10, M(["lectern[facing=south,has_book=false,powered=false]", "chest[facing=south,type=single,waterlogged=false]", "enchanting_table", "smithing_table"][i % 4]))


def lighting_circuit(b, y, x0=118, x1=202, z=110):
    """F9: a lever on the south face of block B (x0-1) switches a cove of redstone lamps flush in the face of a cove wall (plane z): lamps at y+1, dust on top at y+2 (a lamp is
    powered by the dust above it; B strongly powers the first dust), a repeater every 12 cells (signal decay 15).  Shipped OFF."""
    W = b.W; Y = y
    W.fill(x0 - 2, Y, z, x1 + 1, Y + 5, z, WC)
    cells = set()
    for x in range(x0, x1 + 1):
        W.set(x, Y + 1, z, "minecraft:redstone_lamp[lit=false]")
        if (x - x0) % 12 == 11:
            W.set(x, Y + 2, z, "minecraft:repeater[delay=1,facing=west,locked=false,powered=false]")
        else:
            cells.add((x, Y + 2, z))
    cells.add((x0 - 1, Y + 2, z))
    W.set(x0 - 1, Y + 1, z, M("stone_bricks"))
    W.set(x0 - 1, Y + 1, z + 1, "minecraft:lever[face=wall,facing=south,powered=false]")
    wire(W, cells, {})
    G["lighting"] = dict(lever=[x0 - 1, Y + 1, z + 1], lamps=[[x, Y + 1, z] for x in (x0, x0 + 20, x0 + 40, x0 + 60, x1)], y=Y + 1, x0=x0, x1=x1, z=z, block=[x0 - 1, Y + 1, z])
    b.sites["lighting lever (council hall)"] = (x0 - 1, Y, z + 3)


def kit_pad(b, Y, x=100, z=250):
    """F1: pressure plate on block B (floor row); four dispensers (B's N/E/S/W neighbours, facing up) shoot demo kit items onto the pad.  The real Nexus kit is a datapack function
    (kit/nexus - requested): it must power B (setblock a redstone block on the plate cell for 2 ticks) or give the items itself."""
    W = b.W
    W.fill(x - 3, Y - 1, z - 3, x + 3, Y - 1, z + 3, BC)
    W.set(x, Y - 1, z, M("stone_bricks"))
    W.set(x, Y, z, M("polished_blackstone_pressure_plate[powered=false]"))
    kit = [("iron_pickaxe", 1), ("bread", 16), ("torch", 32), ("oak_boat", 1)]
    for (dx, dz), (it, n) in zip(((1, 0), (-1, 0), (0, 1), (0, -1)), kit):
        cont(W, x + dx, Y - 1, z + dz, "dispenser", {0: (M(it), n), 1: (M(it), n)}, facing="up")
    wsign(W, x, Y + 1, z - 4, ["NEXUS KIT PAD", "step on the plate", "demo items only", "datapack kit: requested"], "south") if False else None
    C.sign(W, x, Y, z - 4, ["NEXUS KIT PAD", "step on the plate", "demo items only", "real kit: datapack"], rot=0)
    G["kit_pad"] = dict(plate=[x, Y, z], B=[x, Y - 1, z], dispensers=[[x + 1, Y - 1, z], [x - 1, Y - 1, z], [x, Y - 1, z + 1], [x, Y - 1, z - 1]])
    b.sites["kit pad (F1)"] = (x, Y, z - 2)


def sorter(b, Y, X0=200, Zs=120):
    """B4: hopper-bin sorter.  Chest IN on hopper M0; 8 bin hoppers B_k below main-line hoppers M_k (k=1..8) each filled with 4 non-stackable fillers + 1 target item
    (so the bin accepts ONLY that item, up to a stack); main line runs east; last hopper drops into a 10-hopper riser through the B4 floor to chest OVF in B5 (overflow +
    unsorted items).  Shutdown: lever on block above... locks M0 (powered hopper does not transfer).  Techniques are the generic vanilla hopper-filter idea, own layout."""
    W = b.W
    ty = Y + 1                                       # main line y
    targets = ["cobblestone", "oak_log", "coal", "iron_ingot", "gold_ingot", "redstone", "lapis_lazuli", "diamond"]
    W.fill(X0 - 3, Y, Zs - 3, X0 + 13, Y + 5, Zs + 3, AIR)
    W.fill(X0 - 3, Y - 1, Zs - 3, X0 + 13, Y - 1, Zs + 3, BC)
    cont(W, X0, ty + 1, Zs, "chest", None, facing="south")
    W.set(X0, ty, Zs, "minecraft:hopper[enabled=true,facing=east]")
    for k in range(1, 9):
        x = X0 + k
        W.set(x, ty, Zs, "minecraft:hopper[enabled=true,facing=east]")
        fill = {i: (M("wooden_pickaxe"), 1) for i in range(4)}; fill[4] = (M(targets[k - 1]), 1)
        cont(W, x, Y, Zs, "hopper", fill, facing="down")
        W.set(x, Y - 1, Zs, BC)                                     # solid under bins: bins have no output
    W.set(X0 + 9, ty, Zs, "minecraft:hopper[enabled=true,facing=down]")
    # riser through the B4 floor (slab at Y-1 = 100) and B5 (y 99..92), chest OVF at B5 stand y (Y-10)
    for yy in range(Y, Y - 10, -1):
        W.set(X0 + 9, yy, Zs, "minecraft:hopper[enabled=true,facing=down]")
    W.set(X0 + 9, Y - 1, Zs, "minecraft:hopper[enabled=true,facing=down]")
    cont(W, X0 + 9, Y - 10, Zs, "chest", None, facing="north")
    for yy in range(Y - 9, Y - 1):                                  # glass sleeve round the riser in B5
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            if (dx, dz) != (0, 0):
                W.set(X0 + 9 + dx, yy, Zs + dz, M("tinted_glass"))
    # shutdown: lever on a block north of M0 (lever powers block -> M0 locked)
    W.set(X0, ty, Zs - 1, M("stone_bricks"))
    W.set(X0, ty, Zs - 2, "minecraft:lever[face=wall,facing=north,powered=false]")
    for k, t in enumerate(targets):
        C.sign(W, X0 + k + 1, Y, Zs + 2, [t.replace("_", " ")[:15], "bin %d" % (k + 1), "", ""], rot=0, color="white") if False else None
        wsign(W, X0 + k + 1, Y, Zs + 1, [t.replace("_", " ")[:14], "bin %d" % (k + 1), "", ""], "south", color="white")
    C.sign(W, X0 - 1, Y, Zs - 2, ["SORTER SHUTDOWN", "lever = LOCKED", "(hopper lock)", ""], rot=0)
    G["sorter"] = dict(X0=X0, Zs=Zs, y=ty, bin_y=Y, in_chest=[X0, ty + 1, Zs], lever=[X0, ty, Zs - 2], lock_block=[X0, ty, Zs - 1], ovf=[X0 + 9, Y - 10, Zs], targets=targets,
                       bins=[[X0 + k, Y, Zs] for k in range(1, 9)])
    b.sites["B4 sorter input"] = (X0 - 1, Y, Zs + 2)
    b.sites["B4 sorter shutdown lever"] = (X0 - 1, Y, Zs - 3)


def status_board(b, Y, xs, z_chest, names, feed=None, extra_x=None):
    """meter per channel i (x = xs[i]): probe chest at z_chest (y=Y), comparator at z_chest-1 (facing north, reads the chest), floor strip north: 15 redstone lamps in the floor row (Y-1)
    with dust on top (lamp powered by the dust above): the number of lit lamps = comparator signal (1..15).  Channel inputs are real containers: a chest fullness drives the strip."""
    W = b.W
    G.setdefault("boards", [])
    chans = []
    for i, x in enumerate(xs):
        if not (feed and feed == x):
            cont(W, x, Y, z_chest, "chest", None, facing="south")
        W.set(x, Y, z_chest - 1, "minecraft:comparator[facing=south,mode=compare,powered=false]")
        cells = set()
        for j in range(15):
            zz = z_chest - 2 - j
            W.set(x, Y - 1, zz, "minecraft:redstone_lamp[lit=false]")
            cells.add((x, Y, zz))
        wire(W, cells, {}, extra={(x, Y, z_chest - 2): ("south",)})
        W.fill(x - 1, Y, z_chest - 17, x + 1, Y, z_chest - 17, M("polished_blackstone_slab") + "[type=bottom,waterlogged=false]") if False else None
        wsign(W, x, Y + 1, z_chest + 1, [names[i][:14], "ch %d" % (i + 1), "", ""], "north") if False else None
        C.sign(W, x, Y, z_chest + 1, [names[i][:14], "ch %d" % (i + 1), "probe chest", "-> %d lamps" % 15], rot=8)
        chans.append(dict(name=names[i], chest=[x, Y, z_chest], comp=[x, Y, z_chest - 1], lamps=[[x, Y - 1, z_chest - 2 - j] for j in range(15)]))
    return chans


# ============================================================================================ ABOVE GROUND
DEPTS = ["01 NEXUS", "02 CELESTIALS", "03 ECLIPSE", "04 WAYFARERS", "05 SYNDICATE", "06 SENTINELS", "07 AETHER", "08 ARCHITECTS"]
DEPT_WHERE = ["F2 / B5 / B6", "F8", "F7", "F5", "F4", "F3", "roof + F1 desk", "F6"]


def rail_line(W, x0, x1, y, z, powered_every=3):
    for i, x in enumerate(range(x0, x1 + 1)):
        W.set(x, y - 1, z, M("redstone_block") if i % powered_every == 0 else M("stone_bricks"))
        W.set(x, y, z, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if i % powered_every == 0 else "minecraft:rail[shape=east_west,waterlogged=false]")


def F1(b, Y, k):
    W = b.W
    banner(b, Y, "THE NEXUS", "main interchange", 160, 272)
    # reception desk with a passage in the middle
    for (xa, xb) in ((140, 155), (165, 180)):
        W.fill(xa, Y, 262, xb, Y, 263, QZ); W.fill(xa, Y + 1, 262, xb, Y + 1, 262, slab("quartz"))
    C.sign(W, 147, Y + 2, 262, ["RECEPTION", "welcome to the", "NEXUS", ""], rot=0)
    C.sign(W, 172, Y + 2, 262, ["VISITOR DESK", "credentials", "F3 Sentinels", ""], rot=0)
    for x in range(143, 154, 5):
        W.set(x, Y, 266, V.stairs("quartz", "north")); W.set(x + 25, Y, 266, V.stairs("quartz", "north"))
    # department directory: eight kiosks
    for i, d in enumerate(DEPTS):
        x = 76 + i * 24
        W.fill(x, Y, 246, x, Y + 1, 246, PC)
        C.sign(W, x, Y + 2, 246, [d, DEPT_WHERE[i], "directory", ""], rot=0)
    # Aether air-traffic coordination desk
    W.fill(222, Y, 255, 236, Y, 257, BC); W.fill(222, Y + 1, 255, 236, Y + 1, 255, slab("black_concrete")) if False else None
    for xx in (224, 228, 232):
        W.set(xx, Y + 1, 256, M("lectern[facing=north,has_book=false,powered=false]"))
    C.sign(W, 229, Y + 2, 257, ["07 AETHER", "air traffic desk", "roof terminal: stairs F10", ""], rot=0)
    b.sites["F1 Aether desk"] = (229, Y, 252)
    # rail platforms: tram shuttle (static / local) west and east
    for (xa, xb, nm) in ((70, 140, "WEST"), (180, 250, "EAST")):
        for zz in (185, 195):
            rail_line(W, xa, xb, Y, zz)
            W.set(xa - 1, Y, zz, M("stone_bricks")); W.set(xb + 1, Y, zz, M("stone_bricks"))
        W.fill(xa, Y - 1, 187, xb, Y - 1, 193, M("smooth_quartz"))
        W.fill(xa, Y + 5, 184, xb, Y + 5, 196, BC)
        for xx in range(xa, xb + 1, 8):
            W.set(xx, Y + 4, 190, LAMP); W.fill(xx, Y, 190, xx, Y + 4, 190, PBB) if xx % 16 == 0 else None
        for xx in range(xa + 4, xb, 12):
            W.set(xx, Y, 188, V.stairs("quartz", "south")); W.set(xx, Y, 192, V.stairs("quartz", "north"))
        C.sign(W, xa + 6, Y, 190, ["PLATFORM %s" % nm, "local tram shuttle", "(built, untested)", ""], rot=0)
        # ice-boat dock lane
        W.fill(xa, Y - 1, 209, xb, Y - 1, 213, PBB)
        W.fill(xa, Y - 1, 210, xb, Y - 1, 212, M("blue_ice"))
        for zz in (209, 213):
            W.fill(xa, Y, zz, xb, Y, zz, M("polished_blackstone_brick_wall"))
        for xx in range(xa + 10, xb, 20):
            C.sign(W, xx, Y, 214, ["ICE-BOAT DOCK", "berth %d" % ((xx - xa) // 20 + 1), "boats not placed", ""], rot=0)
        b.sites["F1 platform %s" % nm] = (xa + 4 if nm == "WEST" else xb - 4, Y, 190)
    # grand stair down to B1 (6 wide): stand 141 -> 131 over 10 steps (x 148..153, z 226..235)
    for x in range(148, 154):
        for i in range(10):
            z = 226 + i; yc = 140 - i
            W.fill(x, 131, z, x, yc - 1, z, PBB) if yc > 131 else None
            W.fill(x, yc + 1, z, x, yc + 3, z, AIR)
            W.set(x, yc, z, V.stairs("polished_blackstone_brick", "north"))
    for xx in (147, 154):
        W.fill(xx, 131, 226, xx, 140, 236, PBB); W.fill(xx, Y, 226, xx, Y, 236, M("polished_blackstone_brick_wall"))
    C.sign(W, 150, Y + 1, 224, ["B1 RAILWAY", "B2 ICE BOATS", "stairs down", ""], rot=0)
    b.sites["F1 grand stair top"] = (150, Y, 224)
    kit_pad(b, Y, 100, 250)
    b.sites["F1 reception"] = (160, Y, 258)


def aisle_floor(b, Y, dept, banner_sub):
    banner(b, Y, dept, banner_sub, 160, 272)


def F2(b, Y, k):
    W = b.W
    banner(b, Y, "01 NEXUS", "central command", 160, 272)
    grid(b, Y, {("L", 0): ("F2 Communications", ["note", "jukebox", "lect", "bell"], ["COMMUNICATIONS", "01 NEXUS", "", ""]),
                ("L", 1): ("F2 Automation lab", ["craft", "furn", "comp", "brew", "smith"], ["AUTOMATION LAB", "central automation", "", ""]),
                ("L", 2): ("F2 Server racks", ["barrel", "barrel", "barrel", "barrel", "barrel", "barrel"], ["SERVER RACKS", "model - untested", "", ""]),
                ("R", 0): ("F2 Infrastructure monitoring", ["lect", "cart", "lect", "cart"], ["INFRA MONITORING", "01 NEXUS", "", ""]),
                ("R", 1): ("F2 Dispatch", ["lect", "lect", "bell"], ["DISPATCH", "", "", ""]),
                ("R", 2): ("F2 Nexus department office", ["book", "book", "lect", "chest"], ["NEXUS DEPT OFFICE", "N.E.X.U.S.", "", ""])})
    names = ["B4 OVERFLOW", "SORTER LOCK", "HANGAR", "CHECKPOINT", "RAILWAY", "ICE DOCK", "LOCKDOWN", "POWER"]
    xs = [122 + 4 * i for i in range(8)]
    ch = status_board(b, Y, xs, 150, names)
    G["f2_board"] = dict(y=Y, chans=ch)
    C.sign(W, 138, Y, 154, ["CENTRAL COMMAND", "monitoring wall", "inputs = probe chests", "real feed: B5 board"], rot=0, color="red")
    b.sites["F2 monitoring wall"] = (138, Y, 152)
    b.sites["F2 Communications"] = b.sites["F2 Communications"]


def F3(b, Y, k):
    W = b.W
    banner(b, Y, "06 SENTINELS", "security center", 160, 272)
    grid(b, Y, {("L", 0): ("F3 Visitor management", ["lect", "lect", "chest"], ["VISITOR MGMT", "06 SENTINELS", "", ""]),
                ("L", 1): ("F3 Credential verification", ["lect", "lect", "lect", "grind"], ["CREDENTIAL", "VERIFICATION", "", ""]),
                ("L", 2): ("F3 Armory", ["chest", "chest", "chest", "anvil", "grind"], ["ARMORY", "", "", ""]),
                ("R", 0): ("F3 Emergency response", ["bell", "lect", "chest"], ["EMERGENCY", "RESPONSE", "", ""]),
                ("R", 1): ("F3 Incident records", ["book", "book", "lect"], ["INCIDENT LOG", "", "", ""]),
                ("R", 2): ("F3 Sentinels office", ["book", "lect", "chest"], ["SENTINELS OFFICE", "", "", ""])})
    # security center zone with the credential checkpoint on its south wall (command-controlled iron doors, existing datapack tiers)
    room(W, 120, Y, 95, 80, 80, 8, wall_m=WC, door=None, lamp=True)
    security_door(W, "public", 157, Y, 175, 6, "south")
    G["door_public"] = dict(cmd=[157, Y + 3, 175], slot=[157, Y + 2, 175], doors=[[157 + i, Y, 175] for i in range(6)], y=Y)
    # inner checkpoint (member tier) across the middle of the zone
    W.fill(120, Y, 135, 199, Y + 7, 135, WC)
    security_door(W, "member", 157, Y, 135, 6, "south")
    G["door_member"] = dict(cmd=[157, Y + 3, 135], slot=[157, Y + 2, 135], doors=[[157 + i, Y, 135] for i in range(6)], y=Y)
    for x in (130, 140, 175, 185):
        W.set(x, Y, 168, M("lectern[facing=south,has_book=false,powered=false]"))
    W.fill(145, Y, 160, 175, Y, 160, slab("quartz")); C.sign(W, 160, Y + 1, 160, ["VISITOR DESK", "ID book at checker", "", ""], rot=0)
    # holding cell
    W.fill(125, Y, 100, 135, Y + 3, 100, M("iron_bars")); W.fill(125, Y, 112, 135, Y + 3, 112, M("iron_bars"))
    W.fill(125, Y, 100, 125, Y + 3, 112, M("iron_bars")); W.fill(135, Y, 100, 135, Y + 3, 112, M("iron_bars"))
    W.fill(126, Y, 101, 134, Y + 3, 111, AIR); W.set(130, Y, 100, AIR); W.set(130, Y + 1, 100, AIR); W.set(130, Y + 2, 100, AIR)
    W.fill(125, Y + 4, 100, 135, Y + 4, 112, WC)
    C.sign(W, 130, Y, 114, ["HOLDING CELL", "gameplay only", "", ""], rot=0)
    # emergency console (existing functions) + lockdown indicator driven by monitor/lockdown_lamp
    command_console(W, 150, Y, 100, [("LOCKDOWN", "function riftbrek:lockdown/console_on"), ("LIFT LOCK", "function riftbrek:lockdown/console_off"),
                                     ("ALARMS", "function riftbrek:alarm/all"), ("RESET", "function riftbrek:alarm/reset")])
    C.sign(W, 156, Y, 97, ["EMERGENCY CONTROLS", "lockdown / alarms", "", ""], rot=0, color="red")
    mx, mz = 172, 99
    C.cmdblock(W, mx, Y + 2, mz, "function riftbrek:monitor/lockdown_lamp")
    for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        W.set(mx + dx, Y + 3, mz + dz, "minecraft:redstone_lamp[lit=false]")
    W.set(mx, Y + 4, mz, "minecraft:redstone_lamp[lit=false]")
    W.fill(mx - 1, Y, mz - 1, mx + 1, Y + 1, mz + 1, PBB)
    W.set(mx, Y + 2, mz, M("repeating_command_block[conditional=false,facing=up]"))
    C.cmdblock(W, mx, Y + 2, mz, "function riftbrek:monitor/lockdown_lamp")
    G["lockdown_lamp"] = dict(cmd=[mx, Y + 2, mz], slot=[mx, Y + 3, mz], lamps=[[mx + 1, Y + 3, mz], [mx - 1, Y + 3, mz], [mx, Y + 3, mz + 1], [mx, Y + 3, mz - 1], [mx, Y + 4, mz]])
    C.sign(W, mx, Y, mz + 3, ["LOCKDOWN LAMP", "lit while HQ locked", "", ""], rot=0, color="red")
    b.sites["F3 checkpoint (public tier)"] = (160, Y, 178)
    b.sites["F3 inner zone"] = (160, Y, 120)
    b.sites["F3 console"] = (151, Y, 103)


def F4(b, Y, k):
    W = b.W
    banner(b, Y, "05 SYNDICATE", "bank and market", 160, 272)
    grid(b, Y, {("L", 0): ("F4 Treasury", ["gold", "gold", "chest", "chest", "iron"], ["TREASURY", "05 SYNDICATE", "", ""]),
                ("L", 1): ("F4 Commerce office", ["book", "lect", "chest"], ["COMMERCE", "", "", ""]),
                ("L", 2): ("F4 Accounting", ["lect", "lect", "book", "cart"], ["ACCOUNTING", "", "", ""]),
                ("R", 0): ("F4 Exchange", ["barrel", "barrel", "chest", "lect"], ["EXCHANGE", "", "", ""]),
                ("R", 1): ("F4 Syndicate director", ["book", "lect", "chest"], ["SYNDICATE DIRECTOR", "", "", ""]),
                ("R", 2): ("F4 Contracts", ["lect", "book", "anvil"], ["CONTRACTS", "", "", ""])})
    # bank hall with tellers; vault behind a leader-tier command-controlled door
    room(W, 120, Y, 95, 80, 45, 8, wall_m=WC, door="south", door_w=7)
    W.fill(125, Y, 118, 195, Y, 118, QZ); W.fill(125, Y + 1, 118, 195, Y + 2, 118, M("glass_pane")) if False else None
    for x in range(128, 195, 8):
        W.fill(x, Y + 1, 118, x + 1, Y + 2, 118, M("purple_stained_glass_pane"))
        C.sign(W, x, Y + 1, 119, ["TELLER", "%d" % ((x - 120) // 8), "", ""], rot=0, color="black") if False else None
        W.set(x, Y, 121, V.stairs("quartz", "north"))
    C.sign(W, 160, Y + 3, 119, ["SYNDICATE BANK", "kingdom bank", "", ""], rot=0) if False else wsign(W, 160, Y + 4, 97, ["SYNDICATE BANK", "teller counter south", "", ""], "south")
    W.fill(145, Y, 96, 175, Y + 6, 108, M("iron_block"))
    W.fill(146, Y, 97, 174, Y + 5, 107, AIR)
    W.fill(145, Y, 108, 175, Y + 6, 108, M("iron_block"))
    security_door(W, "leader", 157, Y, 108, 6, "south", frame=M("iron_block"))
    for x in range(148, 173, 3):
        cont(W, x, Y, 98, "chest", None, "south"); W.set(x, Y + 1, 98, M("gold_block"))
    W.set(160, Y, 102, M("gold_block")); W.set(161, Y, 102, M("gold_block"))
    G["door_vault"] = dict(cmd=[157, Y + 3, 108], slot=[157, Y + 2, 108], y=Y)
    W.fill(145, Y + 7, 96, 175, Y + 7, 108, WC)
    # marketplace trading hall: 12 stalls
    for i in range(12):
        x = 105 + (i % 6) * 18; z = 175 + (i // 6) * 18
        W.fill(x, Y, z, x + 4, Y, z + 1, M("barrel[facing=up,open=false]") if False else BC)
        W.fill(x, Y + 1, z, x + 4, Y + 1, z, slab("spruce") if False else slab("dark_oak"))
        for xx in (x, x + 4):
            W.fill(xx, Y, z + 2, xx, Y + 3, z + 2, M("dark_oak_fence")); W.fill(xx, Y, z - 1, xx, Y + 3, z - 1, M("dark_oak_fence"))
        W.fill(x, Y + 4, z - 1, x + 4, Y + 4, z + 2, M("purple_wool") if i % 2 else M("white_wool"))
        cont(W, x + 1, Y + 1, z + 1, "barrel", None); cont(W, x + 3, Y + 1, z + 1, "barrel", None)
        C.sign(W, x + 2, Y + 2, z + 1, ["STALL %d" % (i + 1), "market", "", ""], rot=0)
    b.sites["F4 trading hall"] = (160, Y, 205)
    b.sites["F4 bank hall"] = (160, Y, 125)
    b.sites["F4 vault door"] = (160, Y, 110)


def F5(b, Y, k):
    W = b.W
    banner(b, Y, "04 WAYFARERS", "expedition HQ", 160, 272)
    grid(b, Y, {("L", 0): ("F5 Cartography lab", ["cart", "cart", "cart", "cart", "cart", "lect"], ["CARTOGRAPHY", "04 WAYFARERS", "", ""]),
                ("L", 1): ("F5 Expedition prep", ["barrel", "chest", "barrel", "chest", "craft", "furn"], ["EXPEDITION PREP", "", "", ""]),
                ("L", 2): ("F5 Navigation", ["lode", "lode", "lect", "lect", "cart"], ["NAVIGATION", "lodestones", "", ""]),
                ("R", 0): ("F5 Equipment lockers", ["chest", "chest", "chest", "chest", "chest", "chest"], ["EQUIPMENT", "LOCKERS", "", ""]),
                ("R", 1): ("F5 Briefing room", ["lect", "book"], ["BRIEFING", "", "", ""]),
                ("R", 2): ("F5 Wayfarers office", ["book", "lect", "chest"], ["WAYFARERS OFFICE", "", "", ""])})
    # map wall (decorative pixel map) with cartography tables in front
    cols = ["blue", "light_blue", "green", "lime", "yellow", "brown", "white", "cyan"]
    pic = b.rng.integers(0, 8, size=(10, 60))
    for i in range(10):
        for j in range(60):
            W.set(130 + j, Y + 1 + (9 - i), 100, M(cols[pic[i, j]] + "_concrete"))
    W.fill(129, Y, 100, 190, Y, 100, PBB); W.fill(129, Y + 11, 100, 190, Y + 11, 100, PBB)
    W.fill(129, Y + 1, 100, 129, Y + 10, 100, PBB); W.fill(190, Y + 1, 100, 190, Y + 10, 100, PBB)
    for x in range(132, 190, 8):
        W.set(x, Y, 103, M("cartography_table")); W.set(x + 2, Y, 103, M("lectern[facing=north,has_book=false,powered=false]"))
    C.sign(W, 160, Y + 1, 106, ["EXPEDITION MAP WALL", "decorative model", "(not a live map)", ""], rot=0)
    b.sites["F5 map wall"] = (160, Y, 107)


def F6(b, Y, k):
    W = b.W
    banner(b, Y, "08 ARCHITECTS", "design studios", 160, 272)
    grid(b, Y, {("L", 0): ("F6 Design studio A", ["cart", "craft", "stone", "loom", "grind"], ["DESIGN STUDIO A", "08 ARCHITECTS", "", ""]),
                ("L", 1): ("F6 Design studio B", ["cart", "craft", "smith", "fletch", "stone"], ["DESIGN STUDIO B", "", "", ""]),
                ("L", 2): ("F6 Schematic library", ["book", "book", "book", "chest", "chest", "chest", "lect"], ["SCHEMATIC LIBRARY", "", "", ""]),
                ("R", 0): ("F6 City planning", ["cart", "cart", "lect", "lect"], ["CITY PLANNING", "", "", ""]),
                ("R", 1): ("F6 Megabuild development", ["craft", "craft", "stone", "chest", "chest"], ["MEGABUILD DEV", "", "", ""]),
                ("R", 2): ("F6 Architects office", ["book", "lect", "chest"], ["ARCHITECTS OFFICE", "", "", ""])})
    # scale model of the capital (decorative): 3 x 3 plots, castle in the middle
    base_x, base_z, cell = 124, 100, 22
    W.fill(base_x - 2, Y, base_z - 2, base_x + 3 * cell + 1, Y, base_z + 3 * cell + 1, BC)
    for r in range(3):
        for c in range(3):
            x0, z0 = base_x + c * cell, base_z + r * cell
            W.fill(x0, Y, z0, x0 + cell - 3, Y, z0 + cell - 3, M("green_concrete") if (r, c) != (1, 1) else M("white_concrete"))
            h = 6 if (r, c) == (1, 1) else (5 if (r, c) == (2, 1) else 3 + (r + c) % 3)
            W.fill(x0 + 5, Y + 1, z0 + 5, x0 + cell - 8, Y + h, z0 + cell - 8, PC if (r, c) != (1, 1) else AME)
    C.sign(W, 160, Y + 1, 98, ["CAPITAL SCALE MODEL", "decorative, 1:~15", "", ""], rot=0)
    b.sites["F6 scale model"] = (160, Y, 170)


def F7(b, Y, k):
    W = b.W
    banner(b, Y, "03 ECLIPSE", "inter-faction coordination", 160, 272)
    grid(b, Y, {("L", 0): ("F7 Liaison Birds", ["lect", "book", "chest"], ["LIAISON", "BIGGEST BIRDS", "", ""]),
                ("L", 1): ("F7 Liaison Unstables", ["lect", "book", "chest"], ["LIAISON", "UNSTABLES", "", ""]),
                ("L", 2): ("F7 Liaison Abstracters", ["lect", "book", "chest"], ["LIAISON", "ABSTRACTERS", "", ""]),
                ("R", 0): ("F7 Liaison Archivist", ["lect", "book", "chest"], ["LIAISON", "ARCHIVIST", "", ""]),
                ("R", 1): ("F7 Liaison Wildcards", ["lect", "book", "chest"], ["LIAISON", "WILDCARDS", "", ""]),
                ("R", 2): ("F7 Liaison Half-Bloods", ["lect", "book", "chest"], ["LIAISON", "HALF-BLOODS", "", ""])})
    for (x, nm, lines) in ((110, "F7 Liaison Veil", ["LIAISON", "VEIL", "", ""]), (190, "F7 Liaison Castle", ["LIAISON", "QUEEN'S CASTLE", "", ""])):
        rm(b, Y, x, 44, 28, 30, nm, "south", ["lect", "book", "chest"], lines=lines)
    # coordination table: ring of quartz with 12 chairs, project boards (lecterns) behind
    cx, cz = 160, 150
    for dx in range(-7, 8):
        for dz in range(-7, 8):
            d = math.hypot(dx, dz)
            if 3.5 <= d <= 6.5:
                W.set(cx + dx, Y, cz + dz, QZ)
                W.set(cx + dx, Y + 1, cz + dz, slab("purple_concrete") if False else slab("quartz"))
    for a in range(12):
        ang = a * math.pi / 6
        x = cx + round(9 * math.cos(ang)); z = cz + round(9 * math.sin(ang))
        face = ("west" if x > cx else "east") if abs(x - cx) >= abs(z - cz) else ("north" if z > cz else "south")
        W.set(x, Y, z, V.stairs("purple_stained_glass" if False else "quartz", face))
    W.set(cx, Y, cz, M("sea_lantern")); W.fill(cx - 2, Y, cz - 2, cx + 2, Y, cz + 2, M("sea_lantern")) if False else None
    for i in range(5):
        W.set(125 + i * 15, Y, 215, M("lectern[facing=north,has_book=false,powered=false]"))
    C.sign(W, 160, Y, 214, ["PROJECT BOARDS", "03 ECLIPSE", "", ""], rot=0)
    b.sites["F7 coordination table"] = (cx, Y, cz + 10)


def dome(b, Y, cx, cz):
    W = b.W
    R = 15
    for dy in range(0, 11):
        for dx in range(-R - 1, R + 2):
            for dz in range(-R - 1, R + 2):
                d = math.sqrt(dx * dx + dz * dz + (dy * 1.45) ** 2)
                if 14.0 <= d < 15.6:
                    if dy < 3:
                        W.set(cx + dx, Y + dy, cz + dz, PBB)
                    else:
                        W.set(cx + dx, Y + dy, cz + dz, TG)
    for dy in range(0, 4):                                         # four 5-wide doors N S E W
        W.fill(cx - 2, Y + dy, cz - R - 1, cx + 2, Y + dy, cz - R + 1, AIR); W.fill(cx - 2, Y + dy, cz + R - 1, cx + 2, Y + dy, cz + R + 1, AIR)
        W.fill(cx - R - 1, Y + dy, cz - 2, cx - R + 1, Y + dy, cz + 2, AIR); W.fill(cx + R - 1, Y + dy, cz - 2, cx + R + 1, Y + dy, cz + 2, AIR)
    for dx in range(-R, R + 1):
        for dz in range(-R, R + 1):
            if dx * dx + dz * dz <= (R - 1) ** 2:
                W.set(cx + dx, Y - 1, cz + dz, BC if (dx * 7 + dz * 13) % 11 else M("sea_lantern"))
    W.set(cx, Y, cz, M("lectern[facing=south,has_book=false,powered=false]"))
    for i in range(7):                                             # telescope: copper tube on a tripod
        W.set(cx + 3 + i, Y + 2 + i // 2, cz, M("copper_block"))
    for dx, dz in ((-1, -1), (1, -1), (0, 1)):
        W.fill(cx + 3 + dx, Y, cz + dz, cx + 3 + dx, Y + 1, cz + dz, M("iron_bars")) if False else W.set(cx + 3 + dx, Y, cz + dz, M("iron_block"))
    W.set(cx - 5, Y, cz + 5, M("enchanting_table")); W.set(cx - 5, Y, cz - 5, M("cartography_table")); W.set(cx + 5, Y, cz - 5, M("lodestone"))


def island(b, Y, ix, iz, wall_dir):
    """floating deck: 17-wide disk, end-stone / amethyst underside cone, bridge to the building wall, elytra launch marker"""
    W = b.W
    for dy in range(0, 9):
        r = 8 - dy
        for dx in range(-r, r + 1):
            for dz in range(-r, r + 1):
                if dx * dx + dz * dz <= r * r + r // 2:
                    W.set(ix + dx, Y - 1 - dy, iz + dz, M("end_stone") if dy else (M("smooth_quartz") if (dx + dz) % 2 else M("end_stone_bricks")))
    W.set(ix, Y - 10, iz, AME)
    for dx in range(-8, 9):
        for dz in range(-8, 9):
            if dx * dx + dz * dz <= 64 + 4 and abs(dx) + abs(dz) > 11:
                W.set(ix + dx, Y, iz + dz, M("end_rod[facing=up]")) if (dx + dz) % 4 == 0 else None
    for dx, dz in ((-3, -3), (3, 3), (-3, 3), (3, -3)):
        W.set(ix + dx, Y, iz + dz, M("amethyst_cluster[facing=up,waterlogged=false]"))
    W.set(ix, Y, iz, M("lodestone"))
    C.sign(W, ix + 2, Y, iz + 2, ["FLOATING DECK", "elytra launch", "", ""], rot=0)


def F8(b, Y, k):
    W = b.W
    banner(b, Y, "02 CELESTIALS", "observatory", 160, 272)
    grid(b, Y, {("L", 0): ("F8 Celestials office", ["book", "lect", "chest"], ["CELESTIALS", "02 CELESTIALS", "", ""]),
                ("L", 1): ("F8 End resource vault", ["chest", "chest", "chest", "chest", "barrel", "barrel"], ["END RESOURCES", "rare resources", "", ""]),
                ("L", 2): ("F8 End expedition planning", ["cart", "lect", "lode", "chest"], ["END EXPEDITIONS", "", "", ""]),
                ("R", 0): ("F8 Floating island logistics", ["chest", "barrel", "craft"], ["ISLAND LOGISTICS", "", "", ""]),
                ("R", 1): ("F8 Astronomy library", ["book", "book", "book", "lect", "ench"], ["ASTRONOMY", "LIBRARY", "", ""]),
                ("R", 2): ("F8 Rare resource lab", ["craft", "furn", "brew", "ench", "anvil"], ["RARE RESOURCE LAB", "", "", ""])})
    dome(b, Y, 160, 150)
    b.sites["F8 observatory"] = (160, Y, 144)
    # four floating decks with bridges through openings in the wall (wall T=3)
    X0, X1, Z0, Z1 = b.x0, b.x1, b.z0, b.z1
    spec = [("north", 160, Z0 - 22, "z", Z0), ("south", 160, Z1 + 22, "z", Z1), ("west", X0 - 22, 160, "x", X0), ("east", X1 + 22, 160, "x", X1)]
    for nm, ix, iz, ax, wall in spec:
        island(b, Y, ix, iz, nm)
        if ax == "z":
            sgn = -1 if nm == "north" else 1
            zs = sorted([wall - sgn * 1 if False else wall, iz])
            for z in range(min(wall - 1, iz) if sgn < 0 else wall + 1, (iz if sgn < 0 else iz) + 1) if False else []:
                pass
            lo, hi = (iz, wall) if sgn < 0 else (wall, iz)
            W.fill(ix - 1, Y - 1, lo, ix + 1, Y - 1, hi, M("smooth_quartz"))
            for xx in (ix - 2, ix + 2):
                W.fill(xx, Y, lo, xx, Y, hi, M("polished_blackstone_brick_wall"))
            W.fill(ix - 1, Y, wall - 1 if sgn < 0 else wall, ix + 1, Y + 3, wall + 1 if sgn < 0 else wall + 0, AIR)
            # open the wall (3 thick): z0..z0+2 north, z1-2..z1 south
            if nm == "north":
                W.fill(ix - 1, Y, Z0, ix + 1, Y + 3, Z0 + 2, AIR); W.fill(ix - 1, Y - 1, Z0, ix + 1, Y - 1, Z0 + 2, M("smooth_quartz"))
            else:
                W.fill(ix - 1, Y, Z1 - 2, ix + 1, Y + 3, Z1, AIR); W.fill(ix - 1, Y - 1, Z1 - 2, ix + 1, Y - 1, Z1, M("smooth_quartz"))
        else:
            sgn = -1 if nm == "west" else 1
            lo, hi = (ix, wall) if sgn < 0 else (wall, ix)
            W.fill(lo, Y - 1, iz - 1, hi, Y - 1, iz + 1, M("smooth_quartz"))
            for zz in (iz - 2, iz + 2):
                W.fill(lo, Y, zz, hi, Y, zz, M("polished_blackstone_brick_wall"))
            if nm == "west":
                W.fill(X0, Y, iz - 1, X0 + 2, Y + 3, iz + 1, AIR); W.fill(X0, Y - 1, iz - 1, X0 + 2, Y - 1, iz + 1, M("smooth_quartz"))
            else:
                W.fill(X1 - 2, Y, iz - 1, X1, Y + 3, iz + 1, AIR); W.fill(X1 - 2, Y - 1, iz - 1, X1, Y - 1, iz + 1, M("smooth_quartz"))
        b.sites["F8 deck %s" % nm] = (ix, Y, iz)


def F9(b, Y, k):
    W = b.W
    banner(b, Y, "NEXUS COUNCIL", "department offices", 160, 272)
    names = [("L", 0, "01 Nexus"), ("L", 1, "02 Celestials"), ("L", 2, "03 Eclipse"), ("R", 0, "04 Wayfarers"), ("R", 1, "05 Syndicate"), ("R", 2, "06 Sentinels")]
    spec = {(c, r): ("F9 Director %s" % n, ["book", "lect", "chest"], ["DIRECTOR", n.upper(), "", ""]) for c, r, n in names}
    grid(b, Y, spec)
    for (x, nm, lines) in ((110, "F9 Director 07 Aether", ["DIRECTOR", "07 AETHER", "", ""]), (190, "F9 Director 08 Architects", ["DIRECTOR", "08 ARCHITECTS", "", ""])):
        rm(b, Y, x, 44, 28, 30, nm, "south", ["book", "lect", "chest"], lines=lines)
    # Nexus Council chamber: ring table, 8 seats
    cx, cz = 160, 170
    for dx in range(-8, 9):
        for dz in range(-8, 9):
            d = math.hypot(dx, dz)
            if 4.5 <= d <= 7.5:
                W.set(cx + dx, Y, cz + dz, PT); W.set(cx + dx, Y + 1, cz + dz, slab("purple_concrete") if False else slab("polished_blackstone"))
    for a in range(8):
        ang = a * math.pi / 4 + math.pi / 8
        x = cx + round(11 * math.cos(ang)); z = cz + round(11 * math.sin(ang))
        face = ("west" if x > cx else "east") if abs(x - cx) >= abs(z - cz) else ("north" if z > cz else "south")
        W.set(x, Y, z, V.stairs("quartz", face))
    W.set(cx, Y, cz, M("sea_lantern"))
    C.sign(W, cx, Y + 1, cz + 15, ["NEXUS COUNCIL", "8 departments", "", ""], rot=0)
    lighting_circuit(b, Y)
    b.sites["F9 council"] = (cx, Y, cz + 14)


def F10(b, Y, k):
    W = b.W
    banner(b, Y, "DIRECTOR", "N.E.X.U.S. director suite", 160, 272)
    hidden_door(b, Y, 140, 124)
    # suite rooms south of the front plane
    rm(b, Y, 100, 150, 36, 40, "F10 Director office", "east", ["book", "book", "lect", "chest", "ench"], lines=["DIRECTOR OFFICE", "N.E.X.U.S.", "", ""])
    rm(b, Y, 185, 150, 40, 40, "F10 Private suite", "west", [], lines=["PRIVATE SUITE", "director", "", ""], desk=False)
    V.bed(W, 215, Y, 160, "north", "purple"); V.bed(W, 215, Y, 170, "north", "purple")
    V.chest(W, 190, Y, 152, "south"); V.chest(W, 192, Y, 152, "south")
    W.set(200, Y, 185, M("loom[facing=north]")) if False else None
    for x in range(145, 180, 4):
        W.set(x, Y, 205, V.stairs("quartz", "north")); W.set(x, Y, 209, V.stairs("quartz", "south"))
    W.fill(145, Y, 207, 175, Y, 207, slab("polished_blackstone")); C.sign(W, 160, Y + 1, 207, ["DIRECTOR LOUNGE", "", "", ""], rot=0)
    # elytra balcony east (open wall at z 159..161)
    X1 = b.x1
    W.fill(X1 - 2, Y, 159, X1, Y + 3, 161, AIR); W.fill(X1 - 2, Y - 1, 159, X1 + 14, Y - 1, 161, M("smooth_quartz"))
    for zz in (158, 162):
        W.fill(X1 - 2, Y, zz, X1 + 14, Y, zz, M("polished_blackstone_brick_wall"))
    W.fill(X1 + 15, Y - 1, 157, X1 + 17, Y - 1, 163, M("smooth_quartz")); W.set(X1 + 16, Y, 160, M("end_rod[facing=up]"))
    C.sign(W, X1 + 10, Y, 160, ["ELYTRA LAUNCH", "F10 balcony", "", ""], rot=4)
    b.sites["F10 elytra balcony"] = (X1 + 10, Y, 160)
    # roof stair (13 steps) at x 232..234
    for x in (232, 233, 234):
        for i in range(13):
            z = 196 + i; yc = Y + i
            W.fill(x, Y, z, x, yc - 1, z, WC) if i > 0 else None
            W.fill(x, yc + 1, z, x, yc + 3, z, AIR)
            W.set(x, yc, z, V.stairs("quartz", "south"))
    for xx in (231, 235):
        W.fill(xx, Y, 196, xx, Y + 13, 209, WC)
    C.sign(W, 233, Y + 1, 194, ["ROOF", "07 AETHER terminal", "hangar + gantry", ""], rot=0)
    b.sites["F10 roof stair"] = (233, Y, 194)
    b.sites["F10 director office"] = b.sites["F10 Director office"]


# ============================================================================================ ROOF (07 AETHER)
def roof(b):
    """Aether airship terminal on the roof (stand y 271): hangar, Airlander-10 docking gantry projecting east past the wall, elytra platforms, landing pad.  Static: the working
    blimp belongs to the lead; this is a dock + hangar."""
    W = b.W
    Y = b.fy(10) + FH + 1                     # 272? -> roof slab at fy(10)+12 = 270, stand 271
    Y = b.fy(10) + 13
    # hangar: interior x 60..170, z 60..120 (110 x 60), 26 high, south face open
    hx0, hx1, hz0, hz1 = 60, 170, 60, 120
    W.fill(hx0 - 1, Y, hz0 - 1, hx1 + 1, Y + 27, hz0 - 1, BC); W.fill(hx0 - 1, Y, hz1 + 1, hx1 + 1, Y + 27, hz1 + 1, BC) if False else None
    W.fill(hx0 - 1, Y, hz0 - 1, hx0 - 1, Y + 27, hz1, BC); W.fill(hx1 + 1, Y, hz0 - 1, hx1 + 1, Y + 27, hz1, BC)
    W.fill(hx0 - 1, Y + 28, hz0 - 1, hx1 + 1, Y + 28, hz1, PC)
    for x in range(hx0 + 6, hx1, 12):
        for z in range(hz0 + 6, hz1, 12):
            W.set(x, Y + 27, z, LAMP)
    W.fill(hx0 - 1, Y + 20, hz1, hx1 + 1, Y + 28, hz1, BC)          # lintel over the open south face (arch)
    for x in range(hx0 + 4, hx1 - 3, 10):
        W.fill(x, Y + 12, hz0 - 1, x + 3, Y + 16, hz0 - 1, M("purple_stained_glass"))
    W.fill(hx0, Y - 1, hz0, hx1, Y - 1, hz1, BC)
    for x in range(hx0, hx1 + 1, 6):
        W.fill(x, Y - 1, hz0 + 25, x + 1, Y - 1, hz0 + 25, M("yellow_concrete")) if False else None
    W.fill(hx0 + 10, Y - 1, hz0 + 27, hx1 - 10, Y - 1, hz0 + 28, WC)       # cradle line
    C.sign(W, 100, Y, hz1 + 3, ["07 AETHER", "airship hangar", "dock model - static", ""], rot=0)
    b.sites["roof hangar"] = (110, Y, hz1 + 4)
    b.sites["roof"] = (233, Y, 212)
    # docking gantry: stair up from the roof (x 271..275), arm east at stand y+6 past the wall (x 276..312), pylons to the ground, clamp ring at the end
    gy = Y + 6
    for i in range(5):
        for z in range(158, 163):
            x = 271 + i; yc = Y + i
            if i > 0:
                W.fill(x, Y, z, x, yc - 1, z, BC)
            W.fill(x, yc + 1, z, x, yc + 3, z, AIR)
            W.set(x, yc, z, V.stairs("polished_blackstone_brick", "east"))
    W.fill(276, gy - 1, 158, 312, gy - 1, 162, BC)
    W.fill(276, Y, 158, 276, gy - 2, 162, BC)
    for xx in range(276, 313):
        W.fill(xx, gy, 157, xx, gy, 157, M("polished_blackstone_brick_wall")); W.fill(xx, gy, 163, xx, gy, 163, M("polished_blackstone_brick_wall"))
        if xx % 8 == 0:
            W.set(xx, gy + 1, 157, M("end_rod[facing=up]")); W.set(xx, gy + 1, 163, M("end_rod[facing=up]"))
    for px in (300, 312):
        W.fill(px - 1, 141, 159, px + 1, gy - 2, 161, BC)
    W.fill(313, gy - 1, 156, 317, gy - 1, 164, BC)
    for dz in (-3, 3):
        for dy in range(0, 6):
            W.set(317, gy + dy, 160 + dz, M("polished_blackstone_brick_wall"))
    W.fill(317, gy + 6, 157, 317, gy + 6, 163, OBS)
    W.set(317, gy + 3, 160, M("iron_block"))
    C.sign(W, 305, gy, 160, ["AIRLANDER 10", "docking gantry", "model - static", ""], rot=4)
    G["gantry"] = dict(deck=[276, gy, 160], end=[317, gy, 160])
    b.sites["roof gantry deck"] = (300, gy, 160)
    b.sites["roof gantry stair"] = (270, Y, 160)
    # elytra platform NW corner of the roof + landing pad (hay) on the ground
    W.fill(40, Y - 1, 40, 52, Y - 1, 52, BC); W.fill(44, Y, 44, 48, Y, 48, M("end_rod[facing=up]")) if False else None
    W.set(46, Y, 46, M("end_rod[facing=up]"))
    C.sign(W, 42, Y, 42, ["ELYTRA LAUNCH", "roof NW", "", ""], rot=4)
    b.sites["roof elytra"] = (46, Y, 44)
    gx, gz = 300, 250
    W.fill(gx, 141, gz, gx + 8, 141, gz + 8, M("hay_block[axis=y]"))
    W.fill(gx - 1, 141, gz - 1, gx + 9, 141, gz - 1, M("polished_blackstone_brick_wall")) if False else None
    C.sign(W, gx - 2, 141, gz + 4, ["ELYTRA LANDING", "hay pad", "", ""], rot=4)
    b.sites["elytra landing"] = (gx + 4, 142, gz + 4)


# ============================================================================================ UNDERGROUND
def tunnel_stubs_inside(b):
    """continue the north rail lane inside the building from the wall (z 36) to the ramp foot (z 61)"""
    for z in range(36, 62):
        b._stub_cell(156, 101, z, "rail", "north_south", z)


def transit_lift(b):
    """B4 (y 101) -> B1 (y 131): 1:1 ascending powered-rail ramp x 156 (z 62..92) + parallel 3-wide pedestrian stair x 149..151, in a solid mass x 148..159"""
    W = b.W
    W.fill(148, 100, 62, 159, 139, 92, PBB)
    for i in range(31):
        z = 62 + i; y = 101 + i
        W.fill(154, y, z, 158, y + 3, z, AIR)
        flat = (i == 30)
        shape = "east_west"
        pw = (i % 2 == 0)
        W.set(156, y - 1, z, M("redstone_block") if pw else M("stone_bricks"))
        if flat:
            W.set(156, y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]"); W.set(156, y - 1, z, M("redstone_block"))
        else:
            W.set(156, y, z, ("minecraft:powered_rail[powered=true,shape=ascending_south,waterlogged=false]" if pw else "minecraft:rail[shape=ascending_south,waterlogged=false]"))
    for i in range(30):
        z = 62 + i; y = 101 + i
        W.fill(149, y + 1, z, 151, y + 3, z, AIR)
        for x in (149, 150, 151):
            W.set(x, y, z, V.stairs("polished_blackstone_brick", "south"))
    W.fill(149, 131, 92, 151, 134, 92, AIR)
    for z in range(36, 62):                                              # tunnel lamps + sign
        pass
    C.sign(b.W, 150, 101, 60, ["B4 -> B1", "stairs up 30 steps", "rails: lane x 156", "lift to the terminal"], rot=0)
    C.sign(b.W, 156, 131, 94, ["B1 RAILWAY", "terminal", "", ""], rot=0)
    G["ramp"] = dict(rail_foot=[156, 101, 61], rail_top=[156, 131, 92], stair_foot=[150, 101, 61], stair_top=[150, 131, 93])
    b.sites["B4 ramp rail foot"] = (156, 101, 60)
    b.sites["B4 stair foot"] = (150, 101, 60)
    b.sites["B1 stair top"] = (150, 131, 93)
    b.sites["B1 ramp top"] = (156, 131, 94)


def B1(b, Y, k):
    W = b.W
    banner(b, Y, "B1 RAILWAY", "central railway terminal", 160, 270) if False else None
    rail_z = lambda z0, z1: [(156, z) for z in range(z0, z1 + 1)]
    for i, z in enumerate(range(93, 211)):                              # main line: north-south, straight, powered every 3rd
        pw = i % 3 == 0
        W.set(156, Y - 1, z, M("redstone_block") if pw else M("stone_bricks"))
        W.set(156, Y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]" if pw else "minecraft:rail[shape=north_south,waterlogged=false]")
    W.set(156, Y, 211, M("stone_bricks")); W.set(156, Y + 1, 211, M("stone_bricks"))
    for xa, xb in ((144, 153), (159, 168)):                             # platforms: raised walkway edge, canopy, benches
        W.fill(xa, Y - 1, 100, xb, Y - 1, 205, M("smooth_quartz"))
        W.fill(xa, Y + 6, 100, xb, Y + 6, 205, BC)
        for z in range(100, 206, 10):
            W.set(xa if xa == 144 else xb, Y + 5, z, LAMP)
            W.set(xa + 3 if xa == 144 else xb - 3, Y, z + 3, V.stairs("quartz", "west" if xa == 144 else "east"))
    for z in range(104, 205, 20):
        C.sign(W, 154, Y, z, ["PLATFORM 1", "network line -> B4 ramp", "", ""], rot=4)
        C.sign(W, 158, Y, z, ["PLATFORM 1", "network line -> B4 ramp", "", ""], rot=12)
    grid(b, Y, {("L", 0): ("B1 Rail dispatch", ["lect", "lect", "bell"], ["RAIL DISPATCH", "", "", ""]),
                ("L", 1): ("B1 Ticket hall", ["lect", "chest"], ["TICKET HALL", "", "", ""]),
                ("L", 2): ("B1 Station security", ["lect", "chest"], ["STATION SECURITY", "06 SENTINELS", "", ""]),
                ("R", 0): ("B1 Rail maintenance", ["craft", "anvil", "chest"], ["RAIL MAINT", "", "", ""]),
                ("R", 1): ("B1 Lost property", ["chest", "chest", "barrel"], ["LOST PROPERTY", "", "", ""]),
                ("R", 2): ("B1 Waiting lounge", [], ["WAITING LOUNGE", "", "", ""])})
    b.sites["B1 platform"] = (150, Y, 150)
    b.sites["B1 main line end"] = (156, Y, 209)


def B2(b, Y, k):
    W = b.W
    for z in range(100, 210):
        for x in range(162, 167):
            W.set(x, Y - 1, z, M("blue_ice") if 163 <= x <= 165 else PBB)
    for x in (162, 166):
        W.fill(x, Y, 100, x, Y, 209, M("polished_blackstone_brick_wall"))
    W.fill(163, Y, 210, 165, Y + 2, 210, PBB)
    for xa, xb in ((152, 160), (168, 176)):
        W.fill(xa, Y - 1, 100, xb, Y - 1, 209, M("smooth_quartz"))
        for z in range(104, 209, 12):
            W.set(xa if xa == 152 else xb, Y + 4, z, LAMP)
            W.set(xb if xa == 152 else xa, Y, z, M("oak_boat") if False else V.stairs("quartz", "east" if xa == 152 else "west"))
    for z in range(106, 206, 20):
        C.sign(W, 161, Y + 1, z, ["B2 ICE-BOAT", "terminal berth", "network lane is at", "y101: see doc"], rot=4) if False else C.sign(W, 160, Y, z, ["B2 ICE-BOAT", "terminal berth", "", ""], rot=4)
    grid(b, Y, {("L", 0): ("B2 Boat dispatch", ["lect", "bell"], ["BOAT DISPATCH", "", "", ""]),
                ("L", 1): ("B2 Boat maintenance", ["craft", "anvil", "chest"], ["BOAT MAINT", "", "", ""]),
                ("L", 2): ("B2 Dock office", ["lect", "chest"], ["DOCK OFFICE", "", "", ""]),
                ("R", 0): ("B2 Boat storage", ["chest", "chest", "barrel"], ["BOAT STORAGE", "", "", ""]),
                ("R", 1): ("B2 Ticket kiosk", ["lect"], ["TICKETS", "", "", ""]),
                ("R", 2): ("B2 Waiting room", [], ["WAITING ROOM", "", "", ""])})
    b.sites["B2 dock"] = (160, Y, 150)
    G["b2_lane"] = dict(y=Y - 1, x=[163, 165], z=[100, 209])


def B3(b, Y, k):
    W = b.W
    for i in range(10):
        x = 75 + i * 17
        W.fill(x, Y, 205, x + 1, Y, 207, PBB)
        cont(W, x, Y + 1, 207, "chest", None, "north"); cont(W, x + 1, Y + 1, 207, "hopper", None, "down") if False else None
        cont(W, x, Y, 203, "hopper", None, "down"); cont(W, x, Y - 0, 202, "chest", None, "south")
        C.sign(W, x, Y + 1, 209, ["LOADING BAY", "%d" % (i + 1), "model - untested", ""], rot=0)
    rail_line(W, 70, 250, Y, 212)
    W.set(69, Y, 212, M("stone_bricks")); W.set(251, Y, 212, M("stone_bricks"))
    C.sign(W, 160, Y, 214, ["FREIGHT SIDING", "powered rail", "model - untested", ""], rot=0)
    for r in range(3):
        for x in range(75, 245, 8):
            W.set(x, Y, 100 + r * 10, M("barrel[facing=up,open=false]")); W.set(x + 1, Y, 100 + r * 10, M("barrel[facing=up,open=false]"))
    C.sign(W, 160, Y, 96, ["FREIGHT LOGISTICS", "cargo racks", "model - untested", ""], rot=0)
    grid(b, Y, {("L", 0): ("B3 Freight office", ["lect", "chest"], ["FREIGHT OFFICE", "", "", ""]),
                ("R", 0): ("B3 Customs", ["lect", "chest"], ["CUSTOMS", "", "", ""])}) if False else None
    b.sites["B3 freight yard"] = (160, Y, 195)


def B4(b, Y, k):
    W = b.W
    tunnel_stubs_inside(b)
    transit_lift(b)
    sorter(b, Y, 200, 120)
    # bulk storage hall (model): chest rows, non-stackable shulker bank
    for r in range(6):
        for x in range(70, 140, 2):
            cont(W, x, Y, 130 + r * 4, "chest", None, "south")
    for x in range(72, 138, 3):
        W.set(x, Y, 160 + 0, M("shulker_box[facing=up]")) if False else None
    for x in range(70, 140, 3):
        W.set(x, Y, 170, M("white_shulker_box[facing=up]")); W.set(x, Y, 172, M("purple_shulker_box[facing=up]"))
    C.sign(W, 105, Y, 127, ["BULK STORAGE", "chest rows", "model - untested", ""], rot=0)
    C.sign(W, 105, Y, 168, ["SHULKER BANK", "model - untested", "", ""], rot=0)
    # network concourse labels + stub end signs
    C.sign(W, 154, Y, 40, ["NETWORK LINE", "north stub -> ramp", "to B1 terminal", ""], rot=0)
    C.sign(W, 160, Y, 160, ["B4 AUTOMATIC STORAGE", "network level y101", "", ""], rot=0)
    for (x, z, t) in ((156, 40, ""), ):
        pass
    for lbl, pos in (("EAST stub: ends here", (280, 150)), ("WEST stub: ends here", (40, 150)), ("SOUTH stub: ends here", (150, 280))):
        C.sign(W, pos[0], Y, pos[1], [lbl, "no lift connected", "see doc", ""], rot=0)
    b.sites["B4 storage hall"] = (105, Y, 125)
    b.sites["B4 east stub end"] = (282, Y, 156)
    b.sites["B4 west stub end"] = (38, Y, 156)
    b.sites["B4 south stub end"] = (156, Y, 282)


def B5(b, Y, k):
    W = b.W
    names = ["B4 OVERFLOW", "PROBE 2", "PROBE 3", "PROBE 4", "PROBE 5", "PROBE 6", "PROBE 7", "PROBE 8"]
    xs = [181 + 4 * i for i in range(8)]
    ch = status_board(b, Y, xs, 120, names, feed=209)
    ch[0]["name"] = "B4 OVERFLOW (real: sorter riser)"
    G["b5_board"] = dict(y=Y, chans=ch)
    C.sign(W, 180, Y, 125, ["B5 STATUS BOARD", "ch 1 = B4 sorter overflow", "(real hopper riser)", "ch 2-8 = probes"], rot=0, color="red")
    C.sign(W, 209, Y + 1, 123, ["B4 OVERFLOW", "ch 8 (x 209)", "", ""], rot=0) if False else None
    grid(b, Y, {("L", 0): ("B5 Monitoring office", ["lect", "lect", "bell"], ["MONITORING", "OFFICE", "", ""]),
                ("L", 1): ("B5 Redstone workshop", ["craft", "furn", "anvil"], ["REDSTONE", "WORKSHOP", "", ""]),
                ("L", 2): ("B5 Logs", ["book", "book", "lect"], ["INCIDENT LOGS", "", "", ""]),
                ("R", 2): ("B5 Spare parts", ["chest", "chest", "barrel"], ["SPARE PARTS", "", "", ""])})
    b.sites["B5 status board"] = (190, Y, 124)


ADMIN = [("BOARD REFRESH", "function riftbrek:admin/board_refresh"), ("LOCKDOWN ON", "function riftbrek:admin/lockdown_on"), ("LOCKDOWN OFF", "function riftbrek:admin/lockdown_off"),
         ("ALARM RESET", "function riftbrek:alarm/reset")]


def B6(b, Y, k):
    W = b.W
    room(W, 110, Y, 100, 100, 50, 8, wall_m=WC, door="south", door_w=5)
    command_console(W, 120, Y, 110, ADMIN)
    C.sign(W, 130, Y, 107, ["DATAPACK ADMIN", "OP-only functions", "run as server", ""], rot=0, color="red")
    docs = [["riftbrek:admin/", "board_refresh", "lockdown_on / off", "register, revoke"], ["riftbrek:admin/", "restore, verify", "royal, leader", "visitor, whois"],
            ["riftbrek:alarm/", "all, reset", "room_N, emergency_N", ""], ["riftbrek:id/", "make, give, check", "store, gen", ""],
            ["riftbrek:door/", "<tier>[_w6|_w12]", "public member leader", "royal + 6 factions"], ["riftbrek:kit/", "<faction>, pad_*", "request", "NO nexus kit yet"]]
    for i, l in enumerate(docs):
        x = 118 + i * 14
        W.set(x, Y, 135, M("lectern[facing=south,has_book=false,powered=false]"))
        W.set(x, Y, 136, PBB)
        C.sign(W, x, Y + 1, 135, l, rot=0)
    for x in (115, 125, 195, 205):
        W.set(x, Y, 125, M("chest[facing=south,type=single,waterlogged=false]"))
    C.sign(W, 160, Y, 148, ["ADMIN TERMINAL", "documents existing functions", "no new functions here", ""], rot=0)
    grid(b, Y, {("L", 1): ("B6 Maintenance", ["craft", "anvil", "chest"], ["DATAPACK MAINT", "", "", ""]),
                ("R", 1): ("B6 Backups", ["chest", "chest", "chest"], ["BACKUP ROOM", "", "", ""])})
    b.sites["B6 admin terminal"] = (121, Y, 112)
    b.sites["B6 admin console"] = (160, Y, 145)


def B7(b, Y, k):
    W = b.W
    # master shutdown panel: isolation lock test line + emergency lighting circuit
    room(W, 110, Y, 100, 100, 50, 8, wall_m=WC, door="south", door_w=5)
    C.sign(W, 160, Y + 4, 99, ["B7 EMERGENCY BACKUP CONTROLS", "", "", ""], rot=0, color="red") if False else wsign(W, 160, Y + 4, 99, ["B7 BACKUP CONTROLS", "master / isolation", "", ""], "north", "red")
    # isolation line: chest A -> hopper chain east -> chest B ; lever locks the first hopper
    x0, z0 = 125, 112
    cont(W, x0, Y + 1, z0, "chest", {i: (M("cobblestone"), 64) for i in range(3)}, "south")
    W.set(x0, Y, z0, "minecraft:hopper[enabled=true,facing=east]")
    for i in range(1, 6):
        W.set(x0 + i, Y, z0, "minecraft:hopper[enabled=true,facing=east]")
    cont(W, x0 + 6, Y, z0, "chest", None, "south")
    W.set(x0, Y, z0 - 1, M("stone_bricks")); W.set(x0, Y, z0 - 2, "minecraft:lever[face=wall,facing=north,powered=false]")
    C.sign(W, x0 + 2, Y, z0 - 2, ["ISOLATION 1", "backup transfer line", "lever = LOCKED", ""], rot=0, color="red")
    G["isolation"] = dict(lever=[x0, Y, z0 - 2], block=[x0, Y, z0 - 1], hopper0=[x0, Y, z0], chest_a=[x0, Y + 1, z0], chest_b=[x0 + 6, Y, z0])
    # emergency lamp bank with lever
    cells = set()
    for i in range(10):
        W.set(150 + i, Y, 140, "minecraft:redstone_lamp[lit=false]"); cells.add((150 + i, Y + 1, 140))
    W.set(149, Y + 1, 140, "minecraft:lever[face=floor,facing=east,powered=false]"); W.set(149, Y, 140, PBB)
    wire(W, cells, {}, extra={(150, Y + 1, 140): ("west",)})
    C.sign(W, 150, Y, 142, ["EMERGENCY LIGHTS", "local lever", "", ""], rot=0, color="red")
    G["emerg"] = dict(lever=[149, Y + 1, 140], lamps=[[150 + i, Y, 140] for i in range(10)])
    C.sign(W, 170, Y, 125, ["B4 SORTER SHUTDOWN", "is LOCAL at the B4", "sorter input (lever)", "no cross-level wire"], rot=0, color="red")
    for i, t in enumerate(("MASTER A", "MASTER B", "ISOLATE B1", "ISOLATE B2")):
        W.set(180 + i * 4, Y, 130, PBB); W.set(180 + i * 4, Y + 1, 130, "minecraft:lever[face=floor,facing=east,powered=false]")
        C.sign(W, 180 + i * 4, Y, 132, [t, "model lever", "not wired", ""], rot=0, color="red")
    b.sites["B7 isolation lever"] = (x0, Y, z0 - 3)
    b.sites["B7 panel"] = (160, Y, 135)
    grid(b, Y, {("L", 2): ("B7 Backup generators", ["furn", "furn", "chest"], ["BACKUP POWER", "model", "", ""]),
                ("R", 2): ("B7 Isolation store", ["chest", "chest", "lect"], ["ISOLATION STORE", "", "", ""])})


def tunnels(b, Y):
    """B8: inter-faction service tunnels to the canvas edges (N: Castle, W: Wildcards, E: Veil, S: apron)"""
    W = b.W
    def cell(x, z, ax):
        for d in range(-2, 3):
            xx, zz = (x + d, z) if ax == "z" else (x, z + d)
            for yy in range(Y, Y + 4):
                W.set(xx, yy, zz, AIR)
            W.set(xx, Y - 1, zz, PBB); W.set(xx, Y + 4, zz, PBB)
        for d in (-3, 3):
            xx, zz = (x + d, z) if ax == "z" else (x, z + d)
            for yy in range(Y - 1, Y + 5):
                W.set(xx, yy, zz, PBB)
    for z in range(0, b.z0 + 3):
        cell(160, z, "z")
    for z in range(b.z1 - 2, b.sz):
        cell(160, z, "z")
    for x in range(0, b.x0 + 3):
        cell(x, 160, "x")
    for x in range(b.x1 - 2, b.sx):
        cell(x, 160, "x")
    for z in range(b.z0 + 3, b.z1 - 2):
        for yy in range(Y, Y + 4):
            W.set(160, yy, z, AIR) if W.a[yy, z, 160] == 0 else None


def B8(b, Y, k):
    W = b.W
    tunnels(b, Y)
    W.fill(120, Y - 1, 120, 200, Y - 1, 200, PBB)
    for x in range(124, 197, 12):
        W.set(x, Y, 160, M("sea_lantern")) if False else None
    for lbl, pos, rot in (("N -> QUEEN'S CASTLE", (156, 40), 0), ("W -> WILDCARDS", (45, 156), 4), ("E -> VEIL", (275, 156), 12), ("S -> APRON / ENTRANCE", (156, 275), 8)):
        C.sign(W, pos[0], Y, pos[1], ["SERVICE TUNNEL", lbl, "stub to canvas edge", "lead connects"], rot=rot)
    for x in range(124, 197, 12):
        C.sign(W, x, Y, 121, ["SERVICE TUNNEL", "inter-faction", "", ""], rot=0)
    b.sites["B8 tunnel north"] = (160, Y, 60); b.sites["B8 tunnel west"] = (60, Y, 160); b.sites["B8 tunnel east"] = (260, Y, 160); b.sites["B8 tunnel south"] = (160, Y, 260)
    b.sites["B8 hub"] = (160, Y, 121)


def B9(b, Y, k):
    W = b.W
    for r in range(4):
        for x in range(80, 241, 6):
            kind = ["chest", "barrel", "chest", "barrel"][r]
            if kind == "chest":
                cont(W, x, Y, 110 + r * 12, "chest", {0: (M("powered_rail"), 64), 1: (M("rail"), 64), 2: (M("hopper"), 32), 3: (M("redstone"), 64)}, "south")
            else:
                cont(W, x, Y, 110 + r * 12, "barrel", {0: (M("repeater"), 16), 1: (M("observer"), 16), 2: (M("piston"), 16)})
    C.sign(W, 160, Y, 104, ["RESERVE INFRASTRUCTURE", "spare rails, hoppers, redstone", "pistons, repeaters", ""], rot=0)
    for x in range(90, 231, 20):
        W.fill(x, Y, 170, x + 1, Y + 2, 171, M("iron_block")); C.sign(W, x, Y + 3, 170, ["SPARE", "GENERATOR", "model", ""], rot=0) if False else None
    C.sign(W, 160, Y, 168, ["RESERVE EQUIPMENT", "model storage", "", ""], rot=0)
    grid(b, Y, {("L", 2): ("B9 Reserve workshop", ["craft", "anvil", "smith", "grind"], ["RESERVE WORKSHOP", "", "", ""]),
                ("R", 2): ("B9 Reserve office", ["lect", "chest"], ["RESERVE OFFICE", "", "", ""])})
    b.sites["B9 reserve"] = (160, Y, 150)


def B10(b, Y, k):
    W = b.W
    for r in range(3):
        for c in range(8):
            x = 80 + c * 20; z = 100 + r * 8
            V.bed(W, x, Y, z, "south", "white"); V.bed(W, x + 2, Y, z, "south", "purple")
    C.sign(W, 160, Y, 96, ["EMERGENCY SHELTER", "bunks", "", ""], rot=0)
    for i in range(10):
        cont(W, 80 + i * 12, Y, 140, "chest", {0: (M("bread"), 64), 1: (M("cooked_beef"), 64), 2: (M("torch"), 64), 3: (M("water_bucket"), 1)}, "south")
        cont(W, 80 + i * 12, Y, 142, "barrel", {0: (M("golden_apple"), 8), 1: (M("white_wool"), 32)})
    C.sign(W, 160, Y, 138, ["EMERGENCY SUPPLIES", "food - torches - water", "", ""], rot=0)
    for x in (100, 200):                                                      # sealed water cisterns
        W.fill(x, Y - 1, 160, x + 5, Y - 1, 165, PBB); W.fill(x, Y, 160, x + 5, Y + 1, 165, PBB); W.fill(x + 1, Y, 161, x + 4, Y + 1, 164, M("water[level=0]"))
        W.fill(x, Y + 2, 160, x + 5, Y + 2, 165, M("glass"))
    C.sign(W, 160, Y, 160, ["EMERGENCY EXIT", "stair C (NW corner) to F1", "no permission needed", ""], rot=0, color="red")
    b.sites["B10 supplies"] = (160, Y, 150)


# ============================================================================================ BUILD
def build(out):
    b = Building(KEY, seed=88)
    b.terrain(); b.shell(); b.facade(entrance_w=16)
    above = {1: F1, 2: F2, 3: F3, 4: F4, 5: F5, 6: F6, 7: F7, 8: F8, 9: F9, 10: F10}
    below = {1: B1, 2: B2, 3: B3, 4: B4, 5: B5, 6: B6, 7: B7, 8: B8, 9: B9, 10: B10}
    b.floors(above, below)
    roof(b)
    # transit stubs last (they cut the wall); the lift lives in B4
    b.transit_stubs()
    for k in range(1, 11):
        yy = b.fy(k)
        b.sites["F%d" % k] = (105, yy, 165)
        b.sites["F%d stair A" % k] = (b.wells["A"][0] + 1, yy, b.wells["A"][1] - 2)
    for k in range(1, 11):
        yy = b.by(k)
        b.sites["B%d" % k] = (105, yy, 176)
        b.sites["B%d stair C" % k] = (b.wells["C"][0] + 1, yy, b.wells["C"][1] - 2)
    # lighting for the underground levels
    for k in range(1, 11):
        lattice(b, b.by(k), 9)
    # F-level uses facade lamps; F1..F10 big halls get a few extra ceiling lamps over the aisle
    for k in range(1, 11):
        y = b.fy(k)
        for x in range(60, 262, 14):
            for z in range(60, 262, 14):
                if b.free(x, z) and b.W.a[y + 11, z, x] == 0:
                    b.W.set(x, y + 11, z, LAMP)
    import json
    os.makedirs(out, exist_ok=True)
    json.dump(G, open(os.path.join(out, "nexus_coords.json"), "w"), indent=1)
    return b.save(out)


if __name__ == "__main__":
    build(sys.argv[1])
