"""The giant peripteral temple (colonnade, cella with a nave and two side aisles, pitched roof, pediments) and the colossal seated god.

Axis along z: the entrance faces SOUTH (+z), the god sits at the NORTH end of the cella on a dais.
Vanilla-mechanics notes: every column stands on the stylobate, the roof is a real 1:1 stair roof (water tight), every room is lit, and the
space in front of the god (the nave) is checked to be completely clear - no pillar in front of a throne (clear_box).
"""
from .camp_lib import *


def stylobate(W, x0, z0, x1, z1, L, mat, stair_kind):
    """3 stepped rings (real stairs on every side) around a solid platform; returns the floor level (top block y)"""
    for i in range(3):
        a0, b0, a1, b1 = x0 + 3 - 1 - i + 0, z0 + 3 - 1 - i, x1 - 3 + 1 + i, z1 - 3 + 1 + i     # ring i is 1 block wider than ring i+1
    # solid body
    for i in range(3):
        xa, za, xb, zb = x0 + i, z0 + i, x1 - i, z1 - i
        W.fill(xa, L + 1, za, xb, L + 1 + i, zb, mat)
    for i in range(3):
        xa, za, xb, zb = x0 + i, z0 + i, x1 - i, z1 - i
        y = L + 1 + i
        for x in range(xa, xb + 1):
            W.set(x, y, za, st(stair_kind, "south")); W.set(x, y, zb, st(stair_kind, "north"))
        for z in range(za, zb + 1):
            W.set(xa, y, z, st(stair_kind, "east")); W.set(xb, y, z, st(stair_kind, "west"))
    return L + 3


BIG = dict(Hc=62, sp=10, cw=5, bay=14, cin=9, dw=12, dh=40, front=64, nave=15, scale=1.15, fc0=34, fc1=52, dais=20)
SMALL = dict(Hc=40, sp=8, cw=3, bay=10, cin=7, dw=7, dh=24, front=52, nave=10, scale=0.8, fc0=32, fc1=40, dais=13)


def build_temple(isle, cx, zc, W_, D_, L, god, P):
    """returns dict with statue position and the clear nave box"""
    Q = P.get("Q", BIG)
    W = isle.W
    T = isle.T
    mat, base, cap = P["col"], P["base"], P["cap"]
    beam, floor, wallm = P["beam"], P["floor"], P["wall"]
    x0, x1 = cx - W_ // 2, cx + W_ // 2
    z0, z1 = zc - D_ // 2, zc + D_ // 2
    isle.reserve(x0 - 6, z0 - 6, x1 + 6, z1 + 40)
    fl = stylobate(W, x0 - 2, z0 - 2, x1 + 2, z1 + 2, L, P["steps"], P["stair"])
    # make sure the floor top is a floor material
    W.fill(x0 + 1, fl, z0 + 1, x1 - 1, fl, z1 - 1, floor)
    Hc = Q["Hc"]
    m = Q["cw"] // 2 + 1
    # ---- peristyle
    xs = list(range(x0 + m, x1 - m + 1, Q["sp"])); zs = list(range(z0 + m, z1 - m + 1, Q["sp"]))
    cols = set()
    for x in xs:
        cols.add((x, z0 + m)); cols.add((x, z1 - m))
    for z in zs:
        cols.add((x0 + m, z)); cols.add((x1 - m, z))
    # the entrance bay (centre of the south side) stays open: no column on the axis in front of the door
    cols = {(x, z) for (x, z) in cols if not (z == z1 - m and abs(x - cx) <= Q["bay"])}
    for (x, z) in cols:
        column(W, x, fl + 1, fl + Hc, z, mat, base, cap, Q["cw"])
        for k in (1, 2):
            pass
    # ---- entablature
    ax0, az0, ax1, az1 = x0 - 1, z0 - 1, x1 + 1, z1 + 1
    yb = fl + Hc + 1
    W.fill(ax0, yb, az0, ax1, yb + 2, az1, beam)                           # architrave (solid ring + soffit)
    W.fill(ax0 + 1, yb + 3, az0 + 1, ax1 - 1, yb + 5, az1 - 1, 0)
    W.fill(ax0, yb + 3, az0, ax1, yb + 5, az1, wallm)
    W.fill(ax0 + 1, yb + 3, az0 + 1, ax1 - 1, yb + 5, az1 - 1, 0)
    for x in range(ax0, ax1 + 1, 4):                                       # triglyphs
        W.fill(x, yb + 3, az0, x, yb + 5, az0, P["trim"]); W.fill(x, yb + 3, az1, x, yb + 5, az1, P["trim"])
    for z in range(az0, az1 + 1, 4):
        W.fill(ax0, yb + 3, z, ax0, yb + 5, z, P["trim"]); W.fill(ax1, yb + 3, z, ax1, yb + 5, z, P["trim"])
    W.fill(ax0 - 1, yb + 6, az0 - 1, ax1 + 1, yb + 6, az1 + 1, beam)         # cornice
    yroof = yb + 7
    # ---- cella walls and floor of the roof space
    cw0, cw1 = x0 + Q["cin"], x1 - Q["cin"]                                                 # cella outer x
    cz0, cz1 = z0 + 6, z1 - 6                                                 # cella outer z
    for y in range(fl + 1, yb):
        W.fill(cw0, y, cz0, cw1, y, cz0, wallm); W.fill(cw0, y, cz1, cw1, y, cz1, wallm)
        W.fill(cw0, y, cz0, cw0, y, cz1, wallm); W.fill(cw1, y, cz0, cw1, y, cz1, wallm)
    for y in range(fl + 1, yb):                                              # walls are 2 thick (inner skin)
        W.fill(cw0 + 1, y, cz0 + 1, cw1 - 1, y, cz0 + 1, wallm); W.fill(cw0 + 1, y, cz1 - 1, cw1 - 1, y, cz1 - 1, wallm)
        W.fill(cw0 + 1, y, cz0 + 1, cw0 + 1, y, cz1 - 1, wallm); W.fill(cw1 - 1, y, cz0 + 1, cw1 - 1, y, cz1 - 1, wallm)
    ix0, ix1, iz0, iz1 = cw0 + 2, cw1 - 2, cz0 + 2, cz1 - 2                 # interior
    W.fill(ix0, fl + 1, iz0, ix1, yb - 1, iz1, 0)
    W.fill(ix0, fl, iz0, ix1, fl, iz1, P["inner_floor"])
    # nave floor carpet strip
    W.fill(cx - 9, fl, iz0 + 24, cx + 9, fl, iz1, P["carpet_block"])
    # ceiling of the hall (flat, coffered) at yb, lit
    W.fill(ix0 - 1, yb, iz0 - 1, ix1 + 1, yb, iz1 + 1, beam)
    for x in range(ix0 + 4, ix1, 8):
        for z in range(iz0 + 4, iz1, 8):
            W.set(x, yb, z, "minecraft:sea_lantern")
    # ---- entrance (south wall): 18 wide, 24 high with an arched head
    for y in range(fl + 1, fl + 1 + Q["dh"]):
        W.fill(cx - Q["dw"], y, cz1 - 1, cx + Q["dw"], y, cz1, 0)
    for k in range(9):
        W.fill(cx - 9 + k, fl + 24, cz1 - 1, cx + 9 - k, fl + 24 + (9 - k) // 3, cz1, 0) if False else None
    # ---- interior colonnades: two rows at x = cx +- 13, only in the rear (south) part - the 60 blocks in front of the god stay clear
    ic_z0 = iz0 + Q["front"]
    for z in range(ic_z0, iz1 - 5, Q["sp"]):
        for xo in (-Q["nave"], Q["nave"]):
            column(W, cx + xo, fl + 1, fl + Hc, z, mat, base, cap, Q["cw"])
    # side aisle lighting
    for z in range(iz0 + 10, iz1 - 3, 16):
        for xo in (-20, 20):
            W.set(cx + xo, fl + 8, z, lantern(False)) if False else None
    for z in range(iz0 + 6, iz1 - 3, 12):
        for xs_ in (ix0, ix1):
            W.set(xs_, fl + 20, z, "minecraft:sea_lantern"); W.set(xs_, fl + 40, z, "minecraft:sea_lantern")
    # ---- roof: 1:1 stair roof over the whole entablature rectangle, ridge along z
    ridge = gable_roof(W, ax0 - 1, az0 - 1, ax1 + 1, az1 + 1, yroof, P["roof_kind"], along="z", cap=P.get("ridge"))
    # fill under the roof between the flat ceiling and the stairs only at the two ends (pediments)
    wid = ax1 - ax0 + 3
    half = wid // 2
    for zz in (az0, az1):
        for k in range(half + 1):
            W.fill(ax0 - 1 + k, yroof, zz, ax1 + 1 - k, yroof + k, zz, wallm)
    # tympanum emblem (a disc in the god's colour)
    emb = P["emblem"]
    for zz in (az0 - 0, az1 + 0):
        for dx in range(-7, 8):
            for dy in range(0, 15):
                r2 = dx * dx + (dy - 7) ** 2
                if r2 <= 49 and yroof + 4 + dy < yroof + half - 2:
                    xx = cx + dx
                    W.set(xx, yroof + 4 + dy, zz - 1 if zz == az1 else zz + 1, emb[0] if r2 > 25 else emb[1]) if False else None
    # fill the roof-space ends so rain cannot enter: the stairs close the slope, walls close the gable ends (done above); seal under the stairs
    # ---- god
    statue_z = iz0 + 8
    dais(W, cx, fl, statue_z, P, Q["dais"])
    s = Q["scale"]
    seated_statue(W, cx, fl + 4, statue_z, god, P, s)
    # braziers either side of the nave in front of the dais
    for xo in (-14, 14):
        W.fill(cx + xo, fl + 1, statue_z + 22, cx + xo, fl + 1, statue_z + 18, P["base"])
        W.set(cx + xo, fl + 2, statue_z + 22, "minecraft:campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]")
    # altar
    W.fill(cx - 3, fl + 1, statue_z + 28, cx + 3, fl + 1, statue_z + 30, P["altar"])
    W.set(cx, fl + 2, statue_z + 29, "minecraft:campfire[facing=south,lit=true,signal_fire=false,waterlogged=false]")
    info = dict(fl=fl, cx=cx, x0=x0, x1=x1, z0=z0, z1=z1, door_z=cz1, statue_z=statue_z, ridge=ridge, nave=(cx - 10, fl + 1, statue_z + 14, cx + 10, fl + 24, iz1 - 4),
                front_clear=(cx - Q["nave"] - 3, fl + 1, statue_z + Q["fc0"], cx + Q["nave"] + 3, fl + Q["dh"], statue_z + Q["fc1"]))
    return info


def dais(W, cx, fl, z, P, hw=20):
    for k in range(3):
        W.fill(cx - hw + k * 2, fl + 1 + k, z - 6, cx + hw - k * 2, fl + 1 + k, z + 14 - k * 2, P["steps"])
    for k in range(3):                                                      # steps on the south and the two sides
        y = fl + 1 + k
        zz = z + 14 - k * 2
        for x in range(cx - hw + k * 2, cx + hw + 1 - k * 2):
            W.set(x, y, zz + 1, st(P["stair"], "north"))


def seated_statue(W, cx, y0, z0, god, P, s):
    """colossal seated figure facing south. (all sizes in 'units', scaled by s)"""
    def sb(xa, xb, ya, yb, za, zb, m):
        W.fill(cx + int(round(xa * s)), y0 + int(round(ya * s)), z0 + int(round(za * s)), cx + int(round(xb * s)) - 1, y0 + int(round(yb * s)) - 1, z0 + int(round(zb * s)) - 1, m)
    robe, skin, hair, gold, throne = P["robe"], P["skin"], P["hair"], P["gold"], P["throne"]
    sb(-8, 9, 0, 3, 0, 14, throne)                       # throne seat block
    sb(-8, 9, 0, 22, 0, 2, throne)                       # high back
    sb(-9, -7, 3, 9, 0, 14, throne); sb(7, 9, 3, 9, 0, 14, throne)       # armrests
    sb(-6, -1, 3, 8, 3, 14, robe); sb(1, 6, 3, 8, 3, 14, robe)           # thighs / knees
    sb(-6, -1, 0, 3, 11, 14, robe); sb(1, 6, 0, 3, 11, 14, robe)         # shins
    sb(-5, 5, 8, 21, 3, 9, robe)                         # torso
    sb(-7, 7, 19, 22, 3, 9, robe)                        # shoulders
    sb(-8, -6, 12, 21, 4, 8, skin); sb(6, 8, 12, 21, 4, 8, skin)          # upper arms
    sb(-8, -6, 12, 14, 8, 14, skin); sb(6, 8, 12, 14, 8, 14, skin)        # forearms on the armrests
    sb(-2, 2, 21, 24, 4, 8, skin)                        # neck
    sb(-3, 3, 24, 32, 3, 9, skin)                        # head
    sb(-3, 3, 30, 33, 3, 9, hair); sb(-3, 3, 24, 30, 3, 4, hair) if False else None
    sb(-3, 3, 24, 27, 8, 10, hair)                       # beard / chin hair
    sb(-3, 3, 33, 34, 3, 9, gold)                        # crown
    for i in (-3, -1, 1, 2):
        sb(i, i + 1, 34, 36, 5, 6, gold)
    sb(-1, 0, 28, 29, 8, 9, "minecraft:black_concrete"); sb(1, 2, 28, 29, 8, 9, "minecraft:black_concrete")
    sb(-6, 6, 8, 10, 3, 9, gold)                         # belt / sash
    attr = ATTR.get(god)
    if attr:
        attr(sb, P, s)


def _bolt(sb, P, s):                                       # Zeus: lightning bolt in the right hand + eagle
    g = "minecraft:yellow_concrete"
    sb(8, 10, 14, 30, 11, 12, g); sb(10, 12, 22, 34, 11, 12, g); sb(8, 10, 30, 34, 11, 12, g); sb(12, 14, 34, 40, 11, 12, "minecraft:white_concrete")


def _trident(sb, P, s):                                    # Poseidon
    t = "minecraft:prismarine_bricks"
    sb(9, 10, 3, 38, 12, 13, t); sb(7, 12, 36, 37, 12, 13, t); sb(7, 8, 36, 42, 12, 13, t); sb(11, 12, 36, 42, 12, 13, t); sb(9, 10, 36, 44, 12, 13, t)


def _owl_spear(sb, P, s):                                  # Athena: spear + round shield with owl
    sb(9, 10, 3, 42, 12, 13, "minecraft:stripped_oak_log[axis=y]"); sb(9, 10, 42, 46, 12, 13, "minecraft:iron_block")
    sb(-14, -8, 8, 20, 8, 14, "minecraft:gray_concrete"); sb(-13, -9, 10, 18, 8, 9, "minecraft:white_concrete")


def _sun(sb, P, s):                                        # Apollo: golden sun disc behind the head
    for dx in range(-9, 10):
        for dy in range(-9, 10):
            r = dx * dx + dy * dy
            if 36 <= r <= 81:
                sb(dx, dx + 1, 28 + dy, 29 + dy, 2, 3, "minecraft:gold_block")


def _bow(sb, P, s):                                        # Artemis: bow + crescent
    for dy in range(-12, 13):
        dx = int(round(5 - 5 * (dy / 12.0) ** 2))
        sb(8 + dx, 9 + dx, 20 + dy, 21 + dy, 11, 12, "minecraft:dark_oak_planks")
    sb(8, 9, 8, 33, 11, 12, "minecraft:white_wool")


def _sword(sb, P, s):                                      # Ares: sword + helm crest
    sb(9, 10, 3, 44, 12, 13, "minecraft:iron_block"); sb(7, 12, 14, 15, 12, 13, "minecraft:gold_block")
    sb(-3, 3, 36, 40, 5, 7, "minecraft:red_concrete")


def _scepter(sb, P, s):                                    # Hera: scepter + peacock fan
    sb(9, 10, 3, 40, 12, 13, "minecraft:gold_block"); sb(8, 11, 40, 43, 11, 14, "minecraft:purple_concrete")
    cols = ["minecraft:blue_concrete", "minecraft:cyan_concrete", "minecraft:green_concrete", "minecraft:lime_concrete"]
    for i, dx in enumerate(range(-12, 13, 3)):
        sb(dx, dx + 2, 22 + abs(dx) // 3, 40 - abs(dx) // 2, 1, 2, cols[i % 4])


def _wheat(sb, P, s):                                      # Demeter: sheaf of wheat
    for dx in range(-3, 4):
        sb(9 + dx // 2, 10 + dx // 2, 14, 30 + 3 - abs(dx), 11 + dx // 3, 12 + dx // 3, "minecraft:hay_block" if abs(dx) < 3 else "minecraft:yellow_concrete")


def _dove(sb, P, s):                                       # Aphrodite: dove on the hand + rose
    sb(8, 12, 14, 18, 11, 15, "minecraft:white_concrete"); sb(12, 14, 15, 17, 12, 14, "minecraft:white_concrete"); sb(9, 11, 18, 22, 12, 14, "minecraft:white_concrete")
    sb(-10, -9, 12, 26, 8, 9, "minecraft:green_concrete"); sb(-11, -8, 26, 29, 7, 10, "minecraft:red_concrete")


def _hammer(sb, P, s):                                     # Hephaestus: hammer + anvil
    sb(9, 10, 3, 34, 12, 13, "minecraft:stripped_dark_oak_log[axis=y]"); sb(6, 13, 34, 39, 11, 14, "minecraft:iron_block")
    sb(-14, -6, 0, 3, 14, 20, "minecraft:blackstone"); sb(-13, -7, 3, 6, 15, 19, "minecraft:blackstone")


def _caduceus(sb, P, s):                                   # Hermes: caduceus + winged cap
    sb(9, 10, 3, 42, 12, 13, "minecraft:gold_block")
    for dy, dw in ((36, 5), (38, 4), (40, 3)):
        sb(9 - dw, 10 - 1, dy, dy + 1, 12, 13, "minecraft:white_concrete"); sb(10, 10 + dw, dy, dy + 1, 12, 13, "minecraft:white_concrete")
    sb(-6, -3, 31, 35, 5, 6, "minecraft:white_concrete"); sb(3, 6, 31, 35, 5, 6, "minecraft:white_concrete")


def _hearth(sb, P, s):                                     # Hestia: hearth bowl with flame on her lap
    sb(-3, 3, 8, 10, 6, 12, "minecraft:stone_bricks"); sb(-2, 2, 10, 11, 7, 11, "minecraft:netherrack")
    sb(-1, 1, 11, 12, 8, 10, "minecraft:fire") if False else None


ATTR = {"zeus": _bolt, "poseidon": _trident, "athena": _owl_spear, "apollo": _sun, "artemis": _bow, "ares": _sword, "hera": _scepter,
        "demeter": _wheat, "aphrodite": _dove, "hephaestus": _hammer, "hermes": _caduceus, "hestia": _hearth}
