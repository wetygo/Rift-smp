"""dev harness: build the Exchange alone in a small canvas (ground + stone below), report problems, optionally render."""
import sys, os, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import layout as L, build_exchange as E
from riftbrek.world import World
OX, OZ = 16, 16          # canvas offset of Exchange-local (0,0); the canvas origin is HQ-local (192, 432)
def make():
    W = World(128, 384, 144)
    W.fill(0, 0, 0, 127, L.GROUND_TOP - 1, 143, "minecraft:stone")
    W.fill(0, L.GROUND_TOP, 0, 127, L.GROUND_TOP, 143, "minecraft:grass_block[snowy=false]")
    s = E.build(W, OX, OZ)
    return W, s
if __name__ == "__main__":
    t = time.time(); W, s = make(); print("built %.1fs, palette %d, dest %d, machines %d" % (time.time() - t, len(W.palette), len(E.DEST), len(E.MACH)))

def audit_mem():
    import audit_exchange as AE
    W, s = make()
    GT = L.GROUND_TOP
    D = [(n, OX + x, GT + y, OZ + z) for (n, x, y, z) in E.DEST]
    pairs = {}
    for (n, x, y, z) in D:
        if n.endswith(" foot"): pairs.setdefault(n[:-5], {})["f"] = (x, y, z)
        if n.endswith(" head"): pairs.setdefault(n[:-5], {})["h"] = (x, y, z)
    stairs = [(k, v["f"], v["h"]) for k, v in pairs.items() if "f" in v and "h" in v]
    seed = (OX + 41, GT + 1, OZ - 2)
    res = AE.run_arrays(W.a, W.palette, (0, 0, 0), D, seed, stairs=stairs)
    return W, s, res
if __name__ == "__main__" and len(sys.argv) > 1 and sys.argv[1] == "audit":
    audit_mem()


def make_route(out_json, canvas=True):
    """tour of every destination (nearest-first from the gate) as explicit on-foot cell paths, plus every stair walked up and down"""
    import json, audit_exchange as AE
    W, s, res = audit_mem()
    A = res["A"]; GT = L.GROUND_TOP
    D = {n: (OX + x, GT + y, OZ + z) for (n, x, y, z) in E.DEST}
    cur = A.idx(OX + 41, GT + 1, OZ - 2)
    todo = [(n, A.idx(*c)) for n, c in D.items() if "roof hatch" not in n]
    segs = []
    while todo:
        R = A.reach(cur)
        cand = [(R[c], n, c) for (n, c) in todo if c in R]
        if not cand:
            print("unreachable", [n for n, c in todo]); break
        cand.sort()
        _, n, c = cand[0]
        p = A.path(cur, c)
        segs.append(dict(name=n, cells=[[x - OX + 8400, y - GT + 76, z - OZ + 8640] for (y, z, x) in p]))
        todo = [t for t in todo if t[0] != n]; cur = c
    # stairs both ways
    for nm in ("quarters east stair", "quarters west stair", "stair A", "stair B"):
        f, h = A.idx(*D[nm + " foot"]), A.idx(*D[nm + " head"])
        pu = A.path(f, h); pd = A.path(h, f)
        segs.append(dict(name=nm + " UP", cells=[[x - OX + 8400, y - GT + 76, z - OZ + 8640] for (y, z, x) in pu], start=True))
        segs.append(dict(name=nm + " DOWN", cells=[[x - OX + 8400, y - GT + 76, z - OZ + 8640] for (y, z, x) in pd], start=True))
    json.dump(segs, open(out_json, "w"))
    print("route segments", len(segs), "cells", sum(len(sg["cells"]) for sg in segs))
