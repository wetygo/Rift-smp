"""The Vanguard Exchange: an original, fully furnished, walkable crew district in the RIFTBREK HQ.

Site: world X 8400, Y 76 (ground), Z 8640  (= HQ-local x 208, z 448), between the Wildcards wing, the plaza and the east-west road.
All coordinates below are Exchange-local: ex = world X - 8400, ez = world Z - 8640, ey = world Y - 76 (ey 0 = ground layer, a player stands at ey 1).

Buildings
  Crew Quarters  (2 decks, 20 suites)        ex 44..79  ez  4..26
  Commons        (dining hall + kitchen, operations deck above)   ex 4..38  ez 4..26
  Foundry        (4 hopper-fed smelting lines + workshop)          ex 46..81 ez 38..66
  Greenhouse     (glass barrel vault, 4 crop beds)                 ex 16..36 ez 38..82
Everything is vanilla: hoppers, barrels, furnaces / blast furnaces / smokers, farmland and water.  No command blocks, no mods."""
import math
import numpy as np
from . import layout as L
from . import build_common as C

GT = L.GROUND_TOP

AIR = "minecraft:air"
BRK = "minecraft:polished_blackstone_bricks"
BRKC = "minecraft:cracked_polished_blackstone_bricks"
PB = "minecraft:polished_blackstone"
DT = "minecraft:deepslate_tiles"
TRIM = "minecraft:waxed_weathered_cut_copper"
TRIMS = "minecraft:waxed_weathered_cut_copper_slab[type=bottom,waterlogged=false]"
GLASS = "minecraft:light_blue_stained_glass"
CLEAR = "minecraft:glass"
LAMP = "minecraft:sea_lantern"
OAKP = "minecraft:dark_oak_planks"
SPRP = "minecraft:spruce_planks"
STONE = "minecraft:smooth_stone"
GRASS = "minecraft:grass_block[snowy=false]"
PATH = "minecraft:polished_blackstone_bricks"
DIRT = "minecraft:dirt"

DEST = []        # (name, ex, ey, ez): standing (feet) cell that must be reachable on foot
MACH = []        # machine records for the test / the operating instructions
SIGNS = []


class S:
    def __init__(self, W, ox, oz):
        self.W, self.ox, self.oz = W, ox, oz

    def set(self, x, y, z, b):
        self.W.set(self.ox + x, GT + y, self.oz + z, b)

    def fill(self, x0, y0, z0, x1, y1, z1, b):
        self.W.fill(self.ox + x0, GT + y0, self.oz + z0, self.ox + x1, GT + y1, self.oz + z1, b)

    def get(self, x, y, z):
        return self.W.get(self.ox + x, GT + y, self.oz + z)

    def sign(self, x, y, z, lines, wall=None, rot=0, wood="birch", color="black"):
        C.sign(self.W, self.ox + x, GT + y, self.oz + z, lines, rot=rot, wall=wall, wood=wood, color=color)
        SIGNS.append((x, y, z, [l for l in lines if l]))

    def tile(self, x, y, z, d):
        self.W.tile(self.ox + x, GT + y, self.oz + z, d)


def dest(name, x, y, z):
    DEST.append((name, x, y, z))


def st(kind, facing, half="bottom"):
    return C.stairs(kind, facing, half)


def slab(kind, typ="bottom"):
    return f"minecraft:{kind}_slab[type={typ},waterlogged=false]"


def door(s, x, y, z, facing, hinge="left", wood="dark_oak"):
    s.set(x, y, z, f"minecraft:{wood}_door[facing={facing},half=lower,hinge={hinge},open=false,powered=false]")
    s.set(x, y + 1, z, f"minecraft:{wood}_door[facing={facing},half=upper,hinge={hinge},open=false,powered=false]")


def wdoor(s, x, z, axis, n=1, y=1, ypass=None):
    """door(s) through a wall.  axis 'x': the wall runs along x at row z (the passage runs along z), 'z': wall runs along z at column x (passage along x).
    n = 1 or 2 cells wide (starting at x / z).  Door cell columns are cut 3 high and framed by copper trim; sign above."""
    for i in range(n):
        xx, zz = (x + i, z) if axis == "x" else (x, z + i)
        s.fill(xx, y, zz, xx, y + 1, zz, AIR)
        door(s, xx, y, zz, "south" if axis == "x" else "east", "left" if i == 0 else "right")
        s.set(xx, y + 2, zz, GLASS)                                  # transom window above the door
    ends = [(x - 1, z), (x + n, z)] if axis == "x" else [(x, z - 1), (x, z + n)]
    for (xx, zz) in ends:
        s.fill(xx, y, zz, xx, y + 2, zz, TRIM)
    for i in range(n):
        xx, zz = (x + i, z) if axis == "x" else (x, z + i)
        s.set(xx, y + 3, zz, TRIM)


def bed(s, x, y, z, facing, color):
    """foot at (x,z); the head is one cell toward `facing`."""
    dx, dz = {"north": (0, -1), "south": (0, 1), "east": (1, 0), "west": (-1, 0)}[facing]
    s.set(x, y, z, f"minecraft:{color}_bed[facing={facing},occupied=false,part=foot]")
    s.set(x + dx, y, z + dz, f"minecraft:{color}_bed[facing={facing},occupied=false,part=head]")


def barrel(s, x, y, z, facing="up", items=None):
    s.set(x, y, z, f"minecraft:barrel[facing={facing},open=false]")
    if items:
        s.tile(x, y, z, {"id": "minecraft:barrel", "Items": [{"Slot": C.Byte(i), "id": nm, "count": c} for i, (nm, c) in enumerate(items)]})


def chest(s, x, y, z, facing, items=None):
    s.set(x, y, z, f"minecraft:chest[facing={facing},type=single,waterlogged=false]")
    if items:
        s.tile(x, y, z, {"id": "minecraft:chest", "Items": [{"Slot": C.Byte(i), "id": nm, "count": c} for i, (nm, c) in enumerate(items)]})


def lantern_hang(s, x, y, z):
    s.set(x, y, z, "minecraft:lantern[hanging=true,waterlogged=false]")


def lamp_post(s, x, z):
    s.fill(x, 1, z, x, 3, z, TRIM)
    s.set(x, 4, z, LAMP)
    s.set(x, 0, z, PB)


def seat(s, x, y, z, facing, kind="dark_oak"):
    """a stair used as a chair / bench: the high back is on the `facing` side"""
    s.set(x, y, z, st(kind, facing))


def flight(s, x, y, z, direction, n, kind, pitch, slab_y):
    """straight flight of n steps rising toward `direction`; step i at (x+i*dx, y+i, z+i*dz) (top step in the cell of the floor slab).
    Clears the slab cells whose headroom would be short, fills the support below each step."""
    dx, dz = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}[direction]
    for i in range(n):
        xx, yy, zz = x + i * dx, y + i, z + i * dz
        s.set(xx, yy, zz, st(kind, direction))
        if yy - 1 >= 1:
            s.fill(xx, 1, zz, xx, yy - 1, zz, BRK)
        if n - 4 <= i <= n - 2:
            s.set(xx, slab_y, zz, AIR)                      # headroom over the flight (the 1.8 high body is already rising while it still stands under the cell behind)
    s.set(x + (n - 1) * dx, y + n - 1, z + (n - 1) * dz, st(kind, direction))


# ------------------------------------------------------------------------------------------------------------------------
def block(s, x0, z0, x1, z1, floors, pitch, pil, floor0, floorup, roof, win=None, pil_z=None, name=""):
    """a hollow multi-storey block: BRK walls, copper pilasters every `pil` cells, light-blue framed windows, string courses, lit roof, parapet"""
    H = floors * pitch
    lo, hi = win if win else (2, pitch - 2)
    s.fill(x0, 1, z0, x1, H + 1, z1, AIR)
    s.fill(x0, 0, z0, x1, 0, z1, floor0)
    s.fill(x0, 1, z0, x1, H, z1, BRK)
    s.fill(x0 + 1, 1, z0 + 1, x1 - 1, H - 1, z1 - 1, AIR)
    for k in range(1, floors):
        s.fill(x0 + 1, k * pitch, z0 + 1, x1 - 1, k * pitch, z1 - 1, floorup)
    if floors > 1:                                           # ceiling panel lights of the lower decks (flush in the deck slab)
        for k in range(1, floors):
            for x in range(x0 + 3, x1 - 1, 6):
                for z in range(z0 + 3, z1 - 1, 5):
                    s.set(x, k * pitch, z, LAMP)
    s.fill(x0 + 1, H, z0 + 1, x1 - 1, H, z1 - 1, roof)
    for x in range(x0 + 1, x1 - 1, 4):                       # roof lamps: the white dots of the exterior and the ceiling light of the top deck
        for z in range(z0 + 2, z1 - 1, 4):
            s.set(x, H, z, LAMP)
    for k in range(floors + 1):
        yy = k * pitch
        s.fill(x0, yy, z0, x1, yy, z0, TRIM); s.fill(x0, yy, z1, x1, yy, z1, TRIM)
        s.fill(x0, yy, z0, x0, yy, z1, TRIM); s.fill(x1, yy, z0, x1, yy, z1, TRIM)
    pz = pil_z or pil
    px = [x for x in range(x0, x1 + 1) if (x - x0) % pil == 0 or x == x1]
    pzs = [z for z in range(z0, z1 + 1) if (z - z0) % pz == 0 or z == z1]
    for x in px:
        s.fill(x, 1, z0, x, H, z0, TRIM); s.fill(x, 1, z1, x, H, z1, TRIM)
    for z in pzs:
        s.fill(x0, 1, z, x0, H, z, TRIM); s.fill(x1, 1, z, x1, H, z, TRIM)
    for k in range(floors):
        for x in range(x0 + 1, x1):
            if x in px:
                continue
            for z in (z0, z1):
                s.fill(x, k * pitch + lo, z, x, k * pitch + hi, z, GLASS)
        for z in range(z0 + 1, z1):
            if z in pzs:
                continue
            for x in (x0, x1):
                s.fill(x, k * pitch + lo, z, x, k * pitch + hi, z, GLASS)
    s.fill(x0, H + 1, z0, x1, H + 1, z0, BRK); s.fill(x0, H + 1, z1, x1, H + 1, z1, BRK)
    s.fill(x0, H + 1, z0, x0, H + 1, z1, BRK); s.fill(x1, H + 1, z0, x1, H + 1, z1, BRK)
    return H


def roof_hatch(s, x, z, y_floor_top, H, facing):
    """interior ladder from a floor up to a spruce hatch in the roof slab, so the roof (skylights, chimneys) can be maintained on foot"""
    bx, bz = {"east": (x - 1, z), "west": (x + 1, z), "south": (x, z - 1), "north": (x, z + 1)}[facing]
    for y in range(y_floor_top, H):
        s.set(x, y, z, f"minecraft:ladder[facing={facing},waterlogged=false]")
    s.set(x, H, z, f"minecraft:spruce_trapdoor[facing={facing},half=bottom,open=false,powered=false,waterlogged=false]")
    s.set(x, H + 1, z, AIR)
    dest("roof hatch ladder foot", x, y_floor_top, z)


# ------------------------------------------------------------------------------------------------------------------------
def suite(s, a, row, k, num, bed_color, rug, door_dx):
    """one crew suite: interior 6 wide (a..a+5) x 8 deep.  row 'N' (back wall z=4, door in z=13) or 'S' (back wall z=26, door in z=17); k = deck (0 ground, 1 upper)"""
    pitch = 5
    yf = k * pitch                      # floor slab
    y = yf + 1                          # standing y
    bz, dz = (5, 1) if row == "N" else (25, -1)
    back = "north" if row == "N" else "south"
    toward = "south" if row == "N" else "north"
    Z = lambda d: bz + dz * d
    # beds head to the back wall, one at each end, bedside storage between the bed and the window
    bed(s, a, y, Z(1), back, bed_color)
    bed(s, a + 5, y, Z(1), back, bed_color)
    barrel(s, a + 1, y, Z(0), toward)
    chest(s, a + 4, y, Z(0), toward)
    # desk under the window: crafting table + lectern, a chair
    s.set(a + 2, y, Z(0), "minecraft:crafting_table")
    s.set(a + 3, y, Z(0), f"minecraft:lectern[facing={toward},has_book=false,powered=false]")
    seat(s, a + 2, y, Z(1), toward if False else ("south" if row == "N" else "north"))
    # the chair back is on the far (corridor) side so the sitter faces the desk
    s.set(a + 2, y, Z(1), st("dark_oak", "south" if row == "N" else "north"))
    # rug and light
    for d in range(3, 6):
        for x in (a + 2, a + 3):
            s.set(x, y, Z(d), f"minecraft:{rug}_carpet")
    lantern_hang(s, a + 3, yf + pitch - 1, Z(4))
    s.set(a + 4, y, Z(7), "minecraft:flower_pot" if False else "minecraft:potted_fern")
    s.set(a + 1, y, Z(7), "minecraft:barrel[facing=" + toward + ",open=false]")
    # door + number
    dxx = a + door_dx
    zd = Z(8)
    s.set(dxx, y, zd, AIR)
    door(s, dxx, y, zd, "south" if row == "N" else "north", "left")
    s.sign(dxx, y + 3, Z(9), ["SUITE %s%02d" % ("U" if k else "G", num), "crew quarters", "", ""], wall=("south" if row == "N" else "north"))
    nm = "suite %s%02d" % ("U" if k else "G", num)
    dest(nm + " bed", a + 1, y, Z(1)); dest(nm + " storage", a + 4, y, Z(1)); dest(nm + " desk", a + 3, y, Z(1))
    return nm


def quarters(s):
    x0, z0, x1, z1, pitch = 44, 4, 79, 26, 5
    H = block(s, x0, z0, x1, z1, 2, pitch, 7, PB, OAKP, DT, pil_z=11)
    colors = ["cyan", "blue", "purple", "light_blue", "green", "lime", "yellow", "red", "magenta", "orange"]
    rugs = ["cyan", "blue", "purple", "light_blue", "green", "lime", "yellow", "red", "magenta", "orange"]
    for k in range(2):
        yf = k * pitch
        # partitions between suites and along the corridor
        for xp in (51, 58, 65, 72):
            s.fill(xp, yf + 1, 5, xp, yf + pitch - 1, 12, BRK)
            s.fill(xp, yf + 1, 18, xp, yf + pitch - 1, 25, BRK)
        s.fill(45, yf + 1, 13, 78, yf + pitch - 1, 13, BRK)
        s.fill(45, yf + 1, 17, 78, yf + pitch - 1, 17, BRK)
        num = 1
        for j, a in enumerate((45, 52, 59, 66, 73)):
            suite(s, a, "N", k, num, colors[(j + k * 3) % 10], rugs[(j + 2 + k) % 10], 0 if j == 4 else 2); num += 1
        for j, a in enumerate((45, 52, 59, 66, 73)):
            suite(s, a, "S", k, num, colors[(j + 5 + k * 3) % 10], rugs[(j + 7 + k) % 10], 0 if j == 0 else 2); num += 1
        # corridor: floor stripe, hung lamps, directional signs
        for x in range(46, 78, 6):
            lantern_hang(s, x, yf + pitch - 1, 15)
        s.fill(45, yf + 1, 15, 78, yf + 1, 15, "minecraft:gray_carpet")
        for z in (14, 16):                                     # let the carpet runner not cover the stair feet
            pass
    # stairs: east end (lane z=14, rises east), west end (lane z=16, rises west)
    flight(s, 74, 1, 14, "east", pitch, "polished_blackstone_brick", pitch, pitch)
    flight(s, 50, 1, 16, "west", pitch, "polished_blackstone_brick", pitch, pitch)
    # entrances: west main door (2 wide, into the corridor), east fire door
    wdoor(s, 44, 14, "z", 2)
    wdoor(s, 79, 15, "z", 1)
    s.sign(43, 4, 13, ["CREW QUARTERS", "20 suites, 2 decks", "", ""], wall="west")
    s.sign(43, 4, 17, ["CREW QUARTERS", "main entrance", "", ""], wall="west")
    # roof ladder on the upper deck, west end of the corridor
    roof_hatch(s, 45, 15, pitch + 1, H, "east")
    dest("quarters main entrance", 43, 1, 14)
    dest("quarters ground corridor west", 46, 1, 15)
    dest("quarters ground corridor east", 73, 1, 15)
    dest("quarters fire door outside", 80, 1, 15)
    dest("quarters upper corridor west", 46, 6, 15)
    dest("quarters upper corridor east", 77, 6, 15)
    dest("quarters east stair foot", 73, 1, 14)
    dest("quarters east stair head", 78, 6, 15)
    dest("quarters west stair foot", 51, 1, 16)
    dest("quarters west stair head", 45, 6, 16)
    # skylight over the corridor: none (suites are lit by windows and lamps); roof is walkable via the hatch
    return H


# ------------------------------------------------------------------------------------------------------------------------
def kitchen_line(s):
    """the kitchen smoker line against the east wall: feed barrel -> hopper -> smoker -> hopper -> output barrel; fuel barrel -> hopper -> smoker side"""
    x, z = 37, 8
    barrel(s, x, 1, z, "west")                                   # output barrel
    C.hopper(s.W, s.ox + x, GT + 2, s.oz + z, "down")
    s.set(x, 3, z, "minecraft:smoker[facing=west,lit=false]")
    C.hopper(s.W, s.ox + x, GT + 4, s.oz + z, "down")
    barrel(s, x, 5, z, "west")                                   # feed barrel
    C.hopper(s.W, s.ox + x, GT + 3, s.oz + z + 1, "north")         # fuel hopper into the smoker side (north)
    barrel(s, x, 4, z + 1, "west")                               # fuel barrel
    s.fill(x, 1, z - 1, x, 5, z - 1, TRIM)                       # pylon with the label
    s.fill(x, 1, z + 2, x, 5, z + 2, TRIM)
    s.sign(x - 1, 3, z - 1, ["KITCHEN LINE", "smoker", "top: raw food", "bottom: cooked"], wall="west")
    s.sign(x - 1, 3, z + 2, ["FUEL", "coal / charcoal", "side barrel", ""], wall="west")
    MACH.append(dict(name="kitchen smoker", kind="smoker", furnace=(x, 3, z), feed=(x, 5, z), fuel=(x, 4, z + 1), out=(x, 1, z), stand=(x - 1, 1, z), recipe=("minecraft:beef", "minecraft:cooked_beef")))
    dest("kitchen smoker stand", x - 1, 1, z)
    dest("kitchen fuel stand", x - 1, 1, z + 1)


def commons(s):
    x0, z0, x1, z1, pitch = 4, 4, 38, 26, 6
    H = block(s, x0, z0, x1, z1, 2, pitch, 7, DT, OAKP, DT, pil_z=11)
    # --- ground deck: dining hall (5..26) | serving wall x=27 | kitchen (28..37)
    s.fill(27, 1, 5, 27, pitch - 1, 25, BRK)
    s.fill(27, 1, 14, 27, 3, 16, AIR)                           # serving opening, 3 wide
    s.fill(27, 4, 14, 27, 5, 16, BRK)
    for z in (14, 16):
        s.set(26, 1, z, st("dark_oak", "west"))                   # counter ends
    s.fill(26, 1, 13, 26, 1, 13, slab("dark_oak"))
    s.fill(26, 1, 17, 26, 1, 17, slab("dark_oak"))
    # long tables with benches
    for tx0 in (8, 17):
        for tz in (10, 18):
            s.fill(tx0, 1, tz, tx0 + 5, 1, tz, OAKP)
            for x in range(tx0, tx0 + 6):
                s.set(x, 1, tz - 1, st("dark_oak", "north"))
                s.set(x, 1, tz + 1, st("dark_oak", "south"))
            for x in (tx0 + 1, tx0 + 4):
                s.set(x, 2, tz, "minecraft:candle[candles=2,lit=true,waterlogged=false]")
            s.set(tx0 + 2, 2, tz, "minecraft:potted_poppy")
            lantern_hang(s, tx0 + 2, pitch - 1, tz); lantern_hang(s, tx0 + 3, pitch - 1, tz)
    dest("dining bench A", 9, 1, 12)          # in the aisle between the table rows
    dest("dining bench B", 20, 1, 14)
    # side tables for two along the west wall
    for z in (13, 14, 15, 16):
        s.set(5, 1, z, OAKP) if z in (13, 16) else None
    # hall entrance: south wall double door onto the courtyard; kitchen service door east wall; hatch to the roof from the ops deck
    wdoor(s, 14, 26, "x", 2)
    s.sign(14, 4, 27, ["DINING HALL", "", "", ""], wall="south")
    s.sign(16, 4, 27, ["COMMONS", "mess hall - kitchen", "operations above", ""], wall="south")
    wdoor(s, 38, 20, "z", 1)
    s.sign(39, 4, 20, ["KITCHEN", "service door", "", ""], wall="east")
    dest("commons entrance inside", 14, 1, 24); dest("commons entrance outside", 14, 1, 28); dest("kitchen service door outside", 39, 1, 20)
    # kitchen furnishing
    for x, name in ((28, "minecraft:composter[level=0]"), (29, "minecraft:crafting_table"), (30, "minecraft:cartography_table"),
                    (31, "minecraft:smoker[facing=south,lit=false]"), (32, "minecraft:furnace[facing=south,lit=false]"), (33, "minecraft:furnace[facing=south,lit=false]"),
                    (34, "minecraft:blast_furnace[facing=south,lit=false]")):
        s.set(x, 1, 5, name)
    s.set(35, 1, 5, "minecraft:water_cauldron[level=3]")
    for x in range(28, 38):                                     # cold storage along the south wall
        barrel(s, x, 1, 25, "north")
    for x in (28, 30, 32, 34, 36):
        barrel(s, x, 2, 25, "north")
    s.fill(30, 1, 13, 34, 1, 17, "minecraft:dark_oak_planks")      # central prep island
    s.fill(31, 1, 14, 33, 1, 16, "minecraft:dark_oak_planks")
    s.set(32, 2, 15, "minecraft:potted_azalea_bush")
    for x in (31, 33):
        s.set(x, 2, 14, "minecraft:candle[candles=1,lit=true,waterlogged=false]")
    s.set(30, 1, 15, "minecraft:cauldron")
    s.set(34, 1, 15, "minecraft:barrel[facing=up,open=false]")
    for z, x in ((10, 32), (20, 32)):
        lantern_hang(s, x, pitch - 1, z)
    kitchen_line(s)
    dest("kitchen counter", 30, 1, 6); dest("kitchen island W", 29, 1, 15); dest("kitchen island E", 35, 1, 16); dest("kitchen food store", 32, 1, 24)
    # --- stairs to the operations deck: two flights on the west side
    flight(s, 6, 1, 5, "east", pitch, "dark_oak", pitch, pitch)
    flight(s, 6, 1, 25, "east", pitch, "dark_oak", pitch, pitch)
    dest("stair A foot", 5, 1, 5); dest("stair B foot", 5, 1, 24)
    dest("stair A head", 12, 7, 5); dest("stair B head", 12, 7, 24)
    # --- operations deck (upper): floor y=6 (surface 7), standing y=7
    y = pitch + 1
    ops_stations = [
        (14, "DISPATCH", "minecraft:lectern[facing=south,has_book=false,powered=false]", "minecraft:bell[attachment=floor,facing=south,powered=false]"),
        (19, "LOGISTICS", "minecraft:cartography_table", "minecraft:barrel[facing=up,open=false]"),
        (24, "ENGINEERING", "minecraft:crafting_table", "minecraft:anvil[facing=east]"),
        (29, "QUARTERMASTER", "minecraft:barrel[facing=south,open=false]", "minecraft:chest[facing=south,type=single,waterlogged=false]"),
        (34, "MEDICAL", "minecraft:brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]", "minecraft:cauldron"),
    ]
    for (x, label, b1, b2) in ops_stations:
        s.set(x, y, 5, b1); s.set(x + 1, y, 5, b2)
        s.set(x, y, 7, st("dark_oak", "north"))
        dest("ops " + label.lower(), x, y, 6)
    # wall signs on the north wall above each station (north wall face is at z=4 -> sign in z=5 attached to it; stations are 1 deeper, so place the sign two high)
    for (x, label, b1, b2) in ops_stations:
        s.sign(x, y + 2, 5, [label, "", "", ""], wall="south")
    # central briefing floor-map: the Exchange plan in coloured concrete (11 x 7) with a ring of seats
    mx, mz = 13, 11
    s.fill(mx - 1, y - 1, mz - 1, mx + 21, y - 1, mz + 9, "minecraft:black_concrete")
    s.fill(mx, y - 1, mz, mx + 20, y - 1, mz + 8, "minecraft:green_concrete")
    s.fill(mx + 12, y - 1, mz + 1, mx + 18, y - 1, mz + 3, "minecraft:blue_concrete")          # quarters
    s.fill(mx + 1, y - 1, mz + 1, mx + 7, y - 1, mz + 3, "minecraft:orange_concrete")          # commons
    s.fill(mx + 12, y - 1, mz + 5, mx + 18, y - 1, mz + 7, "minecraft:red_concrete")           # foundry
    s.fill(mx + 1, y - 1, mz + 5, mx + 6, y - 1, mz + 7, "minecraft:lime_concrete")            # greenhouse
    s.fill(mx + 9, y - 1, mz, mx + 10, y - 1, mz + 8, "minecraft:gray_concrete")               # spine
    for x in range(mx - 1, mx + 22):
        s.set(x, y, mz - 2, st("dark_oak", "north")) if x % 2 == 0 else None
        s.set(x, y, mz + 10, st("dark_oak", "south")) if x % 2 == 0 else None
    for x in (mx + 4, mx + 15, mx + 4, mx + 15):
        pass
    s.set(mx + 10, y, mz + 4, "minecraft:lectern[facing=south,has_book=false,powered=false]")
    # ops signs and lights
    for x in range(8, 36, 7):
        for z in (9, 17, 23):
            lantern_hang(s, x, 2 * pitch - 1, z)
    # skylights over the briefing floor: three 4x7 openings framed in copper
    for sx_ in (9, 19, 29):
        s.fill(sx_, H, 12, sx_ + 4, H, 18, CLEAR)
        for x in range(sx_ - 1, sx_ + 6):
            s.set(x, H, 11, TRIM); s.set(x, H, 19, TRIM)
        for z in range(11, 20):
            s.set(sx_ - 1, H, z, TRIM); s.set(sx_ + 5, H, z, TRIM)
        s.fill(sx_, H + 1, 12, sx_ + 4, H + 1, 18, AIR)
    # a signage board and the roof hatch
    roof_hatch(s, 5, 15, pitch + 1, H, "east")
    s.sign(5, y + 1, 18, ["OPERATIONS", "dispatch - logistics", "engineering - medical", ""], wall="east")
    for (nm, xx, zz) in (("ops central lectern", mx + 10, mz + 3), ("ops map west", mx + 2, mz + 4), ("ops map east", mx + 19, mz + 4)):
        dest(nm, xx, y + 0, zz)
    # NB: the map surface is at y-1; players stand ON the map at y
    dest("ops stairs A head", 13, y, 6); dest("ops stairs B head", 13, y, 24)
    dest("ops roof hatch", 6, y, 15)
    return H


# ------------------------------------------------------------------------------------------------------------------------
LINES = [
    ("IRON", "blast_furnace", "raw iron", "minecraft:raw_iron", "minecraft:iron_ingot"),
    ("COPPER", "blast_furnace", "raw copper", "minecraft:raw_copper", "minecraft:copper_ingot"),
    ("GLASS", "furnace", "sand", "minecraft:sand", "minecraft:glass"),
    ("BRICK", "furnace", "clay balls", "minecraft:clay_ball", "minecraft:brick"),
]


def foundry(s):
    x0, z0, x1, z1, pitch = 46, 38, 81, 66, 8
    H = block(s, x0, z0, x1, z1, 1, pitch, 5, "minecraft:smooth_stone", STONE, DT, win=(3, 6), pil_z=7)
    # internal floor accent: yellow service lane along the machine front
    s.fill(47, 0, 43, 80, 0, 43, "minecraft:yellow_concrete")
    s.fill(47, 0, 39, 80, 0, 40, "minecraft:gray_concrete")           # maintenance aisle
    for i, (name, kind, feed_name, inp, out) in enumerate(LINES):
        b = 47 + 6 * i
        f = b + 1
        zf = 41
        s.fill(b, 1, zf, b, 6, zf, TRIM)                                 # pylon
        s.sign(b, 3, zf + 1, ["LINE %d  %s" % (i + 1, name), kind.replace("_", " "), "TOP: " + feed_name, "BOTTOM: output"], wall="south")
        barrel(s, f, 1, zf, "south")                                      # output barrel
        C.hopper(s.W, s.ox + f, GT + 2, s.oz + zf, "down")
        s.set(f, 3, zf, f"minecraft:{kind}[facing=south,lit=false]")
        C.hopper(s.W, s.ox + f, GT + 4, s.oz + zf, "down")
        barrel(s, f, 5, zf, "south")                                      # feed barrel
        C.hopper(s.W, s.ox + f + 1, GT + 3, s.oz + zf, "west")           # fuel hopper into the side of the furnace
        barrel(s, f + 1, 4, zf, "south")                                  # fuel barrel
        MACH.append(dict(name="foundry line %d %s" % (i + 1, name), kind=kind, furnace=(f, 3, zf), feed=(f, 5, zf), fuel=(f + 1, 4, zf), out=(f, 1, zf), stand=(f, 1, zf + 1), recipe=(inp, out)))
        dest("foundry line %d stand" % (i + 1), f, 1, zf + 1)
        dest("foundry line %d rear" % (i + 1), f, 1, zf - 1)
    s.fill(71, 1, 41, 71, 6, 41, TRIM)                                   # last pylon
    # the three-wide gaps between bays: rear (maintenance) and front (public) aisles connect there; hung lamps over the lane
    for x in range(48, 80, 4):
        lantern_hang(s, x, pitch - 1, 43)
    for x in range(48, 80, 4):
        lantern_hang(s, x, pitch - 1, 40)
    # supplies crate wall (west) and the starter store at the loading door
    chest(s, 47, 1, 56, "east", items=[("minecraft:raw_iron", 16), ("minecraft:raw_copper", 16), ("minecraft:sand", 16), ("minecraft:clay_ball", 16), ("minecraft:coal", 32)])
    dest("starter stock", 48, 1, 56)
    # workshop (south half): bench wall on z=65 and three work islands
    for x, b in ((50, "minecraft:crafting_table"), (51, "minecraft:smithing_table"), (52, "minecraft:grindstone[face=floor,facing=north]"), (53, "minecraft:stonecutter[facing=north]"),
                 (54, "minecraft:anvil[facing=north]"), (55, "minecraft:loom[facing=north]"), (56, "minecraft:fletching_table"), (57, "minecraft:cartography_table")):
        s.set(x, 1, 65, b)
    for x in range(59, 72, 2):
        barrel(s, x, 1, 65, "north")
    s.sign(53, 3, 64, ["WORKSHOP", "bench - anvil - grind", "smith - stone - loom", ""], wall="south")
    for x0_ in (52, 62, 72):
        s.fill(x0_, 1, 53, x0_ + 3, 1, 55, OAKP)
        s.set(x0_ + 1, 2, 54, "minecraft:anvil[facing=east]") if x0_ == 52 else s.set(x0_ + 1, 2, 54, "minecraft:crafting_table")
        s.set(x0_ + 2, 2, 54, "minecraft:candle[candles=3,lit=true,waterlogged=false]")
        dest("workshop island %d S" % x0_, x0_ + 1, 1, 56); dest("workshop island %d N" % x0_, x0_ + 1, 1, 52)
    dest("workshop bench", 51, 1, 64); dest("workshop barrels", 62, 1, 64)
    # doors: main (west, 2 wide), loading (east, 2 wide), service door into the maintenance aisle (west, 1 wide)
    wdoor(s, 46, 52, "z", 2)
    wdoor(s, 81, 52, "z", 2)
    wdoor(s, 46, 39, "z", 1)
    s.sign(45, 4, 51, ["FOUNDRY", "and workshop", "", ""], wall="west")
    s.sign(45, 4, 54, ["FOUNDRY", "main door", "", ""], wall="west")
    s.sign(45, 3, 40, ["SERVICE", "maintenance aisle", "", ""], wall="west")
    dest("foundry main door outside", 45, 1, 52); dest("foundry loading door outside", 82, 1, 52); dest("foundry service door outside", 45, 1, 39)
    dest("foundry maintenance aisle W", 47, 1, 39); dest("foundry maintenance aisle E", 79, 1, 40)
    # chimneys beside the east wall; campfire smoke at the top
    for cx, cz in ((83, 40), (83, 45)):
        s.fill(cx, 1, cz, cx + 1, 15, cz + 1, "minecraft:bricks")
        s.fill(cx, 0, cz, cx + 1, 0, cz + 1, PB)
        s.set(cx, 16, cz, "minecraft:campfire[lit=true,signal_fire=false,facing=north,waterlogged=false]")
    # roof ladder in the maintenance aisle east end
    roof_hatch(s, 80, 39, 1, H, "south")
    for z in range(48, 64, 5):                                   # clerestory daylight and ceiling lamps already placed by block(); gantry beams
        s.fill(47, 7, z, 80, 7, z, "minecraft:stripped_dark_oak_log[axis=x]")
    return H


# ------------------------------------------------------------------------------------------------------------------------
def greenhouse(s):
    x0, x1, z0, z1 = 16, 36, 38, 82
    cx = 26
    def h(d):                                                    # outer height of the vault at distance d from the axis
        return 4 + int(round(6.5 * math.sqrt(max(0.0, 1 - (d / 10.5) ** 2))))
    s.fill(x0, 0, z0, x1, 0, z1, DIRT)
    s.fill(x0, 1, z0, x1, 12, z1, AIR)
    for z in range(z0, z1 + 1):
        rib = ((z - z0) % 6 == 0) or z == z1
        for x in range(x0, x1 + 1):
            d = abs(x - cx)
            ht = h(d)
            lo = h(d + 1) if d < 10 else 2
            for y in range(max(lo, 2), ht + 1):
                s.set(x, y, z, TRIM if rib else GLASS)
            if d == 10:
                s.set(x, 1, z, BRK)
    # kneewall and base course
    for z in range(z0, z1 + 1):
        for x in (x0, x1):
            s.fill(x, 1, z, x, 1, z, BRK)
    # end walls: fill the whole profile with glass in a copper frame
    for z in (z0, z1):
        for x in range(x0, x1 + 1):
            d = abs(x - cx)
            for y in range(1, h(d) + 1):
                s.set(x, y, z, TRIM if (d == 10 or y == h(d) or d % 5 == 0) else GLASS)
    # paths and beds
    s.fill(x0 + 1, 0, z0 + 1, x1 - 1, 0, z1 - 1, DIRT)
    for z in range(z0 + 1, z1):
        for x in range(25, 28):
            s.set(x, 0, z, PATH)
    lanes = {53, 60, 67}                       # 60 = the cross lane to the side door (no crop bed in the way)
    crops = [("wheat", "wheat[age=7]"), ("carrots", "carrots[age=7]"), ("potatoes", "potatoes[age=7]"), ("beetroots", "beetroots[age=3]")]
    for side in (0, 1):
        a = 17 if side == 0 else 28
        for z in range(z0 + 2, z1 - 1):
            if z in lanes:
                for x in range(a, a + 8):
                    s.set(x, 0, z, PATH)
                continue
            seg = 0 if z < 53 else 1 if z < 67 else 2
            kind = crops[(seg + side * 2) % 4]
            cols = [(a, "farm"), (a + 1, "farm"), (a + 2, "farm"), (a + 3, "water"), (a + 4, "farm"), (a + 5, "farm"), (a + 6, "farm"), (a + 7, "path")]
            if side == 1:
                cols = [(a, "path"), (a + 1, "farm"), (a + 2, "farm"), (a + 3, "farm"), (a + 4, "water"), (a + 5, "farm"), (a + 6, "farm"), (a + 7, "farm")]
            for (x, what) in cols:
                if what == "farm":
                    s.set(x, 0, z, "minecraft:farmland[moisture=7]")
                    s.set(x, 1, z, "minecraft:" + kind[1])
                elif what == "water":
                    s.set(x, 0, z, "minecraft:water[level=0]")
                else:
                    s.set(x, 0, z, PATH)
    # segment end caps for the water channels (lane blocks are PATH = solid)
    # lamps: hanging lanterns on the ribs, over the aisle
    for z in range(z0 + 6, z1, 6):
        for x in (cx - 5, cx, cx + 5):
            s.set(x, h(abs(x - cx)) - 1, z, "minecraft:lantern[hanging=true,waterlogged=false]")
    # inset floor lights: along the aisle edges and the outer planters
    for z in range(39, 82, 8):
        for x in (24, 28):
            s.set(x, 0, z, LAMP)
        for x in (17, 35):
            if z not in lanes:
                s.set(x, 0, z, LAMP); s.set(x, 1, z, AIR)
    # planter labels, seed barrels and composters at the head of the aisle (north end)
    for i, (x, nm, it) in enumerate(((24, "WHEAT", "minecraft:wheat_seeds"), (28, "CARROT", "minecraft:carrot"))):
        pass
    barrel(s, 18, 1, 40, "south"); barrel(s, 19, 1, 40, "south"); s.set(20, 1, 40, "minecraft:composter[level=0]")
    barrel(s, 34, 1, 40, "south"); barrel(s, 33, 1, 40, "south"); s.set(32, 1, 40, "minecraft:composter[level=0]")
    # cross-lane flower beds at the centre lanes
    for z in (53, 67):
        s.set(26, 1, z, "minecraft:potted_azalea_bush")
    # doors: north (2 wide, onto the walk to the spine), east side door onto the spine walk
    for x in (25, 26):
        s.fill(x, 1, z0, x, 2, z0, AIR)
        door(s, x, 1, z0, "south", "left" if x == 25 else "right")
        s.set(x, 3, z0, GLASS)
    s.fill(24, 1, z0, 24, 4, z0, TRIM); s.fill(27, 1, z0, 27, 4, z0, TRIM); s.fill(25, 4, z0, 26, 4, z0, TRIM)
    s.set(x1, 0, 60, PATH)                                  # door sill level with the lane and the paving outside
    s.fill(x1, 1, 60, x1, 2, 60, AIR)
    door(s, x1, 1, 60, "east", "left")
    s.set(x1, 3, 60, GLASS)
    s.fill(x1, 1, 59, x1, 4, 59, TRIM); s.fill(x1, 1, 61, x1, 4, 61, TRIM); s.set(x1, 4, 60, TRIM)
    s.sign(26, 5, z0 - 1, ["GREENHOUSE", "crops and hydroponics", "", ""], wall="north")
    dest("greenhouse door outside", 26, 1, 36); dest("greenhouse aisle N", 26, 1, 42); dest("greenhouse aisle S", 26, 1, 80)
    dest("greenhouse side door outside", 38, 1, 60); dest("greenhouse seed barrels", 18, 1, 41)
    dest("greenhouse west bed path", 24, 1, 60); dest("greenhouse east bed path", 28, 1, 60)
    dest("greenhouse west farm lane", 20, 1, 53); dest("greenhouse east farm lane", 33, 1, 67)
    dest("greenhouse composter W", 19, 1, 41)
    MACH.append(dict(name="greenhouse", kind="farm", crops=[c[0] for c in crops]))


# ------------------------------------------------------------------------------------------------------------------------
def grounds(s):
    """paths, lamp posts, benches, gate, trees"""
    # ground cover
    s.fill(-20, 0, -2, 90, 0, 92, GRASS)
    # promenade (spine) ex 39..43, and the east-west walk, courtyard, side paths
    def paving(x0, z0, x1, z1):
        s.fill(x0, 0, z0, x1, 0, z1, PATH)
    paving(39, -3, 43, 90)
    paving(4, 28, 88, 36)                               # courtyard / promenade between the two rows
    paving(44, 51, 45, 54)                              # to the foundry main door
    paving(37, 59, 38, 61)                              # greenhouse side door
    paving(36, 39, 38, 40)
    paving(14, 27, 15, 29)                              # commons door walk
    paving(82, 51, 88, 54)                              # foundry loading walk to the plaza
    paving(80, 14, 82, 16)                              # fire door
    paving(39, 19, 39, 21)
    s.fill(44, 0, 38, 45, 0, 40, PATH)
    for x in (40, 42):
        s.fill(x, 0, -3, x, 0, 90, "minecraft:polished_blackstone_bricks")
    s.fill(41, 0, -3, 41, 0, 90, "minecraft:gray_concrete")
    # courtyard centre: raised planter with a tree and seats
    s.fill(38, 0, 29, 44, 0, 35, "minecraft:stone_bricks")
    s.fill(40, 0, 31, 42, 0, 33, GRASS)
    C.tree(s.W, s.ox + 41, s.oz + 32, "cherry", 6)
    for (x, z, f) in ((39, 32, "east"), (43, 32, "west"), (41, 30, "south"), (41, 34, "north")):
        s.set(x, 1, z, st("dark_oak", f))
    dest("courtyard bench", 39, 1, 33)
    # lamp posts along the spine
    for z in range(0, 90, 8):
        lamp_post(s, 38, z); lamp_post(s, 44, z + 4)
    # north gate arch over the promenade, facing the road
    for x in (38, 44):
        s.fill(x, 1, -1, x, 6, -1, TRIM)
    s.fill(38, 7, -1, 44, 7, -1, TRIM)
    s.fill(39, 8, -1, 43, 8, -1, BRK)
    s.sign(41, 7, -2, ["VANGUARD EXCHANGE", "crew - commons - foundry", "greenhouse", ""], wall="north")
    dest("gate", 41, 1, -2); dest("promenade N", 41, 1, 20); dest("promenade S", 41, 1, 85)
    # trees and hedges in the lawns
    for (x, z) in ((0, 30), (2, 2), (8, 90), (70, 86), (60, 78), (84, 70), (84, 30), (84, 4), (26, 88), (12, 90), (48, 74), (76, 78), (0, 60), (0, 10), (86, 84)):
        C.tree(s.W, s.ox + x, s.oz + z, "cherry" if (x + z) % 3 else "oak", 6)
    # flower beds along the north walls
    for x in range(6, 38, 3):
        s.set(x, 1, 2, "minecraft:poppy" if x % 2 else "minecraft:cornflower")
    for x in range(46, 78, 3):
        s.set(x, 1, 2, "minecraft:allium" if x % 2 else "minecraft:azure_bluet")


BE_BLOCKS = {"hopper": "hopper", "barrel": "barrel", "furnace": "furnace", "smoker": "smoker", "blast_furnace": "blast_furnace",
             "lectern": "lectern", "chest": "chest"}


def ensure_block_entities(s, ex=(0, 128), ey=(0, 30), ez=(0, 128)):
    """a hopper / furnace / barrel saved WITHOUT a block entity gets no ticker when its chunk loads, so the machine sits dead until something pokes it.
    Give every one an (empty) block entity so the line runs the moment the chunk loads."""
    W = s.W; n = 0
    pal_hit = {i: BE_BLOCKS[nm.split(":", 1)[1]] for i, (nm, pr) in enumerate(W.palette) if nm.split(":", 1)[1] in BE_BLOCKS}
    if not pal_hit:
        return 0
    sub = W.a[GT + ey[0]:GT + ey[1], s.oz + ez[0]:s.oz + ez[1], s.ox + ex[0]:s.ox + ex[1]]
    for i, bid in pal_hit.items():
        for (y, z, x) in zip(*np.nonzero(sub == i)):
            X, Y, Z = s.ox + ex[0] + int(x), GT + ey[0] + int(y), s.oz + ez[0] + int(z)
            if (X, Y, Z) not in W.tile_pos:
                W.tile(X, Y, Z, {"id": "minecraft:" + bid, "Items": []}); n += 1
    return n


def build(W, ox=208, oz=448):
    """build the whole Exchange into the HQ canvas (HQ-local origin ox, oz) and return the standing-cell list used by the audit"""
    DEST.clear(); MACH.clear(); SIGNS.clear()
    s = S(W, ox, oz)
    grounds(s)
    quarters(s)
    commons(s)
    foundry(s)
    greenhouse(s)
    ensure_block_entities(s)
    return s


def info(ox_world=8400, oz_world=8640):
    """world coordinates of every destination / machine, for the documentation and the live tests"""
    D = [(n, ox_world + x, 76 + y, oz_world + z) for (n, x, y, z) in DEST]
    M = []
    for m in MACH:
        mm = dict(m)
        for k in ("furnace", "feed", "fuel", "out", "stand"):
            if k in mm:
                x, y, z = mm[k]
                mm[k] = (ox_world + x, 76 + y, oz_world + z)
        M.append(mm)
    return D, M
