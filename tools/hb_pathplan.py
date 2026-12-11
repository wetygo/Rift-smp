"""Cell path planner for the live stair walk: BFS over the standable cells of a litematic crop (same rules as camp_walk).
usage: hb_pathplan.py <litematic> <ox> <oz> <out.json> <name:x,y,z->x,y,z> ...   (coordinates in canvas-local x,y(local),z; output in world coords)"""
import sys, os, json, collections
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import validate, camp_walk

def main():
    path, ox, oz, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    d, r, pal, a = validate.load_litematic(path)
    passable, step, ladder = camp_walk.classify(pal)
    P = passable[a]; S = step[a]
    sy = a.shape[0]
    head = np.zeros_like(P); head[:-1] = P[1:]
    below = np.zeros_like(P); below[1:] = ~P[:-1]
    stand = (P | S) & head & (below | S); stand[0] = False
    def ok(c): return stand[c[1], c[2], c[0]]
    def nbrs(c):
        x, y, z = c
        for dx, dz in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            for dy in (0, 1, -1):
                x2, y2, z2 = x + dx, y + dy, z + dz
                if not (0 <= y2 < sy and 0 <= z2 < a.shape[1] and 0 <= x2 < a.shape[2]): continue
                if not stand[y2, z2, x2]: continue
                if dy == 1 and not P[min(y + 2, sy - 1), z, x]: continue
                if dy == -1 and not (P[y + 1, z2, x2] and P[min(y + 2, sy - 1), z2, x2]): continue
                yield (x2, y2, z2)
    segs = []
    for spec in sys.argv[5:]:
        name, rest = spec.split(":", 1)
        s, t = rest.split("->")
        s = tuple(int(v) for v in s.split(",")); t = tuple(int(v) for v in t.split(","))
        def snap(c):
            for dy in (0, 1, -1, 2, -2):
                cc = (c[0], c[1] + dy, c[2])
                if ok(cc): return cc
            raise SystemExit("no standing cell near %s" % (c,))
        s, t = snap(s), snap(t)
        prev = {s: None}; q = collections.deque([s])
        while q:
            c = q.popleft()
            if c == t: break
            for n in nbrs(c):
                if n not in prev: prev[n] = c; q.append(n)
        if t not in prev: print("NO PATH", name); continue
        cells = []; c = t
        while c: cells.append(c); c = prev[c]
        cells.reverse()
        segs.append(dict(name=name, start=len(segs) == 0, cells=[[ox + c[0], c[1] - 64, oz + c[2]] for c in cells]))
        print(name, len(cells), "cells")
    json.dump(segs, open(out, "w"))
main()
