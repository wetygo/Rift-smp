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
from .nbt import Byte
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


def comparator(W, x, y, z, facing, mode="compare"):
    W.set(x, y, z, f"minecraft:comparator[facing={facing},mode={mode},powered=false]")


def repeater(W, x, y, z, facing, delay=1):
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
