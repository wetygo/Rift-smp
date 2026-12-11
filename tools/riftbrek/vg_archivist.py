"""THE ARCHIVIST (A.R.C.H.I.V.I.S.T.) - RIFTBREK Vanguard central records, credentials, storage and equipment.
Canvas 384 x 384(h) x 320, footprint 320 x 256, 10 floors above (F1-F10) and 5 below (B1-B5); see vg_common for the frame.
Local frame: world = local - 64 in y.  F1 stands on y 141, Fk on 141 + 13 (k-1); B1 stands on 131, Bk on 141 - 10 k (B4 = 101 = the shared transit level).
usage: PYTHONPATH=tools python3 -m riftbrek.vg_archivist <outdir>

Machines (all built from standard, well-known vanilla mechanics; "inspired by, not a copy" of nothing in particular - no Wildezz / Storage Tech design was available to us):
  * hopper-filter item sorter bank (B1): bus of hoppers, one filter hopper per item type (4 non-stackable fillers + a (stack-1) token stack, the "41/63 item" signal-strength method),
    comparator + repeater lock on the output hopper, per-type chest, unsorted tail chest with a comparator "full" intake shutdown and a manual shutdown lever;
    input chute = 20 hoppers from the F2 deposit terminals down to the bus head.
  * smelter bank (B3): hopper-fed furnaces / blast furnaces with fuel hoppers, output hoppers and chests;  crafter (autocrafter) cell.
  * hidden 2x2 sticky-piston door, redstone-lamp lighting circuit, dispenser kit pad."""
import os, sys, json, math
import numpy as np
from .nbt import Byte, IntArray
from . import build_common as C
from . import vg_common as V
from .vg_common import Building, room, chest as vchest, barrel, lectern, sign, door_block, bed, WHITE, BLACK, PURPLE, WALL, FLOORM, LAMP

KEY = "archivist"
GY = V.GY
FH = V.FH
AIR = "minecraft:air"
BRK = "minecraft:polished_blackstone_bricks"
SOLID = "minecraft:polished_blackstone"          # redstone conductor used for supports
QZ = "minecraft:smooth_quartz"

# ------------------------------------------------------------------------------------------------------------------------------ small block helpers
def hopper(W, x, y, z, facing="down", items=None):
    W.set(x, y, z, f"minecraft:hopper[facing={facing},enabled=true]")
    if items:
        W.tile(x, y, z, {"id": "minecraft:hopper", "Items": [{"Slot": Byte(s), "id": nm, "count": c} for s, (nm, c) in items]})


OPP = {"north": "south", "south": "north", "east": "west", "west": "east"}


def comparator(W, x, y, z, facing, mode="compare"):
    """facing = direction of the OUTPUT (vanilla's block state points at the input side, so it is flipped here)"""
    facing = OPP[facing]
    W.set(x, y, z, f"minecraft:comparator[facing={facing},mode={mode},powered=false]")


def repeater(W, x, y, z, facing, delay=1):
    facing = OPP[facing]
    W.set(x, y, z, f"minecraft:repeater[delay={delay},facing={facing},locked=false,powered=false]")


def dust(W, x, y, z):
    W.set(x, y, z, "minecraft:redstone_wire[east=none,north=none,south=none,west=none,power=0]")


def chest_items(W, x, y, z, facing="north", items=None, typ="single"):
    W.set(x, y, z, f"minecraft:chest[facing={facing},type={typ},waterlogged=false]")
    if items:
        W.tile(x, y, z, {"id": "minecraft:chest", "Items": [{"Slot": Byte(s), "id": nm, "count": c} for s, (nm, c) in items]})


def barrel_(W, x, y, z, items=None, facing="up"):
    W.set(x, y, z, f"minecraft:barrel[facing={facing},open=false]")
    if items:
        W.tile(x, y, z, {"id": "minecraft:barrel", "Items": [{"Slot": Byte(s), "id": nm, "count": c} for s, (nm, c) in items]})


def lever(W, x, y, z, face="wall", facing="north"):
    W.set(x, y, z, f"minecraft:lever[face={face},facing={facing},powered=false]")


def lamp(W, x, y, z, lit=False):
    W.set(x, y, z, f"minecraft:redstone_lamp[lit={'true' if lit else 'false'}]")


def fill_solid(W, x0, y0, z0, x1, y1, z1, b=SOLID):
    W.fill(x0, y0, z0, x1, y1, z1, b)


FILLER = "minecraft:wooden_hoe"          # 1-stack filler (non-stackable): occupies a hopper slot so only the target item type can merge into slot 0

# ------------------------------------------------------------------------------------------------------------------------------ B1: the item sorter bank
SORT_TYPES = [("minecraft:cobblestone", 63), ("minecraft:dirt", 63), ("minecraft:sand", 63), ("minecraft:oak_log", 63), ("minecraft:coal", 63),
              ("minecraft:iron_ingot", 63), ("minecraft:gold_ingot", 63), ("minecraft:diamond", 63), ("minecraft:redstone", 63), ("minecraft:ender_pearl", 15)]
PITCH = 4


def sorter_cell(W, fx, z, y0=131, item="minecraft:cobblestone", tokens=63):
    """One filter cell.  F = filter hopper at (fx, y0+2, z) under the bus hopper at y0+3; O = output hopper below it; chest below O.
    Signal logic: slots 1-4 of F hold wooden hoes (stack 1 -> 1.0 each) and slot 0 holds `tokens` = (stack-1) of the target: comparator strength 14; one more target item -> full hopper -> 15.
    D1 (comparator) reads F and feeds dust (loss 3 in 3 blocks incl. the step down) into the SIDE of D2 (subtract mode); D2's rear is reference hopper R (4 hoes -> strength 12): out = 12 - (s-3)
    = 1 (lock) at 14 and 0 (unlock) at 15.  D2 -> repeater (4 ticks) -> O: the delay lets O eject the item it just took before it is locked again."""
    cells = {}
    F, O, CH = (fx, y0 + 2, z), (fx, y0 + 1, z), (fx, y0, z)
    hopper(W, *F, facing="north", items=[(0, (item, tokens))] + [(i, (FILLER, 1)) for i in range(1, 5)])
    fill_solid(W, fx, y0 + 2, z - 1, fx, y0 + 2, z - 1)                                 # beam block F faces (so F does not eject)
    hopper(W, *O, facing="down")
    chest_items(W, *CH, facing="north")
    # D1 on the west of F, reads F (rear east), front west = dust A
    fill_solid(W, fx - 1, y0 + 1, z, fx - 1, y0 + 1, z)
    comparator(W, fx - 1, y0 + 2, z, "west")
    for dz in (0, 1, 2):                                                               # A, A2, A3 on supports (pillars down to the floor)
        fill_solid(W, fx - 2, y0, z + dz, fx - 2, y0 + 1, z + dz)
        dust(W, fx - 2, y0 + 2, z + dz)
    # B (dust, one step down) + D2 + repeater + reference R
    fill_solid(W, fx - 1, y0, z + 2, fx - 1, y0, z + 2)
    dust(W, fx - 1, y0 + 1, z + 2)
    fill_solid(W, fx, y0, z + 1, fx, y0, z + 3)
    repeater(W, fx, y0 + 1, z + 1, "north", delay=4)
    comparator(W, fx, y0 + 1, z + 2, "north", mode="subtract")
    hopper(W, fx, y0 + 1, z + 3, facing="south", items=[(i, (FILLER, 1)) for i in range(4)])
    fill_solid(W, fx, y0 + 1, z + 4, fx, y0 + 1, z + 4)                                 # R faces this block (no ejection)
    cells.update(F=F, O=O, chest=CH, R=(fx, y0 + 1, z + 3), D1=(fx - 1, y0 + 2, z), D2=(fx, y0 + 1, z + 2), rep=(fx, y0 + 1, z + 1), dust=[(fx - 2, y0 + 2, z + d) for d in (0, 1, 2)] + [(fx - 1, y0 + 1, z + 2)])
    return cells


def sorter_bank(W, x0, z, y0=131, types=SORT_TYPES, aisle=3, label_wall=True):
    """bus row at z, level y0+3, flowing east from the head hopper at (x0, y0+3, z).  Returns a dict of coordinates."""
    n = len(types)
    first = x0 + 4                                          # F of cell i = first + 2 + PITCH*i
    xs = [first + 2 + PITCH * i for i in range(n)]
    bus_end = xs[-1] + 3
    info = dict(head=(x0, y0 + 3, z), cells=[], bus_end=bus_end)
    for x in range(x0, bus_end + 1):
        hopper(W, x, y0 + 3, z, facing="east")
    # beam (F's solid) is a continuous row at y0+2 on z-1 across the bank
    fill_solid(W, first, y0 + 2, z - 1, bus_end, y0 + 2, z - 1, BRK)
    for i, (it, tok) in enumerate(types):
        c = sorter_cell(W, xs[i], z, y0, it, tok)
        c["item"] = it
        info["cells"].append(c)
        C.sign(W, xs[i], y0 + 2, z - 2, [it.split(":")[1].replace("_", " ").upper(), "filter %d" % (i + 1), "chest below", ""], wall="north", wood="crimson")
    # tail: bus end -> hopper down -> unsorted chest with a "full" comparator
    tx = bus_end + 1
    hopper(W, tx, y0 + 3, z, facing="down")
    hopper(W, tx, y0 + 2, z, facing="down")
    chest_items(W, tx, y0 + 1, z, facing="north")                               # UNSORTED / BULK tail chest
    fill_solid(W, tx, y0, z, tx, y0, z)
    info["tail_chest"] = (tx, y0 + 1, z)
    info["tail_x"] = tx
    return info


def intake_head(W, info, z, y0=131, chute_top=153):
    """the chute (hoppers all facing down) from the F2 terminals ends on the bus head; shutdown lever north of the head hopper, automatic
    'unsorted chest full' lock = repeater south of the head hopper (fed by the overflow guard)."""
    hx = info["head"][0]
    for y in range(y0 + 4, chute_top + 1):
        hopper(W, hx, y, z, facing="down")
    # manual shutdown lever: on a block north of the head hopper, adjacent to it
    fill_solid(W, hx, y0 + 3, z - 2, hx, y0 + 3, z - 2, BRK)
    lever(W, hx, y0 + 3, z - 1, face="wall", facing="south")
    info["lever"] = (hx, y0 + 3, z - 1)
    info["lock_rep"] = (hx, y0 + 3, z + 1)
    repeater(W, hx, y0 + 3, z + 1, "north", delay=1)
    fill_solid(W, hx, y0 + 2, z + 1, hx, y0, z + 1)
    return info


def overflow_guard(W, info, z, y0=131):
    """comparator D3 reads the unsorted chest (rear); side = comparator Cr reading reference hopper R2 (4 hoes = 12): out = max(chest - 12, 0) > 0 when the chest strength >= 13
    (about 85 % full) -> dust + repeaters back to the head repeater, which locks the bus head: intake stops by itself."""
    tx = info["tail_x"]
    cx_, cy_, cz_ = tx, y0 + 1, z
    fill_solid(W, tx, y0, z + 1, tx + 1, y0, z + 1)
    comparator(W, tx, y0 + 1, z + 1, "south", mode="subtract")                     # rear = chest (north)
    comparator(W, tx + 1, y0 + 1, z + 1, "west")                                   # Cr: rear east = R2
    hopper(W, tx + 2, y0 + 1, z + 1, facing="east", items=[(i, (FILLER, 1)) for i in range(4)])
    fill_solid(W, tx + 3, y0 + 1, z + 1, tx + 3, y0 + 1, z + 1)
    fill_solid(W, tx + 1, y0, z + 1, tx + 2, y0, z + 1)
    # signal line: D3 front (tx, y0+1, z+2) -> west along row z+6 ... carried by dust and repeaters
    hx = info["head"][0]
    zz = z + 6
    fill_solid(W, tx, y0, z + 2, tx, y0, zz)
    repeater(W, tx, y0 + 1, z + 2, "south", delay=1)                               # D3's output is small (1..3): a repeater turns it into a full 15
    for zi in range(z + 3, zz + 1):
        dust(W, tx, y0 + 1, zi)
    # west run at y0+1 along z = zz, repeater every 8 blocks
    run = list(range(hx, tx))
    fill_solid(W, hx, y0, zz, tx, y0, zz)
    n = 0
    for x in range(tx - 1, hx - 1, -1):
        n += 1
        if n % 8 == 0:
            repeater(W, x, y0 + 1, zz, "west", delay=1)
        else:
            dust(W, x, y0 + 1, zz)
    # up the head: dust climbs a 3-step staircase (z+4 -> z+2) to the rear of the head repeater
    fill_solid(W, hx, y0, zz - 1, hx, y0, zz - 1)
    for zi in range(z + 5, zz):
        fill_solid(W, hx, y0, zi, hx, y0, zi)
        dust(W, hx, y0 + 1, zi)
    fill_solid(W, hx, y0, z + 4, hx, y0, z + 4); dust(W, hx, y0 + 1, z + 4)
    fill_solid(W, hx, y0, z + 3, hx, y0 + 1, z + 3); dust(W, hx, y0 + 2, z + 3)
    fill_solid(W, hx, y0, z + 2, hx, y0 + 2, z + 2); dust(W, hx, y0 + 3, z + 2)
    info["guard"] = dict(D3=(tx, y0 + 1, z + 1), Cr=(tx + 1, y0 + 1, z + 1), R2=(tx + 2, y0 + 1, z + 1))
    return info


# ------------------------------------------------------------------------------------------------------------------------------ B3: smelter bank
SMELT_UNITS = ["furnace"] * 6 + ["blast_furnace"] * 2


def smelter_bank(W, x0, z, y0=111, kinds=SMELT_UNITS, fuel_each=32):
    """bus row (hoppers facing east) at y0+4; per unit: Hin (pulls from the bus, y0+3) -> furnace (y0+2) -> Hout (y0+1) -> chest (y0); fuel barrel (y0+3) over a side hopper (y0+2) pushing into the furnace.
    The Hin hopper wins items from the bus (an idle hopper under a bus hopper grabs an arriving item before the bus hopper's 8-tick cooldown ends); a full unit lets items travel on to the next unit.
    The bus end feeds the SMELT OVERFLOW chest.  Only smeltable items may be fed (a furnace input slot accepts any item - an unsmeltable item would block that unit)."""
    n = len(kinds)
    info = dict(units=[], head=(x0, y0 + 4, z))
    xs = [x0 + 2 + 3 * i for i in range(n)]
    for x in range(x0, xs[-1] + 3):
        hopper(W, x, y0 + 4, z, facing="east")
    for i, k in enumerate(kinds):
        x = xs[i]
        hopper(W, x, y0 + 3, z, facing="down")
        W.set(x, y0 + 2, z, f"minecraft:{k}[facing=north,lit=false]")
        hopper(W, x, y0 + 1, z, facing="down")
        chest_items(W, x, y0, z, facing="north")
        hopper(W, x + 1, y0 + 2, z, facing="west")
        barrel_(W, x + 1, y0 + 3, z, items=[(0, ("minecraft:coal", fuel_each))])
        fill_solid(W, x + 1, y0 + 1, z, x + 1, y0, z, BRK)
        fill_solid(W, x + 2, y0, z, x + 2, y0 + 3, z, BRK)                     # divider (also carries the bus up above)
        C.sign(W, x, y0 + 1, z - 1, [k.replace("_", " ").upper(), "unit %d" % (i + 1), "out chest below", ""], wall="north", wood="crimson") if False else None
        info["units"].append(dict(hin=(x, y0 + 3, z), furnace=(x, y0 + 2, z), hout=(x, y0 + 1, z), chest=(x, y0, z), fuel=(x + 1, y0 + 3, z), kind=k))
    ex = xs[-1] + 3
    hopper(W, ex, y0 + 4, z, facing="down")
    hopper(W, ex, y0 + 3, z, facing="down")
    chest_items(W, ex, y0 + 2, z, facing="north")
    fill_solid(W, ex, y0, z, ex, y0 + 1, z, BRK)
    info["overflow"] = (ex, y0 + 2, z)
    info["bus_end"] = ex
    info["intake_barrel"] = (x0, y0 + 5, z)
    barrel_(W, x0, y0 + 5, z)                                                    # SMELT IN
    fill_solid(W, x0, y0 + 3, z, x0, y0, z, BRK)
    return info


def crafter_cell(W, x, z, y0=111):
    """one crafter: hopper (feed) above, recipe = stone bricks (2x2 of stone: slots 0,1,3,4 enabled), output chest east, lever = pulse.  Crafter slots 2,5,6,7,8 disabled."""
    fill_solid(W, x - 1, y0, z - 1, x + 3, y0, z + 1, BRK)
    W.set(x, y0 + 1, z, "minecraft:crafter[crafting=false,orientation=east_up,triggered=false]")
    W.tile(x, y0 + 1, z, {"id": "minecraft:crafter", "disabled_slots": IntArray([2, 5, 6, 7, 8]), "crafting_ticks_remaining": 0, "triggered": 0, "Items": []})
    hopper(W, x, y0 + 2, z, facing="down")
    barrel_(W, x, y0 + 3, z)                                                     # CRAFTER IN (stone)
    chest_items(W, x + 1, y0 + 1, z, facing="west")                              # CRAFTER OUT
    fill_solid(W, x, y0 + 1, z + 1, x, y0 + 1, z + 1, BRK)
    lever(W, x, y0 + 2, z + 1, face="wall", facing="south") if False else None
    W.set(x, y0 + 1, z - 1, "minecraft:lever[face=wall,facing=north,powered=false]") if False else None
    # pulse lever on the south block at crafter level (adjacent: powers the crafter)
    W.set(x - 1, y0 + 1, z, "minecraft:lever[face=floor,facing=east,powered=false]")
    return dict(crafter=(x, y0 + 1, z), feed=(x, y0 + 3, z), out=(x + 1, y0 + 1, z), lever=(x - 1, y0 + 1, z))


# ------------------------------------------------------------------------------------------------------------------------------ doors, lighting, kit pad
def piston_door(W, dx, yb, wz, mat="minecraft:black_concrete", lever_side="south"):
    """flush 2 x 2 door in the wall plane z = wz (wall 1 thick, mat = a pushable block - NOT obsidian).  Doorway cells dx, dx+1 (x) and yb, yb+1 (y).
    Sticky pistons at dx-2 (facing east) and dx+3 (facing west), two high each; retracted they hold the door blocks in the pockets dx-1 / dx+2, extended (powered) the heads push them into the doorway.
    Power: a lintel row (conductor blocks at yb+2) with a redstone-dust row on top (yb+3), powered by a redstone TORCH standing on the block at dx-3 (inverter);
    a lever on the south face of that block switches the torch off (= door opens).  The lower pistons are powered by Java quasi-connectivity from the lintel block above the upper pistons."""
    W.fill(dx - 5, yb, wz, dx + 5, yb + 4, wz, mat)
    W.fill(dx, yb, wz, dx + 1, yb + 1, wz, 0)
    for y in (yb, yb + 1):
        W.set(dx - 2, y, wz, "minecraft:sticky_piston[extended=false,facing=east]")
        W.set(dx + 3, y, wz, "minecraft:sticky_piston[extended=false,facing=west]")
        W.set(dx - 1, y, wz, mat)
        W.set(dx + 2, y, wz, mat)
    W.fill(dx - 3, yb + 2, wz, dx + 3, yb + 2, wz, SOLID)
    for x in range(dx - 3, dx + 4):
        dust(W, x, yb + 3, wz)
    W.set(dx - 4, yb + 2, wz, SOLID)                                              # torch block: 2 cells from the pistons so the lever's strong power does not reach them (quasi-connectivity)
    W.set(dx - 4, yb + 3, wz, "minecraft:redstone_torch[lit=true]")
    lever(W, dx - 4, yb + 2, wz + 1, face="wall", facing="south")
    return dict(lever=(dx - 4, yb + 2, wz + 1), pistons=[(dx - 2, yb, wz), (dx - 2, yb + 1, wz), (dx + 3, yb, wz), (dx + 3, yb + 1, wz)], doorway=[(dx, yb, wz), (dx + 1, yb + 1, wz)], torch=(dx - 4, yb + 3, wz))


def lamp_wall(W, x0, y, zmid, length, front="south", mat=BRK):
    """redstone-lamp light wall: 3-thick wall along x (z = zmid-1..zmid+1), lamps in the face row y, conductor blocks behind them (row y, plane zmid), dust row on top (y+1, plane zmid)
    powered from the east end through a block with a lever on the face (front side).  Dust powers the block under it, the powered block powers the lamp in front of it."""
    W.fill(x0, y - 2, zmid - 1, x0 + length + 2, y + 3, zmid + 1, mat)
    fz = zmid + 1 if front == "south" else zmid - 1
    for x in range(x0 + 1, x0 + length + 1):
        lamp(W, x, y, fz, False)
        W.set(x, y, zmid, SOLID)
        dust(W, x, y + 1, zmid)
    ex = x0 + length + 1
    W.set(ex, y, zmid, SOLID)
    dust(W, ex, y + 1, zmid)
    lever(W, ex, y, fz, face="wall", facing=front)
    return dict(lever=(ex, y, fz), lamps=[(x, y, fz) for x in range(x0 + 1, x0 + length + 1)], dust=[(x, y + 1, zmid) for x in range(x0 + 1, ex + 1)])


KIT_ITEMS = [("minecraft:shield", 1), ("minecraft:iron_sword", 1), ("minecraft:iron_pickaxe", 1), ("minecraft:iron_axe", 1), ("minecraft:iron_shovel", 1),
             ("minecraft:cooked_beef", 8), ("minecraft:torch", 16), ("minecraft:oak_boat", 1)]


def kit_pad(W, x, y, z, items=KIT_ITEMS, stock=3):
    """kit pad: 8 DROPPERS (a dispenser would drop the items as entities instead of inserting them; found in the live test) (one item type each, `stock` slots loaded) in a row at y+2 firing SOUTH into a collector hopper line (y+2, z+1, flowing east) that ends in the
    KIT TRAY chest.  (A hopper directly under a dispenser would suck it empty - found in the live test.)  One button pulse fires all 8 once = one kit.
    Dust row on top of the dispensers (y+3), stone button on a pillar at the west end powers the dust."""
    n = len(items)
    for i, (it, c) in enumerate(items):
        dx = x + 2 * i
        W.set(dx, y + 2, z, "minecraft:dropper[facing=south,triggered=false]")
        W.tile(dx, y + 2, z, {"id": "minecraft:dropper", "Items": [{"Slot": Byte(s_), "id": it, "count": c} for s_ in range(stock)]})
        W.set(dx + 1, y + 2, z, SOLID)
    ex = x + 2 * n
    for dx in range(x, ex + 1):
        hopper(W, dx, y + 2, z + 1, facing="east")
    chest_items(W, ex + 1, y + 2, z + 1, facing="south")
    for dx in range(x, x + 2 * n):
        dust(W, dx, y + 3, z)
    fill_solid(W, x, y, z, ex + 1, y + 1, z + 1, BRK)
    W.fill(x, y + 2, z + 1, ex, y + 2, z + 1, 0)
    for dx in range(x, ex + 1):
        hopper(W, dx, y + 2, z + 1, facing="east")
    W.fill(x - 1, y + 1, z, x - 1, y + 3, z, SOLID)
    W.set(x - 1, y + 3, z + 1, "minecraft:stone_button[face=wall,facing=south,powered=false]")
    return dict(button=(x - 1, y + 3, z + 1), dispensers=[(x + 2 * i, y + 2, z) for i in range(n)], tray=(ex + 1, y + 2, z + 1), dust_start=(x, y + 3, z))


# ------------------------------------------------------------------------------------------------------------------------------ furniture helpers
def shelf_block(W, x0, z0, x1, z1, y, h=4, mat="minecraft:bookshelf"):
    W.fill(x0, y, z0, x1, y + h - 1, z1, mat)


def aisles(W, x0, x1, z0, z1, y, h=4, pitch=7):
    """N-S bookshelf rows 2 thick, aisle 5 wide (pitch 7), with a cross opening every 24 blocks in z"""
    for x in range(x0, x1 - 1, pitch):
        shelf_block(W, x, z0, x + 1, z1, y, h)
        for zc in range(z0 + 10, z1, 24):
            W.fill(x, y, zc, x + 1, y + 2, zc + 2, 0)
        W.fill(x, y + h, z0, x + 1, y + h, z1, "minecraft:dark_oak_slab[type=bottom]")


def counter(W, x0, z0, x1, z1, y, mat="minecraft:quartz_block", top="minecraft:smooth_quartz_slab[type=top]"):
    W.fill(x0, y, z0, x1, y, z1, mat)
    W.fill(x0, y + 1, z0, x1, y + 1, z1, top) if top else None


def table(W, x, y, z, w=3, d=2):
    W.fill(x, y, z, x + w - 1, y, z + d - 1, "minecraft:dark_oak_planks")
    for xx in range(x, x + w):
        for zz in range(z, z + d):
            lectern(W, xx, y + 1, zz, "south") if (xx - x) % 2 == 0 else None


def seat_row(W, x, y, z, n, facing="south"):
    for i in range(n):
        W.set(x + i, y, z, V.stairs("quartz", facing))


def pillar(W, x, z, y0, y1, mat="minecraft:quartz_pillar[axis=y]"):
    W.fill(x, y0, z, x, y1, z, mat)


def label(W, x, y, z, lines, wall="south"):
    C.sign(W, x, y, z, lines, wall=wall, wood="crimson")


def banner_wall(W, x, y, z, facing="south", color="purple"):
    W.set(x, y, z, f"minecraft:{color}_wall_banner[facing={facing}]")


def lit_floor_lattice(W, b, y, step=10, h=8):
    for x in range(b.ix0 + 6, b.ix1 - 4, step):
        for z in range(b.iz0 + 6, b.iz1 - 4, step):
            if b.free(x, z, 1, 1):
                W.set(x, y + h, z, LAMP)


# ------------------------------------------------------------------------------------------------------------------------------ the floors
def f1(b, y, k):
    W = b.W
    cx = b.cx
    # reception desks either side of the central path
    counter(W, cx - 40, 255, cx - 10, 256, y)
    counter(W, cx + 10, 255, cx + 40, 256, y)
    for x in (cx - 30, cx - 20, cx + 20, cx + 30):
        lectern(W, x, y + 2, 254, "south") if False else None
    label(W, cx - 25, y + 2, 254, ["RECEPTION", "visitors &", "new members", ""], wall="north")
    label(W, cx + 25, y + 2, 254, ["INFORMATION", "floor guide", "F1-F10 / B1-B5", ""], wall="north")
    # benches and a central ribbon of pillars (all away from the entrance path)
    for z in (215, 230, 245):
        for x0 in (cx - 60, cx + 30):
            seat_row(W, x0, y, z, 12, "south")
    for x in range(70, 330, 26):
        for z in (110, 160, 210):
            if abs(x - cx) > 20 and b.free(x, z, 1, 1):
                pillar(W, x, z, y, y + 10)
                W.set(x, y + 11, z, V.LAMP) if False else None
    # intake tube casing (the chute from F2 runs down through this hall to the B1 sorter bus)
    W.fill(59, y, 99, 61, y + 11, 101, BRK)
    W.fill(60, y, 100, 60, y + 11, 100, 0)
    for yy in range(y, y + 12):
        hopper(W, 60, yy, 100, facing="down")
    for yy in range(y + 2, y + 10):
        W.set(60, yy, 101, "minecraft:purple_stained_glass")
    label(W, 62, y + 1, 101, ["PNEUMATIC", "INTAKE TUBE", "F2 -> B1 sorter", ""], wall="south") if False else None
    label(W, 60, y + 1, 102, ["INTAKE TUBE", "F2 deposit ->", "B1 sorter", ""], wall="south") if False else None
    # lighting circuit: redstone-lamp wall
    info = lamp_wall(W, 100, y + 3, 240, 14, front="south")
    label(W, 124, y + 2, 242, ["LIGHT WALL", "lever on the", "east end block", ""], wall="south") if False else None
    b.sites["F1 reception"] = (cx, y, 250)
    b.sites["F1 lamp wall lever"] = (info["lever"][0], y, info["lever"][2] + 1)
    b.sites["F1 intake tube"] = (60, y, 104)
    b.notes.append(("lamp_wall", info["lever"], info["lamps"][0], info["lamps"][-1]))
    b.lamp_info = info
    b.sites["F1"] = (40, y, 264)


def f2(b, y, k):
    W = b.W
    # deposit terminals: 3 barrels over a hopper line feeding the chute top (60, y-1, 100)
    hopper(W, 60, y - 1, 100, facing="down")
    for x in range(61, 68):
        hopper(W, x, y - 1, 100, facing="west")
    for x in (62, 64, 66):
        barrel_(W, x, y, 100)
    W.fill(59, y - 1, 99, 59, y - 1, 101, "minecraft:smooth_quartz"); W.fill(60, y - 1, 99, 67, y - 1, 99, "minecraft:smooth_quartz"); W.fill(60, y - 1, 101, 67, y - 1, 101, "minecraft:smooth_quartz")
    for x in (62, 64, 66):
        label(W, x, y + 1, 99, ["DEPOSIT", "terminal", "drop items in", ""], wall="south") if False else None
    C.sign(W, 64, y, 98, ["DEPOSIT TERMINALS", "put items in a barrel:", "they travel to the", "B1 sorter"], rot=8)
    # retrieval lockers (manual): a row of barrels with owner signs
    for i in range(12):
        barrel_(W, 80 + 3 * i, y, 140)
        C.sign(W, 80 + 3 * i, y + 1, 140, ["LOCKER %d" % (i + 1), "manual", "retrieval", ""], rot=8) if False else None
    C.sign(W, 98, y, 138, ["RETRIEVAL LOCKERS", "manual stock - not", "an automatic", "retrieval system"], rot=8)
    counter(W, 55, y, 94, 75, y, 94) if False else None
    # waiting counters
    counter(W, 55, 108, 75, 108, y)
    counter(W, 80, 144, 118, 144, y)
    b.sites["F2 deposit terminals"] = (64, y, 102)
    b.sites["F2 retrieval lockers"] = (98, y, 142)
    b.sites["F2"] = (40, y, 264)


def f3(b, y, k):
    W = b.W
    pad = kit_pad(W, 100, y, 120)
    label(W, 100, y + 1, 122, ["KIT PAD", "press the stone", "button: 1 item from", "each dispenser"], wall="south") if False else None
    C.sign(W, 112, y, 124, ["OFFICIAL KIT PAD", "button at the west end", "kit tray at the east end", "(one press = one kit)"], rot=0)
    # eight faction kit alcoves (display chests, empty by default - the datapack hands out the real faction kits)
    names = ["BIRDS", "UNSTABLES", "ABSTRACTERS", "VEIL", "ARCHIVIST", "WILDCARDS", "HALF-BLOODS", "NEXUS"]
    for i, nme in enumerate(names):
        x = 70 + 28 * i
        counter(W, x, 170, x + 14, 170, y)
        C.sign(W, x + 7, y + 1, 171, [nme, "faction kit", "datapack gives", "the kit"], rot=0) if False else None
        label(W, x + 7, y + 1, 169, [nme, "faction kit", "(datapack)", ""], wall="north")
        chest_items(W, x + 3, y + 1, 169, "south"); chest_items(W, x + 11, y + 1, 169, "south")
    b.kit = pad
    b.sites["F3 kit pad"] = (pad["button"][0], y, pad["button"][2] + 1)
    b.sites["F3 kit tray"] = (pad["tray"][0], y, pad["tray"][2] + 1)
    b.sites["F3"] = (40, y, 264)


def f4(b, y, k):
    W = b.W
    # vault: black-concrete box 60 x 40, hidden 2x2 sticky piston door in the south wall
    x, z, w, d, h = 150, 110, 60, 40, 9
    V.room(W, x, y, z, w, d, h, wall_m="minecraft:black_concrete", door="none", lamp=True)
    door = piston_door(W, 178, y, z + d, mat="minecraft:black_concrete")
    # safe-deposit boxes: 4 rows of 40 chests against bookshelf-less walls, aisles 5 wide
    for r in range(4):
        zz = z + 3 + r * 8
        for xx in range(x + 2, x + w - 2):
            if xx % 2 == 0:
                chest_items(W, xx, y, zz, "south")
                chest_items(W, xx, y + 1, zz, "south")
            else:
                W.set(xx, y, zz, "minecraft:polished_blackstone_slab[type=bottom]")
    C.sign(W, 178, y, z + d - 2, ["VALUABLES VAULT", "access: Archivist", "staff only", ""], rot=0) if False else None
    C.sign(W, 176, y, z + d + 3, ["VALUABLES VAULT", "hidden door:", "lever in the niche", "by the bookshelves"], rot=0)
    # bookshelf cladding with the lever niche between two stacks (concealed, not invisible)
    W.fill(b.cx - 15, y, z + d + 1, b.cx - 13, y + 4, z + d + 1, "minecraft:bookshelf") if False else None
    W.fill(171, y, z + d + 1, 173, y + 4, z + d + 1, "minecraft:bookshelf")
    W.fill(175, y, z + d + 1, 177, y + 4, z + d + 1, "minecraft:bookshelf")
    W.set(175, y + 2, z + d + 1, 0) if False else None
    b.door = door
    b.sites["F4 vault outside"] = (179, y, z + d + 4)
    b.sites["F4 vault door"] = (178, y, z + d + 1)
    b.sites["F4 vault inside"] = (178, y, z + d - 2)
    b.sites["F4"] = (40, y, 264)


def f5(b, y, k):
    W = b.W
    # reading halls: bookshelf aisles (5 wide) west and east, reading tables under the open atrium in the middle (double-height feel)
    aisles(W, 60, 100, 70, 230, y, 4)
    aisles(W, 280, 330, 70, 230, y, 4)
    for x in range(115, 270, 18):
        for z in (95, 125, 155, 185):
            table(W, x, y, z, 3, 2)
            seat_row(W, x, y, z + 3, 3, "north")
    # balcony support columns (carry the F6 ring) and lamps
    for x in range(108, 275, 33):
        for z in (80, 205):
            pillar(W, x, z, y, y + 11)
    b.sites["F5 reading hall"] = (190, y, 110)
    b.sites["F5 aisle"] = (104, y, 100)
    b.sites["F5"] = (40, y, 264)


def f6(b, y, k):
    W = b.W
    # atrium hole in the F6 floor (y-1): reading hall F5 below becomes a double-height space; iron-bar railing around it
    ax0, az0, ax1, az1 = 110, 80, 270, 200
    W.fill(ax0, y - 1, az0, ax1, y - 1, az1, 0)
    for x in range(ax0 - 1, ax1 + 2):
        for z in (az0 - 1, az1 + 1):
            W.set(x, y, z, "minecraft:iron_bars"); W.set(x, y + 1, z, "minecraft:iron_bars")
    for z in range(az0 - 1, az1 + 2):
        for x in (ax0 - 1, ax1 + 1):
            W.set(x, y, z, "minecraft:iron_bars"); W.set(x, y + 1, z, "minecraft:iron_bars")
    for x in (ax0 + 40, ax0 + 80, ax0 + 120):                                      # gates in the railing so the balcony is walkable from both sides
        pass
    # galleries: bookshelf rows (aisles 5 wide) + reading nooks on the balcony ring
    aisles(W, 60, 100, 70, 230, y, 4)
    aisles(W, 280, 330, 70, 230, y, 4)
    for x in range(130, 260, 40):
        for z in (212, 225):
            table(W, x, y, z, 3, 2)
    for x in range(120, 260, 30):
        W.fill(x, y, 72, x + 2, y + 3, 72, "minecraft:bookshelf")
    b.sites["F6 gallery"] = (190, y, 215)
    b.sites["F6"] = (40, y, 264)


def f7(b, y, k):
    W = b.W
    names = ["Birds", "Unstables", "Abstracters", "Veil", "Archivist", "Wildcards", "Half-Bloods", "Nexus"]
    for i, nme in enumerate(names):
        x = 60 + 31 * i
        V.room(W, x, y, 70, 25, 22, 9, wall_m=WHITE, door="south", lamp=True)
        for xx in range(x + 1, x + 24, 3):
            W.fill(xx, y, 71, xx + 1, y + 3, 71, "minecraft:bookshelf")
            W.fill(xx, y, 88, xx + 1, y + 3, 88, "minecraft:bookshelf")
        lectern(W, x + 12, y, 80, "south")
        label(W, x + 12, y + 2, 92, [nme.upper(), "faction archive", "history & charters", ""], wall="north")
        b.sites["F7 archive " + nme] = (x + 12, y, 85)
    b.sites["F7"] = (40, y, 264)


def f8(b, y, k):
    W = b.W
    # museum: plinths with glass cases (each holds a showpiece block), timeline carpet strip, signs
    pieces = ["minecraft:amethyst_block", "minecraft:diamond_block", "minecraft:gold_block", "minecraft:netherite_block", "minecraft:emerald_block", "minecraft:lapis_block", "minecraft:iron_block", "minecraft:copper_block"]
    n = 0
    for row, z in enumerate((110, 150, 190)):
        for x in range(90, 300, 30):
            W.fill(x, y, z, x + 2, y, z + 2, "minecraft:polished_blackstone")
            W.fill(x + 1, y + 1, z + 1, x + 1, y + 1, z + 1, pieces[n % len(pieces)])
            W.fill(x, y + 1, z, x + 2, y + 3, z + 2, "minecraft:glass") if False else None
            for dx, dz in ((0, 0), (2, 0), (0, 2), (2, 2), (1, 0), (0, 1), (2, 1), (1, 2)):
                for yy in (1, 2, 3):
                    W.set(x + dx, y + yy, z + dz, "minecraft:tinted_glass") if (yy < 3 or True) and not (dx == 1 and dz == 1) else None
            W.set(x + 1, y + 2, z + 1, 0); W.set(x + 1, y + 3, z + 1, "minecraft:tinted_glass")
            label(W, x + 1, y, z + 3, ["EXHIBIT %d" % (n + 1), "", "", ""], wall="south") if False else None
            n += 1
    for z in (108, 148, 188):
        W.fill(90, y, z, 300, y, z, "minecraft:purple_carpet")
    C.sign(W, 190, y, 100, ["HISTORICAL MUSEUM", "RIFTBREK timeline", "glass cases hold", "showpiece blocks"], rot=0)
    b.sites["F8 museum"] = (190, y, 104)
    b.sites["F8"] = (40, y, 264)


def f9(b, y, k):
    W = b.W
    counter(W, 90, 120, 150, 120, y)
    counter(W, 230, 120, 290, 120, y)
    for x in range(95, 150, 8):
        lectern(W, x, y + 2, 119, "north") if False else lectern(W, x, y + 2, 120, "south")
    for x in range(235, 290, 8):
        lectern(W, x, y + 2, 120, "south")
    for i in range(6):
        V.room(W, 80 + 36 * i, y, 160, 14, 12, 8, wall_m=WHITE, door="north", lamp=True)
        table(W, 84 + 36 * i, y, 164, 3, 2)
    for x in range(100, 300, 3):
        barrel_(W, x, y, 215) if x % 2 == 0 else None
    C.sign(W, 190, y, 118, ["CREDENTIAL ADMIN", "issue / revoke /", "audit passes", "(server permissions)"], rot=0)
    b.sites["F9 credential desks"] = (120, y, 123)
    b.sites["F9"] = (40, y, 264)


def f10(b, y, k):
    W = b.W
    x, z = 130, 100
    V.room(W, x, y, z, 120, 70, 10, wall_m=WHITE, door="south", lamp=True, door_w=5)
    V.room(W, x + 4, y, z + 4, 40, 30, 10, wall_m="minecraft:purple_concrete", door="south", lamp=True)           # private library
    for xx in range(x + 6, x + 44, 3):
        W.fill(xx, y, z + 5, xx + 1, y + 4, z + 5, "minecraft:bookshelf")
    V.room(W, x + 50, y, z + 4, 30, 30, 10, wall_m="minecraft:purple_concrete", door="south", lamp=True)         # bedroom
    bed(W, x + 55, y, z + 10, "south", "purple")
    V.room(W, x + 84, y, z + 4, 30, 30, 10, wall_m="minecraft:purple_concrete", door="south", lamp=True)         # leadership archive (vault chests)
    for xx in range(x + 86, x + 112, 2):
        chest_items(W, xx, y, z + 6, "south")
    # office: desk, lectern, chairs
    counter(W, x + 50, z + 45, x + 70, z + 47, y)
    lectern(W, x + 60, y + 2, z + 46, "south")
    seat_row(W, x + 52, y, z + 52, 5, "north")
    label(W, x + 60, y + 3, z + 69 - 1, ["GRAND ARCHIVIST", "suite & office", "A.R.C.H.I.V.I.S.T.", ""], wall="north") if False else None
    C.sign(W, x + 60, y, z + 76, ["GRAND ARCHIVIST", "office & suite", "Grand Archivist TBD", ""], rot=0)
    b.sites["F10 suite"] = (x + 60, y, z + 74)
    b.sites["F10 office"] = (x + 60, y, z + 55)
    b.sites["F10"] = (40, y, 264)


# ------------------------------------------------------------------------------------------------------------------------------ underground levels
def b1(b, y, k):
    W = b.W
    lit_floor_lattice(W, b, y)
    V.room(W, 56, y, 95, 57, 14, 9, wall_m=BRK, door="west", lamp=True)
    W.fill(84, y, 94, 86, y + 2, 94, 0)                                              # second door (north)
    info = sorter_bank(W, 60, 100, y)
    intake_head(W, info, 100, y)
    overflow_guard(W, info, 100, y)
    C.sign(W, 58, y, 97, ["B1 SORTER BANK", "10 filter cells", "chests in front", "of each label"], rot=0)
    C.sign(W, 62, y, 97, ["INTAKE LEVER", "on the post", "north of the", "bus head"], rot=0) if False else None
    b.sorter = info
    for c in info["cells"]:
        b.sites["B1 chest " + c["item"].split(":")[1]] = (c["chest"][0], y, c["chest"][2] - 1)
    b.sites["B1 sorter aisle"] = (62, y, 97)
    b.sites["B1 intake lever"] = (60, y, 98)
    b.sites["B1 tail chest"] = (info["tail_chest"][0], y, info["tail_chest"][2] - 1)
    b.sites["B1"] = (40, y, 100) if False else (40, y, 90)
    # open the hall wall west of the room toward the stairwell hall is the whole storey (open), sites reachable through the doors


def b2(b, y, k):
    W = b.W
    lit_floor_lattice(W, b, y)
    # bulk storage: 4 rows x 48 single chests (static racks, no hoppers), aisles 5 wide
    for r in range(4):
        z = 90 + 14 * r
        for x in range(70, 70 + 2 * 48, 2):
            vchest(W, x, y, z, "south")
            W.set(x + 1, y, z, "minecraft:polished_blackstone_slab[type=bottom]")
        for x in range(70, 166, 12):
            C.sign(W, x, y + 1, z - 1, ["BULK %d-%d" % (r + 1, (x - 70) // 12 + 1), "static rack", "", ""], wall="north", wood="crimson") if False else None
    C.sign(W, 120, y, 86, ["B2 BULK STORAGE", "192 static chests", "(no hoppers)", ""], rot=0)
    # shulker processing racks: purple shulker boxes (empty) on tables; labelled tested/untested
    V.room(W, 200, y, 90, 60, 40, 9, wall_m=BRK, door="south", lamp=True)
    for i in range(10):
        W.set(205 + 5 * i, y, 100, "minecraft:purple_shulker_box[facing=up]")
        W.set(205 + 5 * i, y, 110, "minecraft:black_shulker_box[facing=up]")
        W.set(205 + 5 * i, y, 120, "minecraft:white_shulker_box[facing=up]")
    C.sign(W, 228, y, 96, ["SHULKER STATION", "racks: purple=untested", "black=tested  white=empty", "unloader: NOT BUILT"], rot=0)
    b.sites["B2 bulk aisle"] = (100, y, 87)
    b.sites["B2 shulker station"] = (230, y, 128)
    b.sites["B2"] = (40, y, 90)


def b3(b, y, k):
    W = b.W
    lit_floor_lattice(W, b, y)
    V.room(W, 56, y, 145, 72, 12, 9, wall_m=BRK, door="west", lamp=True)
    W.fill(80, y, 144, 82, y + 2, 144, 0)
    sm = smelter_bank(W, 60, 151, y)
    cr = crafter_cell(W, 104, 151, y)
    C.sign(W, 58, y, 148, ["B3 SMELTER BANK", "SMELT IN barrel", "(smeltables only)", "6 furnace 2 blast"], rot=0)
    C.sign(W, 106, y, 148, ["AUTOCRAFTER", "stone -> stone bricks", "lever = pulse", ""], rot=0)
    b.smelter, b.crafter = sm, cr
    b.sites["B3 smelter aisle"] = (62, y, 149)
    b.sites["B3 crafter"] = (104, y, 149)
    b.sites["B3"] = (40, y, 148)


def rail_line(W, x0, z0, x1, z1, y, lane):
    """straight lane at stand y: rail (powered every 3rd with a redstone block) or 3-wide blue ice"""
    ax = "east_west" if z0 == z1 else "north_south"
    pts = [(x, z0) for x in range(min(x0, x1), max(x0, x1) + 1)] if z0 == z1 else [(x0, z) for z in range(min(z0, z1), max(z0, z1) + 1)]
    for i, (x, z) in enumerate(pts):
        W.fill(x - (0 if ax == "north_south" else 0), y, z, x, y + 4, z, 0) if False else None
        if lane == "rail":
            W.set(x, y - 1, z, "minecraft:redstone_block" if i % 3 == 0 else "minecraft:stone_bricks")
            W.set(x, y, z, f"minecraft:powered_rail[powered=true,shape={ax},waterlogged=false]" if i % 3 == 0 else f"minecraft:rail[shape={ax},waterlogged=false]")
        else:
            for d in (-1, 0, 1):
                xx, zz = (x, z + d) if ax == "east_west" else (x + d, z)
                W.set(xx, y - 1, zz, "minecraft:blue_ice")


def b4(b, y, k):
    W = b.W
    lit_floor_lattice(W, b, y)
    cx, cz = b.cx, b.cz
    rail_line(W, b.ix0, cz - 4, b.ix1, cz - 4, y, "rail")
    rail_line(W, b.ix0, cz + 4, b.ix1, cz + 4, y, "ice")
    rail_line(W, cx - 4, b.iz0, cx - 4, cz - 40, y, "rail")
    rail_line(W, cx + 4, b.iz0, cx + 4, cz - 40, y, "ice")
    rail_line(W, cx - 4, cz + 40, cx - 4, b.iz1, y, "rail")
    rail_line(W, cx + 4, cz + 40, cx + 4, b.iz1, y, "ice")
    # freight station: platform with loading counters beside the E-W rail
    W.fill(cx - 30, y, cz - 10, cx + 30, y, cz - 7, "minecraft:polished_blackstone_bricks")
    for x in range(cx - 28, cx + 28, 8):
        counter(W, x, cz - 9, x + 3, cz - 9, y + 1, mat="minecraft:black_concrete", top=None)
    C.sign(W, cx, y + 1, cz - 8, ["FREIGHT STATION", "rail y=101 (E-W lane)", "ice lane 8 blocks south", "N-S lanes end 40 short"], rot=0)
    b.sites["B4 freight station"] = (cx, y + 1, cz - 8) if False else (cx, y, cz - 6)
    b.sites["B4"] = (40, y, 90)


def b5(b, y, k):
    W = b.W
    lit_floor_lattice(W, b, y)
    for r in range(3):
        z = 90 + 12 * r
        for x in range(70, 70 + 2 * 40, 2):
            vchest(W, x, y, z, "south")
            W.set(x + 1, y, z, "minecraft:polished_blackstone_slab[type=bottom]")
    # overflow vault + maintenance corridor with signs
    V.room(W, 200, y, 90, 40, 24, 9, wall_m=BRK, door="south", lamp=True)
    for x in range(204, 236, 2):
        vchest(W, x, y, 94, "south")
    C.sign(W, 120, y, 86, ["B5 BACKUP", "OVERFLOW", "MAINTENANCE", "static chests"], rot=0)
    C.sign(W, 220, y, 118, ["OVERFLOW VAULT", "manual transfer from", "B1 tail / B3 overflow", ""], rot=0)
    b.sites["B5 backup aisle"] = (100, y, 87)
    b.sites["B5 overflow vault"] = (220, y, 117)
    b.sites["B5"] = (40, y, 90)


def build(out):
    b = Building(KEY)
    b.terrain(); b.shell(); b.facade()
    b.floors({1: f1, 2: f2, 3: f3, 4: f4, 5: f5, 6: f6, 7: f7, 8: f8, 9: f9, 10: f10}, {1: b1, 2: b2, 3: b3, 4: b4, 5: b5})
    b.transit_stubs(level=4)
    path = b.save(out)
    ox, oz = b.ox, b.oz
    # block-update "nudge" list: a world written straight into region files gets no neighbour updates, so redstone state is stale until each component is re-placed
    # (a Litematica paste does not need this).  Order: dust, torches, comparators, repeaters.
    cmds = {"wire": [], "torch": [], "comp": [], "rep": [], "hop": []}
    for idx, (nm, pr) in enumerate(b.W.palette):
        kind = {"minecraft:hopper": "hop", "minecraft:redstone_wire": "wire", "minecraft:redstone_torch": "torch", "minecraft:comparator": "comp", "minecraft:repeater": "rep"}.get(nm)
        if not kind:
            continue
        st = nm + ("[" + ",".join("%s=%s" % kv for kv in pr.items() if kv[0] not in ("power", "east", "west", "north", "south") or kind != "wire") + "]" if pr else "")
        if kind == "wire":
            st = nm
        for (yy, zz, xx) in np.argwhere(b.W.a == idx):
            if kind == "hop" and (int(xx), int(yy), int(zz)) in b.W.tile_pos:
                continue                                                          # hoppers that hold filter tokens must not be broken
            X, Y, Z = int(xx) + ox, int(yy) - 64, int(zz) + oz
            cmds[kind].append("setblock %d %d %d minecraft:air" % (X, Y, Z))
            cmds[kind].append("setblock %d %d %d %s" % (X, Y, Z, st))
    with open(os.path.join(out, "nudge.txt"), "w") as f:
        for kk in ("wire", "torch", "comp", "rep", "wire", "hop"):
            f.write("\n".join(cmds[kk]) + "\n")
    def w(p):
        return [p[0] + ox, p[1] - 64, p[2] + oz]
    m = dict(origin=[ox, oz], sorter=dict(head=w(b.sorter["head"]), lever=w(b.sorter["lever"]), lock_rep=w(b.sorter["lock_rep"]), tail=w(b.sorter["tail_chest"]),
                                           cells=[dict(item=c["item"], F=w(c["F"]), O=w(c["O"]), chest=w(c["chest"]), D1=w(c["D1"]), D2=w(c["D2"]), rep=w(c["rep"]), dust=[w(d) for d in c["dust"]]) for c in b.sorter["cells"]],
                                           guard={k: w(v) for k, v in b.sorter["guard"].items()}),
             terminal=dict(barrels=[w((x, b.fy(2), 100)) for x in (62, 64, 66)]),
             smelter=dict(head_barrel=w(b.smelter["intake_barrel"]), overflow=w(b.smelter["overflow"]), units=[{k: (w(v) if isinstance(v, tuple) else v) for k, v in u.items()} for u in b.smelter["units"]]),
             crafter={k: w(v) for k, v in b.crafter.items()},
             door=dict(lever=w(b.door["lever"]), pistons=[w(p) for p in b.door["pistons"]], doorway=[w(p) for p in b.door["doorway"]], torch=w(b.door["torch"])),
             lamps=dict(lever=w(b.lamp_info["lever"]), lamps=[w(p) for p in b.lamp_info["lamps"]], dust=[w(p) for p in b.lamp_info["dust"]]),
             kit=dict(button=w(b.kit["button"]), tray=w(b.kit["tray"]), dispensers=[w(p) for p in b.kit["dispensers"]], dust_start=w(b.kit["dust_start"])))
    json.dump(m, open(os.path.join(out, "machines.json"), "w"), indent=1)
    return path


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else ".")
