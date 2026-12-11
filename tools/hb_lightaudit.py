"""Lighting audit CLI (logic in riftbrek/hb_light.py): every standable roofed cell must be within 8 blocks of a light source.
usage: hb_lightaudit.py <litematic> [more...]"""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from riftbrek import hb_light as A

if __name__ == "__main__":
    bad = 0
    for path in sys.argv[1:]:
        cells, L, a, P, names, pal = A.analyse(path)
        far = A.far_cells(cells, L)
        print("%s: standable roofed cells %d, light sources %d, cells >8 from a light: %d" % (os.path.basename(path), len(cells), len(L), len(far)))
        if len(far):
            bad += 1
            keys, cnt = np.unique(far // 16, axis=0, return_counts=True)
            for i in np.argsort(-cnt)[:6]:
                k = keys[i] * 16
                print("   bucket y %d z %d x %d : %d cells" % (k[0], k[1], k[2], cnt[i]))
    sys.exit(1 if bad else 0)
