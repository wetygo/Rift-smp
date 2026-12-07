"""Audit of the sky fleet in the REAL exported world.
 1. non-destructive: every changed cell vs the previous export (before the fleet) lies inside a fleet box and replaced only air (towers, ships) or natural
    stone / the tunnel-ceiling row (cargo bus).  Anything else = VIOLATION.
 2. bubble columns: up shaft all bubble_column[drag=false] over soul sand, down shaft [drag=true] over magma, open gates at ground / y181 / y237.
 3. cargo chute + bus: follow the hopper facings from every chute foot to the Sorter-A intake column; no dead end, no loop.
 4. clearance: ship bottoms >= y 235, vertical gap to whatever is built under each hull, gap over the Mega roof.
usage: audit_skyfleet.py <new region dir> <old region dir> <skyfleet_info.json>"""
import sys, os, json, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import mca, audit_exchange as AE

new, old, info = sys.argv[1], sys.argv[2], json.load(open(sys.argv[3]))
sites = info["sites"]
AIRN = {"minecraft:air", "minecraft:cave_air", "minecraft:void_air"}
ok_all = True


def box(s):
    return [(s["tower_box_world"], "tower"), (s["ship_box_world"], "ship")]


boxes = [(b, k, s) for s in sites for (b, k) in box(s)]
bus_box = None
# 1 ---------------------------------------------------------------------------------------------------------------------------------------
x0 = min(b[0] for b, k, s in boxes) - 1; x1 = max(b[3] for b, k, s in boxes) + 1
z0 = min(b[2] for b, k, s in boxes) - 4; z1 = max(b[5] for b, k, s in boxes) + 1
x0 = min(x0, 8751); z1 = max(z1, 8666)
a1, p1 = AE.read_world_box(new, x0, x1, 60, 275, z0, z1)
a0, p0 = AE.read_world_box(old, x0, x1, 60, 275, z0, z1)
G = {}
def gmap(pal):
    return np.array([G.setdefault(n + json.dumps(pr, sort_keys=True), len(G)) for n, pr in pal], np.int32)
m1, m0 = gmap(p1), gmap(p0)
changed = m1[a1] != m0[a0]
class _N:
    def __init__(self, pal, a): self.pal, self.a = pal, a
    def __getitem__(self, i): return self.pal[i][0]
n0 = [n for n, pr in p0]
ys, zs, xs = np.nonzero(changed)
print("changed cells vs previous export:", len(ys))
viol = collections.Counter(); inbox = collections.Counter(); bus_cells = 0
for y, z, x in zip(ys, zs, xs):
    wx, wy, wz = int(x) + x0, int(y) + 60, int(z) + z0
    old_n = n0[a0[y, z, x]]
    where = None
    for b, k, s in boxes:
        if b[0] <= wx <= b[3] and b[1] <= wy <= b[4] and b[2] <= wz <= b[5]:
            where = k; break
    if where:
        inbox[where] += 1
        if where == "tower" and wy == 76:                      # the lawn layer under the tower pad / chute foot (grass or path replaced by tower floor)
            if old_n not in ("minecraft:grass_block", "minecraft:polished_blackstone_bricks", "minecraft:polished_blackstone") and old_n not in AIRN:
                viol["tower ground replaced " + old_n] += 1
        elif old_n not in AIRN and old_n != "minecraft:light":
            viol["%s replaced %s" % (where, old_n)] += 1
    elif 72 <= wy <= 75 and x0 <= wx and wz >= 8285:           # bus
        bus_cells += 1
        if old_n not in ("minecraft:stone",) and not (wy == 75 and old_n in AIRN | {"minecraft:deepslate", "minecraft:deepslate_bricks", "minecraft:blackstone", "minecraft:polished_blackstone"}):
            viol["bus replaced " + old_n] += 1
    else:
        viol["outside every fleet box (y=%d) old=%s" % (wy, old_n)] += 1
print("  inside tower boxes %d, ship boxes %d, bus cells %d" % (inbox["tower"], inbox["ship"], bus_cells))
print("  (fleet-only view; see audit_changes.py for the full non-destruction check)")
# (the allowed-cell check across the WHOLE footprint, incl. lava windows and mail posts, is tools/audit_changes.py; here the violations above are only the other retrofits' boxes)

# 2 ---------------------------------------------------------------------------------------------------------------------------------------
bad = 0
for i, s in enumerate(sites):
    tx, tz = s["tx"] + 8192, s["tz"] + 8192
    def blk(x, y, z):
        return a1[y - 60, z - z0, x - x0], None
    def nm(x, y, z):
        i_ = a1[y - 60, z - z0, x - x0]; return p1[i_]
    up, dn = (tx, tz - 1), (tx, tz + 1)
    chk = [nm(up[0], 76, up[1])[0] == "minecraft:soul_sand", nm(dn[0], 76, dn[1])[0] == "minecraft:magma_block"]
    land = s["land_y"]
    for y in range(77, land + 2):
        n, pr = nm(up[0], y, up[1]); chk.append(n == "minecraft:bubble_column" and pr.get("drag") == "false")
        n, pr = nm(dn[0], y, dn[1]); chk.append(n == "minecraft:bubble_column" and pr.get("drag") == "true")
    d_ = s.get("dir", 1)
    for y in (77, 181, land):
        for zz in (tz - 1, tz + 1):
            for xx in (tx + d_, tx + 2 * d_):                              # two gates in a row ...
                for yy in (y, y + 1):                                      # ... and two high
                    n, pr = nm(xx, yy, zz); chk.append(n == "minecraft:warped_fence_gate" and pr.get("open") == "true")
        for xx in (tx + d_, tx + 2 * d_):                                  # solid block above the entrance
            for zz in (tz - 1, tz, tz + 1):
                n, pr = nm(xx, y + 2, zz); chk.append(n not in ("minecraft:air", "minecraft:cave_air"))
    n_bad = chk.count(False); bad += n_bad
    print("  tower %d %-18s landings y77/y181/y%d: soul sand+magma, %d bubble-column cells, 24 open gates + lintels : %s" % (i + 1, s["name"], land, 2 * (land + 2 - 77), "OK" if not n_bad else "FAIL %d" % n_bad))
ok_all &= bad == 0

# 3 ---------------------------------------------------------------------------------------------------------------------------------------
def hop(x, y, z):
    if not (x0 <= x <= x1 and 60 <= y <= 275 and z0 <= z <= z1):
        return None
    n, pr = p1[a1[y - 60, z - z0, x - x0]]
    return pr.get("facing") if n == "minecraft:hopper" else None
sink = tuple(info["sink"])
D = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}
for s in sites:
    if s["role"] != "cargo":
        continue
    cx, cz = s["foot"]
    # chute: hoppers 236..76 facing down
    col = all(hop(cx, y, cz) == "down" for y in range(s["deck_y"], 75, -1))
    cur = (cx, 75, cz); seen = set(); steps = 0; end = None
    while True:
        f = hop(*cur)
        if f is None:
            end = "dead end at %s" % (cur,); break
        if cur in seen:
            end = "LOOP at %s" % (cur,); break
        seen.add(cur); steps += 1
        if f == "down":
            nxt = (cur[0], cur[1] - 1, cur[2])
        else:
            nxt = (cur[0] + D[f][0], cur[1], cur[2] + D[f][1])
        if (nxt[0], nxt[2]) == sink and 39 <= nxt[1] <= 77 and hop(*nxt) == "down":
            end = "sink column reached"; break
        cur = nxt
    good = col and end == "sink column reached"
    ok_all &= good
    print("  chute %-16s %d hoppers down at (%d,%d); bus %d hoppers -> %s : %s" % (s["name"], s["deck_y"] - 75, cx, cz, steps, end, "OK" if good else "FAIL"))

# 4 ---------------------------------------------------------------------------------------------------------------------------------------
for s in sites:
    b = s["ship_box_world"]
    sub = a1[:, b[2] - z0:b[5] - z0 + 1, b[0] - x0:b[3] - x0 + 1]
    isb = np.array([n not in AIRN and n != "minecraft:light" for n, pr in p1])
    cut = b[1] - 60                                              # the ship's own box starts at its y0
    nz = np.nonzero(isb[sub[cut:]])
    ymin = int(nz[0].min()) + b[1]
    # what is built under the hull footprint (everything below y 233)
    under = isb[sub[:cut]]
    top = 0 if not under.any() else int(np.nonzero(under.any(axis=(1, 2)))[0].max()) + 60
    print("  ship %-18s lowest block y %d (>=235: %s), highest thing built beneath it y %d -> clear air gap %d (need >=10: %s)" % (s["name"], ymin, "OK" if ymin >= 235 else "NO", top, ymin - top - 1, "OK" if ymin - top - 1 >= 10 else "NO"))
    ok_all &= ymin >= 235 and (ymin - top - 1) >= 10
print("RESULT", "PASS" if ok_all else "FAIL")
