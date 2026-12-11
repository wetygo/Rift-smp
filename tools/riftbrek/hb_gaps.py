"""Gap closers for the Half-Bloods district (spec 09): hidden piston door + lamp circuit (F3), quest board + reward dispenser (F6), B2 hopper chute + kit pad,
B4 transit stub to the canvas edge (y 101), temple garden with 14 dedications, elytra landing + Pegasus statue, CTF midline."""
import math
from . import camp_lib as CL
from .camp_lib import st, sign
from . import build_common as C

CHEST = "minecraft:chest[facing=%s,type=single,waterlogged=false]"


def bookshelf_door(W, y, z=370, d=345):
    """1 wide x 2 high hidden piston door in the south wall (z) of the F3 library; closed = sticky pistons extended (torch inverter keeps them powered),
    either hidden lever (library side x d+4, study side) powers the stone S2 -> torch off -> pistons retract and pull the two bookshelves into the pocket.
    Live-tested in a flat world copy (see docs/vanguard/buildings/halfbloods.md)."""
    BS = "minecraft:bookshelf"
    # casing 3 thick (z-1..z+1), x d+1..d+4, y..y+2
    W.fill(d + 1, y, z - 1, d + 4, y + 2, z + 1, BS)
    W.fill(d, y + 2, z, d, y + 2, z, "minecraft:stone_bricks")           # lintel above the door
    for yy in (y, y + 1):
        W.set(d, yy, z, BS)                                                # the door blocks
        W.set(d + 1, yy, z, "minecraft:piston_head[facing=west,type=sticky,short=false]")
        W.set(d + 2, yy, z, "minecraft:sticky_piston[facing=west,extended=true]")
    W.set(d + 3, y + 1, z, "minecraft:stone_bricks")                      # U (strongly powered by the torch below -> powers the upper piston)
    W.set(d + 3, y, z, "minecraft:redstone_wall_torch[facing=west,lit=true]")
    W.set(d + 4, y, z, "minecraft:stone_bricks"); W.set(d + 4, y + 1, z, "minecraft:stone_bricks")     # S2
    W.set(d + 4, y, z - 1, "minecraft:lever[face=wall,facing=north,powered=false]")        # library side (hidden in the shelf wall, 1 cell niche)
    W.set(d + 4, y, z + 1, "minecraft:lever[face=wall,facing=south,powered=false]")        # study side


def secret_study(W, y, z=370, d=345):
    x0, x1, z0, z1 = d - 4, d + 7, z + 2, z + 8
    W.fill(x0 - 1, y - 1, z0 - 1, x1 + 1, y - 1, z1 + 1, "minecraft:smooth_quartz")
    W.fill(x0 - 1, y, z0 - 1, x1 + 1, y + 4, z1 + 1, "minecraft:white_concrete")
    W.fill(x0, y, z0, x1, y + 3, z1, 0)
    W.fill(x0 - 1, y, z0 - 1, x1 + 1, y + 4, z0 - 1, "minecraft:bookshelf")
    W.fill(d, y, z0 - 1, d, y + 1, z0 - 1, 0)                            # the alcove cell (d, z+1) passage
    W.set(d, y, z + 1, 0); W.set(d, y + 1, z + 1, 0)
    W.fill(x0 - 1, y, z + 1, d - 1, y + 3, z + 1, "minecraft:bookshelf")
    W.fill(d + 5, y, z + 1, x1 + 1, y + 3, z + 1, "minecraft:bookshelf")
    W.set(d + 4, y, z + 1, "minecraft:lever[face=wall,facing=south,powered=false]")
    W.set(d + 4, y + 1, z + 1, "minecraft:bookshelf")
    for xx in range(x0 + 1, x1, 3):
        W.set(xx, y, z1, CHEST % "north")
    W.set(x0 + 2, y, z0 + 2, "minecraft:lectern[facing=east,has_book=false,powered=false]")
    W.set(x0 + 5, y, z0 + 3, "minecraft:enchanting_table")
    W.set(x0 + 3, y + 3, z0 + 2, "minecraft:sea_lantern"); W.set(x1 - 3, y + 3, z0 + 2, "minecraft:sea_lantern"); W.set(x0 + 3, y + 3, z1 - 1, "minecraft:sea_lantern"); W.set(x1 - 3, y + 3, z1 - 1, "minecraft:sea_lantern")
    sign(W, x0 + 1, y, z1 - 1, ["SECRET STUDY", "lever on the east wall", "opens the shelf door", ""], rot=0)


def lamp_circuit(W, y, x=335, z=340):
    """switched lamp row in the F3 library floor: floor lever -> 7 dust -> repeater -> 7 dust, a redstone lamp under every dust (14 signal)."""
    W.set(x - 1, y, z, "minecraft:lever[face=floor,facing=east,powered=false]")
    for i in range(15):
        xx = x + i
        if i == 7:
            W.set(xx, y - 1, z, "minecraft:stone_bricks"); W.set(xx, y, z, "minecraft:repeater[facing=west,delay=1,locked=false,powered=false]")
        else:
            W.set(xx, y - 1, z, "minecraft:redstone_lamp[lit=false]")
            W.set(xx, y, z, "minecraft:redstone_wire[east=side,west=side,north=none,south=none,power=0]")
    sign(W, x - 1, y, z + 2, ["LIBRARY LIGHTS", "lever -> lamp row", "repeater every 8", ""], rot=0)


def dispenser(W, x, y, z, facing, items):
    W.set(x, y, z, "minecraft:dispenser[facing=%s,triggered=false]" % facing)
    W.tile(x, y, z, {"id": "minecraft:dispenser", "Items": [{"Slot": C.Byte(i), "id": nm, "count": c} for i, (nm, c) in enumerate(items)]})
    W.set(x, y + 1, z, "minecraft:stone_button[face=floor,facing=north,powered=false]")


def quest_board(W, y, S):
    """F6: quest board (wall of signs + lecterns) and reward distribution (button -> dispenser, chests)"""
    for i in range(6):
        sign(W, 330 + i * 3, y, 326, ["QUEST %d" % (i + 1), ["capture the flag", "slay the hydra", "map the labyrinth", "deliver a scroll", "retrieve the fleece", "free the satyr"][i], "reward: see desk", ""], rot=0)
        pass
    W.set(329, y, 328, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    sign(W, 345, y, 328, ["QUEST BOARD", "take a quest, return", "to the reward desk", ""], rot=0)
    items = [("minecraft:bread", 8), ("minecraft:torch", 16), ("minecraft:iron_sword", 1), ("minecraft:shield", 1), ("minecraft:arrow", 16)]
    for i in range(3):
        dispenser(W, 350 + i * 3, y, 333, "south", items)
    for i in range(4):
        W.set(350 + i * 2, y, 338, CHEST % "north")
    sign(W, 348, y, 335, ["REWARD DISTRIBUTION", "button: dispenser gives", "1 reward item", "(chests: stock)"], rot=0)
    S["F6 quest board"] = (338, y, 330)
    S["F6 reward desk"] = (353, y, 336)


def b2_core(W, y, S):
    """B2: hopper chute (input chest -> 4 hoppers -> overflow chest) + dispenser kit pad.  NOT a per-item sorter (the comparator-locked filter prototype did not settle)."""
    x, z = 370, 310
    W.set(x + 1, y + 1, z, CHEST % "east")                       # input chest sits ON the first hopper (hoppers pull from the container above)
    for i in range(1, 5):
        W.set(x + i, y, z, "minecraft:hopper[facing=east,enabled=true]")
    W.set(x + 5, y, z, CHEST % "west")
    items = [("minecraft:iron_sword", 1), ("minecraft:shield", 1), ("minecraft:bow", 1), ("minecraft:arrow", 32), ("minecraft:cooked_beef", 16), ("minecraft:white_banner", 1)]
    dispenser(W, x + 9, y, z, "south", items)
    sign(W, x + 2, y, z + 2, ["B2 HOPPER CHUTE", "chest on hopper 1 ->", "(no item filter)", ""], rot=0)
    sign(W, x + 9, y, z + 3, ["KIT PAD", "button: starter kit", "dispenser (6 slots)", ""], rot=0)
    S["B2 chute"] = (x + 2, y, z + 1)
    S["B2 kit pad"] = (x + 9, y, z + 2)


def b4_stub(W, y, cx, cz, S, x_from=466, sx=768):
    """rail + ice stub (3 wide, 5 high, blackstone) along z = cz-4 / cz+4 from the B4 hall to the east canvas edge (towards the capital)"""
    LAMP = "minecraft:sea_lantern"
    for lane, off in (("rail", -4), ("ice", 4)):
        z = cz + off
        for x in range(x_from, sx):
            for d in (-2, -1, 0, 1, 2):
                zz = z + d
                for yy in range(y, y + 5):
                    W.set(x, yy, zz, 0)
                W.set(x, y - 1, zz, "minecraft:polished_blackstone_bricks"); W.set(x, y + 5, zz, "minecraft:polished_blackstone_bricks")
            for d in (-3, 3):
                for yy in range(y - 1, y + 6):
                    W.set(x, yy, z + d, "minecraft:polished_blackstone_bricks")
            if lane == "rail":
                W.set(x, y - 1, z, "minecraft:redstone_block" if x % 3 == 0 else "minecraft:stone_bricks")
                W.set(x, y, z, "minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if x % 3 == 0 else "minecraft:rail[shape=east_west,waterlogged=false]")
            else:
                for d in (-1, 0, 1):
                    W.set(x, y - 1, z + d, "minecraft:blue_ice")
            if x % 12 == 0:
                W.set(x, y + 5, z, LAMP)
    W.fill(x_from, y - 1, cz - 1, x_from, y + 5, cz + 1, 0) if False else None
    sign(W, x_from + 3, y, cz, ["TRANSIT STUB EAST", "rail z-4 / ice z+4", "to the capital (y 101)", ""], rot=4)
    S["B4 east stub"] = (x_from + 6, y, cz - 4)
    S["causeway east"] = (sx - 4, y, cz - 4)


def temple_garden(isle, x0, z0, S, gods, PAL, seated_statue):
    W = isle.W
    from .camp_lib import G
    y = G + 1
    W.fill(x0 - 4, G, z0 - 4, x0 + 40, G, z0 + 14 * 7 + 4, "minecraft:grass_block[snowy=false]")
    W.fill(x0 - 4, G + 1, z0 - 4, x0 + 40, G + 6, z0 + 14 * 7 + 4, 0)
    W.fill(x0 + 16, G, z0 - 4, x0 + 20, G, z0 + 14 * 7 + 4, "minecraft:stone_bricks")                # path
    for i, god in enumerate(gods):
        col, row = divmod(i, 7)
        cx = x0 + 6 if col == 0 else x0 + 30
        cz = z0 + row * 14 + 6
        W.fill(cx - 4, G, cz - 4, cx + 4, G, cz + 4, "minecraft:polished_diorite")
        W.fill(cx - 4, y, cz - 4, cx + 4, y, cz - 4, CL.wall("quartz")) if False else None
        if god == "hades":
            W.fill(cx - 2, y, cz - 2, cx + 2, y, cz + 2, "minecraft:obsidian"); W.fill(cx, y + 1, cz, cx, y + 4, cz, "minecraft:crying_obsidian")
            W.set(cx, y + 5, cz, "minecraft:soul_lantern[hanging=false,waterlogged=false]")
        else:
            try:
                seated_statue(W, cx, y, cz, god, dict(PAL[god]), 0.1)
            except Exception:
                W.fill(cx - 1, y, cz - 1, cx + 1, y + 3, cz + 1, "minecraft:quartz_pillar[axis=y]")
        W.set(cx - 4, y, cz + 4, CL.lantern(False)) if False else None
        W.fill(cx - 4, y, cz + 4, cx - 4, y + 2, cz + 4, CL.wall("quartz")); W.set(cx - 4, y + 3, cz + 4, CL.lantern(False))
        W.fill(cx + 4, y, cz + 4, cx + 4, y + 2, cz + 4, CL.wall("quartz")); W.set(cx + 4, y + 3, cz + 4, CL.lantern(False))
        sign(W, cx, y, cz + 5, ["TEMPLE OF " + god.upper(), "dedication", "shrine garden", ""], rot=0)
        for dx in (-3, 3):
            W.set(cx + dx, y, cz - 3, "minecraft:azalea_leaves[distance=7,persistent=true,waterlogged=false]")
    S["temple garden"] = (x0 + 18, y, z0 + 2)


def pegasus_landing(W, G, S):
    """elytra landing platform (r 11) east of the launch tower with a Pegasus-inspired statue (white wings, not a copy of any build) and a sign"""
    cx, cz = 700, 312
    y = G
    for dx in range(-11, 12):
        for dz in range(-11, 12):
            r = math.hypot(dx, dz)
            if r <= 11:
                W.set(cx + dx, y, cz + dz, "minecraft:smooth_quartz" if r > 4 else "minecraft:purple_concrete")
            if 10 < r <= 11:
                W.set(cx + dx, y + 1, cz + dz, "minecraft:hay_block")
    W.set(cx, y, cz, "minecraft:target")
    # statue: horse body + two wings
    W.fill(cx + 7, y + 1, cz - 1, cx + 9, y + 3, cz + 1, "minecraft:white_wool"); W.fill(cx + 9, y + 3, cz, cx + 10, y + 5, cz, "minecraft:white_wool")
    for sgn in (-1, 1):
        for k in range(1, 6):
            W.fill(cx + 8, y + 3 + k // 2, cz + sgn * (1 + k), cx + 8, y + 4 + k // 2, cz + sgn * (1 + k), "minecraft:white_wool")
    W.fill(cx + 7, y + 1, cz - 1, cx + 9, y + 1, cz + 1, "minecraft:quartz_block")
    W.set(cx - 9, y + 1, cz - 9, CL.lantern(False)); W.set(cx + 9, y + 1, cz + 9, CL.lantern(False))
    sign(W, cx - 6, y + 1, cz, ["ELYTRA LANDING", "Pegasus field", "aim for the target", "launch: tower west"], rot=4)
    S["elytra landing field"] = (cx - 7, y + 1, cz)


def ctf_midline(W, G, CX):
    W.fill(CX - 1, G, 560, CX + 1, G, 740, "minecraft:purple_concrete")
    for z in range(566, 740, 24):
        W.fill(CX, G + 1, z, CX, G + 3, z, "minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]"); W.set(CX, G + 4, z, CL.lantern(False))


def fix_stair_holes(W, log=print):
    """Every C.stairwell (shared framework) leaves the floor-slab hole of flight B starting one cell too late: the step under the slab edge cannot be climbed
    (stepping up 0.5 raises the head 0.5 into the slab: found by the live stair walk).  Open one more slab cell (lanes x0+3, x0+4) for every stairwell built in this canvas."""
    n = 0
    for (x0, z0, y0, floors, fh) in C.STAIRS:
        n1 = min(fh // 2 + 1, fh - 3); n2 = fh - n1
        i0 = max(n2 - 4, 0)
        z = z0 + n1 - 1 - i0
        for f in range(floors - 1):
            ys = y0 + f * fh + fh - 1
            for x in (x0 + 3, x0 + 4):
                W.set(x, ys, z, 0)
            n += 1
    log("stair slab holes widened by one cell: %d" % n)
