"""LIVING QUARTERS - five underground floors (U14 .. U18, 7 blocks tall) under the HQ, one per section (the Royals live on castle floor 3):
 U14 The Unstables   U15 Abstracters   U16 Veil   U17 The Archivist   U18 Wildcards
Each floor: a 568 x 568 block of 12 x 12 apartment rooms (bedrooms, lounges, kitchens, dining, library) on a grid with arch doors, a central core
(banners, section sign, the stair shaft) and avenues; reached by the central stair shaft (U18 .. U1) and the service-ring ladders."""
from .build_common import *
from . import build_common as C
from . import layout as L

FLOORS = [("unstables", "THE UNSTABLES", "light_blue", "blue"), ("abstracters", "ABSTRACTERS", "gray", "black"), ("veil", "VEIL", "purple", "gray"),
          ("archivist", "THE ARCHIVIST", "white", "white"), ("wildcards", "WILDCARDS", "cyan", "light_blue")]
X0, X1 = 100, 667
PROBES = []


def rooms(lv):
    """level rooms for U14..U18 (levels 13..17 in the old numbering)"""
    for i, (key, title, col, ban) in enumerate(FLOORS):
        l = lv[13 + i]
        l.room(X0 - 1, X0 - 1, X1 + 1, X1 + 1, floor="minecraft:polished_blackstone_bricks", ceil=DT)
        l.room(L.RING if False else 39, 380, X0, 388, floor=BRK, h=4)              # stub: service ring -> the block (west)
        l.room(X1, 380, 730, 388, floor=BRK, h=4)                                  # stub: block -> service ring (east)


def build(W, lv, rng):
    """apartment grids (decorated by the room pass afterwards)"""
    for i in range(len(FLOORS)):
        base = lv[13 + i].y0 + 1
        partitions(W, X0, X0, X1, X1, base, h=6, pitch=12, wall=DB, gap=4, gh=4, kind="quarters")


def finish(W, lv, rng):
    """after the room pass: avenues, core, signs, banners and the central stair shaft U18 .. U1"""
    for i, (key, title, col, ban) in enumerate(FLOORS):
        k = 13 + i
        y0 = lv[k].y0
        base = y0 + 1
        # avenues (clear a 9-wide cross through the block + the core) so the floor is navigable and not only a maze of rooms
        for c in (384,):
            W.fill(X0, base, c - 4, X1, base + 5, c + 4, AIR); W.fill(c - 4, base, X0, c + 4, base + 5, X1, AIR)
        W.fill(352, base, 352, 416, base + 5, 416, AIR)                            # the core
        W.fill(X0, y0, 380, X1, y0, 388, "minecraft:polished_blackstone_bricks"); W.fill(380, y0, X0, 388, y0, X1, "minecraft:polished_blackstone_bricks")
        W.fill(352, y0, 352, 416, y0, 416, "minecraft:polished_blackstone_bricks")
        for t in range(X0 + 8, X1, 16):
            for c in (384,):
                W.set(t, y0 + 6, c, SEA); W.set(c, y0 + 6, t, SEA)
        # carpet runners in the section colour along the avenues
        W.fill(X0, base, 384, X1, base, 384, f"minecraft:{col}_carpet"); W.fill(384, base, X0, 384, base, X1, f"minecraft:{col}_carpet")
        # core: colonnade, banners, section sign, lecterns
        for (dx, dz) in ((-20, -20), (20, -20), (-20, 20), (20, 20), (0, -26), (0, 26), (-26, 0), (26, 0)):
            W.fill(384 + dx, base, 384 + dz, 384 + dx, base + 4, 384 + dz, "minecraft:polished_blackstone_bricks"); W.set(384 + dx, base + 5, 384 + dz, GLOW)
        for t in range(-24, 25, 6):
            for z in (352 + 1, 416 - 1):
                W.set(384 + t, base, z, f"minecraft:{ban}_banner[rotation={0 if z < 384 else 8}]")
        C.sign(W, 384, base, 366, [title, "LIVING QUARTERS", "floor U%d" % (14 + i), "apartments + lounges"], rot=0, color=col)
        C.sign(W, 392, base, 366, ["THE ROYALS", "live on castle", "floor 3 (surface)", ""], rot=0, color="yellow")
        # name signs on the avenues every 48 blocks
        for t in range(X0 + 24, X1, 48):
            C.sign(W, t, base, 385, [title[:15], "avenue E-W", "U%d" % (14 + i), ""], rot=0, color=col)
            C.sign(W, 385, base, t, [title[:15], "avenue N-S", "U%d" % (14 + i), ""], rot=4, color=col)
        # stub tunnels ladder-free: the stairwell (central) and the ring ladders connect every floor
        PROBES.append(dict(label="U%d %s" % (14 + i, title), y=y0, key=key))

    # the central stair shaft: real stairs through all 18 floors (U18 up to U1), in the core of every level
    C.stairwell(W, 380, 358, lv[17].y0 + 1, 18, L.LEVEL_H)
    for k in range(1, 18):
        y0 = lv[k].y0
        nm = "U%d" % (k + 1)
        C.sign(W, 392, y0 + 1, 360, [nm, "central stair shaft", "<- stairs", ""], rot=0, color="white") if W.a[y0 + 1, 360, 392] == 0 else None
