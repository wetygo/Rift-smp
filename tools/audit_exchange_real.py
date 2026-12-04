"""Audit the REAL exported world (Anvil region files): every Exchange destination reachable on foot from the gate, every stair walked both ways, no dark walkable interior cells,
and the Exchange footprint byte-compared against the staging copy.
usage: audit_exchange_real.py <region dir> <exchange_info.json> [<stage region dir>]"""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import audit_exchange as AE

regdir, info = sys.argv[1], json.load(open(sys.argv[2]))
stage = sys.argv[3] if len(sys.argv) > 3 else None
box = (8384, 8511, 74, 102, 8624, 8767)
a, pal = AE.read_world_box(regdir, *box)
D = [tuple(d) for d in info["dest"]]
pairs = {}
for (n, x, y, z) in D:
    if n.endswith(" foot"): pairs.setdefault(n[:-5], {})["f"] = (x, y, z)
    if n.endswith(" head"): pairs.setdefault(n[:-5], {})["h"] = (x, y, z)
stairs = [(k, v["f"], v["h"]) for k, v in pairs.items() if "f" in v and "h" in v]
res = AE.run_arrays(a, pal, (box[0], box[2], box[4]), D, (8441, 77, 8638), stairs=stairs)
A, R = res["A"], res["R"]
BUILDINGS = [(44, 79, 4, 26), (4, 38, 4, 26), (46, 81, 38, 66), (16, 36, 38, 82)]      # quarters, commons, foundry, greenhouse
L = A.lighting(None)
dark = 0; tot = 0; ex = []
for (y, z, x) in R:
    wx, wy, wz = x + box[0], y + box[2], z + box[4]
    if not any(8400 + a0 <= wx <= 8400 + a1 and 8640 + b0 <= wz <= 8640 + b1 for (a0, a1, b0, b1) in BUILDINGS) or not 77 <= wy <= 96:
        continue
    tot += 1
    # outdoors (open sky) is excluded: only count cells with a solid roof within 6 blocks above
    if A.coll[y + 2:y + 8, z, x].any() and L[y, z, x] == 0:
        dark += 1; ex.append((wx, wy, wz))
print("walkable Exchange cells (reachable from the gate):", tot, " dark under a roof:", dark, ex[:10])
ok = not res["bad"] and all(u and d for _, u, d in res["stairs"]) and dark == 0
if stage:
    b, pb = AE.read_world_box(stage, 8400, 8482, 70, 106, 8640, 8723)
    c, pc = AE.read_world_box(regdir, 8400, 8482, 70, 106, 8640, 8723)
    nm = lambda arr, pl: np.array([n + str(sorted(p.items())) for n, p in pl])[arr]
    sb, sc = nm(b, pb), nm(c, pc)
    base = np.full(sb.shape, "minecraft:air[]", dtype=object); base[:76 - 70] = "minecraft:stone[]"; base[76 - 70] = "minecraft:grass_block[('snowy', 'false')]"
    built = sb != base                                    # every cell the Exchange builder actually placed
    diff = int(((sb != sc) & built).sum()); same = diff == 0
    print("Exchange-placed cells: %d; real export differs from the staging copy in %d of them" % (int(built.sum()), diff))
    ok = ok and bool(same)
print("RESULT", "PASS" if ok else "FAIL", "| destinations", res["ok"], "/", len(D), "| stairs", [(n, u, d) for n, u, d in res["stairs"]])
