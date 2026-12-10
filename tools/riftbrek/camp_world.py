"""Camp Half-Blood world assembly: the bridge network between the 15 isles, the approach road from the Pipeline gate, and the Pipeline South Annex ring.
usage: python -m riftbrek.camp_world bridges <outdir>      (litematic with every bridge strip; origin world X 2192, Z 11536)
       python -m riftbrek.camp_world ring <outdir>          (the annex ring litematic; origin world X -2736, Z 11520)"""
import os, sys, json
import numpy as np
from .camp_lib import *
from .camp_build import COLX, ROWZ, LAYOUT, GODS

ORIGIN = (2192, 11536)                  # world coordinates of the bridges litematic origin (multiples of 16)
RING = dict(px=-2736, pz=11520, lx=16816, lz=5424)


def strip(sx, sz):
    W = World(sx, SY, sz)
    return W


def deck_strip(length, along, centre=16, width=15):
    """a bridge strip: `along` = 'x' (strip is length x 32) or 'z' (32 x length); deck at y=140 with walls and lanterns, quartz piers every 48 blocks down to y=100"""
    sx, sz = (length, 32) if along == "x" else (32, length)
    W = strip(sx, sz)
    deck = "minecraft:smooth_quartz"
    for i in range(length):
        for w in range(-width // 2, width // 2 + 1):
            x, z = (i, centre + w) if along == "x" else (centre + w, i)
            W.a[G, z, x] = W.B(deck)
        for w in (-(width // 2) - 1, width // 2 + 1):
            x, z = (i, centre + w) if along == "x" else (centre + w, i)
            W.a[G, z, x] = W.B("minecraft:quartz_bricks")
            W.a[G + 1, z, x] = W.B(wall("quartz"))
            if i % 16 == 8:
                W.a[G + 2, z, x] = W.B(lantern(False))
        if i % 48 == 24:                                 # piers (the bridge never floats on nothing)
            for w in (-(width // 2) - 1, width // 2 + 1):
                x, z = (i, centre + w) if along == "x" else (centre + w, i)
                W.fill(x - 1, FLOOR_Y, z - 1, x + 1, G - 1, z + 1, "minecraft:stone_bricks")
    return W


def build_bridges(out_dir):
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import annex
    os.makedirs(out_dir, exist_ok=True)
    regions, total = {}, 0
    have = set(LAYOUT.values())
    for name, (c, r) in LAYOUT.items():
        if (c + 1, r) in have:
            x0 = COLX[c] + SX
            ln = COLX[c + 1] - x0
            z0 = ROWZ[r] + C0 - 16
            w = deck_strip(ln, "x")
            regions[f"bridge {name}-east"] = (w, (x0 - ORIGIN[0], 0, z0 - ORIGIN[1]))
        if (c, r + 1) in have:
            z0 = ROWZ[r] + SZ
            ln = ROWZ[r + 1] - z0
            x0 = COLX[c] + C0 - 16
            w = deck_strip(ln, "z")
            regions[f"bridge {name}-south"] = (w, (x0 - ORIGIN[0], 0, z0 - ORIGIN[1]))
    # approach road from the Pipeline gate (x 5648..5679) to the Arrival isle north causeway (x = 5200 + 466)
    z0 = 11536
    ln = ROWZ[0] - z0
    w = deck_strip(ln, "z", centre=18, width=19)
    regions["approach road"] = (w, (5648 - ORIGIN[0], 0, z0 - ORIGIN[1]))
    packed = {}
    for k, (W, pos) in regions.items():
        prep = dict(arr=W.a, pal=W.palette, size=(W.sx, SY, W.sz), tiles=W.tiles, ents=[])
        packed[k] = annex.pack_region(prep, position=pos)
        total += int(np.count_nonzero(W.a))
    path = os.path.join(out_dir, "RIFTBREK_CAMP_BRIDGES.litematic")
    annex.write_litematic(path, packed, "Camp Half-Blood bridges", "RIFTBREK Design", "marble bridges between the 15 isles + the approach road from the Pipeline gate",
                          total=total, enclosing=(max(p[0] for _, p in regions.values()) + 1024, SY, max(p[2] for _, p in regions.values()) + 1024))
    print("saved", path, "bridges", len(regions), "blocks", total)
    return path


def build_ring(out_dir):
    from . import build_pipeline as BP
    BP.configure(RING["lx"], RING["lz"])
    os.makedirs(out_dir, exist_ok=True)
    R = BP.build()
    path = os.path.join(out_dir, "RIFTBREK_PIPELINE_SOUTH_ANNEX.litematic")
    total = BP.save(R, path)
    json.dump(BP.PROBES, open(os.path.join(out_dir, "annex_probes.json"), "w"), indent=1)
    print("saved", path, "solid", total)
    return path


if __name__ == "__main__":
    what, out = sys.argv[1], sys.argv[2]
    if what == "bridges":
        build_bridges(out)
    else:
        build_ring(out)
