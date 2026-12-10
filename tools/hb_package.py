"""Packages the Half-Bloods build: ONE combined .litematic (all regions at their true relative positions, origin world X -2736 Z 11520), world files zip, material CSV, manifest + checksums.
usage: hb_package.py <hb build dir> <out dir>"""
import sys, os, gzip, json, hashlib, zipfile, csv, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from riftbrek import nbt, hb_lib as H
import validate
hb, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
ORIGIN = (-2736, 11520)
parts = []                      # (name, litematic path, world origin x, z)
for g in H.ORDER:
    ox, oz = H.isle_origin(g)
    parts.append(("Isle of %s" % g.title(), os.path.join(hb, "RIFTBREK_ISLE_%s.litematic" % g.upper()), ox, oz))
parts.append(("Half-Bloods district", os.path.join(hb, "RIFTBREK_HALF_BLOODS_DISTRICT.litematic"), 5296, 14016))
parts.append(("Hub bridges", os.path.join(hb, "RIFTBREK_HB_BRIDGES.litematic"), *json.load(open(os.path.join(hb, "bridges.json")))["origin"]))
parts.append(("Approach boulevard", os.path.join(hb, "RIFTBREK_HB_APPROACH.litematic"), 5648, 11536))
parts.append(("Pipeline South Annex", os.path.join(os.path.dirname(hb), "camp", "ring", "RIFTBREK_PIPELINE_SOUTH_ANNEX.litematic"), -2736, 11520))
sys.path.insert(0, os.path.dirname(__file__))
import annex
regions, total = {}, 0
mat = {}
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
lit = os.path.join(out, "RIFTBREK_HALF_BLOODS_MASTER.litematic")
annex.write_litematic(lit, regions, "RIFTBREK Half-Bloods master", "RIFTBREK Design",
                      "Mount Olympus district + 12 Olympian isles + hub bridges + Pipeline South Annex (origin world X -2736 Z 11520)", total=total, enclosing=(szx, 384, szz))
print("litematic", lit, os.path.getsize(lit), "regions", len(regions), "blocks", total, flush=True)
with open(os.path.join(out, "RIFTBREK_HALF_BLOODS_MATERIALS.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["block", "count"])
    for n, c in sorted(mat.items(), key=lambda kv: -kv[1]):
        w.writerow([n, c])
# world files zip
zp = os.path.join(out, "RIFTBREK_HALF_BLOODS_WORLD_FILES.zip")
with zipfile.ZipFile(zp, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
    for sub in ("region", "entities"):
        d = os.path.join(hb, "all", sub)
        if os.path.isdir(d):
            for fn in sorted(os.listdir(d)):
                z.write(os.path.join(d, fn), "%s/%s" % (sub, fn))
print("zip", zp, os.path.getsize(zp))
