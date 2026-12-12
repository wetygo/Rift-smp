"""Flying fleet models: the (symmetric) Airlander 10 as merged block_display boxes, in two liveries.
   ship : purple upper hull / black belly / light-blue bands (brand), queen : purple + black only, scaled x2 at spawn time.
usage: make_fleet_model.py   -> riftbrek/fleet_boxes.json"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import build_skyfleet as S

SKIP = ("door", "trapdoor", "button", "lever", "tripwire", "sign", "banner", "command_block", "shulker", "furnace", "crafting", "bed", "pressure_plate")
CUBE_SUFFIX = ("_slab", "_stairs", "_wall", "_pane", "_bars", "_lantern", "lightning_rod")


def paint(kind, short, y, z):
    if kind == "ship":
        return S.livery(short, {}, y, z)
    # queen: purple + black only
    if short == "white_concrete":
        band = (z // 12) % 2 == 0
        if y >= 12:
            return "black_concrete" if band else "purple_concrete"
        return "purple_concrete" if band else "black_concrete"
    if short == "smooth_quartz":
        return "black_concrete"
    if short in ("smooth_quartz_slab", "smooth_quartz_stairs"):
        return short.replace("smooth_quartz", "purpur")
    if short == "black_concrete":
        return "purple_concrete" if y < 12 else "black_concrete"        # lettering stays readable
    return short


def boxes(kind):
    a, pal = S.hull()
    ids = np.full(a.shape, -1, np.int32); keys = {}
    for y, z, x in zip(*np.nonzero(a)):
        n, p = pal[a[y, z, x]]
        short = n.split(":")[1]
        if any(k in short for k in SKIP):
            continue
        nn = paint(kind, short, int(y), int(z))
        key = (nn, tuple(sorted(p.items())))
        ids[y, z, x] = keys.setdefault(key, len(keys))
    inv = {v: k for k, v in keys.items()}
    solid = ids >= 0
    pad = np.pad(solid, 1)
    expo = ~(pad[:-2, 1:-1, 1:-1] & pad[2:, 1:-1, 1:-1] & pad[1:-1, :-2, 1:-1] & pad[1:-1, 2:, 1:-1] & pad[1:-1, 1:-1, :-2] & pad[1:-1, 1:-1, 2:])
    ids = np.where(expo, ids, -1)
    Y, Z, X = a.shape
    vis = np.zeros(a.shape, bool); out = []
    for y in range(Y):
        for z in range(Z):
            for x in range(X):
                k = ids[y, z, x]
                if k < 0 or vis[y, z, x]:
                    continue
                nm, pr = inv[k]
                ox, oy, oz = x - 31, y - 1, z - 45          # centred on the hull: x 31, z 45, y 1 = keel
                if any(nm.endswith(sf) for sf in CUBE_SUFFIX):
                    vis[y, z, x] = True; out.append(["minecraft:" + nm, dict(pr), ox, oy, oz, 1, 1, 1]); continue
                x2 = x
                while x2 + 1 < X and ids[y, z, x2 + 1] == k and not vis[y, z, x2 + 1]: x2 += 1
                z2 = z
                while z2 + 1 < Z and all(ids[y, z2 + 1, xx] == k and not vis[y, z2 + 1, xx] for xx in range(x, x2 + 1)): z2 += 1
                y2 = y
                while y2 + 1 < Y and all(ids[y2 + 1, zz, xx] == k and not vis[y2 + 1, zz, xx] for zz in range(z, z2 + 1) for xx in range(x, x2 + 1)): y2 += 1
                vis[y:y2 + 1, z:z2 + 1, x:x2 + 1] = True
                out.append(["minecraft:" + nm, dict(pr), ox, oy, oz, x2 - x + 1, y2 - y + 1, z2 - z + 1])
    return out


def turned(bx):
    """the same model turned 180 degrees about the vertical axis (x -> -x, z -> -z): [name, props, ox, oy, oz, sx, sy, sz]"""
    return [[n, p, -(x + sx - 1), y, -(z + sz - 1), sx, sy, sz] for (n, p, x, y, z, sx, sy, sz) in bx]


def rotated(bx):
    """the same model turned 180 degrees about the vertical axis (for the return leg): x,z negated, horizontal facings swapped"""
    swap = {"east": "west", "west": "east", "north": "south", "south": "north"}
    out = []
    for (nm, pr, x, y, z, sx, sy, sz) in bx:
        pr2 = dict(pr)
        if "facing" in pr2 and pr2["facing"] in swap:
            pr2["facing"] = swap[pr2["facing"]]
        out.append([nm, pr2, -(x + sx), y, -(z + sz), sx, sy, sz])
    return out


_ROT = {"north": "south", "south": "north", "east": "west", "west": "east"}


def rotate180(bx):
    """the model turned round (heading -z): x,z -> -x,-z, facings swapped"""
    out = []
    for (nm, pr, x, y, z, sx, sy, sz) in bx:
        pr = dict(pr)
        if "facing" in pr and pr["facing"] in _ROT:
            pr["facing"] = _ROT[pr["facing"]]
        out.append([nm, pr, -x - sx, y, -z - sz, sx, sy, sz])
    return out


if __name__ == "__main__":
    res = {k: boxes(k) for k in ("ship", "queen")}
    res.update({k + "_rev": rotate180(v) for k, v in list(res.items())})
    res["ship_rot"] = rotated(res["ship"]); res["queen_rot"] = rotated(res["queen"])
    res["ship_back"] = turned(res["ship"]); res["queen_back"] = turned(res["queen"])
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "riftbrek", "fleet_boxes.json"), "w"), separators=(",", ":"))
    for k, v in res.items():
        print(k, len(v), "boxes")
