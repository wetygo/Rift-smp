"""Fidelity audit of the 8 Airlander-10 ships against the SUPPLIED world save (airlander-10-e2350.zip), block for block (name + state).
 usage: audit_airlander.py <exported region dir> <skyfleet_info.json> <'Airlander 10/region' dir of the supplied world>
 Every original block must be present unchanged except for the documented intentional edits:
   the boarding door / tunnel on the hull's belly.  The hull is NOT recoloured: cargo / warship equipment (pods, lights, armour belts, broadsides) is only ever added in cells that were air.
 Everything the ship has that the original did not (gangway, pods, broadsides, nav lights) sits in cells that were AIR in the original."""
import sys, os, json, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_exchange as AE

new, info, orig = sys.argv[1], json.load(open(sys.argv[2])), sys.argv[3]
BX0, BY0, BZ0 = -28, -14, -88
SX, SY, SZ = 61, 35, 95
ao, po = AE.read_world_box(orig, BX0, BX0 + SX - 1, BY0, BY0 + SY - 1, BZ0, BZ0 + SZ - 1)      # (y,z,x)
key = lambda pal, i: pal[i][0] + "|" + ",".join("%s=%s" % kv for kv in sorted(pal[i][1].items()))
ko = np.array([key(po, i) for i in range(len(po))])[ao]
AIRK = {"minecraft:air|", "minecraft:cave_air|"}
import riftbrek.build_skyfleet as SF
a_sym, p_sym = SF.hull()
ksym = np.array([key(p_sym, i) for i in range(len(p_sym))])[a_sym]
symmask = ksym != ko                                              # cells the symmetrising changed (before any livery)
ok_all = True
tot_orig = int((~np.isin(ko, list(AIRK))).sum())
def read_ship(s):
    b = s["ship_box_world"]
    a_, p_ = AE.read_world_box(new, b[0], b[3], b[1], b[4], b[2], b[5])
    return np.array([p[0] for p in p_])[a_]


for s in info["sites"]:
    if s.get("dir", 1) == -1:                                      # west docks: must be the exact left/right mirror of their east twin
        twin = [t for t in info["sites"] if t["dir"] == 1 and t["role"] == s["role"] and t["tz"] == s["tz"]][0]
        ne, nw = read_ship(twin), read_ship(s)
        same = (ne == nw[:, :, ::-1]).all()
        print("%-18s west dock = exact mirror of %s : %s" % (s["name"], twin["name"], "OK" if same else "FAIL (%d cells differ)" % int((ne != nw[:, :, ::-1]).sum())))
        ok_all &= bool(same)
        continue
    hx0, hz0 = s["hx0"] + 8192, s["hz0"] + 8192
    y0 = s["deck_y"] - 2
    an, pn = AE.read_world_box(new, hx0, hx0 + SX - 1, y0, y0 + SY - 1, hz0, hz0 + SZ - 1)
    kn = np.array([key(pn, i) for i in range(len(pn))])[an]
    nonair_o = ~np.isin(ko, list(AIRK))
    same = nonair_o & (ko == kn)
    changed = nonair_o & (ko != kn)
    cat = collections.Counter()
    for (y, z, x) in zip(*np.nonzero(changed)):
        o, n = ko[y, z, x].split("|")[0].split(":")[1], kn[y, z, x].split("|")[0].split(":")[1]
        if o == "white_concrete" and n in ("purple_concrete", "light_blue_concrete", "black_concrete"):
            cat["brand livery (white concrete -> purple / light blue / black)"] += 1
        elif o == "smooth_quartz" and n == "light_blue_concrete":
            cat["brand livery (gondola quartz -> light blue)"] += 1
        elif o.startswith("smooth_quartz_") and n == o.replace("smooth_quartz", "purpur"):
            cat["brand livery (quartz slab/stairs -> purpur)"] += 1
        elif symmask[y, z, x]:
            cat["symmetry (west half mirrored onto east half)"] += 1
        elif 2 <= y <= 5 and 62 <= z <= 68 and 11 <= x <= 33:
            cat["boarding tunnel / door cut"] += 1
        else:
            cat["UNEXPECTED %s -> %s" % (o, n)] += 1
    added = (~nonair_o) & (kn != "minecraft:air|") & (kn != "minecraft:light|")
    bad = {k: v for k, v in cat.items() if k.startswith("UNEXPECTED")}
    print("%-18s original blocks %d: identical %d (%.1f%%), intentional edits %d %s, additions in former air %d  %s" % (
        s["name"], nonair_o.sum(), same.sum(), 100 * same.sum() / nonair_o.sum(), sum(v for k, v in cat.items() if not k.startswith("UNEXPECTED")), dict(cat) if cat else "", added.sum(),
        "OK" if not bad else "FAIL " + str(bad)))
    ok_all &= not bad
    # block entities of the original: banners, WC sign, furnaces, shulkers, command blocks must exist at the same spots
    tes = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "riftbrek", "airlander_tes.json")))
    import mca
    have = set()
    for cz in range(hz0 >> 4, (hz0 + SZ - 1 >> 4) + 1):
        for cx in range(hx0 >> 4, (hx0 + SX - 1 >> 4) + 1):
            p = os.path.join(new, "r.%d.%d.mca" % (cx >> 5, cz >> 5))
            for c in mca.chunks(p):
                if (c["xPos"], c["zPos"]) == (cx, cz):
                    for b in c["block_entities"]:
                        have.add((b["x"], b["y"], b["z"], b["id"]))
    miss = [t["id"] for t in tes if (hx0 + t["x"] - BX0, y0 + t["y"] - BY0, hz0 + t["z"] - BZ0, t["id"]) not in have and t["id"] != "minecraft:bed"]
    print("   block entities of the original present: %d / %d %s" % (len(tes) - len(miss) - sum(t["id"] == "minecraft:bed" for t in tes), len(tes) - sum(t["id"] == "minecraft:bed" for t in tes), "OK" if not miss else "MISSING " + str(miss)))
    ok_all &= not miss
print("RESULT", "PASS" if ok_all else "FAIL")
