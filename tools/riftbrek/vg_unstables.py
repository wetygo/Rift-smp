"""RIFTBREK VANGUARD - THE UNSTABLES (U.N.S.T.A.B.L.E.S.): 224 x 224 footprint, F1-F10 above ground, B1-B5 below.  Canvas 288 x 384 x 288.
usage: PYTHONPATH=tools python3 -m riftbrek.vg_unstables <outdir>
Local frame: world = local - 64 in y; F1 stands on y 141, Fk on 141 + 13 (k-1); Bk on 141 - 10 k (B4 = 101 = shared transit level).
Real mechanics (status in docs/vanguard/buildings/unstables.md): hidden 2x2 sticky-piston door, redstone-lamp lighting circuit, 3 redstone logic puzzles (iron doors),
3 lab mechanisms, mechanics demos (signal decay, piston push limit, quasi-connectivity), dispenser kit pads (F5, B3), hopper-filter item sorter (B2), rail + ice terminal (B4).
The 32 creator rooms are generic playful redstone/tech decor 'inspired by <name>'s public work' - not canonical gear or builds.
The hidden door, lighting circuit and sorter reuse standard vanilla techniques already built by sibling workers (vg_wildcards / vg_archivist) - generic, not any creator's design."""
import os, sys, json
import numpy as np
from . import vg_common as V
from .vg_common import Building, room, bed, door_block, WHITE, PURPLE, BLACK, LAMP
from . import build_common as C
from .nbt import Byte
from . import vg_archivist as AR

KEY = "unstables"
M = lambda n: "minecraft:" + n
QZ, SQ, PBB, BRK = M("quartz_block"), M("smooth_quartz"), M("polished_blackstone_bricks"), M("polished_blackstone")
AIR = 0
FH = V.FH
CREATORS = ["ParrotX2", "SpokeIsHere", "Wemmbu", "FlameFrags", "Wifies", "TheobaldTheBird", "ManePear", "JumperWho", "Kenadian", "Horace Altman", "ClownPierce",
            "Boosfer", "Ashswagg", "Eggchan", "Jaden_MAN", "RainaDrop", "MinuteTech", "PrinceZam", "FerreMC", "LettuceK", "JamatoP", "Mapicc", "Lomedy", "Derapchu",
            "Deputy Ace", "Marlowww", "Fantst", "Dol9hin", "Rekrap2", "Reddoons", "4CVIT", "Leow0ok"]
ACC = ["purple", "magenta", "pink", "gray", "light_gray", "white", "black"]
INFO = {}          # coordinates for the doc / live tests


# ---------------------------------------------------------------------------------------------------------------- helpers
def conc(c):
    return M(c + "_concrete")


def sg(W, x, y, z, lines, wall=None, rot=0):
    C.sign(W, x, y, z, lines, wall=wall, rot=rot)


def cont(W, x, y, z, kind, items=None, facing=None):
    if kind == "chest":
        W.set(x, y, z, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % (facing or "south"))
    elif kind == "barrel":
        W.set(x, y, z, "minecraft:barrel[facing=up,open=false]")
    elif kind in ("dispenser", "dropper"):
        W.set(x, y, z, "minecraft:%s[facing=%s,triggered=false]" % (kind, facing or "south"))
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


def lever(W, x, y, z, face, facing):
    W.set(x, y, z, "minecraft:lever[face=%s,facing=%s,powered=false]" % (face, facing))


def rm(b, x, y, z, w, d, name, door="south", h=7, wall=WHITE, lines=None, door_w=3, site=True):
    """room (V.room: walls, ceiling, ceiling lamps, doorway) + doorway sign + site just inside the door"""
    W = b.W
    room(W, x, y, z, w, d, h, wall_m=wall, door=door, door_w=door_w)
    xc, zc = x + w // 2, z + d // 2
    ln = lines or [name[:15], "", "", ""]
    if door == "south":
        sg(W, xc + 3, y + 1, z + d + 1, ln, wall="south"); st = (xc, y, z + d - 1)
    elif door == "north":
        sg(W, xc + 3, y + 1, z - 2, ln, wall="north"); st = (xc, y, z)
    elif door == "east":
        sg(W, x + w + 1, y + 1, zc + 3, ln, wall="east"); st = (x + w - 1, y, zc)
    else:
        sg(W, x - 2, y + 1, zc + 3, ln, wall="west"); st = (x, y, zc)
    if site:
        b.sites[name] = st
    return st


def hopper(W, x, y, z, facing="down"):
    W.set(x, y, z, "minecraft:hopper[facing=%s,enabled=true]" % facing)


# ---------------------------------------------------------------------------------------------------------------- creator rooms
class Fr:
    """room-local frame: u = along the width (0..w-1), v = depth from the BACK wall (0) to the door wall (d-1); door on 's' or 'n'"""
    def __init__(s, W, x, z, w, d, y, door):
        s.W, s.x, s.z, s.w, s.d, s.y, s.door = W, x, z, w, d, y, door
        s.front = "south" if door == "s" else "north"
        s.back = "north" if door == "s" else "south"

    def xz(s, u, v):
        return (s.x + u, s.z + v) if s.door == "s" else (s.x + u, s.z + s.d - 1 - v)

    def put(s, u, v, dy, blk):
        x, z = s.xz(u, v); s.W.set(x, s.y + dy, z, blk)

    def fill(s, u0, v0, u1, v1, dy0, dy1, blk):
        x0, z0 = s.xz(u0, v0); x1, z1 = s.xz(u1, v1); s.W.fill(x0, s.y + dy0, z0, x1, s.y + dy1, z1, blk)

    def tile(s, u, v, dy, data):
        x, z = s.xz(u, v); s.W.tile(x, s.y + dy, z, data)


def th_circuit(f, u0, w, acc):                 # lever -> dust -> repeater -> dust -> lamp, on a black board
    f.fill(u0 + 1, 3, u0 + w - 2, 9, -1, -1, conc("black"))
    u = u0 + 3
    f.put(u, 6, 0, "minecraft:lever[face=floor,facing=east,powered=false]")
    cells = []
    for i in range(1, 6):
        cells.append(f.xz(u + i, 6))
    f.put(u + 6, 6, 0, "minecraft:repeater[delay=1,facing=%s,locked=false,powered=false]" % ("west"))
    for i in range(7, 11):
        cells.append(f.xz(u + i, 6))
    f.put(u + 11, 6, 0, "minecraft:redstone_lamp[lit=false]")
    wire(f.W, {(x, f.y, z) for (x, z) in cells}, extra={(f.xz(u + 1, 6)[0], f.y, f.xz(u + 1, 6)[1]): ("west",)})


def th_pistons(f, u0, w, acc):
    for i in range(6):
        f.put(u0 + 3 + i * 3, 4, 0, "minecraft:sticky_piston[extended=false,facing=up]")
        f.put(u0 + 3 + i * 3, 4, 1, M("slime_block"))
        f.put(u0 + 4 + i * 3, 4, 0, "minecraft:observer[facing=east,powered=false]")
    f.fill(u0 + 2, 3, u0 + 21, 5, -1, -1, conc(acc))


def th_farm(f, u0, w, acc):
    f.fill(u0 + 3, 3, u0 + 12, 7, -1, -1, M("polished_blackstone_bricks"))
    for u in range(u0 + 4, u0 + 12):
        f.put(u, 4, 0, "minecraft:farmland[moisture=7]"); f.put(u, 4, 1, "minecraft:wheat[age=7]")
        f.put(u, 5, 0, "minecraft:water[level=0]")
        f.put(u, 6, 0, "minecraft:farmland[moisture=7]"); f.put(u, 6, 1, "minecraft:carrots[age=7]")
    f.fill(u0 + 3, 4, u0 + 3, 6, 0, 0, M("polished_blackstone_bricks")); f.fill(u0 + 12, 4, u0 + 12, 6, 0, 0, M("polished_blackstone_bricks"))


def th_music(f, u0, w, acc):
    for i in range(8):
        f.put(u0 + 3 + i, 3, -1, M(["stone", "oak_planks", "gold_block", "bone_block", "glass", "hay_block", "clay", "iron_block"][i]))
        f.put(u0 + 3 + i, 3, 0, "minecraft:note_block[instrument=harp,note=%d,powered=false]" % (i * 3))
    f.put(u0 + 13, 3, 0, "minecraft:jukebox[has_record=false]")


def th_lamps(f, u0, w, acc):                   # lamp board: each lamp has its own lever on its face (lever powers the lamp block)
    f.fill(u0 + 3, 3, u0 + 10, 3, 0, 3, conc("black"))
    for i in range(6):
        f.put(u0 + 4 + i, 3, 1, "minecraft:redstone_lamp[lit=false]")
        f.put(u0 + 4 + i, 4, 1, "minecraft:lever[face=wall,facing=%s,powered=false]" % f.front)


def th_storage(f, u0, w, acc):
    for i in range(8):
        f.put(u0 + 3 + i, 1, 0, "minecraft:barrel[facing=up,open=false]")
        f.put(u0 + 3 + i, 1, 1, "minecraft:hopper[facing=down,enabled=true]") if False else None
        f.put(u0 + 3 + i, 2, 0, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % f.front)


def th_rail(f, u0, w, acc):
    x1, x2, v1, v2 = u0 + 3, u0 + 14, 3, 9
    rail = lambda sh: "minecraft:rail[shape=%s,waterlogged=false]" % sh
    d = f.door == "s"
    for u in range(x1 + 1, x2):
        f.put(u, v1, 0, rail("east_west")); f.put(u, v2, 0, rail("east_west"))
    for v in range(v1 + 1, v2):
        f.put(x1, v, 0, rail("north_south")); f.put(x2, v, 0, rail("north_south"))
    sh = ("south_east", "south_west", "north_east", "north_west") if d else ("north_east", "north_west", "south_east", "south_west")
    f.put(x1, v1, 0, rail(sh[0])); f.put(x2, v1, 0, rail(sh[1])); f.put(x1, v2, 0, rail(sh[2])); f.put(x2, v2, 0, rail(sh[3]))


def th_brew(f, u0, w, acc):
    for i in range(5):
        f.put(u0 + 3 + i * 2, 3, 0, "minecraft:brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]")
        f.put(u0 + 3 + i * 2, 3, -1, M("quartz_block"))
    for i in range(3):
        f.put(u0 + 15 + i, 3, 0, M("cauldron"))


def th_smith(f, u0, w, acc):
    blks = ["smithing_table", "grindstone[face=floor,facing=%s]" % f.front, "loom[facing=%s]" % f.front, "cartography_table", "fletching_table", "stonecutter[facing=%s]" % f.front,
            "blast_furnace[facing=%s,lit=false]" % f.front, "smoker[facing=%s,lit=false]" % f.front]
    for i, bl in enumerate(blks):
        f.put(u0 + 3 + i, 1, 0, M(bl))


def th_lib(f, u0, w, acc):
    for u in range(u0 + 3, u0 + 15):
        f.fill(u, 1, u, 1, 0, 2, M("bookshelf"))
    f.put(u0 + 8, 4, 0, "minecraft:enchanting_table")
    f.put(u0 + 8, 5, 0, "minecraft:lectern[facing=%s,has_book=false,powered=false]" % f.front)


def th_dispense(f, u0, w, acc):
    for i in range(6):
        f.put(u0 + 3 + i * 2, 1, 0, "minecraft:dispenser[facing=%s,triggered=false]" % f.front)
        f.put(u0 + 3 + i * 2, 8, 0, M("target"))


THEMES = [th_circuit, th_pistons, th_farm, th_music, th_lamps, th_storage, th_rail, th_brew, th_smith, th_lib, th_dispense]


def creator_room(b, idx, x, z, w, d, y, door, subs=1, name=None):
    """a real furnished room: walls/ceiling/lamps, doorway + sign, floor pattern, theme(s), bed, desk, chest, banner, lamp"""
    W = b.W
    name = name or CREATORS[idx]
    h = 7
    dd = {"s": "south", "n": "north"}[door]
    st = rm(b, x, y, z, w, d, "room " + name, door=dd, h=h,
            lines=[name[:15], "creator-themed room", "inspired by public", "work; not canon"])
    f = Fr(W, x, z, w, d, y, door)
    acc = ACC[idx % len(ACC)]
    # floor pattern: border ring in the accent colour, white aisle from the door to the middle
    f.fill(0, 0, w - 1, d - 1, -1, -1, conc("black"))
    f.fill(1, 1, w - 2, d - 2, -1, -1, conc("white") if idx % 2 else conc("purple"))
    f.fill(2, 2, w - 3, d - 3, -1, -1, conc(acc))
    f.fill(w // 2 - 1, d // 2, w // 2 + 1, d - 1, -1, -1, conc("white"))
    per = w // subs
    for s in range(subs):
        THEMES[(idx + s * 3) % len(THEMES)](f, s * per, per, ACC[(idx + s) % len(ACC)])
    # standard furniture
    f.put(1, 0, 0, "minecraft:white_bed[facing=%s,occupied=false,part=foot]" % f.front) if False else None
    c = ACC[idx % 7] if ACC[idx % 7] not in ("black",) else "gray"
    if door == "s":
        f.put(1, 1, 0, "minecraft:%s_bed[facing=south,occupied=false,part=foot]" % "purple"); f.put(1, 2, 0, "minecraft:purple_bed[facing=south,occupied=false,part=head]")
    else:
        f.put(1, 1, 0, "minecraft:purple_bed[facing=north,occupied=false,part=foot]"); f.put(1, 2, 0, "minecraft:purple_bed[facing=north,occupied=false,part=head]")
    f.put(w - 2, 1, 0, M("crafting_table")); f.put(w - 2, 2, 0, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % f.front)
    f.put(w - 2, 3, 0, "minecraft:lectern[facing=%s,has_book=false,powered=false]" % f.front)
    f.put(w - 3, 0, 1, "minecraft:purple_banner[rotation=0]") if False else None
    f.put(w // 2, 0, 0, M("amethyst_block")); f.put(w // 2, 0, 1, M("amethyst_cluster[facing=up,waterlogged=false]")) if False else None
    for u in (w // 2 - 4, w // 2 + 4):
        f.put(u, 0, 0, M("end_rod[facing=up]"))
        f.put(u, 0, -1, M("purple_stained_glass")) if False else None
    b.sites["creator room " + name] = st
    b.doors.append(st)
    INFO.setdefault("rooms", {})[name] = dict(x=x, z=z, w=w, d=d, floor=y, theme=THEMES[idx % len(THEMES)].__name__)


# ---------------------------------------------------------------------------------------------------------------- machines
def hidden_door(b, y, a=120, Z=139):
    """hidden 2x2 sticky-piston door (standard flush-door technique, same as vg_wildcards): hall wall plane Z, closet north.  Closed = powered (pistons extended); a hidden lever in a bookshelf
    hole flips a torch inverter: lever ON -> pistons retract -> door blocks pulled back -> OPEN.  Shipped closed."""
    W = b.W
    Y = y
    room(W, a - 8, Y, Z - 11, 21, 11, 6, wall_m=WHITE, door=None, lamp=True)
    W.fill(a - 9, Y, Z, a + 13, Y + 5, Z, WHITE)
    for ax in (a, a - 14, a - 28):
        W.fill(ax, Y, Z + 1, ax + 1, Y + 1, Z + 1, AIR)
    for ax in (a - 14, a - 28):
        W.set(ax, Y, Z + 1, M("amethyst_cluster[facing=up,waterlogged=false]")); W.set(ax + 1, Y + 1, Z + 1, M("lantern[hanging=false]"))
    pl, pr = a - 2, a + 3
    for px, face in ((pl, "east"), (pr, "west")):
        for yy in (Y, Y + 1):
            W.set(px, yy, Z, "minecraft:sticky_piston[extended=true,facing=%s]" % face)
    for yy in (Y, Y + 1):
        W.set(a - 1, yy, Z, "minecraft:piston_head[facing=east,short=false,type=sticky]")
        W.set(a + 2, yy, Z, "minecraft:piston_head[facing=west,short=false,type=sticky]")
        W.set(a, yy, Z, WHITE); W.set(a + 1, yy, Z, WHITE)
    cells, pw = set(), {}
    for px in (pl, pr):
        W.set(px, Y, Z - 1, M("stone_bricks")); cells |= {(px, Y + 1, Z - 1)}
    kx = a + 6
    cells |= {(x, Y, Z - 2) for x in range(pl, kx + 1)}
    for c in cells:
        pw[c] = 15
    W.set(kx, Y, Z, M("stone_bricks"))
    W.set(kx, Y, Z - 1, "minecraft:redstone_wall_torch[facing=north,lit=true]")
    wire(W, cells, pw, extra={(kx, Y, Z - 2): ("south",)})
    W.fill(kx - 5, Y, Z + 2, kx + 5, Y + 4, Z + 2, M("bookshelf"))
    W.fill(kx - 5, Y + 1, Z + 1, kx + 5, Y + 4, Z + 1, M("bookshelf"))
    for xx in list(range(kx - 5, kx)) + list(range(kx + 1, kx + 6)):
        W.set(xx, Y, Z + 1, M("bookshelf"))
    W.set(kx, Y, Z + 2, AIR)
    W.set(kx, Y, Z + 1, "minecraft:lever[face=wall,facing=south,powered=false]")
    INFO["door"] = dict(a=a, Z=Z, y=Y, lever=(kx, Y, Z + 1), door_cells=[(a, Y, Z), (a + 1, Y, Z), (a, Y + 1, Z), (a + 1, Y + 1, Z)],
                        pistons=[(pl, Y, Z), (pl, Y + 1, Z), (pr, Y, Z), (pr, Y + 1, Z)], closet=(a + 2, Y, Z - 6), torch=(kx, Y, Z - 1))
    b.sites["hidden door alcove (hall side)"] = (a, Y, Z + 3)
    for i, xx in enumerate(range(a - 6, a + 12, 3)):
        W.set(xx, Y, Z - 10, M(["smithing_table", "anvil[facing=east]", "grindstone[face=floor,facing=east]", "crafting_table", "barrel[facing=up,open=false]", "fletching_table"][i % 6]))
    sg(W, a + 2, Y + 3, Z - 10, ["FOUNDERS' CLOSET", "hidden room", "", ""], wall="south") if False else None


def lighting_circuit(b, y, x0=104, x1=128, z=198):
    """lever -> dust on top of a row of redstone lamps flush in the hall's south wall (z) with a repeater in the middle.  Shipped OFF."""
    W = b.W
    cells = set()
    for x in range(x0, x1 + 1):
        W.set(x, y + 2, z, "minecraft:redstone_lamp[lit=false]")
        if x == (x0 + x1) // 2:
            W.set(x, y + 3, z, "minecraft:repeater[delay=1,facing=west,locked=false,powered=false]")
        else:
            cells.add((x, y + 3, z))
    W.fill(x0 - 1, y, z, x0 - 1, y + 2, z, QZ)
    W.set(x0 - 1, y + 3, z, "minecraft:lever[face=floor,facing=east,powered=false]")
    wire(W, cells, {}, extra={(x0, y + 3, z): ("west",)})
    INFO["lighting"] = dict(lever=(x0 - 1, y + 3, z), lamps=[(x, y + 2, z) for x in range(x0, x1 + 1)])
    b.sites["lighting lever (meeting hall)"] = (x0 - 1, y, z - 1)


def logic_lock(b, y, x0, zw, kinds, name, plates=False):
    """NOR-of-inverted-inputs lock in the dividing wall plane zw (puzzle room south z>zw, reward room north).  Lever inputs: lever on the south face of wall block B (row y+1);
    plate inputs: plate on a pad block south of the wall, torch in the wall cell (row y).  'inv' inputs put a torch on the reward side of B (OFF when the input is active), 'dir' inputs a dust cell.
    Every input feeds ONE continuous dust row at z = zw-2; the row powers block Cb; torch Tout on Cb's south face is ON only when the row is dead = every required input satisfied
    -> the iron door directly south of Tout opens."""
    W = b.W
    n = len(kinds)
    ry = y if plates else y + 1
    step = 4 if plates else 2
    xs = [x0 + step * i for i in range(n)]
    cells, extra = set(), {}
    inv = [(plates or k == "inv") for k in kinds]
    zr = zw - 2
    for x, iv in zip(xs, inv):
        if plates:
            W.set(x, y, zw + 1, BRK); W.set(x, y + 1, zw + 1, "minecraft:polished_blackstone_pressure_plate[powered=false]")
            W.set(x, y, zw, "minecraft:redstone_wall_torch[facing=north,lit=true]")
            cells.add((x, ry, zw - 1)); extra[(x, ry, zw - 1)] = ("south",)
        else:
            W.set(x, y + 1, zw, M("stone_bricks")); lever(W, x, y + 1, zw + 1, "wall", "south")
            if iv:
                W.set(x, y + 1, zw - 1, "minecraft:redstone_wall_torch[facing=north,lit=true]")
                extra[(x, ry, zr)] = ("south",)
            else:
                cells.add((x, ry, zw - 1))
    xl = xs[-1]
    for x in range(xs[0], xl + 2):
        cells.add((x, ry, zr))
    for (x, yy, z) in cells:
        if yy > y:
            W.set(x, yy - 1, z, BRK)
    wire(W, cells, {c: 15 for c in cells}, extra=extra)
    cb = xl + 2
    W.set(cb, ry, zr, M("stone_bricks"))
    W.set(cb, ry, zw - 1, "minecraft:redstone_wall_torch[facing=south,lit=false]")
    door_block(W, cb, y, zw, "south", "iron")
    INFO.setdefault("puzzles", {})[name] = dict(kinds=kinds, inputs=[(x, y + 1, zw + 1) for x in xs], door=(cb, y, zw), tout=(cb, ry, zw - 1), cb=(cb, ry, zr))


def puzzle_suite(b, x, y, name, kinds, plates, hint, k):
    W = b.W
    zw = 99
    rm(b, x, y, 100, 26, 22, "puzzle " + name, door="south", h=8, lines=["PUZZLE " + name, hint[0], hint[1], "escape room"])
    rm(b, x, y, 88, 26, 11, "reward " + name, door="east", h=8, lines=["REWARD ROOM", "puzzle " + name, "exit east", ""], site=False)
    W.fill(x, y, zw, x + 25, y + 7, zw, WHITE)
    logic_lock(b, y, x + 4, zw, kinds, name, plates=plates)
    b.sites["puzzle room " + name] = (x + 12, y, 110)
    cont(W, x + 3, y, 90, "chest", {0: (M("redstone"), 32), 1: (M("amethyst_shard"), 8)}, "south")
    sg(W, x + 12, y + 2, 101, ["Escape room " + name, hint[0], hint[1], ""], wall="south") if False else None
    b.sites["reward room " + name] = (x + 12, y, 94)


def kit_bank(b, x0, y, z, items, supply=False, name="kit"):
    """dispenser kit bank: dispensers (x0+i, y+1, z) face south into a hopper row (y+1, z+1) -> collection chest.  Power: a dust row on top of a block row behind the dispensers
    (z-1); a stone button at the west end; the east end cell (x0+n, y+2, z-1) is the datapack trigger cell (place a redstone_block there for 2 ticks)."""
    W = b.W
    n = len(items)
    W.fill(x0 - 2, y, z - 1, x0 + n + 1, y, z + 1, BRK)
    for i, (it, c) in enumerate(items):
        x = x0 + i
        cont(W, x, y + 1, z, "dispenser", {0: (it, c)}, "south")
        W.set(x, y + 1, z - 1, M("stone_bricks"))
        W.set(x, y + 1, z + 1, "minecraft:hopper[facing=east,enabled=true]")
        if supply:
            W.set(x, y + 2, z, "minecraft:hopper[facing=down,enabled=true]")
            cont(W, x, y + 3, z, "chest", {0: (it, 64), 1: (it, 64)}, "south")
    cells = {(x0 + i, y + 2, z - 1) for i in range(n)}
    wire(W, cells, {}, extra={(x0, y + 2, z - 1): ("west",)})
    W.set(x0 - 2, y + 2, z - 1, M("stone_bricks"))
    W.set(x0 - 1, y + 2, z - 1, "minecraft:stone_button[face=wall,facing=east,powered=false]")
    cont(W, x0 + n, y + 1, z + 1, "chest", None, "west")
    W.set(x0 + n, y + 1, z - 1, M("stone_bricks"))
    INFO[name] = dict(dispensers=[(x0 + i, y + 1, z) for i in range(n)], button=(x0 - 1, y + 2, z - 1), tray=(x0 + n, y + 1, z + 1), trigger=(x0 + n, y + 2, z - 1))
    sg(W, x0 + n // 2, y + 2, z + 3, ["KIT DISPENSER", "press the button", "datapack: redstone", "block @ trigger"], rot=0)
    b.sites[name + " button"] = (x0 - 1, y, z - 2) if False else (x0 - 1, y, z - 3)
    b.sites[name + " tray"] = (x0 + n, y, z + 3)


KIT_ITEMS = [(M("redstone"), 64), (M("repeater"), 16), (M("comparator"), 16), (M("observer"), 16), (M("sticky_piston"), 16), (M("hopper"), 16), (M("lever"), 16), (M("redstone_lamp"), 16)]


# ---------------------------------------------------------------------------------------------------------------- floors
def avenue_signs(b, y, k, text):
    sg(b.W, 150, y + 2, 230, ["F%d" % k, text, "", ""], rot=8)


def F1(b, y, k):
    W = b.W
    b.sites["F1"] = (144, y, 215)
    for x0, x1 in ((118, 134), (153, 169)):                      # reception desks
        W.fill(x0, y, 232, x1, y, 232, QZ); W.fill(x0, y + 1, 232, x1, y + 1, 232, M("quartz_slab[type=bottom,waterlogged=false]"))
        for x in range(x0 + 2, x1, 5):
            W.set(x, y + 2, 232, "minecraft:lectern[facing=south,has_book=false,powered=false]") if False else None
    sg(W, 126, y + 2, 232, ["RECEPTION", "visitors sign in", "", ""], rot=0); sg(W, 161, y + 2, 232, ["MEETING HALL", "north of here", "", ""], rot=0)
    for x in (75, 100, 190, 215):                               # lounge benches
        for i in range(5):
            W.set(x + i, y, 218, "minecraft:purple_terracotta_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]" if False else "minecraft:quartz_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]")
    sg(W, 40, y + 1, 36, ["UNDERGROUND", "B1-B5 stairs:", "the walled well", "NW corner"], wall="south") if False else sg(W, 47, y, 38, ["B1-B5 DOWN", "stair well C", "is west of here", ""], rot=4)
    # meeting hall
    rm(b, 100, y, 140, 89, 58, "meeting hall", door="south", h=10, lines=["MEETING HALL", "lighting lever", "south wall", ""])
    for i in range(10):
        W.fill(118, y, 160 + i * 2, 170, y, 160 + i * 2, conc("black")) if False else None
    W.fill(116, y, 168, 172, y, 172, conc("black")); W.fill(116, y + 1, 168, 172, y + 1, 172, M("black_carpet"))
    for x in range(118, 172, 3):
        for zz, fc in ((166, "south"), (174, "north")):
            W.set(x, y, zz, "minecraft:polished_blackstone_brick_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" % fc)
    W.set(144, y, 185, "minecraft:lectern[facing=north,has_book=false,powered=false]")
    hidden_door(b, y, a=120, Z=139)
    lighting_circuit(b, y, 104, 128, 198)
    b.sites["meeting hall"] = (144, y, 190)
    avenue_signs(b, y, k, "RECEPTION")


def F2(b, y, k):
    specs = [("A", ["inv", "inv", "inv"], False, ["pull all 3 levers", "AND gate"]), ("B", ["plate", "plate"], True, ["stand on both", "plates (2 players)"]),
             ("C", ["inv", "dir", "inv", "dir"], False, ["4-lever combo", "find the code"])]
    for i, (nm, kinds, plates, hint) in enumerate(specs):
        puzzle_suite(b, 60 + 62 * i, y, nm, kinds, plates, hint, k)
    avenue_signs(b, y, k, "PUZZLES + ESCAPE")


def F3(b, y, k):
    W = b.W
    # (a) chest monitor: barrel -> hopper -> chest -> comparator -> dust -> lamp
    cont(W, 60, y + 2, 100, "barrel"); W.set(60, y + 1, 100, "minecraft:hopper[facing=down,enabled=true]"); cont(W, 60, y, 100, "chest", None, "south")
    W.set(61, y, 100, "minecraft:comparator[facing=west,mode=compare,powered=false]")
    wire(W, {(62, y, 100)}, {}, extra={(62, y, 100): ("west", "east")})
    W.set(63, y, 100, "minecraft:redstone_lamp[lit=false]")
    sg(W, 61, y + 2, 98, ["LAB 1: CHEST MONITOR", "barrel>hopper>chest", "comparator lights", "the lamp"], wall="south") if False else sg(W, 61, y + 1, 103, ["LAB 1 CHEST MONITOR", "put items in barrel", "lamp = chest not", "empty"], rot=0)
    # (b) observer toggle counter: lever -> observer -> dropper -> chest
    W.set(79, y, 106, M("stone_bricks")); lever(W, 80, y, 106, "wall", "east") if False else None
    W.set(79, y, 106, M("stone_bricks")); W.set(80, y, 106, "minecraft:lever[face=wall,facing=east,powered=false]")
    W.set(81, y, 106, "minecraft:observer[facing=west,powered=false]")
    cont(W, 82, y, 106, "dropper", {0: (M("redstone"), 40)}, "south"); cont(W, 82, y, 107, "chest", None, "south")
    sg(W, 81, y + 1, 109, ["LAB 2 TOGGLE COUNT", "every lever flip", "drops 1 item", "(observer>dropper)"], rot=0)
    # (c) observer pulse + repeater extender: lever pulses two observers; A drives a lamp directly, B through a 4-delay repeater
    W.set(99, y, 101, M("stone_bricks")); W.set(100, y, 101, "minecraft:lever[face=wall,facing=east,powered=false]")
    W.set(101, y, 101, "minecraft:observer[facing=west,powered=false]"); W.set(102, y, 101, "minecraft:redstone_lamp[lit=false]")
    W.set(100, y, 102, "minecraft:observer[facing=north,powered=false]"); W.set(100, y, 103, "minecraft:repeater[delay=4,facing=north,locked=false,powered=false]")
    W.set(100, y, 104, "minecraft:redstone_lamp[lit=false]")
    sg(W, 103, y + 1, 105, ["LAB 3 PULSE", "lamp E: observer", "lamp S: +repeater", "extender"], rot=4)
    INFO["lab"] = dict(barrel=(60, y + 2, 100), chest=(60, y, 100), lamp1=(63, y, 100), lever2=(80, y, 106), dropper=(82, y, 106), chest2=(82, y, 107),
                       lever3=(100, y, 101), lampA=(102, y, 101), lampB=(100, y, 104))
    b.sites["lab 1"] = (62, y, 103); b.sites["lab 2"] = (81, y, 109); b.sites["lab 3"] = (101, y, 105)
    sg(W, 150, y + 2, 120, ["F3 REDSTONE LAB", "tested vs untested:", "see unstables.md", ""], rot=8)
    avenue_signs(b, y, k, "REDSTONE LAB")


def F4(b, y, k):
    W = b.W
    b.sites["lab4 decay"] = (60, y, 112)
    for i, (z, kind) in enumerate(((100, "15 dust > lamp ON"), (103, "16 dust > lamp OFF"), (106, "16+rep > lamp ON"))):
        W.set(60, y, z, M("stone_bricks")); W.set(59, y, z, "minecraft:lever[face=wall,facing=west,powered=false]")
        cells = set()
        for x in range(61, 61 + (15 if i == 0 else 16 if i == 1 else 17)):
            if i == 2 and x == 68:
                W.set(x, y, z, "minecraft:repeater[delay=1,facing=west,locked=false,powered=false]")
            else:
                cells.add((x, y, z))
        wire(W, cells)
        lx = max(c[0] for c in cells) + 1 if i != 2 else 78
        if i == 2:
            lx = 78
        W.set(lx, y, z, "minecraft:redstone_lamp[lit=false]")
        sg(W, 59, y + 1, z + 1, [kind, "", "", ""], rot=4) if False else sg(W, 60, y + 1, z + 1, ["", "", "", ""], rot=0) if False else None
        INFO.setdefault("decay", []).append(dict(lever=(59, y, z), lamp=(lx, y, z)))
    sg(W, 62, y + 1, 109, ["SIGNAL DECAY", "line1 15 dust: ON", "line2 16 dust: OFF", "line3 repeater: ON"], rot=0)
    # piston push limit: 12 blocks move, 13 do not
    for i, (z, n) in enumerate(((100, 12), (104, 13))):
        W.set(99, y, z, M("stone_bricks")); W.set(98, y, z, "minecraft:lever[face=wall,facing=west,powered=false]")
        W.set(100, y, z, "minecraft:piston[extended=false,facing=east]")
        W.fill(101, y, z, 100 + n, y, z, PBB)
        INFO.setdefault("push", []).append(dict(lever=(98, y, z), piston=(100, y, z), n=n))
    sg(W, 106, y + 1, 108, ["PISTON PUSH LIMIT", "row 1: 12 blocks", "row 2: 13 blocks", "(limit is 12)"], rot=0)
    # quasi-connectivity: lever > dust, the dust is DIAGONALLY above the piston (it powers the cell above the piston, not the piston)
    W.set(137, y + 1, 100, M("stone_bricks")); W.set(138, y + 1, 100, "minecraft:lever[face=wall,facing=east,powered=false]")
    wire(W, {(139, y + 1, 100)}, {}, extra={(139, y + 1, 100): ("west", "east")}); W.set(139, y, 100, PBB)
    W.set(140, y, 100, "minecraft:piston[extended=false,facing=east]"); W.set(141, y, 100, PBB)
    INFO["quasi"] = dict(lever=(138, y + 1, 100), piston=(140, y, 100))
    sg(W, 140, y + 1, 103, ["QUASI-CONNECTIVITY", "dust is diagonal", "to the piston, yet", "it extends"], rot=0)
    b.sites["lab4 push"] = (104, y, 110); b.sites["lab4 quasi"] = (140, y, 104)
    # hopper rate bench: chest > hopper > chest
    cont(W, 180, y + 2, 100, "chest", None, "south"); W.set(180, y + 1, 100, "minecraft:hopper[facing=down,enabled=true]"); cont(W, 180, y, 100, "chest", None, "south")
    INFO["hopper_bench"] = dict(src=(180, y + 2, 100), dst=(180, y, 100)); b.sites["lab4 hopper"] = (180, y, 103)
    sg(W, 180, y + 1, 103, ["HOPPER RATE BENCH", "20 items: time it", "(vanilla 2.5/s)", ""], rot=0)
    avenue_signs(b, y, k, "MECHANICS LAB")


def F5(b, y, k):
    W = b.W
    room(W, 60, y, 60, 70, 30, 8, wall_m=WHITE, door="south", door_w=5)
    sg(W, 100, y + 1, 91, ["CREATOR KIT VAULT", "chests: kits per", "creator room", ""], wall="south")
    b.sites["kit vault"] = (95, y, 85)
    n = 0
    for zz in (62, 66):
        for x in range(63, 127, 3):
            if n >= 40:
                break
            cont(W, x, y, zz, "chest", {0: (M("redstone"), 16), 1: (M("repeater"), 4)}, "south" if zz == 62 else "north")
            n += 1
    kit_bank(b, 150, y, 70, KIT_ITEMS, supply=False, name="kit pad F5")
    W.fill(140, y, 66, 172, y, 82, BRK) if False else None
    b.sites["kit pad F5"] = (155, y, 76)
    avenue_signs(b, y, k, "CREATOR KIT VAULT")


def F6(b, y, k):
    W = b.W
    rm(b, 60, y, 60, 130, 50, "museum", door="south", h=9, lines=["UNSTABLE SMP", "MUSEUM", "generic exhibits", "no real history"], door_w=7)
    names = ["Founders", "Redstone Hall", "Builds", "Trophies", "Timeline", "Gallery"]
    for i, nm in enumerate(names):
        x = 66 + i * 21
        W.fill(x, y, 66, x + 12, y, 70, conc("purple")); W.fill(x + 1, y + 1, 67, x + 11, y + 1, 69, QZ)
        W.fill(x + 1, y + 1, 67, x + 11, y + 1, 69, M("quartz_slab[type=bottom,waterlogged=false]"))
        for j in range(4):
            W.set(x + 2 + j * 3, y + 2, 68, M("amethyst_block")); W.set(x + 2 + j * 3, y + 3, 68, M("end_rod[facing=up]"))
        sg(W, x + 6, y + 1, 72, [nm, "exhibit hall %d" % (i + 1), "model: generic", ""], rot=0)
    b.sites["museum"] = (125, y, 100)
    avenue_signs(b, y, k, "MUSEUM")


def F7(b, y, k):
    idx = 4
    for zr, door in ((38, "s"), (72, "n"), (99, "s"), (133, "n")):
        for col in range(7):
            x = 38 + 29 * col
            creator_room(b, idx, x, zr, 28, 26, y, door)
            idx += 1
    sg(b.W, 150, y + 2, 230, ["F7 CREATOR ROOMS", "28 rooms", "corridors z65 z126", "east strip"], rot=8)


def big_rooms(b, y, k, i0):
    for j in range(2):
        creator_room(b, i0 + j, 40 + j * 108, 40, 100, 90, y, "s", subs=3)
    avenue_signs(b, y, k, "CREATOR ROOMS")


def F8(b, y, k):
    big_rooms(b, y, k, 2)


def F9(b, y, k):
    big_rooms(b, y, k, 0)


def F10(b, y, k):
    W = b.W
    rm(b, 90, y, 80, 110, 70, "leader suite", door="south", h=9, lines=["LEADER SUITE", "private", "", ""], door_w=5)
    bed(W, 100, y, 85, "south", "purple"); W.fill(110, y, 84, 126, y, 84, M("bookshelf")); W.fill(110, y + 1, 84, 126, y + 1, 84, M("bookshelf"))
    W.fill(140, y, 100, 150, y, 102, conc("black")); W.set(145, y + 1, 101, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    cont(W, 104, y, 85, "chest", {0: (M("diamond"), 3)}, "south")
    # observation deck along the south glass facade
    for x in range(60, 230, 6):
        for i in range(3):
            W.set(x + i, y, 238, "minecraft:quartz_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]")
    sg(W, 150, y + 1, 236, ["OBSERVATION DECK", "facade windows", "", ""], rot=8)
    b.sites["leader suite"] = (145, y, 140); b.sites["observation deck"] = (145, y, 232)


# ---------------------------------------------------------------------------------------------------------------- underground
def B1(b, y, k):
    W = b.W
    for i in range(4):
        x = 60 + i * 45
        rm(b, x, y, 80, 38, 30, "test bay %d" % (i + 1), door="south", h=7, lines=["TEST BAY %d" % (i + 1), ["piston", "hopper", "dispenser", "observer"][i], "bench (static)", ""])
        for j in range(6):
            W.set(x + 4 + j * 5, y, 84, ["sticky_piston[extended=false,facing=up]", "hopper[facing=down,enabled=true]", "dispenser[facing=up,triggered=false]", "observer[facing=up,powered=false]"][i].join(["minecraft:", ""]))
        W.fill(x + 3, y, 100, x + 30, y, 100, M("crafting_table")) if False else None
    b.sites["B1 bays"] = (79, y, 108)
    b.sites["B1"] = (60, y, 70)
    sg(W, 62, y + 1, 70, ["B1 MACHINE TESTING", "bays south of here", "", ""], rot=4)


def B2(b, y, k):
    W = b.W
    b.sites["B2"] = (60, y, 70)
    x0, z = 60, 100
    info = AR.sorter_bank(W, x0, z, y0=y, types=AR.SORT_TYPES[:8])
    hx = info["head"][0]
    W.set(hx, y + 4, z, "minecraft:hopper[facing=down,enabled=true]")
    cont(W, hx, y + 5, z, "chest", None, "south")
    AR.intake_head(W, info, z, y0=y, chute_top=y + 4)
    AR.overflow_guard(W, info, z, y0=y)
    INFO["sorter"] = {kk: (vv if not isinstance(vv, list) else vv) for kk, vv in info.items() if kk != "cells"}
    INFO["sorter"]["cells"] = [dict(item=c["item"], F=c["F"], chest=c["chest"]) for c in info["cells"]]
    INFO["sorter"]["intake_chest"] = (hx, y + 5, z)
    sg(W, 62, y + 1, 95, ["B2 AUTOMATIC STORAGE", "8-type hopper-filter", "sorter + unsorted tail", "see doc"], rot=0)
    b.sites["sorter intake"] = (hx - 2, y, z - 3 + 1)
    b.sites["sorter tail"] = (info["tail_x"], y, z + 8) if False else (info["tail_x"] + 3, y, z - 3)
    for i in range(30):                                          # bulk vault (static model)
        cont(W, 70 + i * 2, y, 180, "barrel")
        cont(W, 70 + i * 2, y, 184, "barrel")
    sg(W, 100, y + 1, 178, ["BULK VAULT", "barrels (static)", "", ""], rot=0)
    b.sites["B2 vault"] = (100, y, 176)


def B3(b, y, k):
    W = b.W
    b.sites["B3"] = (60, y, 70)
    kit_bank(b, 70, y, 100, KIT_ITEMS, supply=True, name="kit B3")
    sg(W, 72, y + 1, 70, ["B3 EQUIPMENT", "DISTRIBUTION", "kit bank south", "supply chests above"], rot=0)
    b.sites["kit B3 area"] = (80, y, 108)


def B4(b, y, k):
    W = b.W
    b.sites["B4"] = (60, y, 126)
    # west rail line z 140 (stub enters at x<35), buffer stop at x 110; platform south side
    for x in range(35, 111):
        if x % 3 == 0 and x < 105:
            W.set(x, y - 1, 140, M("redstone_block")); W.set(x, y, 140, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]")
        else:
            W.set(x, y, 140, "minecraft:rail[shape=east_west,waterlogged=false]")
    W.fill(111, y, 140, 111, y + 1, 140, BRK)
    W.fill(60, y, 142, 108, y, 145, QZ) if False else W.fill(60, y, 141, 108, y, 143, conc("white"))
    for x in range(35, 111):                                     # blue ice lane for boats (z 148)
        W.set(x, y - 1, 148, M("blue_ice")); W.set(x, y - 1, 147, M("blue_ice")); W.set(x, y - 1, 149, M("blue_ice"))
    cont(W, 70, y, 150, "dispenser", {0: (M("oak_boat"), 4)}, "north")
    W.set(70, y, 153, M("stone_bricks")); W.set(70, y, 154, "minecraft:lever[face=floor,facing=east,powered=false]") if False else None
    W.set(71, y, 150, M("stone_bricks")); W.set(72, y, 150, "minecraft:stone_button[face=wall,facing=east,powered=false]")
    # south rail line x 140 from the stub, buffer at z 190
    for z in range(190, 253):
        if z % 3 == 0:
            W.set(140, y - 1, z, M("redstone_block")); W.set(140, y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]")
        else:
            W.set(140, y, z, "minecraft:rail[shape=north_south,waterlogged=false]")
    W.fill(140, y, 189, 140, y + 1, 189, BRK)
    for z in range(190, 253):
        for x in (147, 148, 149):
            W.set(x, y - 1, z, M("blue_ice"))
    W.fill(142, y, 195, 145, y, 245, conc("white"))
    sg(W, 62, y + 1, 138, ["RAIL + ICE TERMINAL", "B4 = transit y101", "west line > Birds", "south line > Abstr."], rot=0)
    sg(W, 150, y + 1, 188, ["SOUTH LINE", "rail x140 / ice x148", "", ""], rot=0)
    INFO["transit"] = dict(rail_w=(36, y, 140), rail_s=(140, y, 251), boat_dispenser=(70, y, 150), boat_button=(72, y, 150), y=y)
    b.sites["rail platform west"] = (80, y, 142); b.sites["rail platform south"] = (143, y, 200); b.sites["ice dock"] = (72, y, 152)
    b.transit_stubs(level=4, sides=("west", "south"))


def B5(b, y, k):
    W = b.W
    b.sites["B5"] = (60, y, 70)
    rm(b, 60, y, 80, 100, 60, "research archive", door="south", h=7, lines=["RESEARCH ARCHIVE", "B5", "", ""], door_w=5)
    for z in range(86, 130, 6):
        W.fill(64, y, z, 150, y + 2, z, M("bookshelf")); W.fill(64, y, z + 1, 150, y, z + 1, M("lectern[facing=south,has_book=false,powered=false]")) if False else None
    for i in range(6):
        cont(W, 70 + i * 3, y, 135, "chest", {0: (M("book"), 16)}, "north")
    b.sites["archive"] = (100, y, 135)


# ---------------------------------------------------------------------------------------------------------------- lighting pass + dark check
OKFLOOR = ("concrete", "quartz", "tiles", "bricks", "deepslate", "blackstone", "terracotta", "stone", "calcite", "smooth")


def light_pass(b, y, step=7, off=3):
    """sea lanterns flush in the floor (the cell under the standing cell) on a 7 x 7 grid wherever a 3-high clear air column stands on a plain floor block"""
    W = b.W
    names = [n.split(":")[1] for n, p in W.palette]
    ok = np.array([any(t in nm for t in OKFLOOR) and not nm.endswith(("slab", "stairs", "stone_button")) and "redstone" not in nm for nm in names])
    n = 0
    for z in range(b.iz0 + off, b.iz1, step):
        for x in range(b.ix0 + off, b.ix1, step):
            if W.a[y, z, x] == 0 and W.a[y + 1, z, x] == 0 and W.a[y + 2, z, x] == 0 and ok[W.a[y - 1, z, x]]:
                W.set(x, y - 1, z, M("sea_lantern")); n += 1
    return n


def dark_fix(b, y, k, thr=8):
    """multi-source BFS over standable air cells at level y from every sea lantern / lamp-type light under or beside; any cell > thr steps from light gets a lantern in the floor"""
    W = b.W
    names = [n.split(":")[1] for n, p in W.palette]
    lights = np.array([nm in ("sea_lantern", "glowstone", "shroomlight") for nm in names])
    a = W.a
    air = (a[y] == 0) & (a[y + 1] == 0)
    src = lights[a[y - 1]] & air
    from collections import deque
    fixed = 0
    for _ in range(4):
        dist = np.full(air.shape, 999, np.int32)
        dq = deque()
        for z, x in zip(*np.nonzero(src)):
            dist[z, x] = 0; dq.append((z, x))
        while dq:
            z, x = dq.popleft(); d = dist[z, x] + 1
            if d > thr + 6:
                continue
            for dz, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                z2, x2 = z + dz, x + dx
                if 0 <= z2 < air.shape[0] and 0 <= x2 < air.shape[1] and air[z2, x2] and dist[z2, x2] > d:
                    dist[z2, x2] = d; dq.append((z2, x2))
        # walkable cells in the footprint interior
        inside = np.zeros_like(air); inside[b.iz0:b.iz1 + 1, b.ix0:b.ix1 + 1] = True
        okf = np.array([any(t in nm for t in OKFLOOR) and not nm.endswith(("slab", "stairs")) for nm in names])
        dark = air & inside & (dist > thr) & okf[a[y - 1]] & (a[y + 2] == 0)
        # exclude cells inside stair wells (no floor lantern there is fine, they are lit by the well lantern)
        zs, xs = np.nonzero(dark)
        if not len(zs):
            break
        placed = set()
        for z, x in zip(zs, xs):
            if all(abs(z - pz) + abs(x - px) > thr for pz, px in placed):
                W.set(x, y - 1, z, M("sea_lantern")); placed.add((z, x)); fixed += 1
                src[z, x] = True
    zs, xs = np.nonzero(air & (dist > thr + 2) & inside & (a[y + 2] == 0))
    return fixed, int(len(zs))


# ---------------------------------------------------------------------------------------------------------------- build
def build(out_dir, seed=1):
    b = Building(KEY, seed)
    b.terrain(); b.shell(); b.facade()
    above = {1: F1, 2: F2, 3: F3, 4: F4, 5: F5, 6: F6, 7: F7, 8: F8, 9: F9, 10: F10}
    below = {1: B1, 2: B2, 3: B3, 4: B4, 5: B5}
    for k, fn in above.items():
        b.sites["F%d" % k] = (144, b.fy(k), 230)
    for k, fn in below.items():
        b.sites["B%d" % k] = (60, b.by(k), 70)
    b.floors(above, below)
    for k in range(1, 11):
        y = b.fy(k); n = light_pass(b, y); fx, left = dark_fix(b, y, k)
        b.log("F%d floor lamps %d (+%d dark-fix) remaining dark %d" % (k, n, fx, left))
    for k in range(1, 6):
        y = b.by(k); n = light_pass(b, y); fx, left = dark_fix(b, y, k)
        b.log("B%d floor lamps %d (+%d dark-fix) remaining dark %d" % (k, n, fx, left))
    # sites for the stair wells
    for nm, (x, z) in b.wells.items():
        b.sites["stair %s F1" % nm if nm != "C" else "stair C F1"] = (x + 1, b.fy(1), z - 1)
    path = b.save(out_dir)
    json.dump(INFO, open(os.path.join(out_dir, "unstables.info.json"), "w"), default=lambda o: list(o), indent=1)
    return path


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "/tmp/vg_unstables")
