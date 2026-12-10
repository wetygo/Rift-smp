#!/usr/bin/env bash
# usage: hb_finish.sh <scratch dir>   - copies the Half-Bloods deliverables into dist/, writes docs + manifest + checksums
SP=$1
cd /home/user/Rift-smp
cp $SP/hbout/RIFTBREK_HALF_BLOODS_MASTER.litematic $SP/hbout/RIFTBREK_HALF_BLOODS_WORLD_FILES.zip dist/
cp $SP/hbout/RIFTBREK_HALF_BLOODS_MATERIALS.csv docs/HALF_BLOODS_MATERIALS.csv
cp $SP/hb/walk_live.log docs/HALF_BLOODS_WALK_TEST.log 2>/dev/null
python3 -I tools/hb_docs.py $SP/hb $SP/hb/walk_live.log
python3 - <<'P'
import hashlib, json, os, time
files = ["dist/RIFTBREK_HALF_BLOODS_MASTER.litematic", "dist/RIFTBREK_HALF_BLOODS_WORLD_FILES.zip", "dist/RIFTBREK_MOD_PACKAGE.zip", "dist/riftbrek-vanguard-1.2.0.jar", "dist/RIFTBREK_Vanguard_Datapack.zip",
         "docs/HALF_BLOODS.md", "docs/HALF_BLOODS_MATERIALS.csv"]
man = dict(created=time.strftime("%Y-%m-%d"), minecraft="1.21.11", loader="fabric 0.19.5", fabric_api="0.141.6+1.21.11", mod="riftbrek-vanguard 1.2.0", files={})
lines = []
for f in files:
    if os.path.exists(f):
        h = hashlib.sha256(open(f, "rb").read()).hexdigest()
        man["files"][f] = dict(sha256=h, bytes=os.path.getsize(f)); lines.append("%s  %s" % (h, f))
json.dump(man, open("docs/HALF_BLOODS_MANIFEST.json", "w"), indent=1)
open("docs/HALF_BLOODS_SHA256SUMS.txt", "w").write("\n".join(lines) + "\n")
print("manifest written", len(lines))
P
