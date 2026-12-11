"""Capital connectors (lead): ground, streets, shared transit tunnels at y 101, HB link, royal skybridge middle section, perimeter wall ring, Chunk Ban Square (simulated).
usage: python -m riftbrek.vg_connect <outdir>        ->  RIFTBREK_VG_CONNECT.litematic (origin world X 7200 Z 13824) + RIFTBREK_VG_WALL.litematic (origin X 7184 Z 13808)"""
import os, sys, json, math
import numpy as np
from .world import World
from . import vg_common as V
from . import build_common as C

SX0, SZ0, CELL = V.SX0, V.SZ0, V.CELL
G = V.G
Y = V.TRANSIT_Y
KEYS = list(V.SPEC)


def canvas(key):
    ox, oz = V.origin(key); sx, sz = V.canvas_size(key)
    return ox, oz, sx, sz


def centre(key):
    return V.cell_centre(key)


H_PAIRS = [("birds", "unstables"), ("archivist", "castle"), ("castle", "abstracters"), ("wildcards", "nexus"), ("nexus", "veil")]
V_PAIRS = [("birds", "castle"), ("castle", "nexus"), ("unstables", "abstracters"), ("abstracters", "veil"), ("archivist", "wildcards")]


def lanes():
    """list of (kind, [(x, z) polyline points in WORLD coordinates]); kind rail / ice.  Lane centre lines match Building.transit_stubs (rail -4, ice +4 across the travel axis)."""
    out = []
    for a, b in H_PAIRS:
        ax, az, asx, asz = canvas(a); bx, bz, _, _ = canvas(b); cz = centre(a)[1]
        out.append(("rail", [(ax + asx - 1, cz - 4), (bx, cz - 4)])); out.append(("ice", [(ax + asx - 1, cz + 4), (bx, cz + 4)]))
    for a, b in V_PAIRS:
        ax, az, asx, asz = canvas(a); bx, bz, _, _ = canvas(b); cx = centre(a)[0]
        out.append(("rail", [(cx - 4, az + asz - 1), (cx - 4, bz)])); out.append(("ice", [(cx + 4, az + asz - 1), (cx + 4, bz)]))
    # Half-Bloods link: district east edge (X 6063, stub z = 14400 +-4) -> west edge of the capital -> Birds west stub (z 14080 +-4)
    out.append(("rail", [(6064, 14396), (7204, 14396), (7204, 14076), (canvas("birds")[0], 14076)]))
    out.append(("ice", [(6064, 14404), (7212, 14404), (7212, 14084), (canvas("birds")[0], 14084)]))
    return out


def paint_tunnels(W, ox, oz):
    """two passes so crossing lanes never wall each other in: pass 1 walls/floor/roof, pass 2 air + rails / ice"""
    L = lanes()
    cells = {}
    for kind, pts in L:
        for (xa, za), (xb, zb) in zip(pts, pts[1:]):
            n = max(abs(xb - xa), abs(zb - za))
            dx = (xb > xa) - (xb < xa); dz = (zb > za) - (zb < za)
            for i in range(n + 1):
                cells[(kind, xa + dx * i, za + dz * i)] = ("x" if dz == 0 else "z", i)
    def inb(x, z): return 0 <= x - ox < W.sx and 0 <= z - oz < W.sz
    for (kind, x, z), (ax, i) in cells.items():
        for d in range(-3, 4):
            for e in range(-3, 4):
                xx, zz = x + d, z + e
                if inb(xx, zz):
                    for yy in range(Y - 1, Y + 6):
                        W.a[yy, zz - oz, xx - ox] = W.B("minecraft:polished_blackstone_bricks")
    for (kind, x, z), (ax, i) in cells.items():
        for d in range(-2, 3):
            for e in range(-2, 3):
                xx, zz = x + d, z + e
                if inb(xx, zz):
                    for yy in range(Y, Y + 5):
                        W.a[yy, zz - oz, xx - ox] = 0
    for (kind, x, z), (ax, i) in cells.items():
        if not inb(x, z):
            continue
        shape = "east_west" if ax == "x" else "north_south"
        lx, lz = x - ox, z - oz
        if kind == "rail":
            W.set(lx, Y - 1, lz, "minecraft:redstone_block" if (x + z) % 3 == 0 else "minecraft:stone_bricks")
            W.set(lx, Y, lz, f"minecraft:powered_rail[powered=true,shape={shape},waterlogged=false]" if (x + z) % 3 == 0 else f"minecraft:rail[shape={shape},waterlogged=false]")
        else:
            for d in (-1, 0, 1):
                W.set(lx + (d if ax == "z" else 0), Y - 1, lz + (d if ax == "x" else 0), "minecraft:blue_ice")
        if (x + z) % 12 == 0:
            W.set(lx, Y + 5, lz, V.LAMP)
    # corners of the rail polylines need curved rails
    for kind, pts in L:
        if kind != "rail":
            continue
        for (p0, p1, p2) in zip(pts, pts[1:], pts[2:]):
            x, z = p1
            if not inb(x, z):
                continue
            a = (p0[0] - x, p0[1] - z); c = (p2[0] - x, p2[1] - z)
            arms = set()
            for (vx, vz) in (a, c):
                arms.add("west" if vx < 0 else "east" if vx > 0 else ("north" if vz < 0 else "south"))
            shp = {frozenset(("north", "west")): "north_west", frozenset(("north", "east")): "north_east", frozenset(("south", "west")): "south_west", frozenset(("south", "east")): "south_east"}[frozenset(arms)]
            W.set(x - ox, Y, z - oz, f"minecraft:rail[shape={shp},waterlogged=false]"); W.set(x - ox, Y - 1, z - oz, "minecraft:stone_bricks")


ROADS = []          # (x0, z0, x1, z1) world, inclusive
LAMPS = []


def plan_roads():
    R = ROADS
    for bx in (SX0 + CELL, SX0 + 2 * CELL):                                  # N-S borders
        R.append((bx - 8, SZ0, bx + 7, SZ0 + 3 * CELL - 1))
    for bz in (SZ0 + CELL, SZ0 + 2 * CELL):                                  # E-W borders
        R.append((SX0, bz - 8, SX0 + 3 * CELL - 1, bz + 7))
    R.append((SX0 + CELL // 2 + CELL - 12, SZ0 + 2 * CELL, SX0 + CELL // 2 + CELL + 11, SZ0 + 3 * CELL - 1))      # main avenue x 7968 to the south gate
    R.append((SX0 + CELL // 2 + CELL - 12, SZ0, SX0 + CELL // 2 + CELL + 11, SZ0 + CELL))                          # avenue north part (Birds approach)
    # each building's entrance road (south apron) from its canvas south edge to the next E-W border road
    for k in KEYS:
        ox, oz, sx, sz = canvas(k); cx = centre(k)[0]
        R.append((cx - 12, oz + sz, cx + 12, oz + sz + 40))
    # Half-Bloods link road along the Birds row to the west gate
    R.append((6064, 14072, 7199, 14087))


def paint_ground(W, ox, oz):
    W.fill(0, 40, 0, W.sx - 1, G - 4, W.sz - 1, "minecraft:deepslate")
    W.fill(0, G - 3, 0, W.sx - 1, G - 1, W.sz - 1, "minecraft:stone")
    W.fill(0, G, 0, W.sx - 1, G, W.sz - 1, "minecraft:grass_block[snowy=false]")
    for (x0, z0, x1, z1) in ROADS:
        a0, b0, a1, b1 = max(x0 - ox, 0), max(z0 - oz, 0), min(x1 - ox, W.sx - 1), min(z1 - oz, W.sz - 1)
        if a0 > a1 or b0 > b1:
            continue
        W.fill(a0, G, b0, a1, G, b1, "minecraft:stone_bricks")
        for x in range(a0, a1 + 1):
            for z in range(b0, b1 + 1):
                if (x + ox + z + oz) % 11 == 0:
                    W.a[G, z, x] = W.B("minecraft:polished_blackstone_bricks")
        # lamp posts along the long edges every 24
        if (x1 - x0) > (z1 - z0):
            for x in range(a0 + 4, a1, 24):
                for z in (b0, b1):
                    W.fill(x, G + 1, z, x, G + 4, z, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]"); W.set(x, G + 5, z, "minecraft:lantern[hanging=false,waterlogged=false]")
        else:
            for z in range(b0 + 4, b1, 24):
                for x in (a0, a1):
                    W.fill(x, G + 1, z, x, G + 4, z, "minecraft:polished_blackstone_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]"); W.set(x, G + 5, z, "minecraft:lantern[hanging=false,waterlogged=false]")


def chunk_ban_square(W, ox, oz):
    """48 x 48 simulated checkpoint pad just inside the south gate: command blocks run the existing safe zone functions (no chunk is touched)"""
    cx, cz = SX0 + CELL // 2 + CELL, SZ0 + 3 * CELL - 40
    x0, z0 = cx - 24, cz - 24
    for x in range(x0, x0 + 48):
        for z in range(z0, z0 + 48):
            lx, lz = x - ox, z - oz
            if 0 <= lx < W.sx and 0 <= lz < W.sz:
                W.a[G, lz, lx] = W.B("minecraft:polished_blackstone" if ((x - x0) // 4 + (z - z0) // 4) % 2 else "minecraft:purple_concrete")
    for x in (x0, x0 + 47):
        for z in (z0, z0 + 47):
            W.fill(x - ox, G + 1, z - oz, x - ox, G + 7, z - oz, "minecraft:obsidian"); W.set(x - ox, G + 8, z - oz, V.LAMP)
    for x in range(x0, x0 + 48):
        for z in (z0, z0 + 47): W.set(x - ox, G, z - oz, "minecraft:crying_obsidian")
    for z in range(z0, z0 + 48):
        for x in (x0, x0 + 47): W.set(x - ox, G, z - oz, "minecraft:crying_obsidian")
    C.cmdblock(W, cx - ox, G - 1, cz - oz, "function riftbrek:zone/chunkban")
    C.sign(W, cx - ox, G + 1, z0 - oz - 2, ["CHUNK BAN SQUARE", "SIMULATED ZONE", "no chunk is touched", "unauthorised: ejected"], rot=8)


def skybridge(W, ox, oz):
    """middle of the royal skybridge: Castle canvas north edge (z 14400, F10 stand y 258) -> Birds canvas south edge (z 14223, F11 stand y 271): glass corridor, a 13-step stair run
    (stairs facing north = ascending toward Birds) 20 blocks before the Birds end; drawn into whichever ground strip contains each cell (bounds-checked)"""
    cx = SX0 + CELL // 2 + CELL
    ycast, ybirds = V.GY + 13 * 9, V.GY + 13 * 10
    z_from, z_to = 14399, 14224
    run0 = z_to + 20
    BR = "minecraft:polished_blackstone_bricks"; GL = "minecraft:purple_stained_glass"
    def S(x, y, z, bl):
        W.set(x - ox, y, z - oz, bl)
    for z in range(z_to, z_from + 1):
        if z >= run0 + 13:
            ys = ycast
        elif z >= run0:
            ys = ycast + (12 - (z - run0)) + 1                      # floor level (stand y) above the step block
        else:
            ys = ybirds
        for x in range(cx - 3, cx + 4):
            S(x, ys - 1, z, BR)
            for yy in range(ys, ys + 4):
                S(x, yy, z, 0)
            S(x, ys + 4, z, GL)
        for x in (cx - 4, cx + 4):
            for yy in range(ys - 1, ys + 5):
                S(x, yy, z, GL if yy > ys - 1 else BR)
        if z % 12 == 0:
            S(cx, ys + 3, z, V.LAMP)
    for k in range(13):                                                # the steps: block y = ycast + k, stairs facing north (ascend toward Birds)
        z = run0 + 12 - k
        ysb = ycast + k
        for x in range(cx - 3, cx + 4):
            for yy in range(ysb + 1, ysb + 5):
                S(x, yy, z, 0)
            S(x, ysb, z, V.stairs("polished_blackstone_brick", "north"))
            for yy in range(ycast - 1, ysb):
                S(x, yy, z, BR)
    for z in range(z_to + 8, z_from, 40):
        for x in (cx - 4, cx + 4):
            for yy in range(G + 1, ycast - 1):
                S(x, yy, z, BR)


def build_connect(out):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import annex
    plan_roads()
    regions = []
    for c in range(3):
        for r in range(3):
            X0, Z0 = SX0 + CELL * c, SZ0 + CELL * r
            key = next((k for k in KEYS if V.SPEC[k][1] == (c, r)), None)
            if key is None:
                regions.append(("gateway cell", X0, Z0, CELL, CELL))
            else:
                ox, oz, sx, sz = canvas(key)
                for nm, (a, b, w, d) in (("N", (X0, Z0, CELL, oz - Z0)), ("S", (X0, oz + sz, CELL, Z0 + CELL - oz - sz)), ("W", (X0, oz, ox - X0, sz)), ("E", (ox + sx, oz, X0 + CELL - ox - sx, sz))):
                    if w > 0 and d > 0:
                        regions.append(("%s %s" % (key, nm), a, b, w, d))
    packed, total = {}, 0
    for (nm, a, b, w, d) in regions:
        W = World(w, 384, d)
        paint_ground(W, a, b)
        paint_tunnels(W, a, b)
        if nm == "gateway cell":
            pass
        packed[nm] = (W, (a - SX0, 0, b - SZ0))
    # the south part (chunk ban square) and skybridge live in the strips that contain them
    for nm, (W, pos) in packed.items():
        a, b = pos[0] + SX0, pos[2] + SZ0
        if nm == "nexus S":
            chunk_ban_square(W, a, b)
        if nm in ("birds S", "castle N"):
            skybridge(W, a, b)
    out_regions = {}
    for nm, (W, pos) in packed.items():
        prep = dict(arr=W.a, pal=W.palette, size=(W.sx, 384, W.sz), tiles=W.tiles, ents=[])
        out_regions[nm] = annex.pack_region(prep, position=pos)
        total += int(np.count_nonzero(W.a))
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "RIFTBREK_VG_CONNECT.litematic")
    annex.write_litematic(path, out_regions, "Vanguard capital connectors", "RIFTBREK Design", "ground, roads, transit tunnels, Chunk Ban Square (simulated)", total=total, enclosing=(3 * CELL, 384, 3 * CELL))
    print("saved", path, "regions", len(out_regions), "blocks", total)
    return path


def build_skybridge(out):
    """the glass corridor between the Birds and Castle canvases: its own thin strip region (x 7952..7983, z 14224..14399)"""
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import annex
    ox, oz, w, d = SX0 + CELL // 2 + CELL - 16, 14224, 32, 14400 - 14224
    W = World(w, 384, d)
    skybridge(W, ox, oz)
    prep = dict(arr=W.a, pal=W.palette, size=(w, 384, d), tiles=[], ents=[])
    path = os.path.join(out, "RIFTBREK_VG_SKYBRIDGE.litematic")
    annex.write_litematic(path, {"royal skybridge": annex.pack_region(prep, position=(0, 0, 0))}, "Royal skybridge", "RIFTBREK Design", "Castle F10 -> Birds F11", total=int(np.count_nonzero(W.a)), enclosing=(w, 384, d))
    print("saved", path)
    return path, (ox, oz)


def build_wall(out):
    from . import build_pipeline as BP
    BP.configure(1568, 1568)
    BP.EXTRA_GATES_W[:] = [14080 - 6 - (13808 + 16)]
    os.makedirs(out, exist_ok=True)
    R = BP.build()
    path = os.path.join(out, "RIFTBREK_VG_WALL.litematic")
    BP.save(R, path)
    print("saved", path)
    return path


if __name__ == "__main__":
    out = sys.argv[1]
    what = sys.argv[2] if len(sys.argv) > 2 else "all"
    if what in ("all", "connect"):
        build_connect(out)
    if what in ("all", "wall"):
        build_wall(out)
