"""Packages the whole Vanguard capital: ONE master .litematic (every building + connectors + wall + Half-Bloods district/isles/bridges + Pipeline South Annex, origin world X -2736 Z 11520),
material CSV, world-files zips (split so each stays well under 100 MB).  usage: vg_package.py <scratchpad> <outdir>"""
import sys, os, gzip, json, zipfile, csv, glob
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from riftbrek import nbt, hb_lib as H
import validate, annex
SP, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
ORIGIN = (-2736, 11520)
parts = []
for k in ("castle", "birds", "unstables", "abstracters", "veil", "archivist", "wildcards", "nexus"):
    p = os.path.join(SP, "vg", k, "RIFTBREK_VG_%s.litematic" % k.upper())
    if os.path.exists(p):
        o = json.load(open(p.replace(".litematic", ".sites.json")))["origin"]
        parts.append(("Vanguard " + k, p, o[0], o[1]))
parts.append(("Vanguard connectors", os.path.join(SP, "vg/lead/RIFTBREK_VG_CONNECT.litematic"), 7200, 13824))
parts.append(("Vanguard wall", os.path.join(SP, "vg/lead/RIFTBREK_VG_WALL.litematic"), 7184, 13808))
hb = os.path.join(SP, "hb")
for g in H.ORDER:
    ox, oz = H.isle_origin(g)
    parts.append(("Isle of %s" % g.title(), os.path.join(hb, "RIFTBREK_ISLE_%s.litematic" % g.upper()), ox, oz))
parts.append(("Half-Bloods district", os.path.join(hb, "RIFTBREK_HALF_BLOODS_DISTRICT.litematic"), 5296, 14016))
parts.append(("Hub bridges", os.path.join(hb, "RIFTBREK_HB_BRIDGES.litematic"), *json.load(open(os.path.join(hb, "bridges.json")))["origin"]))
parts.append(("Approach boulevard", os.path.join(hb, "RIFTBREK_HB_APPROACH.litematic"), 5648, 11536))
parts.append(("Pipeline South Annex", os.path.join(SP, "camp/ring/RIFTBREK_PIPELINE_SOUTH_ANNEX.litematic"), -2736, 11520))
regions, total, mat = {}, 0, {}
szx = szz = 0
for (nm, path, ox, oz) in parts:
    d = nbt.loads(gzip.open(path).read())
    for rn, r in d["Regions"].items():
        pos = r["Position"]
        pal, a = validate.decode_region(r)
        cnt = np.bincount(a.ravel(), minlength=len(pal))
        for i, (n, p) in enumerate(pal):
            if cnt[i] and n != "minecraft:air":
                mat[n] = mat.get(n, 0) + int(cnt[i])
        total += int(np.count_nonzero(a))
        p3 = (pos["x"] + ox - ORIGIN[0], pos["y"], pos["z"] + oz - ORIGIN[1])
        prep = dict(arr=a, pal=pal, size=(a.shape[2], a.shape[0], a.shape[1]), tiles=list(r["TileEntities"]), ents=[])
        regions["%s / %s" % (nm, rn)] = annex.pack_region(prep, position=p3)
        szx = max(szx, p3[0] + a.shape[2]); szz = max(szz, p3[2] + a.shape[1])
        del a
    print("region", nm, flush=True)
lit = os.path.join(out, "RIFTBREK_VANGUARD_MASTER.litematic")
annex.write_litematic(lit, regions, "RIFTBREK Vanguard master", "RIFTBREK Design", "capital (8 buildings + Castle) + Half-Bloods district + 12 Olympian isles + connectors + Pipeline South Annex; origin world X -2736 Z 11520",
                      total=total, enclosing=(szx, 384, szz))
print("litematic", lit, os.path.getsize(lit), "regions", len(regions), "blocks", total, flush=True)
with open(os.path.join(out, "RIFTBREK_VANGUARD_MATERIALS.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["block", "count"])
    for n, c in sorted(mat.items(), key=lambda kv: -kv[1]):
        w.writerow([n, c])
