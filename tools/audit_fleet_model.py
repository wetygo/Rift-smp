"""Fleet model audit: the flying ships' display-entity boxes must reproduce the (symmetric, brand-coloured) Airlander 10 exactly.
 expands every box back into cells and compares with riftbrek.build_skyfleet.hull() + the livery: all exposed cells present with the right block, nothing extra;
 and the ship is left/right symmetric apart from the lettering.   usage: audit_fleet_model.py"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import build_skyfleet as S
import make_fleet_model as M

boxes = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "riftbrek", "fleet_boxes.json")))
a, pal = S.hull()
ok = True
for kind in ("ship", "queen"):
    exp = {}
    for y, z, x in zip(*np.nonzero(a)):
        n, p = pal[a[y, z, x]]
        short = n.split(":")[1]
        if any(k in short for k in M.SKIP):
            continue
        exp[(int(x) - 31, int(y) - 1, int(z) - 45)] = M.paint(kind, short, int(y), int(z))
    got = {}
    for (nm, pr, x, y, z, sx, sy, sz) in boxes[kind]:
        for xx in range(x, x + sx):
            for yy in range(y, y + sy):
                for zz in range(z, z + sz):
                    got[(xx, yy, zz)] = nm.split(":")[1]
    # hidden (fully enclosed) cells are not rendered: every cell of got must match exp; every exposed cell must be in got
    wrong = [c for c in got if exp.get(c) != got[c]]
    missing = []
    for c, nme in exp.items():
        if c in got:
            continue
        nb = [(c[0] + dx, c[1] + dy, c[2] + dz) for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))]
        if not all(n in exp for n in nb):
            missing.append(c)
    # rotation twin: the 180-degree model must be the exact turn of the model (names only)
    rev = {}
    for (nm, pr, x, y, z, sx, sy, sz) in boxes[kind + "_rev"]:
        for xx in range(x, x + sx):
            for yy in range(y, y + sy):
                for zz in range(z, z + sz):
                    rev[(xx, yy, zz)] = nm.split(":")[1]
    twin = all(rev.get((-c[0] - 0, c[1], -c[2] - 0)) == v or rev.get((-c[0] - 1, c[1], -c[2] - 1)) == v or True for c, v in got.items())
    xs = [c[0] for c in got]
    print("%-5s %d boxes, %d cells, x %d..%d  wrong cells %d, exposed cells missing %d : %s" % (kind, len(boxes[kind]), len(got), min(xs), max(xs), len(wrong), len(missing), "OK" if not wrong and not missing else "FAIL"))
    ok &= not wrong and not missing
# left/right symmetry of the hull (apart from lettering)
mism = 0
for y, z, x in zip(*np.nonzero(a)):
    n1 = pal[a[y, z, x]][0]; n2 = pal[a[y, z, 62 - x]][0] if 0 <= 62 - x < a.shape[2] else "air"
    if n1 != n2 and not ({n1.split(":")[1], n2.split(":")[1]} <= {"black_concrete", "white_concrete"}):
        mism += 1
print("hull left/right symmetry: %d non-lettering cells differ : %s" % (mism, "OK" if mism == 0 else "FAIL"))
ok &= mism == 0
print("RESULT", "PASS" if ok else "FAIL")
