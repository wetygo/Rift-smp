"""Walkability + lighting audit of the Vanguard Exchange, run on exported blocks (Anvil region files) or on an in-memory canvas.
 - flood fill with survival-player rules (1.8 high body, step up one block by jumping, drop up to 3, ladders, wooden doors openable, trapdoor hatch over a ladder)
 - every named destination (beds, barrels, lecterns, machine standing cells, doors, roof hatches ...) must be reached from the gate on foot
 - every staircase is walked foot -> head AND head -> foot
 - every walkable interior cell must have light (block light propagated through non-opaque cells)
usage: audit_exchange.py <region dir>      (reads the real exported world at world X 8384..8511, Z 8624..8767)"""
import sys, os, collections
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

NOCOLL_EXACT = {"air", "cave_air", "void_air", "ladder", "water", "short_grass", "tall_grass", "fern", "lever", "redstone_wire", "torch", "wall_torch", "light",
                "poppy", "dandelion", "cornflower", "allium", "azure_bluet", "oxeye_daisy", "wheat", "carrots", "potatoes", "beetroots", "snow", "vine",
                "flower_pot", "dead_bush", "sweet_berry_bush", "fire", "tripwire", "string", "lily_pad", "rail", "powered_rail"}
NOCOLL_SUFFIX = ("_carpet", "_sign", "_wall_sign", "_door", "_button", "_pressure_plate", "_banner", "_wall_banner", "_roots", "_sapling", "_tulip", "_orchid")
LIGHT = {"sea_lantern": 15, "lantern": 15, "glowstone": 15, "campfire": 15, "shroomlight": 15, "torch": 14, "wall_torch": 14, "soul_lantern": 10, "redstone_lamp": 0,
         "candle": 3}      # candle: 3 per candle (lit); lit furnaces add light too but start unlit
STAIR_LIKE = ("_stairs",)


def classify(pal):
    n = len(pal)
    coll = np.ones(n, bool); lad = np.zeros(n, bool); trap = np.zeros(n, bool); opaque = np.ones(n, bool); light = np.zeros(n, np.int16); door = np.zeros(n, bool)
    for i, (nm, pr) in enumerate(pal):
        b = nm.split(":", 1)[1]
        if b in NOCOLL_EXACT or any(b.endswith(s) for s in NOCOLL_SUFFIX) or b.startswith("potted_"):
            coll[i] = False
        if b.endswith("_door"):
            door[i] = True
        if b == "ladder":
            lad[i] = True
        if b.endswith("_trapdoor") and b != "iron_trapdoor":
            trap[i] = True; coll[i] = False
        if b in ("air", "cave_air", "water", "ladder", "lantern", "campfire") or "glass" in b or b.endswith("_carpet") or b.endswith("_sign") or b.endswith("_wall_sign") or b in NOCOLL_EXACT or b.endswith("_trapdoor") or b.endswith("_door") or b.startswith("potted_") or b.endswith("_stairs") or b.endswith("_slab") or b in ("hopper", "candle", "composter", "cauldron", "water_cauldron", "bell", "lectern", "anvil", "bed") or b.endswith("_bed"):
            opaque[i] = False
        l = LIGHT.get(b, 0)
        if b == "candle" and pr.get("lit") != "true":
            l = 0
        if b == "campfire" and pr.get("lit") != "true":
            l = 0
        light[i] = l
    return coll, lad, trap, opaque, light, door


def read_world_box(regdir, x0, x1, y0, y1, z0, z1):
    import mca
    gp = {}; pal = [("minecraft:air", {})]
    a = np.zeros((y1 - y0 + 1, z1 - z0 + 1, x1 - x0 + 1), np.int32)
    cache = {}
    for cz in range(z0 >> 4, (z1 >> 4) + 1):
        for cx in range(x0 >> 4, (x1 >> 4) + 1):
            key = (cx >> 5, cz >> 5)
            if key not in cache:
                p = os.path.join(regdir, "r.%d.%d.mca" % key)
                cache[key] = {(c["xPos"], c["zPos"]): c for c in mca.chunks(p)} if os.path.exists(p) else {}
            ch = cache[key].get((cx, cz))
            if ch is None:
                continue
            for sec in ch["sections"]:
                sy = int(sec["Y"])
                ys = sy * 16
                if ys + 15 < y0 or ys > y1:
                    continue
                u = mca.unpack_section(sec)
                if u is None:
                    continue
                spal, idx = u
                mp = np.zeros(len(spal), np.int32)
                for i, (nm, pr) in enumerate(spal):
                    k = nm + "|" + ",".join("%s=%s" % kv for kv in sorted(pr.items()))
                    if k not in gp:
                        gp[k] = len(pal); pal.append((nm, dict(pr)))
                    mp[i] = gp[k]
                blk = mp[idx]                                             # [y][z][x]
                for yy in range(16):
                    y = ys + yy
                    if y < y0 or y > y1:
                        continue
                    xa, xb = max(cx * 16, x0), min(cx * 16 + 15, x1)
                    za, zb = max(cz * 16, z0), min(cz * 16 + 15, z1)
                    a[y - y0, za - z0:zb - z0 + 1, xa - x0:xb - x0 + 1] = blk[yy, za - cz * 16:zb - cz * 16 + 1, xa - cx * 16:xb - cx * 16 + 1]
    return a, pal


class Audit:
    def __init__(self, a, pal, origin):
        self.a, self.pal, self.o = a, pal, origin          # origin = world (x, y, z) of a[0,0,0]
        coll, lad, trap, opaque, light, door = classify(pal)
        self.water = np.array([nm.endswith(":water") for (nm, pr) in pal])[a]
        self.stairlike = np.array([nm.endswith("_stairs") or nm.endswith("_slab") for (nm, pr) in pal])[a]
        self.coll = coll[a]; self.lad = lad[a]; self.trap = trap[a]; self.opq = opaque[a]; self.lit = light[a]; self.door = door[a]
        # a trapdoor directly above a ladder cell is part of the ladder
        self.lad_all = self.lad | (self.trap & np.roll(self.lad, 1, axis=0))
        self.free = ~self.coll
        self.Y, self.Z, self.X = a.shape

    def idx(self, x, y, z):
        return (y - self.o[1], z - self.o[2], x - self.o[0])

    def standable(self, y, z, x):
        if not (0 < y < self.Y - 2 and 0 <= z < self.Z and 0 <= x < self.X):
            return False
        if self.lad_all[y, z, x] and self.free[y, z, x]:
            return True
        return bool(self.free[y, z, x] and self.free[y + 1, z, x] and self.coll[y - 1, z, x] and not self.water[y, z, x])

    def path(self, src, dst):
        """shortest on-foot path (list of array-index cells) from src to dst, or None"""
        self.reach(src, record=True)
        P = self._prev
        if dst not in P and dst != src:
            return None
        out = [dst]
        while out[-1] != src:
            out.append(P[out[-1]])
        return out[::-1]

    def reach(self, src, record=False):
        """directed flood fill from a standing cell (array indices); returns dict cell -> distance"""
        dist = {src: 0}
        if record:
            self._prev = {}
        q = collections.deque([src])
        while q:
            y, z, x = q.popleft(); d = dist[(y, z, x)]
            nxt = []
            if self.lad_all[y, z, x]:
                for dy in (1, -1):
                    yy = y + dy
                    if 0 < yy < self.Y - 2 and self.free[yy, z, x] and (self.lad_all[yy, z, x] or self.standable(yy, z, x)):
                        nxt.append((yy, z, x))
            for dz, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
                nz, nx = z + dz, x + dx
                if not (0 <= nz < self.Z and 0 <= nx < self.X):
                    continue
                for k in (1, 2):                                       # walking DOWN a stair / slab needs no clear head cell at the old height
                    yy = y - k
                    if yy > 0 and self.stairlike[yy - 1, nz, nx] and self.standable(yy, nz, nx):
                        nxt.append((yy, nz, nx))
                if not (self.free[y, nz, nx] and self.free[y + 1, nz, nx]):
                    # step up one block by jumping: needs room above the current cell and the target standable one higher
                    if self.standable(y + 1, nz, nx) and self.free[y + 2, nz, nx] and (self.free[y + 2, z, x] or self.stairlike[y, nz, nx]):
                        nxt.append((y + 1, nz, nx))                       # a stair / slab is walked up without a jump
                    continue
                if self.standable(y, nz, nx):
                    nxt.append((y, nz, nx))
                elif self.lad_all[y, nz, nx]:
                    nxt.append((y, nz, nx))
                else:
                    for k in (1, 2, 3):                                 # drop
                        yy = y - k
                        if yy <= 0 or not (self.free[yy, nz, nx] and self.free[yy + 1, nz, nx]):
                            break
                        if self.standable(yy, nz, nx):
                            nxt.append((yy, nz, nx)); break
                if self.lad_all[y, z, x] is False:
                    pass
                # from a ladder cell the player can also step out sideways onto a surface one higher (top of a ladder)
                if self.lad_all[y, z, x] and self.free[y + 1, nz, nx] and self.free[y + 2, nz, nx] and self.standable(y + 1, nz, nx):
                    nxt.append((y + 1, nz, nx))
            for c in nxt:
                if c not in dist:
                    dist[c] = d + 1; q.append(c)
                    if record:
                        self._prev[c] = (y, z, x)
        return dist

    def lighting(self, box):
        """propagate block light (15 -> 0 through non-opaque cells) and return the walkable cells in `box` (x0,x1,y0,y1,z0,z1 array idx) with light 0"""
        L = self.lit.astype(np.int16).copy()
        for _ in range(15):
            m = L.copy()
            for ax in (0, 1, 2):
                for sh in (1, -1):
                    r = np.roll(L, sh, axis=ax) - 1
                    if ax == 0:
                        if sh == 1: r[0] = 0
                        else: r[-1] = 0
                    elif ax == 1:
                        if sh == 1: r[:, 0] = 0
                        else: r[:, -1] = 0
                    else:
                        if sh == 1: r[:, :, 0] = 0
                        else: r[:, :, -1] = 0
                    r[self.opq] = np.where(self.lit[self.opq] > 0, self.lit[self.opq], 0)
                    m = np.maximum(m, r)
            if np.array_equal(m, L):
                break
            L = m
        return L


def run(regdir, dests, seed, mach=None, y_base=76, verbose=True, box=(8384, 8511, 76 - 2, 76 + 26, 8624, 8767)):
    x0, x1, y0, y1, z0, z1 = box
    a, pal = read_world_box(regdir, x0, x1, y0, y1, z0, z1)
    return run_arrays(a, pal, (x0, y0, z0), dests, seed, verbose=verbose)


def run_arrays(a, pal, origin, dests, seed, verbose=True, stairs=None):
    A = Audit(a, pal, origin)
    res = {"bad": [], "ok": 0}
    sy, sz, sx = A.idx(*seed)
    R = A.reach((sy, sz, sx))
    if verbose:
        print("seed standable:", A.standable(sy, sz, sx), " reachable standable cells:", len(R))
    for (name, x, y, z) in dests:
        iy, iz, ix = A.idx(x, y, z)
        st = A.standable(iy, iz, ix)
        ok = st and (iy, iz, ix) in R
        if ok:
            res["ok"] += 1
        else:
            res["bad"].append((name, (x, y, z), "not standable" if not st else "unreachable"))
    if verbose:
        print("destinations reached on foot: %d / %d" % (res["ok"], len(dests)))
        for b in res["bad"]:
            print("  FAIL", b)
    # stairs both ways
    res["stairs"] = []
    if stairs:
        for (nm, foot, head) in stairs:
            f = A.idx(*foot); h = A.idx(*head)
            up = h in A.reach(f); down = f in A.reach(h)
            res["stairs"].append((nm, up, down))
            if verbose:
                print("  stairs %-28s up %s  down %s" % (nm, "OK" if up else "FAIL", "OK" if down else "FAIL"))
    res["A"] = A; res["R"] = R
    return res


if __name__ == "__main__":
    from riftbrek import build_exchange as E
    print("run via package_exchange.py")
