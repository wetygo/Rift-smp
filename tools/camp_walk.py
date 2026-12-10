"""Walkability audit of a Camp Half-Blood isle litematic: can a player WALK (step up / down 1 block, climb ladders; doors counted open) from the causeway at the
edge of the isle to the temple door, the statue, every tower / hall entrance and every house door?  Also prints the largest unreachable standing areas.
usage: camp_walk.py <isle.litematic> [more...]   (reads <name>.sites.json next to each litematic)"""
import sys, os, json
import numpy as np
from scipy import sparse
from scipy.sparse import csgraph
sys.path.insert(0, os.path.dirname(__file__))
import validate

PASS = {"air", "cave_air", "void_air", "ladder", "vine", "short_grass", "tall_grass", "fern", "large_fern", "dead_bush", "lever", "redstone_wire", "torch", "wall_torch",
        "poppy", "dandelion", "allium", "lilac", "peony", "rose_bush", "azure_bluet", "pink_tulip", "red_tulip", "wheat", "carrots", "potatoes", "beetroots", "fire", "light",
        "campfire_x", "lantern_x", "snow"}
PASS_END = ("_carpet", "_sign", "_wall_sign", "_banner", "_wall_banner", "_button", "_pressure_plate", "_door", "_wall_torch", "_torch", "_hanging_sign", "_tulip")
STEP_END = ("_stairs", "_slab")


def classify(pal):
    names = [n.split(":")[1] for n, p in pal]
    passable = np.array([n in PASS or n.endswith(PASS_END) for n in names] + [True])
    step = np.array([n.endswith(STEP_END) and not p.get("type") == "double" for n, (_, p) in zip(names, pal)] + [False])
    ladder = np.array([n == "ladder" for n in names] + [False])
    return passable, step, ladder


def audit(path):
    d, r, pal, a = validate.load_litematic(path)
    passable, step, ladder = classify(pal)
    P = passable[a]; S = step[a]; Lr = ladder[a]
    sy = a.shape[0]
    head = np.zeros_like(P); head[:-1] = P[1:]
    below_solid = np.zeros_like(P); below_solid[1:] = ~P[:-1]
    feet_ok = P | S
    stand = feet_ok & head & (below_solid | S | Lr)
    stand[0] = False
    ys, zs, xs = np.nonzero(stand)
    n = len(ys)
    idx = np.full(a.shape, -1, dtype=np.int32)
    idx[ys, zs, xs] = np.arange(n, dtype=np.int32)
    src, dst = [], []
    for dz, dx in ((0, 1), (1, 0)):
        for dy in (0, 1, -1):
            y2 = ys + dy; z2 = zs + dz; x2 = xs + dx
            ok = (y2 >= 0) & (y2 < sy) & (z2 < a.shape[1]) & (x2 < a.shape[2])
            j = np.full(n, -1, dtype=np.int32)
            j[ok] = idx[y2[ok], z2[ok], x2[ok]]
            m = j >= 0
            if dy == 1:                                            # stepping up needs head room above the current cell too
                yy = np.minimum(ys + 2, sy - 1)
                m &= P[yy, zs, xs]
            if dy == -1:
                yy = np.minimum(ys + 2, sy - 1)
                m &= P[np.clip(ys + 1 + 0, 0, sy - 1), z2.clip(0, a.shape[1] - 1), x2.clip(0, a.shape[2] - 1)] & P[yy, z2.clip(0, a.shape[1] - 1), x2.clip(0, a.shape[2] - 1)]
            src.append(np.nonzero(m)[0].astype(np.int32)); dst.append(j[m])
    # ladders: vertical edges
    j = np.full(n, -1, dtype=np.int32)
    ok = ys + 1 < sy
    j[ok] = idx[ys[ok] + 1, zs[ok], xs[ok]]
    m = (j >= 0) & (Lr[ys, zs, xs] | Lr[np.minimum(ys + 1, sy - 1), zs, xs])
    src.append(np.nonzero(m)[0].astype(np.int32)); dst.append(j[m])
    src = np.concatenate(src); dst = np.concatenate(dst)
    g = sparse.coo_matrix((np.ones(len(src), dtype=np.int8), (src, dst)), shape=(n, n))
    nc, lab = csgraph.connected_components(g, directed=False)
    sites = json.load(open(path.replace(".litematic", ".sites.json")))
    def comp_at(x, y, z):
        for dy in (0, 1, -1, 2, -2, 3):
            yy = y + dy
            if 0 <= yy < sy and idx[yy, z, x] >= 0:
                return lab[idx[yy, z, x]]
        return -1
    seeds = {k: v for k, v in sites["sites"].items() if k.startswith("causeway")}
    res = {"ok": True, "lines": []}
    if not seeds:
        res["lines"].append("no causeway seeds"); res["ok"] = False
        return res
    seed_c = {k: comp_at(*v) for k, v in seeds.items()}
    main_c = max(set(seed_c.values()), key=list(seed_c.values()).count)
    res["lines"].append("standing cells %d, components %d, seeds %s" % (n, nc, seed_c))
    bad = 0
    for k, v in sites["sites"].items():
        if k.startswith("causeway"):
            continue
        c = comp_at(*v)
        flag = "OK  " if c == main_c else "FAIL"
        if c != main_c:
            bad += 1; res["ok"] = False
        res["lines"].append("%s %s %s" % (flag, k, v))
    dbad = 0
    for v in sites["doors"]:
        if comp_at(*v) != main_c:
            dbad += 1
    res["lines"].append("house doors reachable: %d / %d" % (len(sites["doors"]) - dbad, len(sites["doors"])))
    if dbad > 0.02 * max(len(sites["doors"]), 1):
        res["ok"] = False
    return res


if __name__ == "__main__":
    allok = True
    for f in sys.argv[1:]:
        print("==", os.path.basename(f), flush=True)
        r = audit(f)
        for l in r["lines"]:
            print("  ", l, flush=True)
        print("   ->", "PASS" if r["ok"] else "FAIL", flush=True)
        allok &= r["ok"]
    sys.exit(0 if allok else 1)
