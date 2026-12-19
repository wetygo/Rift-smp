"""The twelve hub bridges: straight 9 wide quartz decks (deck block y 244, stand y 245) with wall railings, lanterns every 16 and a pier every 80 blocks, from the hub gates
on the Mount Olympus terrace to the arrival platforms of the isles.  Cells are computed once (deterministic) and drawn by whoever owns the chunk:
the district canvas draws its part, the isle canvases already hold their platforms, the rest is written here as one-chunk regions.
usage: python -m riftbrek.hb_bridges <outdir>"""
import os, sys, math, json
import numpy as np
from . import hb_lib as H
from .world import World

DECK = H.DECK_Y
WIDTH = 9
SY = 384


def bridge_cells():
    cells = {}
    piers = []
    for god in H.ORDER:
        gx, gz = H.hub_gate(god)
        lx, lz = H.landing(god)
        dx, dz = lx - gx, lz - gz
        L = math.hypot(dx, dz)
        ux, uz = dx / L, dz / L
        px, pz = -uz, ux
        n = int(L / 0.35)
        for i in range(n + 1):
            cx_, cz_ = gx + ux * i * 0.35, gz + uz * i * 0.35
            for w in np.arange(-WIDTH / 2 - 1.0, WIDTH / 2 + 1.01, 0.35):
                x, z = int(math.floor(cx_ + px * w)), int(math.floor(cz_ + pz * w))
                aw = abs(w)
                code = 1 if aw <= WIDTH / 2 else 2
                old = cells.get((x, z))
                if old is None or code < old:
                    cells[(x, z)] = code
            if i % int(16 / 0.35) == 0 and 0 < i < n:
                for s in (-1, 1):
                    x, z = int(math.floor(cx_ + px * s * (WIDTH / 2 + 0.5))), int(math.floor(cz_ + pz * s * (WIDTH / 2 + 0.5)))
                    cells[(x, z)] = 3
        for i in range(int(L / 80) + 1):
            if i * 80 > 20 and L - i * 80 > 20:
                piers.append((int(round(gx + ux * i * 80)), int(round(gz + uz * i * 80))))
    return cells, piers


def owner_boxes():
    d = H.DIST
    boxes = [(d["x"], d["z"], d["x"] + d["size"], d["z"] + d["size"])]
    for g in H.ORDER:
        ox, oz = H.isle_origin(g)
        boxes.append((ox, oz, ox + H.ISLE, oz + H.ISLE))
    return boxes


def inside(boxes, x, z):
    return any(b[0] <= x < b[2] and b[1] <= z < b[3] for b in boxes)


def draw(W, ox, oz, cells, piers):
    """write the bridge cells that fall inside the canvas W (world origin ox, oz)"""
    qd = W.B("minecraft:smooth_quartz"); qb = W.B("minecraft:quartz_bricks"); wl = W.B("minecraft:diorite_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]")
    lt = W.B("minecraft:lantern[hanging=false,waterlogged=false]")
    for (x, z), code in cells.items():
        lx, lz = x - ox, z - oz
        if not (0 <= lx < W.sx and 0 <= lz < W.sz):
            continue
        if code == 1:
            W.a[DECK, lz, lx] = qd
            W.a[DECK + 1:DECK + 4, lz, lx] = 0
        elif code == 2:
            W.a[DECK, lz, lx] = qb; W.a[DECK + 1, lz, lx] = wl
        else:
            W.a[DECK, lz, lx] = qb; W.a[DECK + 1, lz, lx] = wl; W.a[DECK + 2, lz, lx] = lt
    for (x, z) in piers:
        lx, lz = x - ox, z - oz
        if 1 <= lx < W.sx - 1 and 1 <= lz < W.sz - 1:
            W.fill(lx - 1, 141, lz - 1, lx + 1, DECK - 1, lz + 1, "minecraft:stone_bricks")


def build_tiles(out):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import annex
    cells, piers = bridge_cells()
    boxes = owner_boxes()
    chunks = {}
    for (x, z), c in cells.items():
        if inside(boxes, x, z):
            continue
        chunks.setdefault((x >> 4, z >> 4), []).append(((x, z), c))
    pier_ch = {}
    for (x, z) in piers:
        if not inside(boxes, x, z):
            pier_ch.setdefault(((x - 1) >> 4, (z - 1) >> 4), []).append((x, z))
            pier_ch.setdefault(((x + 1) >> 4, (z + 1) >> 4), []).append((x, z))
    keys = sorted(set(chunks) | set(pier_ch))
    minx = min(k[0] for k in keys) * 16; minz = min(k[1] for k in keys) * 16
    regions, total = {}, 0
    for k in keys:
        W = World(16, SY, 16)
        draw(W, k[0] * 16, k[1] * 16, dict(chunks.get(k, [])), pier_ch.get(k, []))
        prep = dict(arr=W.a, pal=W.palette, size=(16, SY, 16), tiles=[], ents=[])
        regions["bridge %d,%d" % k] = annex.pack_region(prep, position=(k[0] * 16 - minx, 0, k[1] * 16 - minz))
        total += int(np.count_nonzero(W.a))
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "RIFTBREK_HB_BRIDGES.litematic")
    annex.write_litematic(path, regions, "Hub bridges", "RIFTBREK Design", "twelve bridges between the Mount Olympus hub terrace and the twelve isles",
                          total=total, enclosing=(max(k[0] for k in keys) * 16 - minx + 16, SY, max(k[1] for k in keys) * 16 - minz + 16))
    json.dump(dict(origin=[minx, minz], chunks=len(keys), cells=len(cells)), open(os.path.join(out, "bridges.json"), "w"))
    print("saved", path, "chunks", len(keys), "cells", len(cells), "origin", (minx, minz))
    return path, (minx, minz)



def build_approach(out):
    """28 wide boulevard on the ground from the Pipeline annex gate (z 11536) to the district north edge (z 14016): world x 5648..5695, 3 chunks wide"""
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import annex
    ln = 14016 - 11536
    W = World(48, SY, ln)
    for z in range(ln):
        for x in range(12, 40):
            W.a[140, z, x] = W.B("minecraft:stone_bricks" if (x + z) % 9 else "minecraft:smooth_quartz")
        for x in (10, 41):
            W.a[140, z, x] = W.B("minecraft:stone_bricks")
            if z % 24 == 8:
                W.a[141:144, z, x] = W.B("minecraft:diorite_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]"); W.a[144, z, x] = W.B("minecraft:lantern[hanging=false,waterlogged=false]")
    prep = dict(arr=W.a, pal=W.palette, size=(48, SY, ln), tiles=[], ents=[])
    path = os.path.join(out, "RIFTBREK_HB_APPROACH.litematic")
    annex.write_litematic(path, {"approach boulevard": annex.pack_region(prep, position=(0, 0, 0))}, "Approach boulevard", "RIFTBREK Design", "gate of the Pipeline South Annex to the Half-Bloods district",
                          total=int(np.count_nonzero(W.a)), enclosing=(48, SY, ln))
    print("saved", path)


if __name__ == "__main__":
    if len(sys.argv) > 2 and sys.argv[2] == "approach":
        build_approach(sys.argv[1]); sys.exit(0)
    build_tiles(sys.argv[1])
