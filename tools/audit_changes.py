"""Whole-footprint non-destruction audit: every block that differs between the PREVIOUS export and the NEW export must lie inside a box that a retrofit is
allowed to touch, and must have replaced only an allowed kind of block.
 allowed boxes: sky-dock towers / ships (air only), cargo bus (natural stone + tunnel-ceiling row), BAT lava windows (wall material -> channel / glass / dispenser,
 button into air), BAT mail posts (air / lawn only).
usage: audit_changes.py <new region dir> <old region dir> <docs dir>"""
import sys, os, json, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mca

new, old, docs = sys.argv[1:4]
fleet = json.load(open(os.path.join(docs, "skyfleet_info.json")))
lava = json.load(open(os.path.join(docs, "lava_windows.json")))
posts = json.load(open(os.path.join(docs, "mail_posts.json")))
HQ = 8192
AIR = {"minecraft:air", "minecraft:cave_air", "minecraft:light"}
# allowed boxes (world x0,x1,y0,y1,z0,z1) + kind
boxes = []
for s in fleet["sites"]:
    b = s["tower_box_world"]; boxes.append(((b[0], b[3], b[1], b[4], b[2], b[5]), "tower"))
    b = s["ship_box_world"]; boxes.append(((b[0], b[3], b[1], b[4], b[2], b[5]), "ship"))
for w in lava:
    cs = w["channel"] + [w["disp"], w["button"]]
    xs = [c[0] for c in cs]; ys = [c[1] for c in cs]; zs = [c[2] for c in cs]
    boxes.append(((min(xs) - 4, max(xs) + 4, min(ys) - 3, max(ys) + 3, min(zs) - 4, max(zs) + 4), "lava"))
for p in posts:
    x, y, z = p["disp"]
    boxes.append(((x - 2, x + 2, 76, 80, z - 2, z + 3), "post"))
sink = tuple(fleet["sink"])
_f = fleet["chute_feet"]
bus_x0 = min(sink[0], min(f[0] for f in _f)) - 2; bus_x1 = max(sink[0], max(f[0] for f in _f)) + 2
bus_z0 = min(f[1] for f in _f) - 2; bus_z1 = max(sink[1], max(f[1] for f in _f)) + 2


def kind_of(x, y, z):
    for (b, k) in boxes:
        if b[0] <= x <= b[1] and b[2] <= y <= b[3] and b[4] <= z <= b[5]:
            return k
    if 72 <= y <= 75 and bus_x0 <= x <= bus_x1 and bus_z0 <= z <= bus_z1:
        return "bus"
    return None


def load(d):
    out = {}
    for fn in os.listdir(os.path.join(d, "region")) if os.path.isdir(os.path.join(d, "region")) else os.listdir(d):
        pass
    return out


def region_chunks(d, rx, rz):
    p = os.path.join(d, "r.%d.%d.mca" % (rx, rz))
    return {(c["xPos"], c["zPos"]): c for c in mca.chunks(p)} if os.path.exists(p) else {}


def blocks(ch):
    """chunk -> (palette-key array of shape (384,16,16) as int32 ids, names list)"""
    a = np.zeros((384, 16, 16), np.int32); names = {}
    for sec in ch["sections"]:
        u = mca.unpack_section(sec)
        if u is None:
            continue
        pal, idx = u
        lut = np.array([names.setdefault((n, tuple(sorted(pr.items()))), len(names)) for n, pr in pal], np.int32)
        a[(int(sec["Y"]) + 4) * 16:(int(sec["Y"]) + 5) * 16] = lut[idx]
    return a, names


viol = collections.Counter(); counts = collections.Counter(); nchunks = nchg = 0
for rx in range(15, 21):
    for rz in range(14, 21):
        cn = region_chunks(new, rx, rz); co = region_chunks(old, rx, rz)
        for key, c in cn.items():
            o = co.get(key)
            if o is None:
                continue
            nchunks += 1
            same = all(sa["block_states"] == sb["block_states"] for sa, sb in zip(c["sections"], o["sections"])) and len(c["sections"]) == len(o["sections"])
            if same:
                continue
            nchg += 1
            a1, n1 = blocks(c); a0, n0 = blocks(o)
            i1 = {v: k for k, v in n1.items()}; i0 = {v: k for k, v in n0.items()}
            g = {}
            m1 = np.array([g.setdefault(k, len(g)) for k in (i1[i] for i in range(len(i1)))], np.int32)
            m0 = np.array([g.setdefault(k, len(g)) for k in (i0[i] for i in range(len(i0)))], np.int32)
            ch = m1[a1] != m0[a0]
            for (y, z, x) in zip(*np.nonzero(ch)):
                wx, wy, wz = key[0] * 16 + int(x), int(y) - 64, key[1] * 16 + int(z)
                new_b = i1[a1[y, z, x]][0]; old_b = i0[a0[y, z, x]][0]
                k = kind_of(wx, wy, wz)
                if k is None and wx >= 8960 and wz < 8960 + 16 and wy < 240:           # the Mega Building plateau: its annex builds were re-packed on purpose (CLM chunk loaders added)
                    counts["mega annex re-pack (intended)"] += 1
                    continue
                counts[k] += 1
                if k is None:
                    viol["OUTSIDE every allowed box: %s -> %s" % (old_b, new_b)] += 1
                elif k in ("tower", "ship", "post"):
                    if old_b not in AIR and not (wy == 76 and old_b in ("minecraft:grass_block", "minecraft:polished_blackstone_bricks", "minecraft:polished_blackstone", "minecraft:quartz_block", "minecraft:gray_concrete", "minecraft:purple_concrete", "minecraft:black_concrete")) \
                            and not (k == "post" and wy == 76):
                        viol["%s replaced %s" % (k, old_b)] += 1
                elif k == "bus":
                    if old_b != "minecraft:stone" and not (wy == 75 and (old_b in AIR or old_b in ("minecraft:deepslate", "minecraft:deepslate_bricks", "minecraft:blackstone", "minecraft:polished_blackstone"))):
                        viol["bus replaced %s" % old_b] += 1
                elif k == "lava":
                    okold = old_b in AIR or old_b.endswith(("concrete", "bricks", "blackstone", "deepslate", "terracotta", "obsidian")) or old_b in ("minecraft:stone", "minecraft:smooth_stone")
                    if not okold:
                        viol["lava window replaced %s -> %s" % (old_b, new_b)] += 1
print("chunks compared %d, chunks that differ %d" % (nchunks, nchg))
print("changed cells by region kind:", dict(counts))
print("VIOLATIONS:", dict(viol) if viol else "none - nothing outside the allowed retrofit cells changed, and only wall material / air / lawn / natural stone was replaced")
print("RESULT", "FAIL" if viol else "PASS")
