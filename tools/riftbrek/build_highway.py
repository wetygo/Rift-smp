"""ICE BOAT HIGHWAYS - level U1 (the first underground floor, 7 blocks tall) is the ICE BOAT HIGHWAY DISTRIBUTION CENTRE.

Five trunk tunnels (7 wide inside, 5 high) run under the whole spawn kingdom from the Distribution Centre under the RIFTBREK Vanguard HQ to every city:
    z = 7040  (Skyreach - Gearhold - Mycelia - Endreach - Jade Dynasty)      x 6528 .. 10624
    x = 8576  north spoke (HQ -> Mycelia / the row above)                    z 7040 .. 8576
    z = 8576  east trunk (HQ -> Mega building -> Pandora -> Redstone City -> Ithaca)   x 8576 .. 12672
    x = 8576  south spoke (HQ -> Frostholm)                                  z 8576 .. 10112
    z = 10112 (Frostholm - Sandspire - Emberforge)                           x 8576 .. 10624
Floor = a 3-wide lane of BLUE ICE (boats glide at ~40 m/s) with a 2-wide stone walkway on each side, lit by hanging lanterns.  Every city has a BOAT DOCK at its
centre (chests with boats, destination signs, real stairs up to the surface).  Inside a build the tunnel is carved by carve(); the stretches between the builds
are separate 32-wide strips (gap_strips()).
"""
import numpy as np
from .build_common import *
from . import build_common as C
from . import layout as L
from .world import World

R = 3                  # tunnel half width (air x c-3 .. c+3), lining at c+-4
ICE = "minecraft:blue_ice"
WALK = "minecraft:polished_blackstone_bricks"
LANT = "minecraft:lantern[hanging=true]"

# (axis of the RUN, fixed coordinate of the centre line, start, end)   axis "x": runs along x at z = fixed
TRUNKS = [
    ("x", 7040, 6528, 10624, "NORTH ROW"),
    ("z", 8576, 7040, 8576, "NORTH SPOKE"),
    ("x", 8576, 8576, 12672, "EAST TRUNK"),
    ("z", 8576, 8576, 10112, "SOUTH SPOKE"),
    ("x", 10112, 8576, 10624, "SOUTH ROW"),
]
# destinations (name, world x, world z) for the signs
CITIES = [("RIFTBREK HQ", 8576, 8576), ("Mycelia", 8576, 7040), ("Skyreach", 6528, 7040), ("Gearhold", 7552, 7040), ("Endreach", 9600, 7040),
          ("Jade Dynasty", 10624, 7040), ("Pandora", 10624, 8576), ("Redstone City", 11648, 8576), ("Ithaca", 12672, 8576),
          ("Frostholm", 8576, 10112), ("Sandspire", 9600, 10112), ("Emberforge", 10624, 10112)]
# built boxes (world x0, z0, x1, z1) the strips must not overlap (each is carved by its own builder)
BOXES = {"ward": (7808, 7808, 10111, 9343), "pandora": (10240, 8192, 11007, 8959), "redstone city": (11264, 8192, 12031, 8959), "ithaca": (12288, 8192, 13055, 8959),
         "frostholm": (8192, 9728, 8959, 10495), "sandspire": (9216, 9728, 9983, 10495), "emberforge": (10240, 9728, 11007, 10495),
         "skyreach": (6144, 6656, 6911, 7423), "gearhold": (7168, 6656, 7935, 7423), "mycelia": (8192, 6656, 8959, 7423),
         "endreach": (9216, 6656, 9983, 7423), "jade": (10240, 6656, 11007, 7423)}
PROBES = []


def floor_y():
    return L.GROUND_TOP - 6        # slab y of U1; air floor_y+1 .. GROUND_TOP-1; the ceiling is the ground layer (GROUND_TOP)


def _pos(W, x, y, z):
    return 0 <= x < W.sx and 0 <= z < W.sz and 0 <= y < W.sy


def _cell(W, x, z, fy, kind):
    """one cross-section cell of a tunnel; kind: 'ice' | 'walk' | 'wall' | 'air'"""
    if not (0 <= x < W.sx and 0 <= z < W.sz):
        return
    g = L.GROUND_TOP
    if kind == "wall":
        return
    W.set(x, fy, z, ICE if kind == "ice" else WALK)
    W.fill(x, fy + 1, z, x, g - 1, z, AIR)
    top = W.a[g + 1, z, x] if g + 1 < W.sy else 0
    W.set(x, g, z, "minecraft:grass_block[snowy=false]" if top == 0 else DT)


def tunnel(W, axis, c, a0, a1, label=None, lights=True):
    """carve a straight highway tunnel in local coords: runs along `axis` from a0..a1 (inclusive) with its centre line at the other coordinate c"""
    fy = floor_y()
    for t in range(c - R - 1, c + R + 2):
        kind = "wall" if abs(t - c) == R + 1 else ("ice" if abs(t - c) <= 1 else "walk")
        for a in range(max(a0, 0), a1 + 1):
            x, z = (a, t) if axis == "x" else (t, a)
            if kind == "wall":
                if 0 <= x < W.sx and 0 <= z < W.sz:
                    col = W.a[fy - 1:L.GROUND_TOP, z, x]
                    keep = np.isin(col, [W.B(ICE), W.B(WALK)])          # a crossing tunnel's floor stays
                    col[(col != 0) & ~keep] = W.B(DB)                    # line only the solid rock (an existing corridor / room keeps its air)
            else:
                _cell(W, x, z, fy, kind)
    if lights:
        for a in range(max(a0, 0) + 4, a1 + 1, 8):
            for t in (c - 2, c + 2):
                x, z = (a, t) if axis == "x" else (t, a)
                if 0 <= x < W.sx and 0 <= z < W.sz and W.a[L.GROUND_TOP, z, x] != 0:
                    W.set(x, L.GROUND_TOP - 1, z, LANT)
    # a glowing arrow/trim line along the walkway edge and a mile-marker sign every 64 blocks
    for a in range(max(a0, 0) + 32, a1 + 1, 64):
        x, z = (a, c + R) if axis == "x" else (c + R, a)
        if 0 <= x < W.sx and 0 <= z < W.sz:
            W.set(x, fy + 1, z, SEA)
    return fy


def sign_on_wall(W, axis, c, a, lines, side=+1, color="light_blue"):
    """wall sign on the lining (side +1 / -1) facing the tunnel"""
    fy = floor_y()
    if axis == "x":
        x, z = a, c + side * (R + 1)
        facing = "north" if side > 0 else "south"
    else:
        x, z = c + side * (R + 1), a
        facing = "west" if side > 0 else "east"
    if not (0 <= x < W.sx and 0 <= z < W.sz):
        return
    W.set(x, fy + 2, z, DB)
    sx_, sz_ = (x, z + (-1 if side > 0 else 1)) if axis == "x" else (x + (-1 if side > 0 else 1), z)
    C.sign(W, sx_, fy + 2, sz_, lines, wall=facing, color=color)


def dock_stairs(W, axis, c, a, side=+1, label="BOAT DOCK"):
    """real stairs from the highway up to the surface: a switchback stairwell (x0..x0+4 by z0..z0+11) beside the tunnel, joined by a short corridor"""
    fy = floor_y(); base = fy + 1; fh = L.GROUND_TOP + 1 - base      # 6: from the walkway up to the first surface layer
    if axis == "x":
        x0, z0 = a, c + R + 1 + 3 if side > 0 else c - R - 1 - 3 - 11
        # corridor from the stairwell's front (z0 - 1) to the tunnel
        if side > 0:
            W.fill(x0, base, c + R, x0 + 4, base + 3, z0 - 1, AIR); W.fill(x0, fy, c + R + 1, x0 + 4, fy, z0 - 1, WALK)
        else:
            return None
    else:
        x0, z0 = c + R + 1 + 5, a - 5
        W.fill(c + R + 1, base, z0 - 3, x0 + 4, base + 3, z0 - 1, AIR); W.fill(c + R + 1, fy, z0 - 3, x0 + 4, fy, z0 - 1, WALK)
        W.fill(x0, fy, z0 - 3, x0 + 4, fy, z0 - 1, WALK)
    C.stairwell(W, x0, z0, base, 2, fh)
    PROBES.append((x0, z0, base))
    return x0, z0


def dock_hall(W, cx, cz, axis, label):
    """BOAT DOCK at a city centre: a 25x25 hall on the trunk with boat chests, destination signs and real stairs up to the surface.
    The city's existing hub ladder shaft (cx+12, cz+12) is kept (re-placed against the east wall)."""
    fy = floor_y(); g = L.GROUND_TOP
    x0, z0, x1, z1 = cx - 12, cz - 12, cx + 12, cz + 12
    if not (0 <= x0 and x1 < W.sx and 0 <= z0 and z1 < W.sz):
        return
    top = {y: int(W.a[y, z1, x1]) for y in range(g, min(g + 3, W.sy))}                 # hub hatch cells (trapdoor etc.)
    lad = W.a[g - 1, z1, x1] != 0 and "ladder" in W.palette[W.a[g - 1, z1, x1]][0]
    col = W.a[fy - 1:g, :, :]
    sub = col[:, z0 - 1:z1 + 2, x0 - 1:x1 + 2]
    sub[sub != 0] = W.B(DB)                                                           # lining on the solid rock only
    W.fill(x0, fy + 1, z0, x1, g - 1, z1, AIR)
    W.fill(x0, fy, z0, x1, fy, z1, WALK)
    ceil = "minecraft:grass_block[snowy=false]"
    for x in range(x0, x1 + 1):
        for z in range(z0, z1 + 1):
            if W.a[g, z, x] != 0 and "command_block" in W.palette[W.a[g, z, x]][0]:
                continue
            W.set(x, g, z, ceil if (g + 1 >= W.sy or W.a[g + 1, z, x] == 0) else DT)
    if lad:                                                                           # hub ladder shaft: ladders against the east lining, hatch kept
        for y in range(fy - 1, g):
            W.set(x1, y, z1, "minecraft:ladder[facing=west,waterlogged=false]")
        for y, v in top.items():
            W.a[y, z1, x1] = v
    # the lane continues through the hall as blue ice
    if axis in ("x", "both"):
        W.fill(x0, fy, cz - 1, x1, fy, cz + 1, ICE)
    if axis in ("z", "both"):
        W.fill(cx - 1, fy, z0, cx + 1, fy, z1, ICE)
    for x in (x0 + 2, x1 - 2):
        for z in (z0 + 2, z1 - 2):
            if (x, z) == (x1 - 2, z1 - 2):
                continue
            W.fill(x, fy + 1, z, x, g - 2, z, "minecraft:polished_blackstone"); W.set(x, g - 1, z, SEA)
    items = [("minecraft:oak_boat", 16), ("minecraft:spruce_boat", 16), ("minecraft:cherry_boat", 16), ("minecraft:bamboo_raft", 16)]
    for (px, pz, f) in ((cx - 7, cz - 7, "south"), (cx + 7, cz - 7, "south"), (cx - 7, cz + 7, "north")):
        W.set(px, fy + 1, pz, "minecraft:polished_blackstone_bricks")
        C.chest(W, px, fy + 2, pz, f, items=items)
    C.sign(W, cx - 3, fy + 1, cz - 5, ["BOAT DOCK", label[:15], "chests = boats", "go to a lane"], rot=0, color="light_blue")
    C.sign(W, cx + 3, fy + 1, cz - 5, ["ICE BOAT", "HIGHWAY", "ride the blue ice", "to any city"], rot=0, color="light_blue")
    surface_stairs(W, cx + 4, cz + 3)


def carve(W, ox, oz, skip=(), docks=None, signs=True):
    """carve every trunk stretch that lies inside the build W (whose local (0,0) is world (ox, oz)); skip = world boxes (x0,z0,x1,z1) of OTHER builds inside W's extent.
    docks: {city name: (local cx, local cz)} - boat docks at those local points (must lie on a trunk)."""
    n = 0
    fy_ = floor_y()
    saved = [(t["x"], t["y"], t["z"], int(W.a[t["y"], t["z"], t["x"]])) for t in W.tiles
             if fy_ <= t["y"] <= L.GROUND_TOP and 0 <= t["x"] < W.sx and 0 <= t["z"] < W.sz and "command_block" in W.palette[W.a[t["y"], t["z"], t["x"]]][0]]
    for tr in TRUNKS:
        axis, c, a0, a1, name = tr
        # world interval along the run clipped to W
        lo_w, hi_w = (ox, ox + W.sx - 1) if axis == "x" else (oz, oz + W.sz - 1)
        c_loc = (c - oz) if axis == "x" else (c - ox)
        if not (0 <= c_loc < (W.sz if axis == "x" else W.sx)):
            continue
        lo, hi = max(a0, lo_w), min(a1, hi_w)
        if lo > hi:
            continue
        segs = [(lo, hi)]
        for (bx0, bz0, bx1, bz1) in skip:
            p0, p1 = (bx0, bx1) if axis == "x" else (bz0, bz1)
            q0, q1 = (bz0, bz1) if axis == "x" else (bx0, bx1)
            if not (q0 - R - 2 <= c <= q1 + R + 2):
                continue
            nxt = []
            for (s0, s1) in segs:
                if p1 < s0 or p0 > s1:
                    nxt.append((s0, s1)); continue
                if s0 < p0 - 1:
                    nxt.append((s0, p0 - 1))
                if s1 > p1 + 1:
                    nxt.append((p1 + 1, s1))
            segs = nxt
        for (s0, s1) in segs:
            o_ = ox if axis == "x" else oz
            tunnel(W, axis, c_loc, s0 - o_, s1 - o_)
            n += s1 - s0 + 1
            for (end_w, at_end) in ((s0, s0 == a0), (s1, s1 == a1)):          # a tunnel that ends inside this build gets a wall (nothing may leak in)
                if at_end:
                    e = end_w - o_ + (-1 if end_w == s0 else 1)
                    for t in range(c_loc - R - 1, c_loc + R + 2):
                        x, z = (e, t) if axis == "x" else (t, e)
                        if 0 <= x < W.sx and 0 <= z < W.sz:
                            W.fill(x, floor_y() - 1, z, x, L.GROUND_TOP - 1, z, DB)
            if signs:
                trunk_signs_local(W, ox, oz, tr, s0, s1)
    for (x, y, z, idx) in saved:                       # zone / pad command blocks that sit in the ceiling layer keep working
        W.a[y, z, x] = idx
    return n


def trunk_signs_local(W, ox, oz, tr, s0, s1):
    axis, c, a0, a1, name = tr
    for a in range(((s0 + 127) // 256) * 256 + 128 - (256 if ((s0 + 127) // 256) * 256 + 128 - 256 >= s0 else 0), s1 + 1, 256):
        if a < s0 or a < a0 + 64 or a > a1 - 64:
            continue
        la, ha = [], []
        for nm, cx, cz in CITIES:
            p = cx if axis == "x" else cz
            q = cz if axis == "x" else cx
            if q != c:
                continue
            (la if p < a else ha).append((abs(p - a), nm))
        la.sort(); ha.sort()
        L1 = ["<< " + la[0][1][:11], "%d blocks" % la[0][0]] if la else ["<< (end)", ""]
        L2 = [ha[0][1][:11] + " >>", "%d blocks" % ha[0][0]] if ha else ["(end) >>", ""]
        al = (a - ox) if axis == "x" else (a - oz)
        cl = (c - oz) if axis == "x" else (c - ox)
        sign_on_wall(W, axis, cl, al, [name, L1[0], L1[1], "ICE BOAT HIGHWAY"], side=+1)
        sign_on_wall(W, axis, cl, al + 3, [name, L2[0], L2[1], "ICE BOAT HIGHWAY"], side=-1)


def gap_intervals(tr):
    """stretches of a trunk that lie in none of the BOXES and not in the HQ (HQ origin 8192, 768)"""
    axis, c, a0, a1, name = tr
    boxes = list(BOXES.values()) + [(8192, 8192, 8959, 8959)]
    segs = [(a0, a1)]
    for (bx0, bz0, bx1, bz1) in boxes:
        p0, p1 = (bx0, bx1) if axis == "x" else (bz0, bz1)
        q0, q1 = (bz0, bz1) if axis == "x" else (bx0, bx1)
        if not (q0 - R - 2 <= c <= q1 + R + 2):
            continue
        nxt = []
        for (s0, s1) in segs:
            if p1 < s0 or p0 > s1:
                nxt.append((s0, s1)); continue
            if s0 < p0:
                nxt.append((s0, p0 - 1))
            if s1 > p1:
                nxt.append((p1 + 1, s1))
        segs = nxt
    return segs


def gap_strips(SY=384):
    """-> {name: (px, pz, World)}: standalone 32-wide strips for the stretches between the builds (world coords of the strip's local (0,0) = (px, pz))."""
    out = {}
    k = 0
    g = L.GROUND_TOP
    for tr in TRUNKS:
        axis, c, a0, a1, name = tr
        for (s0, s1) in gap_intervals(tr):
            s0 = (s0 // 16) * 16; s1 = (s1 // 16) * 16 + 15
            ln = s1 - s0 + 1
            if ln < 16:
                continue
            if axis == "x":
                px, pz, sx, sz = s0, c - 16, ln, 32
            else:
                px, pz, sx, sz = c - 16, s0, 32, ln
            W = World(sx, SY, sz)
            W.fill(0, 0, 0, sx - 1, g - 1, sz - 1, "minecraft:deepslate")
            W.fill(0, g - 4, 0, sx - 1, g - 1, sz - 1, "minecraft:stone")
            W.fill(0, g, 0, sx - 1, g, sz - 1, "minecraft:grass_block[snowy=false]")
            cl = 16
            if axis == "x":
                tunnel(W, "x", cl, 0, sx - 1)
                _surface_road(W, "x", cl, sx, sz)
            else:
                tunnel(W, "z", cl, 0, sz - 1)
                _surface_road(W, "z", cl, sx, sz)
            trunk_signs_local(W, px, pz, tr, max(s0, a0), min(s1, a1))
            k += 1
            out["%s %d" % (name.title(), k)] = (px, pz, W)
    return out


def _surface_road(W, axis, c, sx, sz):
    """a paved boulevard with lamps above the buried highway (so the route is visible on the surface)"""
    g = L.GROUND_TOP
    if axis == "x":
        W.fill(0, g, c - 2, sx - 1, g, c + 2, "minecraft:stone_bricks")
        for x in range(4, sx, 16):
            W.fill(x, g + 1, c - 3, x, g + 4, c - 3, "minecraft:polished_blackstone_wall[up=true]"); W.set(x, g + 5, c - 3, SEA)
    else:
        W.fill(c - 2, g, 0, c + 2, g, sz - 1, "minecraft:stone_bricks")
        for z in range(4, sz, 16):
            W.fill(c - 3, g + 1, z, c - 3, g + 4, z, "minecraft:polished_blackstone_wall[up=true]"); W.set(c - 3, g + 5, z, SEA)


# ------------------------------------------------------------------------------------------------ the Distribution Centre (HQ)
NAMES_N = ["Mycelia", "Skyreach", "Gearhold", "Endreach", "Jade Dynasty"]
SPEC = {"N": ("NORTH LANE", ["MYCELIA 1,536", "ROW: Skyreach /", "Gearhold / Endreach /", "Jade Dynasty"]),
        "E": ("EAST LANE", ["PANDORA 2,048", "REDSTONE CITY 3,072", "ITHACA 4,096", ""]),
        "S": ("SOUTH LANE", ["FROSTHOLM 1,536", "ROW: Sandspire /", "Emberforge", ""])}


def distribution_centre(W, cx=384, cz=384, H=88):
    """The ICE BOAT HIGHWAY DISTRIBUTION CENTRE: hall (cx +- H) carved by U1's level room; here the islands, the blue-ice roundabout, boat docks, departure boards, pillars and stairs."""
    fy = floor_y(); g = L.GROUND_TOP; base = fy + 1
    # pillars + lanterns on a grid
    for x in range(cx - H + 8, cx + H, 16):
        for z in range(cz - H + 8, cz + H, 16):
            if max(abs(x - cx), abs(z - cz)) <= 60 or abs(x - cx) <= 4 or abs(z - cz) <= 4:       # no pillar in a lane
                continue
            W.fill(x, base, z, x + 1, g - 2, z + 1, "minecraft:polished_blackstone_bricks"); W.fill(x, g - 2, z, x + 1, g - 2, z + 1, GLOW)
    # roundabout: square ring of blue ice, half-size 52..54, island (|d| <= 51) with pavement
    for d in range(52, 55):
        W.fill(cx - d, fy, cz - d, cx + d, fy, cz - d, ICE); W.fill(cx - d, fy, cz + d, cx + d, fy, cz + d, ICE)
        W.fill(cx - d, fy, cz - d, cx - d, fy, cz + d, ICE); W.fill(cx + d, fy, cz - d, cx + d, fy, cz + d, ICE)
    W.fill(cx - 51, fy, cz - 51, cx + 51, fy, cz + 51, "minecraft:smooth_quartz")
    for k in range(0, 51, 10):                                                     # glowing inlay
        W.fill(cx - 50 + k, fy, cz - 50 + k, cx + 50 - k, fy, cz - 50 + k, "minecraft:purple_concrete" if k % 20 == 0 else "minecraft:smooth_quartz")
    # raise the curbs: a 1-block quartz kerb inside the ice ring (island side) so boats stay on the ring, with gaps at the three lane mouths
    for d in (51,):
        for t in range(-d, d + 1):
            if abs(t) <= 4:
                continue
            for (x, z) in ((cx + t, cz - d), (cx + t, cz + d), (cx - d, cz + t), (cx + d, cz + t)):
                W.set(x, fy + 1, z, "minecraft:quartz_slab[type=bottom]")
    # lane mouths: the three trunks run into the ring; the ice continues to a boarding pier on the island, with boat chests either side + a departure board
    for (dx, dz, nm) in ((0, -1, "N"), (1, 0, "E"), (0, 1, "S")):
        px_, pz_ = (1, 0) if dx == 0 else (0, 1)                      # perpendicular unit vector
        pt = lambda r, w: (cx + dx * r + px_ * w, cz + dz * r + pz_ * w)
        for r in range(51, 37, -1):
            for w in (-1, 0, 1):
                x, z = pt(r, w); W.set(x, fy, z, ICE)
        title, rows = SPEC[nm]
        for w, f in ((-4, "south" if dx == 0 else "east"), (4, "north" if dx == 0 else "west")):
            x, z = pt(40, w)
            W.set(x, fy + 1, z, "minecraft:polished_blackstone_bricks")
            C.chest(W, x, fy + 2, z, f, items=[("minecraft:oak_boat", 16), ("minecraft:spruce_boat", 16), ("minecraft:cherry_boat", 16), ("minecraft:bamboo_raft", 16)])
        x, z = pt(38, 6)
        W.fill(x, fy + 1, z, x, fy + 3, z, "minecraft:polished_blackstone_bricks")
        C.sign(W, x, fy + 4, z, [title, rows[0], rows[1], rows[2]], rot={(0, -1): 0, (1, 0): 4, (0, 1): 8}[(dx, dz)], color="light_blue")
        x, z = pt(36, 6)
        C.sign(W, x, fy + 1, z, ["BOARD HERE", "place a boat on", "the BLUE ICE", "and ride"], rot={(0, -1): 0, (1, 0): 4, (0, 1): 8}[(dx, dz)], color="white")
    C.sign(W, cx - 6, fy + 1, cz + 40, ["ICE BOAT HIGHWAY", "DISTRIBUTION CENTRE", "U1 - first underground floor", "stairs: central shaft"], rot=0, color="light_blue")
    # four-way info pavilion in the island centre: a lectern desk + banners
    for (ox_, oz_) in ((-12, -12), (12, -12), (-12, 12), (12, 12)):
        W.fill(cx + ox_, fy + 1, cz + oz_, cx + ox_, fy + 5, cz + oz_, "minecraft:polished_blackstone_bricks"); W.set(cx + ox_, fy + 6, cz + oz_, SEA)
    for t in range(-10, 11, 4):
        W.set(cx + t, fy + 1, cz - 20, "minecraft:purple_banner[rotation=0]"); W.set(cx + t, fy + 1, cz + 20, "minecraft:purple_banner[rotation=8]")
    # surface stairs (4): west / east / north / south of the ring, inside the hall
    exits = []
    for (x0, z0) in ((cx - H + 4, cz - 4), (cx + H - 10, cz - 4), (cx - 22, cz - H + 4), (cx + 14, cz + H - 14)):
        surface_stairs(W, x0, z0)
        exits.append((x0, z0))
    return exits


def surface_stairs(W, x0, z0, label="ICE BOAT HIGHWAY"):
    """stairwell (5 wide) from the U1 floor up through the ground layer; a small stone kiosk at the top"""
    fy = floor_y(); g = L.GROUND_TOP; base = fy + 1; fh = g + 1 - base
    C.stairwell(W, x0, z0, base, 2, fh)
    depth = fh // 2 + 1 + 3
    W.fill(x0, g + 1, z0 - 4, x0 + 4, g + 5, z0 + depth, AIR)                       # clear the kiosk space + 4-deep forecourt (whatever stood there)
    W.fill(x0 - 1, g + 1, z0, x0 - 1, g + 3, z0 + depth + 1, BRK); W.fill(x0 + 5, g + 1, z0, x0 + 5, g + 3, z0 + depth + 1, BRK)
    W.fill(x0 - 1, g + 1, z0 + depth + 1, x0 + 5, g + 3, z0 + depth + 1, BRK)
    W.fill(x0 - 1, g + 4, z0, x0 + 5, g + 4, z0 + depth + 1, DT)                      # the kiosk is one block lower than before (3 clear, roof at g+4)
    W.fill(x0, g, z0 - 4, x0 + 4, g, z0 - 1, "minecraft:stone_bricks")
    W.set(x0 + 2, g + 3, z0 + 2, "minecraft:lantern[hanging=true]")
    C.sign(W, x0 + 2, g + 1, z0 - 2, [label, "stairs down to the", "boat highways", "(U1)"], rot=0, color="light_blue")
    PROBES.append((x0, z0))


CITY_ORIGIN = {"frostholm": (8192, 9728), "sandspire": (9216, 9728), "emberforge": (10240, 9728), "skyreach": (6144, 6656), "gearhold": (7168, 6656),
               "mycelia": (8192, 6656), "endreach": (9216, 6656), "jade": (10240, 6656), "pandora": (10240, 8192), "rcity": (11264, 8192), "ithaca": (12288, 8192)}
CITY_TITLE = {"frostholm": "FROSTHOLM", "sandspire": "SANDSPIRE", "emberforge": "EMBERFORGE", "skyreach": "SKYREACH", "gearhold": "GEARHOLD", "mycelia": "MYCELIA",
              "endreach": "ENDREACH", "jade": "JADE DYNASTY", "pandora": "PANDORA", "rcity": "REDSTONE CITY", "ithaca": "ITHACA CITY"}


def city(W, name):
    """highway tunnels through a city build + its boat dock on the first free stretch of a lane near the centre (the centre itself usually holds the big landmark)"""
    ox, oz = CITY_ORIGIN[name]
    n = carve(W, ox, oz)
    lanes = []                                    # (axis, fixed local coordinate, local lo, local hi)
    for (axis, c, a0, a1, nm) in TRUNKS:
        if axis == "x" and oz <= c < oz + W.sz:
            lanes.append(("x", c - oz, max(a0, ox) - ox, min(a1, ox + W.sx - 1) - ox))
        if axis == "z" and ox <= c < ox + W.sx:
            lanes.append(("z", c - ox, max(a0, oz) - oz, min(a1, oz + W.sz - 1) - oz))
    g = L.GROUND_TOP
    cands = []
    for (axis, c, lo, hi) in lanes:
        for d in range(48, 340, 8):
            for sgn in (-1, 1):
                t = 384 + sgn * d
                if lo + 20 <= t <= hi - 20:
                    cands.append((d, axis, c, t))
    cands.sort()
    for (d, axis, c, t) in cands:
        hx, hz = (t, c) if axis == "x" else (c, t)
        # kiosk footprint (hx+4 .. hx+8, hz+3-4 .. hz+3+depth+1) must be free air above a plain ground
        x0, z0 = hx + 4, hz + 3
        reg = W.a[g + 1:g + 7, z0 - 5:z0 + 12, x0 - 2:x0 + 8]
        top = W.a[g, z0 - 5:z0 + 12, x0 - 2:x0 + 8]
        if reg.any():
            continue
        names = {W.palette[i][0] for i in np.unique(top)}
        if names & {"minecraft:water", "minecraft:lava", "minecraft:ice", "minecraft:blue_ice", "minecraft:frosted_ice"}:
            continue
        if (hx - 14 < 0) or (hx + 14 >= W.sx) or (hz - 14 < 0) or (hz + 14 >= W.sz):
            continue
        dock_hall(W, hx, hz, axis, CITY_TITLE[name])
        PROBES.append(("dock", name, hx + ox, hz + oz))
        return n
    print("  WARNING: no free spot for the boat dock in", name)
    return n


ORIGIN = (6400, 6992)          # world X, Z of the gap-strip litematic's local (0, 0)


def main(out_dir):
    import os, sys, json
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import annex
    strips = gap_strips()
    regions, total = {}, 0
    info = []
    for nm, (px, pz, W) in strips.items():
        prep = dict(arr=W.a, pal=W.palette, size=(W.sx, W.sy, W.sz), tiles=W.tiles, ents=[])
        regions["Highway " + nm] = annex.pack_region(prep, position=(px - ORIGIN[0], 0, pz - ORIGIN[1]))
        total += int(np.count_nonzero(W.a))
        info.append(dict(name=nm, x=px, z=pz, sx=W.sx, sz=W.sz))
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "RIFTBREK_ICE_BOAT_HIGHWAYS.litematic")
    annex.write_litematic(path, regions, "Ice Boat Highways", "RIFTBREK Design",
                          "U1 highway tunnels between the cities (32-wide strips). Origin: world X %d, Z %d." % ORIGIN, total=total, enclosing=(11000, 384, 4000))
    json.dump(info, open(os.path.join(out_dir, "highway_info.json"), "w"), indent=1)
    print("saved", path, "strips", len(strips), "blocks", total)
    return path, info
