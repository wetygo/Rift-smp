"""RIFTBREK VANGUARD - WILDCARDS headquarters (W.I.L.D.C.A.R.D.S.): 256 x 256, 10 floors above ground + 5 below, industrial engineering complex.
usage: PYTHONPATH=tools python3 -m riftbrek.vg_wildcards <outdir>

Local frame: canvas origin = world (7296, 14944); local y = world y + 64; F1 stands on y 141 (world 77), Fk on 141 + 13 (k-1), Bk on 141 - 10 k.
Real mechanics built here (see docs/vanguard/buildings/wildcards.md for the status of each): hidden 2x2 piston door, redstone-lamp lighting circuit, water-flush crop farms,
observer/piston harvesters, cobble/stone/basalt generators, hopper item sorter, furnace bank, crafter, B1 master/isolation controls.  Everything that depends on mob spawning is
marked 'remote site / not functional here'.  Techniques are generic vanilla ones - inspired by common public techniques, not a copy of any creator's design."""
import os, sys, json
import numpy as np
from . import vg_common as V
from .vg_common import Building, room, bed, chest, barrel, lectern, sign, door_block, stairs, LAMP, WHITE, PURPLE, BLACK, PANE
from . import build_common as C
from .nbt import Byte, IntArray

KEY = "wildcards"
M = lambda n: "minecraft:" + n
QZ, PBB, SQ = M("quartz_block"), M("polished_blackstone_bricks"), M("smooth_quartz")
DT, AIR = M("deepslate_tiles"), 0
GLASS = M("tinted_glass")
WC, PC, BC, PRC = M("white_concrete"), M("purple_concrete"), M("black_concrete"), M("purple_terracotta")
FH = V.FH


# ------------------------------------------------------------------------------------------------ small helpers
def slab(m, t="bottom"):
    return "minecraft:%s_slab[type=%s,waterlogged=false]" % (m, t)


def hopper_tile(W, x, y, z, facing="down", items=None, kind="hopper"):
    W.set(x, y, z, "minecraft:hopper[enabled=true,facing=%s]" % facing)
    # always write the block entity: a hopper without one only starts ticking once something touches it (found in the live test)
    W.tile(x, y, z, {"id": M("hopper"), "Items": [{"Slot": Byte(s), "id": it, "count": c} for s, (it, c) in (items or {}).items()]})


def cont(W, x, y, z, kind, items=None, facing=None):
    """chest / barrel / dispenser / dropper with block-entity items {slot: (id, count)}"""
    if kind == "chest":
        W.set(x, y, z, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % (facing or "south"))
    elif kind == "barrel":
        W.set(x, y, z, "minecraft:barrel[facing=up,open=false]")
    elif kind in ("dispenser", "dropper"):
        W.set(x, y, z, "minecraft:%s[facing=%s,triggered=false]" % (kind, facing or "south"))
    elif kind == "furnace":
        W.set(x, y, z, "minecraft:furnace[facing=%s,lit=false]" % (facing or "south"))
    if items:
        W.tile(x, y, z, {"id": M(kind), "Items": [{"Slot": Byte(s), "id": it, "count": c} for s, (it, c) in items.items()]})


def wire(W, cells, power=None, extra=None):
    """redstone dust cells {(x,y,z)}: connection state like vanilla (side / up / none, a single connection extends to the opposite side). power: dict cell->level.
    extra: dict cell -> iterable of directions that connect to a non-dust component (repeater, torch, lever...)."""
    D = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
    opp = {"north": "south", "south": "north", "west": "east", "east": "west"}
    cells = set(cells)
    power = power or {}
    extra = extra or {}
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


def rm(b, x, y, z, w, d, name, door="south", h=7, wall=WC, kind=None, lines=None, door_w=3):
    """room with a named doorway and a site just inside the door; returns the interior rectangle"""
    room(b.W, x, y, z, w, d, h, wall_m=wall, door=door, door_w=door_w)
    doorway_sign(b, x, y, z, w, d, door, (lines or [name, "", "", ""]) if lines else [name[:15], "", "", ""])
    xc, zc = x + w // 2, z + d // 2
    site = {"south": (xc, y, z + d - 1), "north": (xc, y, z), "east": (x + w - 1, y, zc), "west": (x, y, zc)}[door]
    b.sites[name] = site
    if kind:
        KINDS[kind](b, x, y, z, w, d, door)
    return (x, z, w, d)


def centre_clear(W, x, y, z):
    return True


# ------------------------------------------------------------------------------------------------ furniture kinds
def f_office(b, x, y, z, w, d, door):
    W = b.W
    zb = z if door != "north" else z + d - 1
    W.fill(x + 1, y, zb, x + w - 2, y + 4, zb, M("bookshelf")) if w > 6 else None
    # desk (slab row) with chair in front and a lectern
    dz = z + d // 2 + (1 if door == "north" else -2)
    W.fill(x + 2, y, dz, x + w - 3, y, dz, slab("polished_blackstone"))
    W.set(x + w // 2 - 2, y + 1, dz, M("lectern[facing=south,has_book=false,powered=false]"))
    W.set(x + w // 2 + 2, y + 1, dz, M("purple_candle[candles=2,lit=false,waterlogged=false]"))
    for cx in (x + 3, x + w - 4):
        W.set(cx, y, dz + 1, stairs("purple_terracotta".replace("purple_terracotta", "quartz"), "north"))


def f_workshop(b, x, y, z, w, d, door):
    W = b.W
    items = ["crafting_table", "smithing_table", "anvil[facing=east]", "grindstone[face=floor,facing=east]", "stonecutter[facing=south]", "loom[facing=south]",
             "fletching_table", "cartography_table", "blast_furnace[facing=south,lit=false]", "barrel[facing=up,open=false]"]
    zz = z + 1 if door != "north" else z + d - 2
    for i, xx in enumerate(range(x + 1, x + w - 1, 2)):
        W.set(xx, y, zz, M(items[i % len(items)]))
        W.set(xx, y, zz + (1 if door == "north" else -1) * -1 if False else zz, M(items[i % len(items)]))
    for xx in range(x + 1, x + w - 1):
        W.set(xx, y + 1, zz, AIR)
    W.fill(x + 1, y + 3, zz, x + w - 2, y + 3, zz, M("iron_bars"))


def f_bunk(b, x, y, z, w, d, door):
    W = b.W
    if door == "south":
        bed(W, x, y, z, "south", "purple")
        cont(W, x + w - 1, y, z, "chest", facing="south")
        W.set(x + w - 1, y + 1, z, M("lantern[hanging=false]"))
    else:
        bed(W, x, y, z + d - 1, "north", "purple")
        cont(W, x + w - 1, y, z + d - 1, "chest", facing="north")
        W.set(x + w - 1, y + 1, z + d - 1, M("lantern[hanging=false]"))


def f_none(b, x, y, z, w, d, door):
    pass


KINDS = {"office": f_office, "workshop": f_workshop, "bunk": f_bunk, "none": f_none}


def hline(W, x0, x1, y, z, blk):
    W.fill(x0, y, z, x1, y, z, blk)


def site(b, name, x, y, z):
    b.sites[name] = (x, y, z)




# ------------------------------------------------------------------------------------------------ the hidden 2x2 piston door (F1 reception / tool crib)
HD = {}       # coordinates of the hidden door, for the doc and the live test


def hidden_door(b, y, a=200, Z=222):
    """Wall plane z=Z separates the reception (south, front plane z=Z+1) from the tool crib (north).  Door cells x=a,a+1 / y,y+1 in plane Z; sticky pistons at a-2 and a+3 (both rows)
    push 'door' blocks into the doorway when POWERED (closed = powered).  A hidden lever on block K flips a torch inverter: lever ON -> torch OFF -> pistons retract and pull the door
    blocks back -> OPEN.  Closet-side wiring: bus dust z=Z-2, S blocks z=Z-1 carrying the upper dust (stepping up) so both piston rows receive power.
    Shipped state = closed (pistons extended, heads placed, dust powered 15, torch lit, lever off)."""
    W = b.W
    Y = y
    W.fill(48, Y, Z, 272, Y + 11, Z, WC)                                  # partition wall plane (hangar / reception)
    W.fill(48, Y, Z + 1, 272, Y + 11, Z + 1, QZ)                          # front plane (reception side)
    W.fill(48, Y + 8, Z + 1, 272, Y + 8, Z + 1, PC)
    room(W, a - 8, Y, Z - 11, 21, 11, 6, wall_m=WC, door=None, lamp=True)  # tool crib, its south wall is the wall plane
    for ax in (a, a - 14, a - 28):                                        # 2 x 2 alcoves, 1 deep, in the front plane
        W.fill(ax, Y, Z + 1, ax + 1, Y + 1, Z + 1, AIR)
    for ax in (a - 14, a - 28):                                           # decoys: same alcove, plain back wall, amethyst + lantern
        W.set(ax, Y, Z + 1, M("amethyst_cluster[facing=up,waterlogged=false]"))
        W.set(ax + 1, Y + 1, Z + 1, M("lantern[hanging=false]"))
    pl, pr = a - 2, a + 3
    for px, face in ((pl, "east"), (pr, "west")):
        for yy in (Y, Y + 1):
            W.set(px, yy, Z, "minecraft:sticky_piston[extended=true,facing=%s]" % face)
    for yy in (Y, Y + 1):
        W.set(a - 1, yy, Z, "minecraft:piston_head[facing=east,short=false,type=sticky]")
        W.set(a + 2, yy, Z, "minecraft:piston_head[facing=west,short=false,type=sticky]")
        W.set(a, yy, Z, WC); W.set(a + 1, yy, Z, WC)                     # the door blocks (white concrete = the wall)
    cells, pw = set(), {}
    for px in (pl, pr):
        W.set(px, Y, Z - 1, M("stone_bricks"))                            # S: powered block beside the lower piston, carries the upper dust
        cells |= {(px, Y + 1, Z - 1)}
    kx = a + 6                                                            # block K: lever from the front, torch on its closet face
    cells |= {(x, Y, Z - 2) for x in range(pl, kx + 1)}
    for c in cells:
        pw[c] = 15
    W.set(kx, Y, Z, M("stone_bricks"))
    W.set(kx, Y, Z - 1, "minecraft:redstone_wall_torch[facing=north,lit=true]")
    wire(W, cells, pw, extra={(kx, Y, Z - 2): ("south",)})
    # hidden lever: a 1 x 1 hole at floor level in a bookshelf wall (2 planes thick) in front of K
    W.fill(kx - 5, Y, Z + 2, kx + 5, Y + 4, Z + 2, M("bookshelf"))
    W.fill(kx - 5, Y + 1, Z + 1, kx + 5, Y + 4, Z + 1, M("bookshelf"))
    for xx in list(range(kx - 5, kx)) + list(range(kx + 1, kx + 6)):
        W.set(xx, Y, Z + 1, M("bookshelf"))
    W.set(kx, Y, Z + 2, AIR)
    W.set(kx, Y, Z + 1, "minecraft:lever[face=wall,facing=south,powered=false]")
    HD.update(a=a, Z=Z, y=Y, lever=(kx, Y, Z + 1), K=(kx, Y, Z), torch=(kx, Y, Z - 1), door_cells=[(a, Y, Z), (a + 1, Y, Z), (a, Y + 1, Z), (a + 1, Y + 1, Z)],
              pistons=[(pl, Y, Z), (pl, Y + 1, Z), (pr, Y, Z), (pr, Y + 1, Z)], closet=(a + 2, Y, Z - 6))
    b.sites["hidden door alcove (reception side)"] = (a, Y, Z + 3)
    # tool crib furniture: workbench row + chests
    for i, xx in enumerate(range(a - 6, a + 12, 3)):
        W.set(xx, Y, Z - 10, M(["smithing_table", "anvil[facing=east]", "grindstone[face=floor,facing=east]", "crafting_table", "barrel[facing=up,open=false]", "fletching_table"][i % 6]))


# ------------------------------------------------------------------------------------------------ redstone lighting circuit (F1 reception cove)
LC = {}


def lighting_circuit(b, y, x0=60, x1=84, z=223):
    """a lever switches a cove of redstone lamps on the reception face of the partition wall: lamps at y+2 flush in the wall face (plane z), dust on top of the lamps at y+3 (a
    lamp is powered by the dust above it), one repeater at the middle (signal decay 15); lever on a post at the west end.  Shipped OFF."""
    W = b.W
    Y = y
    cells = set()
    for x in range(x0, x1 + 1):
        W.set(x, Y + 2, z, "minecraft:redstone_lamp[lit=false]")
        if x == (x0 + x1) // 2:
            W.set(x, Y + 3, z, "minecraft:repeater[delay=1,facing=west,locked=false,powered=false]")
        else:
            cells.add((x, Y + 3, z))
    W.fill(x0 - 1, Y, z, x0 - 1, Y + 2, z, QZ)
    # the lever sits on top of a short pillar at the west end, directly beside the first dust cell
    W.set(x0 - 1, Y + 3, z, "minecraft:lever[face=floor,facing=east,powered=false]")
    wire(W, cells, {}, extra={(x0, Y + 3, z): ("west",)})
    LC.update(lever=(x0 - 1, Y + 3, z), lamps=[(x, Y + 2, z) for x in range(x0, x1 + 1)], y=Y + 2)
    b.sites["lighting lever (reception)"] = (x0 - 1, Y, z + 1)


# ------------------------------------------------------------------------------------------------ floors
KIT = {}


def F1(b, Y, k):
    """main engineering hangar (north) + reception (south band) + airship cradle model + kit pad"""
    W = b.W
    hidden_door(b, Y)
    lighting_circuit(b, Y)
    for (x0, x1) in ((90, 96), (130, 146), (250, 262)):                    # three gates between reception and hangar
        W.fill(x0, Y, 222, x1, Y + 5, 223, AIR)
        for xx in range(x0 - 1, x1 + 2, x1 - x0 + 2):
            W.fill(xx, Y, 222, xx, Y + 5, 223, PBB)
    C.sign(W, 138, Y + 6, 224, ["MAIN ENGINEERING HANGAR", "gate B - cradle bay", "", ""], wall="south")
    C.sign(W, 93, Y + 6, 224, ["GATE A", "west bays", "", ""], wall="south")
    C.sign(W, 256, Y + 6, 224, ["GATE C", "east bays / lift", "", ""], wall="south")
    # reception: front desk, seating, directory pillars
    W.fill(140, Y, 246, 180, Y, 247, slab("polished_blackstone"))
    W.fill(140, Y + 1, 246, 140, Y + 1, 247, PBB); W.fill(180, Y + 1, 246, 180, Y + 1, 247, PBB)
    for xx in range(144, 177, 4):
        W.set(xx, Y + 1, 246, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    C.sign(W, 160, Y + 1, 249, ["RECEPTION", "W.I.L.D.C.A.R.D.S.", "Chief Coordinator: TBD", ""], rot=0)
    for xx in range(64, 130, 6):
        for zz in (236, 240):
            W.set(xx, Y, zz, stairs("quartz", "north")); W.set(xx + 1, Y, zz, stairs("quartz", "north")); W.set(xx + 2, Y, zz, stairs("quartz", "north"))
    for xx in (60, 100, 220, 262):                                         # directory pillars
        W.fill(xx, Y, 250, xx + 1, Y + 6, 251, BC)
        C.sign(W, xx, Y + 4, 252, ["DIRECTORY", "F1 hangar  F2 farms", "F3 warehouse F4 maint", "F5 flying F6 lab"], wall="south")
        C.sign(W, xx + 1, Y + 3, 252, ["F7 workshops F8 beds", "F9 admin F10 chief", "B1 controls B2 store", "B3 prod B4 rail B5"], wall="south")
    # kit distribution pad: 8 dispensers flush in the front plane (z=223), a ceiling button under each (press = one item)
    kit = ["shield", "iron_pickaxe", "iron_axe", "iron_shovel", "redstone", "piston", "observer", "hopper"]
    KIT["cells"] = []
    for i, it in enumerate(kit):
        x = 216 + 2 * i
        cont(W, x, Y + 2, 223, "dispenser", {0: ("minecraft:" + it, 1)}, facing="south")
        W.set(x, Y + 1, 223, "minecraft:stone_button[face=ceiling,facing=north,powered=false]")
        KIT["cells"].append((x, Y + 2, 223))
    C.sign(W, 223, Y + 5, 224, ["KIT PAD", "button under each dispenser", "one item per press", ""], wall="south")
    b.sites["kit pad"] = (223, Y, 226)
    # hangar: crane beam, floor bays, cradle
    for z in (100, 180):
        W.fill(35, Y + 10, z, 284, Y + 10, z, BC)
        W.fill(35, Y + 11, z, 284, Y + 11, z, M("iron_bars"))
        for x in range(60, 285, 40):
            W.fill(x, Y + 8, z, x, Y + 9, z, M("iron_chain[axis=y,waterlogged=false]"))
            W.set(x, Y + 7, z, M("lantern[hanging=true]"))
    for x in range(56, 270, 30):
        for z in (70, 200):
            W.fill(x, Y - 1, z, x + 24, Y - 1, z, PC); W.fill(x, Y - 1, z + 14, x + 24, Y - 1, z + 14, PC)
    # airship cradle (static model, not a working vehicle)
    cx, cz = 160, 140
    for x in range(cx - 24, cx + 25, 12):                                  # cradle pylons
        for dz in (-5, 5):
            W.fill(x, Y, cz + dz, x, Y + 2, cz + dz, BC)
    W.fill(cx - 24, Y + 3, cz - 5, cx + 24, Y + 3, cz + 5, M("black_concrete"))
    for i in range(0, 6):                                                  # hull taper
        W.fill(cx - 24 + i, Y + 4 + i // 2, cz - 4 + i // 2, cx + 24 - i, Y + 4 + i // 2, cz + 4 - i // 2, PC if i % 2 == 0 else PRC)
    W.fill(cx - 18, Y + 8, cz - 3, cx + 18, Y + 9, cz + 3, M("white_wool"))
    W.fill(cx - 14, Y + 10, cz - 2, cx + 14, Y + 10, cz + 2, M("white_wool"))
    C.sign(W, cx, Y + 4, cz + 8, ["AIRSHIP CRADLE", "STATIC MODEL", "not a working vehicle", ""], rot=0)
    # emergency station sign (the real controls are in B1)
    C.sign(W, 60, Y + 3, 70, ["EMERGENCY MACHINERY", "CONTROLS: see B1", "(stairs C, north-west)", ""], wall="south")
    for (nm, x, z) in (("hangar centre", 100, 150), ("hangar east", 230, 150), ("reception", 160, 240), ("cradle bay", 160, 156)):
        b.sites[nm] = (x, Y, z)
    b.sites["F1"] = (160, Y, 264)


def sub_rooms(b, Y, specs, h=8):
    for (x, z, w, d, name, door, kind) in specs:
        rm(b, x, Y, z, w, d, name, door=door, h=h, kind=kind)


def F3(b, Y, k):
    """construction materials warehouse: racked aisles of barrels, receiving dock, crane beam, labelled bays"""
    W = b.W
    for z in range(56, 230, 24):
        for x in range(60, 262, 22):
            for dz in (0, 3):
                W.fill(x, Y, z + dz, x + 15, Y, z + dz, PBB)               # rack base
                for yy in (Y + 1, Y + 4, Y + 7):
                    for xx in range(x, x + 16, 2):
                        W.set(xx, yy, z + dz, M("barrel[facing=up,open=false]"))
                        W.set(xx, yy + 1, z + dz, M("barrel[facing=up,open=false]"))
                    W.fill(x, yy + 2, z + dz, x + 15, yy + 2, z + dz, M("polished_blackstone_slab[type=top,waterlogged=false]") if yy < Y + 7 else PBB)
                W.fill(x, Y + 1, z + dz, x, Y + 8, z + dz, PBB); W.fill(x + 15, Y + 1, z + dz, x + 15, Y + 8, z + dz, PBB)
            W.fill(x, Y + 9, z - 1, x + 15, Y + 9, z + 4, AIR)
            C.sign(W, x + 7, Y + 3, z - 1 if False else z + 2, ["BAY %d-%d" % (z // 24, x // 22), "stone  wood  glass", "metal  redstone", ""], wall="south") if False else None
    for z in range(56, 230, 24):
        C.sign(W, 52, Y + 2, z + 1, ["AISLE %d" % (z // 24), "construction", "materials", ""], rot=4)
    W.fill(35, Y + 10, 120, 284, Y + 10, 120, BC)
    b.sites["warehouse aisle"] = (58, Y, 62 + 1)
    b.sites["F3"] = (160, Y, 264)
    rm(b, 52, Y, 236, 24, 14, "warehouse office", door="east", h=7, kind="office")


def F4(b, Y, k):
    sub_rooms(b, Y, [(60, 60, 40, 24, "maintenance hall 1", "south", "workshop"), (110, 60, 40, 24, "maintenance hall 2", "south", "workshop"),
                     (160, 60, 40, 24, "diagnostics bay", "south", "workshop"), (210, 60, 40, 24, "spare parts store", "south", "office")])
    W = b.W
    sp = {0: ("minecraft:piston", 32), 1: ("minecraft:sticky_piston", 32), 2: ("minecraft:observer", 32), 3: ("minecraft:hopper", 32), 4: ("minecraft:repeater", 32),
          5: ("minecraft:comparator", 32), 6: ("minecraft:redstone", 64), 7: ("minecraft:iron_ingot", 64)}
    for i, x in enumerate(range(212, 248, 4)):
        cont(W, x, Y, 80, "chest", dict(sp), facing="south")
        W.set(x, Y + 1, 80, "minecraft:lantern[hanging=false]")
    sub_rooms(b, Y, [(60, 110, 60, 40, "machine test hall", "south", "none"), (140, 110, 50, 40, "tool library", "south", "workshop"), (210, 110, 40, 40, "minecart and rail repair", "south", "none")])
    for i, x in enumerate(range(64, 118, 6)):                                # test hall: machine stands (piston / hopper / observer on a plinth)
        W.fill(x, Y, 125, x + 3, Y, 128, PBB)
        W.set(x + 1, Y + 1, 126, M(["piston[extended=false,facing=up]", "observer[facing=up,powered=false]", "hopper[enabled=true,facing=down]", "dispenser[facing=up,triggered=false]", "sticky_piston[extended=false,facing=up]"][i % 5]))
    b.sites["F4"] = (160, Y, 264)


def F5(b, Y, k):
    """flying-machine testing: a bounded test bay (x 70..250, z 100..110, 10 high) with obsidian end stops, tinted-glass gallery and a control room; the sample is a labelled MODEL"""
    W = b.W
    x0, x1, z0, z1 = 70, 250, 100, 110
    W.fill(x0 - 4, Y - 1, z0 - 1, x1 + 4, Y - 1, z1 + 1, M("obsidian"))
    W.fill(x0 - 4, Y, z0 - 1, x1 + 4, Y + 9, z1 + 1, M("polished_blackstone_bricks"))
    W.fill(x0 - 3, Y, z0, x1 + 3, Y + 8, z1, AIR)
    W.fill(x0 - 4, Y + 10, z0 - 1, x1 + 4, Y + 10, z1 + 1, M("obsidian"))
    W.fill(x0 - 4, Y, z0, x0 - 2, Y + 8, z1, M("obsidian")); W.fill(x1 + 2, Y, z0, x1 + 4, Y + 8, z1, M("obsidian"))
    for x in range(x0 + 2, x1 - 1, 12):                                    # viewing windows (south wall)
        W.fill(x, Y + 2, z1 + 1, x + 7, Y + 6, z1 + 1, GLASS)
    for x in range(x0 + 2, x1 - 1, 12):
        for zz in (z0 + 1, z1 - 1):
            W.set(x, Y + 8, zz, M("sea_lantern"))
    # observation gallery south of the bay
    rm(b, 90, Y, 113, 130, 14, "flying-machine gallery", door="south", h=7, kind="none")
    for x in range(95, 215, 6):
        W.set(x, Y, 120, stairs("quartz", "north")); W.set(x, Y, 124, stairs("quartz", "north"))
    for x in range(92, 215, 12):
        W.fill(x, Y + 2, 112, x + 7, Y + 6, 112, GLASS)
    W.fill(100, Y, 111, 102, Y + 2, 112, AIR)
    # control room + gate into the bay (west end)
    rm(b, 52, Y, 113, 24, 14, "flying-machine control room", door="south", h=7, kind="office")
    W.fill(x0 - 2, Y, z0 + 4, x0 + 2, Y + 2, z0 + 6, AIR)                  # door through the end stop (obsidian) for the engineers
    # sample machine: LABELLED MODEL (not tested) - 2 sticky pistons, 2 slime, 2 observers = 6 blocks, far below the push limit of 12
    sx, sz = 120, 105
    W.set(sx, Y, sz, "minecraft:sticky_piston[extended=false,facing=east]"); W.set(sx + 1, Y, sz, M("slime_block"))
    W.set(sx + 2, Y, sz, M("slime_block")); W.set(sx + 3, Y, sz, "minecraft:sticky_piston[extended=false,facing=west]")
    W.set(sx, Y + 1, sz, "minecraft:observer[facing=east,powered=false]"); W.set(sx + 3, Y + 1, sz, "minecraft:observer[facing=west,powered=false]")
    W.fill(sx - 2, Y - 1 + 0, sz - 1, sx + 5, Y - 1, sz + 1, M("obsidian"))
    C.sign(W, 118, Y + 1, 105, ["MODEL - UNTESTED", "slime flying machine", "6 blocks (limit 12)", "bay is clear 60 m"], wall="west") if False else C.sign(W, 116, Y, 105, ["MODEL - UNTESTED", "slime flying machine", "6 blocks, limit 12", "do not power"], rot=4)
    W.fill(x0 - 1, Y, z0 + 4, x0 - 1, Y + 2, z0 + 6, AIR)
    b.sites["flying-machine bay (west end)"] = (x0 + 4, Y, 105)
    b.sites["F5"] = (160, Y, 264)


def F6(b, Y, k):
    """advanced redstone laboratory: benches with small real circuits (lever -> dust ruler -> lamp, NOT gate, comparator reader) - static checked, labelled"""
    W = b.W
    rm(b, 52, Y, 52, 220, 30, "redstone lab hall", door="south", h=9, kind="none")
    for i, x in enumerate(range(60, 250, 24)):
        W.fill(x, Y, 60, x + 18, Y, 72, PBB)
        W.fill(x, Y + 1, 60, x + 18, Y + 1, 60, M("polished_blackstone_slab[type=bottom,waterlogged=false]"))
        # bench A: dust ruler with lamps at 14 and 16
    x = 60
    W.set(x + 1, Y + 1, 66, "minecraft:lever[face=floor,facing=east,powered=false]")
    cells = {(x + 2 + i, Y + 1, 66) for i in range(15)}
    wire(W, cells, {}, extra={(x + 2, Y + 1, 66): ("west",)})
    W.set(x + 17, Y + 1, 66, "minecraft:redstone_lamp[lit=false]")
    C.sign(W, x + 1, Y + 1, 69, ["BENCH 1", "signal decay ruler", "15 dust: lamp lit", "16th would not"], rot=0)
    x = 84
    W.fill(x + 1, Y + 1, 66, x + 1, Y + 1, 66, M("stone"))
    W.set(x + 1, Y + 2, 66, "minecraft:lever[face=floor,facing=east,powered=false]")
    W.set(x + 2, Y + 1, 66, "minecraft:redstone_wall_torch[facing=east,lit=true]")
    W.set(x + 3, Y + 1, 66, "minecraft:redstone_lamp[lit=true]")
    C.sign(W, x + 1, Y + 1, 69, ["BENCH 2", "NOT gate", "lever on -> torch off", ""], rot=0)
    x = 108
    W.set(x + 1, Y + 1, 66, "minecraft:comparator[facing=west,mode=compare,powered=false]")
    cont(b.W, x, Y + 1, 66, "chest", facing="east")
    W.set(x + 2, Y + 1, 66, "minecraft:redstone_lamp[lit=false]")
    C.sign(W, x + 1, Y + 1, 69, ["BENCH 3", "comparator reads chest", "fill it -> lamp", ""], rot=0)
    x = 132
    W.set(x + 1, Y + 1, 66, "minecraft:sticky_piston[extended=false,facing=east]"); W.set(x + 2, Y + 1, 66, M("slime_block"))
    W.set(x, Y + 1, 66, "minecraft:lever[face=wall,facing=east,powered=false]") if False else None
    C.sign(W, x + 1, Y + 1, 69, ["BENCH 4", "piston push limit 12", "(static plinth)", ""], rot=0)
    sub_rooms(b, Y, [(52, 100, 50, 40, "circuit design office", "south", "office"), (110, 100, 50, 40, "prototype build room", "south", "workshop"),
                     (170, 100, 50, 40, "test chamber (sealed)", "south", "none")], h=8)
    b.sites["F6"] = (160, Y, 264)


def F7(b, Y, k):
    specs = []
    for i, x in enumerate(range(52, 250, 50)):
        for j, z in enumerate((56, 110, 164)):
            specs.append((x, z, 44, 36, "workshop %d%d" % (j + 1, i + 1), "south", "workshop"))
    sub_rooms(b, Y, specs, h=8)
    b.sites["F7"] = (160, Y, 264)


def F8(b, Y, k):
    """member accommodation: 72 bunk cells in 3 paired blocks, lounge, canteen"""
    W = b.W
    n = 0
    for zc in (60, 82, 104):
        for i in range(12):
            x = 52 + 6 * i
            rm(b, x, Y, zc - 6, 5, 6, "cell %d" % (n + 1), door="south", h=5, kind="bunk", lines=None) if False else None
            room(W, x, Y, zc - 6, 5, 6, 5, wall_m=WC, door="south", door_w=1, lamp=False)
            W.set(x + 2, Y + 4, zc - 3, M("sea_lantern"))
            bed(W, x, Y, zc - 6, "south", "purple"); cont(W, x + 4, Y, zc - 6, "chest", facing="south")
            W.set(x + 4, Y + 1, zc - 6, M("lantern[hanging=false]"))
            door_block(W, x + 2, Y, zc, "south", "iron")
            n += 1
            room(W, x, Y, zc + 6, 5, 6, 5, wall_m=WC, door="north", door_w=1, lamp=False)
            W.set(x + 2, Y + 4, zc + 8, M("sea_lantern"))
            bed(W, x, Y, zc + 11, "north", "purple"); cont(W, x + 4, Y, zc + 11, "chest", facing="north")
            W.set(x + 4, Y + 1, zc + 11, M("lantern[hanging=false]"))
            door_block(W, x + 2, Y, zc + 5, "north", "iron")
            n += 1
        C.sign(W, 52, Y + 1, zc + 2, ["CORRIDOR %d" % (zc // 22), "cells %d-%d" % (n - 23, n), "", ""], rot=4)
    b.sites["bunk corridor"] = (60, Y, 62 + 0)
    b.sites["bunk corridor (south)"] = (60, Y, 86)
    sub_rooms(b, Y, [(150, 52, 50, 40, "member lounge", "south", "office"), (150, 110, 50, 36, "canteen", "south", "none"), (210, 52, 50, 40, "bath house", "south", "none"),
                     (210, 110, 50, 36, "quiet study", "south", "office")], h=8)
    for x in range(154, 196, 3):                                           # canteen: smokers, barrels, long tables
        W.set(x, Y, 114, M("smoker[facing=south,lit=false]")); W.set(x, Y, 116, slab("spruce"))
    b.sites["F8"] = (160, Y, 264)


def F9(b, Y, k):
    specs = []
    for i, x in enumerate(range(52, 250, 50)):
        for j, z in enumerate((56, 100, 144)):
            specs.append((x, z, 44, 36 if j < 2 else 40, "admin office %d%d" % (j + 1, i + 1), "south", "office"))
    sub_rooms(b, Y, specs, h=8)
    W = b.W
    rm(b, 110, Y, 196, 100, 26, "project planning hall", door="south", h=9, kind="none")
    for x in range(118, 206, 8):                                           # planning tables with maps
        W.fill(x, Y, 205, x + 4, Y, 211, PBB); W.set(x + 2, Y + 1, 208, M("cartography_table"))
        W.set(x + 2, Y + 1, 206, M("lectern[facing=south,has_book=false,powered=false]"))
    b.sites["F9"] = (160, Y, 264)


def F10(b, Y, k):
    """Chief Coordinator's suite + roof access stair to the airship dock deck"""
    W = b.W
    rm(b, 96, Y, 56, 60, 40, "chief coordinator office", door="south", h=9, kind="office",
       lines=["CHIEF COORDINATOR", "TBD", "", ""])
    rm(b, 164, Y, 56, 44, 40, "suite bedroom", door="south", h=8, kind="none")
    bed(W, 190, Y, 62, "south", "purple"); bed(W, 192, Y, 62, "south", "purple"); cont(W, 200, Y, 62, "chest", facing="south")
    rm(b, 96, Y, 108, 60, 36, "coordinator lounge", door="south", h=8, kind="none")
    rm(b, 164, Y, 108, 44, 36, "council chamber", door="south", h=9, kind="none")
    for x in range(170, 202, 6):
        W.fill(x, Y, 124, x + 3, Y, 134, PBB)
    for x in range(100, 150, 5):
        W.set(x, Y, 112, M("bookshelf")); W.set(x, Y + 1, 112, M("bookshelf"))
    # roof stair: 12 steps along +x at z 160..161 from stand 258 up to the roof deck (stand 271)
    sx, sz = 100, 160
    for i in range(13):
        for dz in (0, 1):
            W.fill(sx + i, Y - 1, sz + dz, sx + i, Y + i - 1, sz + dz, PBB) if i > 0 else None
            W.set(sx + i, Y + i, sz + dz, stairs("quartz", "east"))
            W.fill(sx + i, Y + i + 1, sz + dz, sx + i, Y + i + 3, sz + dz, AIR)
    roofy = Y + 12                                                           # roof slab of F10
    for dz in (0, 1):
        W.fill(sx + 10, roofy, sz + dz, sx + 12, roofy, sz + dz, AIR)
    W.fill(sx + 13, roofy + 1, sz, sx + 15, roofy + 3, sz + 1, AIR)
    b.sites["roof stair foot"] = (sx - 1, Y, sz)
    b.sites["F10"] = (160, Y, 264)
    # roof deck: airship docking mast and gangway (static model)
    ry = roofy + 1
    for x in range(100, 140, 4):
        for z in (150, 172):
            W.fill(x, ry, z, x, ry + 1, z, M("iron_bars"))
    W.fill(100, ry, 150, 139, ry, 150, M("iron_bars")); W.fill(100, ry, 172, 139, ry, 172, M("iron_bars"))
    W.fill(135, ry, 151, 139, ry, 171, AIR)
    # mast
    W.fill(150, ry, 160, 150, ry + 14, 161, BC); W.fill(149, ry + 14, 159, 152, ry + 14, 162, PC)
    for z in range(160, 175):
        W.set(151, ry + 10, z, M("iron_bars"))
    W.fill(151, ry + 10, 162, 151, ry + 10, 175, M("polished_blackstone_slab[type=bottom,waterlogged=false]"))
    C.sign(W, 148, ry, 160, ["AIRSHIP DOCK", "mooring mast: model", "no vehicle built", "gangway to z 175"], rot=4)
    b.sites["roof dock deck"] = (sx + 14, ry, sz)


# stand-ins: F2 / B1..B5 are defined in the chunks below


# ------------------------------------------------------------------------------------------------ F2 industrial farms (24 bays)
FARM = {}      # coordinates for the live tests / doc

CROPS = {"wheat": ("wheat[age=0]", "wheat_seeds"), "carrots": ("carrots[age=0]", "carrot"), "potatoes": ("potatoes[age=0]", "potato"), "beetroot": ("beetroots[age=0]", "beetroot_seeds")}


def lamp_post(W, x, y, z):
    W.set(x, y, z, M("lantern[hanging=false]"))


def bay_crop(b, x0, z0, Y, door, crop, key):
    """water-flush crop farm: 6 rows of farmland (hydrated by covered troughs), crops uprooted by a dispenser-placed water stream and carried into pickup hoppers -> collector hoppers -> chest"""
    W = b.W
    W.fill(x0, Y, z0, x0 + 49, Y, z0 + 27, PBB)                            # raised platform, stand Y+1
    zs = z0 + 2 if door == "south" else z0 + 12
    xa = x0 + 8
    zr_list = []
    for zw in range(zs, zs + 13, 4):                                         # walls
        W.fill(xa - 1, Y, zw, xa + 7, Y + 1, zw, PBB)
        for xx in range(xa, xa + 7, 3):
            lamp_post(W, xx, Y + 2, zw)
    for zt in (zs + 2, zs + 6, zs + 10):                                     # covered troughs
        W.fill(xa - 1, Y, zt, xa - 1, Y + 1, zt, PBB)
        for xx in range(xa, xa + 6):
            W.set(xx, Y, zt, "minecraft:water[level=0]"); W.set(xx, Y + 1, zt, PBB)
        W.fill(xa + 6, Y, zt, xa + 6, Y + 1, zt, PBB)
        for zr in (zt - 1, zt + 1):
            zr_list.append(zr)
    crop_state, _ = CROPS[crop]
    for zr in zr_list:
        for xx in range(xa, xa + 6):
            W.set(xx, Y, zr, "minecraft:farmland[moisture=7]")
            if xx > xa:
                W.set(xx, Y + 1, zr, "minecraft:" + crop_state)
        cont(W, xa - 1, Y + 1, zr, "dispenser", {0: ("minecraft:water_bucket", 1)}, facing="east")
        W.set(xa - 1, Y, zr, PBB)
        hopper_tile(W, xa + 6, Y, zr, "east")
        W.set(xa - 2, Y + 1, zr, "minecraft:lever[face=wall,facing=west,powered=false]") if False else None
    for zz in range(zs + 1, zs + 12):
        W.set(xa + 7, Y + 1, zz, PBB)
        hopper_tile(W, xa + 7, Y, zz, "south")
    W.set(xa + 7, Y, zs + 12, M("chest[facing=north,type=single,waterlogged=false]"))
    W.set(xa + 7, Y + 1, zs + 12, PBB)
    # one lever per dispenser (outside the wall, pillar west of the dispenser)
    for zr in zr_list:
        W.set(xa - 2, Y, zr, PBB); W.set(xa - 2, Y + 1, zr, "minecraft:lever[face=floor,facing=east,powered=false]")
        # lever on floor-face sits on block (xa-2,Y); dispenser is at xa-1 -> weak power reaches the dispenser by adjacency
    C.sign(W, x0 + 2, Y + 1, z0 + (24 if door == "south" else 3), [crop.upper(), "water-flush farm", "6 rows, hoppers->chest", "lever = flush"], rot=0)
    FARM[key] = dict(x0=x0, z0=z0, Y=Y, xa=xa, rows=zr_list, chest=(xa + 7, Y, zs + 12), dispenser=[(xa - 1, Y + 1, zr) for zr in zr_list], lever=[(xa - 2, Y + 1, zr) for zr in zr_list],
                     crop_cells=[(xx, Y + 1, zr_list[0]) for xx in range(xa + 1, xa + 6)], pickup=(xa + 6, Y, zr_list[0]), farmland=(xa + 3, Y, zr_list[0]))


def bay_stem(b, x0, z0, Y, door, crop, key):
    W = b.W
    W.fill(x0, Y, z0, x0 + 49, Y, z0 + 27, PBB)
    zs = z0 + 3 if door == "south" else z0 + 14
    stem = {"pumpkin": "pumpkin_stem[age=7]", "melon": "melon_stem[age=7]"}[crop]
    cells = set(); pw = {}
    for u in range(7):
        p = x0 + 5 + 6 * u
        for zr, tz in ((zs, zs + 1), (zs + 2, zs + 1)):
            W.fill(p - 1, Y, zs - 1, p + 2, Y + 1, zs - 1, PBB); W.fill(p - 1, Y, zs + 3, p + 2, Y + 1, zs + 3, PBB)
            W.set(p - 1, Y, zr, PBB); W.set(p - 1, Y + 1, zr, PBB); W.set(p + 2, Y, zr, PBB); W.set(p + 2, Y + 1, zr, PBB)
            W.set(p, Y, zr, "minecraft:farmland[moisture=7]"); W.set(p + 1, Y, zr, "minecraft:farmland[moisture=7]")
            W.set(p, Y + 1, zr, "minecraft:" + stem)
            W.set(p, Y + 2, zr, "minecraft:observer[facing=down,powered=false]")
            W.set(p + 1, Y + 2, zr, "minecraft:piston[extended=false,facing=down]")
            cells |= {(p, Y + 3, zr), (p + 1, Y + 3, zr)}
        W.fill(p - 1, Y, zs + 1, p + 2, Y, zs + 1, PBB)
        W.set(p, Y, zs + 1, M("water")); W.set(p + 1, Y, zs + 1, M("water"))
        W.fill(p - 1, Y + 1, zs + 1, p + 2, Y + 1, zs + 1, PBB)
        W.set(p + 1, Y + 4, zs, M("sea_lantern")) if False else None
        lamp_post(W, p - 1, Y + 2, zs - 1)
    wire(W, cells, {})
    C.sign(W, x0 + 2, Y + 1, z0 + (24 if door == "south" else 3), [crop.upper() + "S", "observer + piston", "harvester (breaks fruit)", "collect by hand"], rot=0)
    FARM[key] = dict(x0=x0, z0=z0, Y=Y, stem=(x0 + 5, Y + 1, zs), fruit=(x0 + 6, Y + 1, zs), piston=(x0 + 6, Y + 2, zs), observer=(x0 + 5, Y + 2, zs))


def bay_cane(b, x0, z0, Y, door, plant, key):
    W = b.W
    W.fill(x0, Y, z0, x0 + 49, Y, z0 + 27, PBB)
    zs = z0 + 4 if door == "south" else z0 + 14
    soil = "sand" if plant in ("sugar_cane", "cactus") else "podzol"
    for u in range(6):
        p = x0 + 6 + 7 * u
        z = zs
        W.fill(p - 1, Y, z - 1, p + 3, Y + 1, z + 3, PBB)
        W.set(p, Y, z, M(soil))
        W.set(p + 1, Y, z + 1, M("water")) if False else None
        W.set(p, Y, z + 1, M("water"))
        W.set(p, Y + 1, z + 1, PBB)
        state = {"sugar_cane": "sugar_cane[age=0]", "bamboo": "bamboo[age=0,leaves=none,stage=0]", "cactus": "cactus[age=0]"}[plant]
        W.set(p, Y + 1, z, "minecraft:" + state)
        if plant == "cactus":
            for (cx_, cz_) in ((p - 1, z), (p + 1, z), (p, z - 1), (p, z + 1)):
                W.set(cx_, Y + 1, cz_, AIR)
            continue
        W.fill(p + 1, Y + 1, z, p + 1, Y + 2, z, PBB) if False else None
        W.set(p + 1, Y + 1, z, PBB)
        W.set(p + 1, Y + 2, z, "minecraft:piston[extended=false,facing=west]")
        W.set(p + 1, Y + 3, z, "minecraft:observer[facing=west,powered=false]")
        W.set(p + 2, Y + 3, z, PBB)
        W.set(p + 2, Y + 1, z, PBB)
        wire(W, {(p + 2, Y + 2, z)}, {})
        lamp_post(W, p - 1, Y + 2, z - 1)
    p = x0 + 6
    C.sign(W, x0 + 2, Y + 1, z0 + (24 if door == "south" else 3), [plant.upper().replace("_", " "), "planter row (6)", "observer harvest" if plant != "cactus" else "manual harvest", "collect by hand"], rot=0)
    FARM[key] = dict(x0=x0, z0=z0, Y=Y, soil=(p, Y, zs), plant=(p, Y + 1, zs), piston=(p + 1, Y + 2, zs), observer=(p + 1, Y + 3, zs), dust=(p + 2, Y + 2, zs), block=(p + 2, Y + 3, zs))
    W.set(p + 2, Y + 3, zs, PBB)


def bay_gen(b, x0, z0, Y, door, kind, key):
    """vertical generator: lava SOURCE directly above the gap cell, water source beside the gap (no source touches the other fluid; the lava source's lower neighbour is the gap, which
    is excluded from the lava-water reaction).  Lava flowing down into the gap meets the water -> cobblestone (or basalt over soul soil with blue ice).  Mined from the south face."""
    W = b.W
    zs = z0 + 8
    gx = x0 + 10
    base = Y + 3 if kind == "stone" else Y + 2
    W.fill(gx - 4, Y, zs - 2, gx + 4, Y + 9, zs + 8, AIR)
    W.fill(gx - 3, Y, zs - 1, gx + 2, base + 2, zs, PBB)                  # body: rimmed
    W.fill(gx - 3, base, zs + 1, gx - 1, base + 2, zs + 1, PBB); W.fill(gx + 1, base, zs + 1, gx + 2, base + 2, zs + 1, PBB)   # side walls of the front cell
    for i in range(base - Y):                                              # access ramp in front (south)
        W.fill(gx - 1, Y, zs + 1 + i, gx + 1, base - 1 - i, zs + 1 + i, PBB)
    W.fill(gx - 3, base + 2, zs - 1, gx + 2, base + 2, zs, PBB)
    gap = (gx, base, zs)
    W.fill(gx - 3, base, zs - 1, gx + 2, base + 1, zs - 1, PBB)
    W.set(gx, base + 1, zs, M("lava[level=0]")); W.set(gx, base + 2, zs, M("tinted_glass"))
    if kind == "basalt":
        W.set(gx, base - 1, zs, M("soul_soil")); W.set(gx, base, zs, M("basalt[axis=y]")); W.set(gx + 1, base, zs, M("blue_ice"))
        W.set(gx - 1, base, zs, PBB)
        FARM[key] = dict(gap=(gx, base, zs), lava=(gx, base + 1, zs), ice=(gx + 1, base, zs))
        note = ["BASALT", "lava above, soul soil", "below, blue ice beside", "mine from south"]
    else:
        W.set(gx - 1, base, zs, M("water[level=0]")); W.set(gx - 1, base + 1, zs, PBB)
        W.set(gx + 1, base, zs, PBB)
        W.set(gx, base, zs, M("cobblestone"))
        hopper_tile(W, gx, base - 1, zs, "down")
        FARM[key] = dict(gap=(gx, base, zs), lava=(gx, base + 1, zs), water=(gx - 1, base, zs), hopper=(gx, base - 1, zs))
        if kind == "cobblestone":
            cont(W, gx, base - 2, zs, "chest", facing="south")
            FARM[key]["chest"] = (gx, base - 2, zs)
        else:
            W.set(gx, base - 2, zs, M("furnace[facing=south,lit=false]"))
            hopper_tile(W, gx, base - 3, zs, "east")
            cont(W, gx + 1, base - 3, zs, "chest", facing="south")
            hopper_tile(W, gx - 1, base - 2, zs, "east")
            cont(W, gx - 1, base - 1, zs, "chest", {0: ("minecraft:coal", 64)}, facing="south")
            FARM[key]["furnace"] = (gx, base - 2, zs); FARM[key]["out_chest"] = (gx + 1, base - 3, zs)
        note = [kind.upper(), "lava above gap,", "water beside; mine", "from south, hopper"]
    C.sign(W, x0 + 2, Y, z0 + (24 if door == "south" else 3), note, rot=0)


def bay_tree(b, x0, z0, Y, door, key):
    W = b.W
    for i in range(5):
        for j in range(2):
            x, z = x0 + 6 + 8 * i, z0 + 6 + 12 * j
            W.fill(x - 2, Y, z - 2, x + 2, Y, z + 2, M("dirt"))
            W.set(x, Y + 1, z, M("oak_sapling[stage=0]"))
            lamp_post(W, x + 2, Y + 1, z + 2)
    C.sign(W, x0 + 2, Y, z0 + (24 if door == "south" else 3), ["WOOD", "10 oak plots, 12 high", "bay (small trees)", "chop by hand"], rot=0)


def bay_pen(b, x0, z0, Y, door, animal, key):
    W = b.W
    W.fill(x0 + 4, Y - 1, z0 + 3, x0 + 24, Y - 1, z0 + 20, M("grass_block[snowy=false]"))
    for x in range(x0 + 4, x0 + 25):
        for z in (z0 + 3, z0 + 20):
            W.set(x, Y, z, M("oak_fence"))
    for z in range(z0 + 3, z0 + 21):
        for x in (x0 + 4, x0 + 24):
            W.set(x, Y, z, M("oak_fence"))
    W.fill(x0 + 8, Y, z0 + 8, x0 + 11, Y, z0 + 9, M("hay_block[axis=x]"))
    lamp_post(W, x0 + 6, Y, z0 + 5)
    hopper_tile(W, x0 + 14, Y - 0, z0 + 12, "south") if False else None
    C.sign(W, x0 + 2, Y, z0 + (24 if door == "south" else 3), [animal.upper(), "fenced pen on grass", "MOBS: spawn eggs", "not placed here"], rot=0)


def bay_remote(b, x0, z0, Y, door, name, why, where, key):
    W = b.W
    W.fill(x0 + 6, Y, z0 + 6, x0 + 14, Y, z0 + 12, BC)
    W.fill(x0 + 6, Y + 1, z0 + 6, x0 + 14, Y + 1, z0 + 6, PBB)
    cont(W, x0 + 10, Y + 1, z0 + 9, "chest", facing="south")
    hopper_tile(W, x0 + 10, Y, z0 + 9, "down") if False else None
    C.sign(W, x0 + 8, Y + 1, z0 + 8, [name.upper(), "REMOTE SITE", "not built here", "not functional here"], rot=0)
    C.sign(W, x0 + 2, Y, z0 + (24 if door == "south" else 3), [name.upper(), why[:15], where[:15], "delivery chest"], rot=0)
    FARM[key] = dict(remote=True, why=why, where=where)


def bay_misc(b, x0, z0, Y, door, kind, key):
    W = b.W
    zs = z0 + 8
    if kind == "moss":
        W.fill(x0 + 5, Y, zs, x0 + 24, Y, zs + 10, M("moss_block"))
        for x in range(x0 + 6, x0 + 24, 4):
            W.set(x, Y + 1, zs + 2, M("azalea[waterlogged=false]")) if False else W.set(x, Y + 1, zs + 2, M("moss_carpet"))
        cont(W, x0 + 26, Y, zs + 4, "dispenser", {0: ("minecraft:bone_meal", 64)}, facing="west")
        W.set(x0 + 26, Y + 1, zs + 4, "minecraft:stone_button[face=floor,facing=east,powered=false]")
        W.set(x0 + 25, Y, zs + 4, M("moss_block"))
        note = ["MOSS", "moss bed + bone-meal", "dispenser (manual)", "not tested"]
    elif kind == "honey":
        for i in range(4):
            W.set(x0 + 8 + 4 * i, Y, zs, M("campfire[facing=south,lit=false,signal_fire=false,waterlogged=false]"))
            W.set(x0 + 8 + 4 * i, Y + 1, zs, M("bee_nest[facing=south,honey_level=0]"))
        cont(W, x0 + 30, Y, zs, "dispenser", {0: ("minecraft:glass_bottle", 16)}, facing="west")
        note = ["HONEY", "hives on campfires", "BEES NOT PLACED", "entities: describe"]
    elif kind == "kelp":
        W.fill(x0 + 5, Y, zs, x0 + 16, Y + 6, zs + 8, GLASS)
        W.fill(x0 + 6, Y, zs + 1, x0 + 15, Y + 6, zs + 7, M("water"))
        W.fill(x0 + 6, Y, zs + 1, x0 + 15, Y, zs + 7, M("sand"))
        W.fill(x0 + 6, Y + 1, zs + 1, x0 + 15, Y + 6, zs + 7, M("water"))
        W.fill(x0 + 5, Y + 7, zs, x0 + 16, Y + 7, zs + 8, GLASS)
        for x in range(x0 + 7, x0 + 15, 2):
            W.set(x, Y + 1, zs + 3, M("kelp[age=0]"))
        note = ["KELP", "sealed glass tank", "growth only: manual", "harvest by hand"]
    elif kind == "paper":
        W.fill(x0 + 6, Y, zs, x0 + 14, Y, zs + 6, PBB)
        hopper_tile(W, x0 + 10, Y + 2, zs + 3, "down", None)
        W.set(x0 + 10, Y + 3, zs + 3, M("chest[facing=south,type=single,waterlogged=false]"))
        W.set(x0 + 10, Y + 1, zs + 3, "minecraft:crafter[crafting=false,orientation=up_north,triggered=false]")
        W.tile(x0 + 10, Y + 1, zs + 3, {"id": M("crafter"), "disabled_slots": IntArray([3, 4, 5, 6, 7, 8])})
        note = ["PAPER", "crafter: 3 cane->paper", "see B3 for tested", "module"]
    C.sign(W, x0 + 2, Y, z0 + (24 if door == "south" else 3), note, rot=0)
    FARM[key] = dict(kind=kind)


FARM_MAP = [
    ("wheat", "crop"), ("carrots", "crop"), ("potatoes", "crop"), ("beetroot", "crop"),
    ("pumpkins", "stem"), ("melons", "stem"), ("sugar cane", "cane"), ("bamboo", "cane"),
    ("cobblestone", "gen"), ("stone", "gen"), ("basalt", "gen"), ("wood", "tree"),
    ("moss", "misc"), ("iron", "remote"), ("gold", "remote"), ("wool", "pen"),
    ("leather", "pen"), ("experience", "remote"), ("paper", "misc"), ("gunpowder", "remote"),
    ("honey", "misc"), ("slime", "remote"), ("kelp", "misc"), ("cactus", "cane"),
]
REMOTE = {"iron": ("iron golem: spawn rules", "village/Overworld"), "gold": ("zombified piglins: Nether", "Nether gold biome"), "experience": ("hostile mob grinder: dark+mob cap", "dark tower remote"),
          "gunpowder": ("creepers spawn in dark", "dark remote site"), "slime": ("slime chunks / swamp", "swamp or slime chunk")}


def F2(b, Y, k):
    W = b.W
    ZR = (44, 79, 111, 146, 178, 213)
    XC = (50, 105, 160, 215)
    for r, z0 in enumerate(ZR):
        for c, x0 in enumerate(XC):
            name, typ = FARM_MAP[r * 4 + c]
            door = "south" if r % 2 == 0 else "north"
            key = name.replace(" ", "_")
            room(W, x0, Y, z0, 50, 28, 12, wall_m=WC, door=door, door_w=5)
            for lx in range(x0 + 4, x0 + 48, 8):
                for lz in range(z0 + 4, z0 + 26, 8):
                    W.set(lx, Y + 11, lz, M("sea_lantern"))
            xc = x0 + 25
            dz_ = z0 + 28 if door == "south" else z0 - 1
            W.fill(xc - 2, Y + 3, dz_, xc + 2, Y + 3, dz_, AIR)
            if door == "south":
                C.sign(W, xc, Y + 4, z0 + 29, ["FARM: " + name.upper(), typ, "", ""], wall="south")
                b.sites["farm " + name] = (xc, Y, z0 + 27)
            else:
                C.sign(W, xc, Y + 4, z0 - 2, ["FARM: " + name.upper(), typ, "", ""], wall="north")
                b.sites["farm " + name] = (xc, Y, z0)
            if typ == "crop":
                bay_crop(b, x0, z0, Y, door, key if key in CROPS else key, key)
            elif typ == "stem":
                bay_stem(b, x0, z0, Y, door, "pumpkin" if name == "pumpkins" else "melon", key)
            elif typ == "cane":
                bay_cane(b, x0, z0, Y, door, {"sugar cane": "sugar_cane", "bamboo": "bamboo", "cactus": "cactus"}[name], key)
            elif typ == "gen":
                bay_gen(b, x0, z0, Y, door, name, key)
            elif typ == "tree":
                bay_tree(b, x0, z0, Y, door, key)
            elif typ == "pen":
                bay_pen(b, x0, z0, Y, door, "sheep (wool)" if name == "wool" else "cows (leather)", key)
            elif typ == "remote":
                bay_remote(b, x0, z0, Y, door, name, *REMOTE[name], key)
            else:
                bay_misc(b, x0, z0, Y, door, key if key in ("moss", "honey", "kelp", "paper") else name, key)
    # west aisle and corridor ends are open; floor sign
    b.sites["F2"] = (160, Y, 264)


# ------------------------------------------------------------------------------------------------ B1 machine controls
CT = {}


def B1(b, Y, k):
    """master shutdown + per-machine isolation switches (torch logic): RUN_k = NOT( NOT master OR NOT iso_k ).  lever ON = run.  Status lamps: RUN lamp per machine, SHUTDOWN lamp at the bus end"""
    W = b.W
    room(W, 52, Y, 52, 110, 24, 8, wall_m=WC, door="south", door_w=5)
    doorway_sign(b, 52, Y, 52, 110, 24, "south", ["B1 MACHINE CONTROLS", "master + isolation", "", ""])
    b.sites["B1 control hall"] = (107, Y, 75)
    z0 = 58
    names = ["sorter", "furnace bank", "crafter", "rail depot", "farm pumps", "lighting", "hangar cranes", "backup bus"]
    xs = 56
    W.set(xs, Y, z0 + 1, PBB)                                                       # KM
    W.set(xs, Y, z0 + 2, "minecraft:lever[face=wall,facing=south,powered=true]")    # master lever (on)
    W.set(xs, Y, z0, "minecraft:redstone_wall_torch[facing=north,lit=false]")
    xk = [64 + 6 * i for i in range(8)]
    bus = set(); reps = {69, 81, 93, 105}
    for x in range(xs + 1, xk[-1] + 2):
        if x in reps:
            W.set(x, Y, z0, "minecraft:repeater[delay=1,facing=west,locked=false,powered=false]")
        else:
            bus.add((x, Y, z0))
    W.set(xk[-1] + 2, Y, z0, "minecraft:redstone_lamp[lit=false]")
    wire(W, bus, {}, extra={(xs + 1, Y, z0): ("west",)})
    CT.update(master=(xs, Y, z0 + 2), master_torch=(xs, Y, z0), bus_end_lamp=(xk[-1] + 2, Y, z0), iso=[], lamps=[], blocks=[], run_torch=[])
    for i, x in enumerate(xk):
        W.set(x, Y, z0 + 1, "minecraft:repeater[delay=1,facing=north,locked=false,powered=false]")
        W.set(x, Y, z0 + 2, PBB)                                                    # B_k
        W.set(x + 3, Y, z0 + 2, PBB)                                                # KI
        W.set(x + 3, Y, z0 + 3, "minecraft:lever[face=wall,facing=south,powered=true]")
        W.set(x + 2, Y, z0 + 2, "minecraft:redstone_wall_torch[facing=west,lit=false]")
        wire(W, {(x + 1, Y, z0 + 2)}, {}, extra={(x + 1, Y, z0 + 2): ("east",)})
        W.set(x, Y, z0 + 3, "minecraft:redstone_wall_torch[facing=south,lit=true]")
        run = {(x, Y, z0 + 4), (x, Y, z0 + 5), (x, Y, z0 + 6)}
        wire(W, run, {(x, Y, z0 + 4): 15, (x, Y, z0 + 5): 14, (x, Y, z0 + 6): 13}, extra={(x, Y, z0 + 4): ("north",)})
        W.set(x, Y, z0 + 7, "minecraft:redstone_lamp[lit=true]")
        C.sign(W, x, Y + 1, z0 + 9, [names[i].upper(), "lever ON = run", "lamp = RUN", ""], rot=0)
        CT["iso"].append((x + 3, Y, z0 + 3)); CT["lamps"].append((x, Y, z0 + 7)); CT["blocks"].append((x, Y, z0 + 2)); CT["run_torch"].append((x, Y, z0 + 3))
    C.sign(W, xs, Y + 1, z0 + 4, ["MASTER SHUTDOWN", "lever OFF = stop all", "SD lamp at bus end", ""], rot=4)
    b.sites["B1 master lever"] = (xs, Y, z0 + 3)
    # relay and service rooms
    rm(b, 52, Y, 90, 40, 20, "relay and wiring room", door="south", h=7, kind="workshop")
    rm(b, 100, Y, 90, 40, 20, "controls library", door="south", h=7, kind="office")
    b.sites["B1"] = (160, Y, 264)


# ------------------------------------------------------------------------------------------------ B2 materials storage with hopper sorter core
SO = {}


def B2(b, Y, k):
    """small real sorter core: input chest -> hopper line -> 3 filter channels (filter hopper below the line, comparator + threshold dust + repeaters, torch-locked collector hopper, chest)
    -> overflow chest at the end.  Plus bulk storage aisles of chests/barrels (empty)."""
    W = b.W
    xs, zs = 60, 100
    room(W, 52, Y, 90, 90, 30, 9, wall_m=WC, door="south", door_w=5)
    doorway_sign(b, 52, Y, 90, 90, 30, "south", ["B2 MATERIAL STORAGE", "sorter core + bulk", "", ""])
    b.sites["B2 sorter hall"] = (97, Y, 118)
    filters = ["minecraft:cobblestone", "minecraft:oak_log", "minecraft:iron_ingot"]
    cx0 = [xs + 6 + 8 * i for i in range(3)]
    xend = cx0[-1] + 8
    W.fill(xs - 1, Y, zs - 1, xend + 1, Y, zs + 4, PBB)
    for x in range(xs - 1, xend + 1):
        hopper_tile(W, x, Y + 3, zs, "east")
    cont(W, xs - 1, Y + 4, zs, "chest", facing="south")
    cont(W, xend + 1, Y + 3, zs, "chest", facing="west")
    SO.update(input=(xs - 1, Y + 4, zs), overflow=(xend + 1, Y + 3, zs), ch=[], filters=filters)
    for xc, flt in zip(cx0, filters):
        hopper_tile(W, xc, Y + 2, zs, "west", {0: (flt, 1), 1: ("minecraft:stick", 6), 2: ("minecraft:stick", 5), 3: ("minecraft:stick", 5), 4: ("minecraft:stick", 5)})
        W.set(xc - 1, Y + 2, zs, PBB)
        hopper_tile(W, xc, Y + 1, zs, "down"); W.set(xc, Y + 1, zs, "minecraft:hopper[enabled=false,facing=down]")
        cont(W, xc, Y, zs, "chest", facing="south")
        W.set(xc + 1, Y + 2, zs, "minecraft:comparator[facing=west,mode=compare,powered=false]")
        W.set(xc + 2, Y + 1, zs, PBB)
        wire(W, {(xc + 2, Y + 2, zs)}, {(xc + 2, Y + 2, zs): 1}, extra={(xc + 2, Y + 2, zs): ("west",)})
        W.set(xc + 3, Y, zs, PBB); W.set(xc + 3, Y, zs + 1, PBB); W.set(xc + 3, Y, zs + 2, PBB); W.set(xc + 2, Y, zs + 2, PBB); W.set(xc + 1, Y, zs + 2, PBB)
        wire(W, {(xc + 3, Y + 1, zs), (xc + 2, Y + 2, zs)}, {(xc + 2, Y + 2, zs): 1}, extra={(xc + 3, Y + 1, zs): ("south",), (xc + 2, Y + 2, zs): ("west",)})
        W.set(xc + 3, Y + 1, zs + 1, "minecraft:repeater[delay=1,facing=north,locked=false,powered=false]")
        wire(W, {(xc + 3, Y + 1, zs + 2), (xc + 2, Y + 1, zs + 2)}, {}, extra={(xc + 3, Y + 1, zs + 2): ("north",), (xc + 2, Y + 1, zs + 2): ("west",)})
        W.set(xc + 1, Y + 1, zs + 2, "minecraft:repeater[delay=1,facing=east,locked=false,powered=false]")
        W.set(xc, Y + 1, zs + 2, PBB)                                                # B
        W.set(xc, Y + 1, zs + 1, "minecraft:redstone_wall_torch[facing=north,lit=true]")
        SO["ch"].append(dict(x=xc, F=(xc, Y + 2, zs), G=(xc, Y + 1, zs), chest=(xc, Y, zs), cmp=(xc + 1, Y + 2, zs), filter=flt))
        C.sign(W, xc, Y + 4, zs + 2, [flt.split(":")[1].upper()[:15], "filter channel", "", ""], rot=0) if False else None
        C.sign(W, xc, Y, zs + 4, [flt.split(":")[1].upper()[:15], "filter channel", "", ""], rot=0)
    C.sign(W, xs - 1, Y, zs + 3, ["INPUT CHEST", "above the hopper", "overflow at east end", ""], rot=0)
    # bulk storage aisles
    for z in range(130, 250, 12):
        for x in range(60, 230, 3):
            for yy in (Y, Y + 1, Y + 2):
                W.set(x, yy, z, M("barrel[facing=up,open=false]") if (x // 3 + z // 12) % 2 else M("chest[facing=south,type=single,waterlogged=false]"))
        W.fill(60, Y + 3, z, 228, Y + 3, z, PBB)
    for z in range(130, 250, 12):
        C.sign(W, 56, Y, z + 1, ["BULK ROW", "%d" % ((z - 118) // 12), "", ""], rot=4)
    b.sites["B2 bulk aisle"] = (58, Y, 125)
    b.sites["B2"] = (160, Y, 264)


# ------------------------------------------------------------------------------------------------ B3 production: furnace bank + crafter
PR = {}


def B3(b, Y, k):
    W = b.W
    room(W, 52, Y, 90, 110, 30, 9, wall_m=WC, door="south", door_w=5)
    doorway_sign(b, 52, Y, 90, 110, 30, "south", ["B3 PRODUCTION", "furnace bank + crafter", "", ""])
    b.sites["B3 production hall"] = (107, Y, 118)
    xs, zs = 62, 100
    n = 8
    xe = xs + 2 * n
    W.fill(xs - 3, Y - 1, zs - 1, xe + 2, Y - 1, zs + 4, PBB)
    for x in range(xs - 1, xe + 1):
        hopper_tile(W, x, Y + 3, zs, "east")                                         # ore line
        hopper_tile(W, x, Y + 2, zs + 1, "east")                                     # fuel line
        hopper_tile(W, x, Y, zs, "east")                                              # output line
    cont(W, xs - 1, Y + 4, zs, "chest", facing="south")
    cont(W, xs - 1, Y + 3, zs + 1, "chest", facing="south")
    cont(W, xe, Y + 3, zs, "chest", facing="west"); cont(W, xe, Y + 2, zs + 1, "chest", facing="west"); cont(W, xe, Y, zs, "chest", facing="west")
    W.set(xs - 1, Y + 2, zs + 1, PBB) if False else None
    W.set(xs - 3, Y + 3, zs, PBB); W.set(xs - 4, Y + 3, zs, "minecraft:lever[face=wall,facing=west,powered=false]")
    fur = []
    for i in range(n):
        x = xs + 2 * i
        W.set(x, Y + 1, zs, "minecraft:furnace[facing=south,lit=false]")
        hopper_tile(W, x, Y + 2, zs, "down")
        hopper_tile(W, x, Y + 1, zs + 1, "north")
        fur.append((x, Y + 1, zs))
    PR.update(furnaces=fur, ore_in=(xs - 1, Y + 4, zs), fuel_in=(xs - 1, Y + 3, zs + 1), out=(xe, Y, zs), ore_over=(xe, Y + 3, zs), lever=(xs - 4, Y + 3, zs))
    C.sign(W, xs, Y, zs + 5, ["FURNACE BANK", "8 furnaces, hopper fed", "iso lever west end", "(locks ore line)"], rot=0)
    # crafter module: chest -> hopper -> crafter (3 enabled slots = 3 in a row) -> chest in front; button on the crafter
    cx, cz = 62, 112
    W.set(cx - 1, Y - 1, cz - 1, PBB) if False else None
    W.fill(cx - 2, Y - 1, cz - 2, cx + 3, Y - 1, cz + 2, PBB)
    cont(W, cx, Y + 4, cz, "chest", facing="south")
    hopper_tile(W, cx, Y + 3, cz, "down")
    W.set(cx, Y + 2, cz, "minecraft:crafter[crafting=false,orientation=north_up,triggered=false]")
    W.tile(cx, Y + 2, cz, {"id": M("crafter"), "disabled_slots": IntArray([3, 4, 5, 6, 7, 8])})
    cont(W, cx, Y + 2, cz - 1, "chest", facing="south")
    W.set(cx, Y + 1, cz, PBB); W.set(cx, Y, cz, PBB)
    W.set(cx + 1, Y + 2, cz, "minecraft:stone_button[face=wall,facing=east,powered=false]")
    PR.update(crafter=(cx, Y + 2, cz), crafter_in=(cx, Y + 4, cz), crafter_out=(cx, Y + 2, cz - 1), button=(cx + 1, Y + 2, cz))
    C.sign(W, cx + 2, Y, cz + 1, ["AUTOCRAFTER", "3 sugar cane -> 3 paper", "button on crafter", ""], rot=0)
    # super smelter model: blast furnace line (static)
    for i in range(6):
        W.set(90 + 2 * i, Y, 130, "minecraft:blast_furnace[facing=south,lit=false]")
    C.sign(W, 90, Y, 132, ["BLAST FURNACE ROW", "static, not hopper fed", "", ""], rot=0)
    rm(b, 52, Y, 140, 40, 20, "production office", door="south", h=7, kind="office")
    b.sites["B3 furnace bank"] = (xs, Y, zs + 6)
    b.sites["B3"] = (160, Y, 264)


# ------------------------------------------------------------------------------------------------ B4 railway maintenance depot (transit level)
def B4(b, Y, k):
    W = b.W
    cx = b.cx
    rx, ix = cx - 4, cx + 4
    # hall around the lanes
    room(W, 110, Y, 100, 100, 70, 9, wall_m=WC, door="south", door_w=7, lamp=True)
    doorway_sign(b, 110, Y, 100, 100, 70, "south", ["B4 RAIL DEPOT", "maintenance", "", ""])
    b.sites["B4 depot hall"] = (160, Y, 160)
    for z in range(36, 284):                                                          # through rail lane + ice lane, N-S
        W.set(rx, Y - 1, z, M("redstone_block") if z % 3 == 0 else M("stone_bricks"))
        W.set(rx, Y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]" if z % 3 == 0 else "minecraft:rail[shape=north_south,waterlogged=false]")
        for d in (-1, 0, 1):
            W.set(ix + d, Y - 1, z, M("blue_ice"))
    for x in list(range(36, 150)) + list(range(168, 284)):                          # E-W lanes (dead-end inside; the lead connects the outside)
        W.set(x, Y - 1, cx - 4, M("redstone_block") if x % 3 == 0 else M("stone_bricks"))
        W.set(x, Y, cx - 4, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if x % 3 == 0 else "minecraft:rail[shape=east_west,waterlogged=false]")
        for d in (-1, 0, 1):
            W.set(x, Y - 1, cx + 4 + d, M("blue_ice"))
    for x in (149, 168):
        W.set(x, Y, cx - 4, PBB); W.set(x, Y + 1, cx - 4, PBB)
    # clear the lanes inside the hall of walls (room() walls cross them) - keep the hall door/lanes open
    W.fill(rx, Y, 100, rx, Y + 4, 100, AIR); W.fill(rx, Y, 169, rx, Y + 4, 169, AIR)
    W.fill(rx - 1, Y, 100, rx + 1, Y + 3, 100, AIR); W.fill(rx - 1, Y, 169, rx + 1, Y + 3, 169, AIR)
    W.fill(ix - 1, Y, 100, ix + 1, Y + 3, 100, AIR); W.fill(ix - 1, Y, 169, ix + 1, Y + 3, 169, AIR)
    # platform + servicing bays beside the main rail lane
    W.fill(rx + 2, Y, 110, rx + 2, Y, 160, QZ)
    for z in range(112, 160, 12):
        W.set(rx - 3, Y, z, M("anvil[facing=east]")); W.set(rx - 3, Y, z + 2, M("grindstone[face=floor,facing=east]"))
        cont(W, rx - 4, Y, z + 4, "chest", {0: ("minecraft:minecart", 8), 1: ("minecraft:powered_rail", 32), 2: ("minecraft:rail", 64), 3: ("minecraft:oak_boat", 4)}, facing="east")
    C.sign(W, rx + 2, Y + 1, 108, ["RAIL DEPOT B4", "rail lane x west", "ice-boat lane x east", "transit level y=101"], rot=0)
    rm(b, 52, Y, 180, 50, 30, "track maintenance shop", door="south", h=7, kind="workshop")
    rm(b, 120, Y, 180, 60, 30, "rolling stock store", door="south", h=7, kind="office")
    rm(b, 190, Y, 180, 60, 30, "ice-boat dock office", door="south", h=7, kind="office")
    b.sites["B4 rail lane"] = (rx, Y, 120)
    b.sites["B4 ice lane"] = (ix, Y + 1, 120)
    b.sites["B4"] = (160, Y, 264)


def B5(b, Y, k):
    W = b.W
    rm(b, 52, Y, 90, 70, 40, "backup machinery store", door="south", h=8, kind="none")
    sp = {0: ("minecraft:piston", 64), 1: ("minecraft:sticky_piston", 64), 2: ("minecraft:observer", 64), 3: ("minecraft:hopper", 64), 4: ("minecraft:repeater", 64),
          5: ("minecraft:comparator", 64), 6: ("minecraft:redstone", 64), 7: ("minecraft:redstone_lamp", 64), 8: ("minecraft:crafter", 16), 9: ("minecraft:dispenser", 32)}
    for i, x in enumerate(range(56, 118, 3)):
        cont(W, x, Y, 94, "chest", dict(sp), facing="south")
        cont(W, x, Y, 100, "chest", dict(sp), facing="north") if False else None
    rm(b, 130, Y, 90, 70, 40, "emergency supplies", door="south", h=8, kind="none")
    sup = {0: ("minecraft:iron_ingot", 64), 1: ("minecraft:coal", 64), 2: ("minecraft:cobblestone", 64), 3: ("minecraft:oak_planks", 64), 4: ("minecraft:glass", 64), 5: ("minecraft:torch", 64), 6: ("minecraft:bread", 64)}
    for x in range(134, 196, 3):
        cont(W, x, Y, 94, "chest", dict(sup), facing="south")
    rm(b, 210, Y, 90, 50, 40, "backup control room", door="south", h=8, kind="office", lines=["BACKUP CONTROL", "restart checklist", "", ""])
    C.sign(W, 215, Y + 1, 100, ["RESTART ORDER", "1 master lever OFF", "2 iso levers OFF", "3 master ON, then isolations"], rot=0)
    b.sites["B5"] = (160, Y, 264)


# ------------------------------------------------------------------------------------------------ build
def build(out_dir):
    b = Building(KEY)
    b.terrain(); b.shell(); b.facade()
    above = {1: F1, 2: F2, 3: F3, 4: F4, 5: F5, 6: F6, 7: F7, 8: F8, 9: F9, 10: F10}
    below = {1: B1, 2: B2, 3: B3, 4: B4, 5: B5}
    b.floors(above, below)
    b.transit_stubs()
    path = b.save(out_dir)
    coords = dict(HD=HD, LC=LC, KIT=KIT, FARM=FARM, CT=CT, SO=SO, PR=PR, origin=[b.ox, b.oz])
    json.dump(coords, open(os.path.join(out_dir, "wildcards_coords.json"), "w"), default=list, indent=1)
    return path


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "/tmp/vg_wildcards")
