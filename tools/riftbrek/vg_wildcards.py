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
from .nbt import Byte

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
    if items:
        W.tile(x, y, z, {"id": M("hopper"), "Items": [{"Slot": Byte(s), "id": it, "count": c} for s, (it, c) in items.items()]})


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
            W.fill(x, Y + 8, z, x, Y + 9, z, M("chain[axis=y,waterlogged=false]"))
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
    for z in range(56, 250, 24):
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
    for z in range(56, 250, 24):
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
    rm(b, 90, Y, 114, 130, 14, "flying-machine gallery", door="south", h=7, kind="none")
    for x in range(95, 215, 6):
        W.set(x, Y, 120, stairs("quartz", "north")); W.set(x, Y, 124, stairs("quartz", "north"))
    # control room + gate into the bay (west end)
    rm(b, 52, Y, 114, 24, 14, "flying-machine control room", door="south", h=7, kind="office")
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
        W.fill(sx + 10, roofy, sz + dz, sx + 15, roofy, sz + dz, AIR)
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
