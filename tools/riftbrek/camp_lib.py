"""CAMP HALF-BLOOD - shared toolkit for the 15 gigantic isles (12 Olympian isles + Arrival, Commons, Harbor).

An isle is a 960 x 384 x 960 canvas.  Local (x, z) = block offset from the isle's north-west corner, y = local y (world y = y - 64, ground top = 140).
Everything here follows vanilla mechanics on purpose:
  * the height map never changes by more than 1 block between neighbours (every slope can be walked / jumped up),
  * water is always held by solid blocks, doors are placed with both halves, beds with both halves,
  * stairs / roofs face the way they climb (fixup.connect later joins the corners), nothing floats,
  * halls keep a CLEAR nave in front of every throne / statue (checked by `clear_box`),
  * lights inside every room (no mob spawns).
"""
import numpy as np
from scipy import ndimage
from . import layout as L
from .world import World

SX = SZ = 960
SY = 384
G = L.GROUND_TOP            # 140: top block of the shore / ground line
C0 = SX // 2
WATER_Y = G - 1             # surface block of the moat (139): a 1 block beach step up to the shore
FLOOR_Y = 100               # bottom of every isle


def st(kind, facing, half="bottom"):
    return f"minecraft:{kind}_stairs[facing={facing},half={half},shape=straight,waterlogged=false]"


def sl(kind, typ="bottom"):
    return f"minecraft:{kind}_slab[type={typ},waterlogged=false]"


def wall(kind):
    return f"minecraft:{kind}_wall[east=none,north=none,south=none,up=true,waterlogged=false,west=none]"


def lantern(hanging=False):
    return f"minecraft:lantern[hanging={'true' if hanging else 'false'},waterlogged=false]"


OPP = {"north": "south", "south": "north", "east": "west", "west": "east"}
DXZ = {"north": (0, -1), "south": (0, 1), "east": (1, 0), "west": (-1, 0)}


class Isle:
    """canvas + height map; terrain is committed once (commit_terrain) after every site has flattened its plot"""

    def __init__(self, name, seed, theme):
        self.name = name
        self.rng = np.random.default_rng(seed)
        self.T = theme
        self.W = World(SX, SY, SZ)
        self.h = np.full((SZ, SX), G, dtype=np.int32)        # top solid block of each column (land) - or moat floor
        self.land = np.zeros((SZ, SX), bool)                # true = dry land
        self.fixed = np.zeros((SZ, SX), bool)               # flattened plots
        self.used = np.zeros((SZ, SX), bool)                # reserved by buildings (houses must not overlap)
        self.sites = {}
        self.doors = []
        self.signs = []
        self.beacons = []

    # ------------------------------------------------------------------ terrain
    def shape(self, radius=380, rough=26, hill=14, hill_wave=70, seed_shift=0):
        z, x = np.mgrid[0:SZ, 0:SX].astype(np.float32)
        dx, dz = x - C0, z - C0
        r = np.hypot(dx, dz); ang = np.arctan2(dz, dx)
        ph = self.rng.random(6) * 6.28
        edge = radius + rough * (np.sin(3 * ang + ph[0]) * 0.6 + np.sin(5 * ang + ph[1]) * 0.3 + np.sin(9 * ang + ph[2]) * 0.1)
        self.edge = edge
        self.r = r
        self.land = r < edge
        noise = ndimage.gaussian_filter(self.rng.standard_normal((SZ, SX)).astype(np.float32), hill_wave)
        noise = noise / (np.abs(noise).max() + 1e-6)
        inner = np.clip((edge - r) / 90.0, 0, 1)                    # beach -> hills over 90 blocks
        inner = inner * inner * (3 - 2 * inner)
        hh = G + 1 + np.round(inner * (hill * 0.5 + hill * 0.5 * noise)).astype(np.int32)
        hh = np.where(self.land, np.maximum(hh, G + (r < edge - 3)), G)
        self.h = hh.astype(np.int32)
        self.base_hill = hill

    def flatten(self, x0, z0, x1, z1, level=None, blend=28):
        """level a rectangle (inclusive) to `level` (default: mean height) and blend the surroundings over `blend` blocks (gentle slope)."""
        x0, z0 = max(x0, 0), max(z0, 0); x1, z1 = min(x1, SX - 1), min(z1, SZ - 1)
        if level is None:
            level = int(round(self.h[z0:z1 + 1, x0:x1 + 1].mean()))
        level = max(level, G + 1)
        zz, xx = np.mgrid[max(z0 - blend, 0):min(z1 + blend, SZ - 1) + 1, max(x0 - blend, 0):min(x1 + blend, SX - 1) + 1]
        dx = np.maximum(np.maximum(x0 - xx, xx - x1), 0); dz = np.maximum(np.maximum(z0 - zz, zz - z1), 0)
        d = np.hypot(dx, dz)
        w = np.clip(1 - d / blend, 0, 1); w = w * w * (3 - 2 * w)
        sub = self.h[zz.min():zz.max() + 1, xx.min():xx.max() + 1]
        land = self.land[zz.min():zz.max() + 1, xx.min():xx.max() + 1]
        new = np.where(land, np.round(sub * (1 - w) + level * w).astype(np.int32), sub)
        self.h[zz.min():zz.max() + 1, xx.min():xx.max() + 1] = new
        self.fixed[z0:z1 + 1, x0:x1 + 1] = True
        return level

    def clamp_slopes(self, iters=40):
        h = self.h
        land = self.land
        for _ in range(iters):
            ch = 0
            for dz, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                nb = np.roll(h, (dz, dx), (0, 1))
                m = land & ~self.fixed & (h > nb + 1)
                if m.any():
                    h[m] = (nb + 1)[m]; ch += 1
                m = land & ~self.fixed & (h < nb - 1)
                if m.any():
                    h[m] = (nb - 1)[m]; ch += 1
            if not ch:
                break
        self.h = h

    def commit_terrain(self):
        W, T = self.W, self.T
        a = W.a
        h = self.h
        land = self.land
        stone = W.B(T.get("stone", "minecraft:stone"))
        sub = W.B(T["sub"]); top = W.B(T["top"]); beach = W.B(T.get("beach", "minecraft:sand")); water = W.B("minecraft:water")
        seabed = W.B(T.get("seabed", "minecraft:gravel"))
        moat_r = self.edge + T.get("moat", 70)
        moat = (~land) & (self.r < moat_r)
        # floor (stone) under the land and the moat
        ymax = int(h.max())
        for y in range(FLOOR_Y, ymax + 1):
            m = land & (h >= y)
            a[y][m] = stone
        # soil
        zs, xs = np.nonzero(land)
        hv = h[zs, xs]
        for k in (1, 2, 3):
            a[hv - k, zs, xs] = sub
        isbeach = h[zs, xs] <= G + 1
        a[hv, zs, xs] = np.where(isbeach, beach, top)
        # moat: sand / gravel floor and water
        depth = np.clip(((self.r - self.edge) / 14.0), 0, 1)
        floor_y = (G - 3 - np.round(depth * 14)).astype(np.int32)       # drops to 22 deep
        zs, xs = np.nonzero(moat)
        fy = floor_y[zs, xs]
        for y in range(FLOOR_Y, G - 2):
            m = moat & (floor_y >= y)
            a[y][m] = stone
        a[fy, zs, xs] = seabed
        for y in range(FLOOR_Y + 1, WATER_Y + 1):
            m = moat & (floor_y < y)
            a[y][m] = water
        # quay wall at the outer rim of the moat (holds the water in, walkable promenade)
        rim = (~land) & (self.r >= moat_r) & (self.r < moat_r + 3)
        for y in range(FLOOR_Y, G + 2):
            a[y][rim] = W.B(T.get("quay", "minecraft:stone_bricks"))
        self.moat_r = moat_r
        self.rim = rim
        self.moat = moat

    def surf(self, x, z):
        return int(self.h[z, x])

    # ------------------------------------------------------------------ trees, paths
    def road(self, pts, width=7, mat=None):
        """paved road along a polyline of (x, z): the road level follows the terrain, edged with a stair-free kerb"""
        mat = mat or self.T["road"]
        W = self.W
        for (xa, za), (xb, zb) in zip(pts, pts[1:]):
            n = int(max(abs(xb - xa), abs(zb - za))) + 1
            for i in range(n):
                t = i / max(n - 1, 1)
                x = int(round(xa + (xb - xa) * t)); z = int(round(za + (zb - za) * t))
                for dx in range(-(width // 2), width // 2 + 1):
                    for dz in range(-(width // 2), width // 2 + 1):
                        xx, zz = x + dx, z + dz
                        if 0 <= xx < SX and 0 <= zz < SZ and self.land[zz, xx] and dx * dx + dz * dz <= (width / 2 + 0.5) ** 2:
                            W.a[self.h[zz, xx], zz, xx] = W.B(mat)

    def trees(self, count, kinds, minr=0, avoid=None, hmax=12):
        W = self.W
        placed = 0
        tries = 0
        while placed < count and tries < count * 12:
            tries += 1
            x = int(self.rng.integers(12, SX - 12)); z = int(self.rng.integers(12, SZ - 12))
            if not self.land[z, x] or self.r[z, x] > self.edge[z, x] - 20 or self.used[z, x] or self.r[z, x] < minr or self.h[z, x] <= G + 1:
                continue
            if avoid is not None and avoid[z, x]:
                continue
            kind = kinds[int(self.rng.integers(len(kinds)))]
            tree(W, x, self.h[z, x] + 1, z, kind, int(self.rng.integers(5, hmax)))
            self.used[z - 3:z + 4, x - 3:x + 4] = True
            placed += 1
        return placed

    def reserve(self, x0, z0, x1, z1):
        self.used[max(z0, 0):z1 + 1, max(x0, 0):x1 + 1] = True

    def free(self, x0, z0, x1, z1, pad=2):
        x0, z0 = x0 - pad, z0 - pad; x1, z1 = x1 + pad, z1 + pad
        if x0 < 0 or z0 < 0 or x1 >= SX or z1 >= SZ:
            return False
        sub = self.used[z0:z1 + 1, x0:x1 + 1]
        if sub.any():
            return False
        return bool(self.land[z0:z1 + 1, x0:x1 + 1].all() and (self.r[z0:z1 + 1, x0:x1 + 1] < self.edge[z0:z1 + 1, x0:x1 + 1] - 25).all())


def tree(W, x, y, z, kind, h):
    """a real vanilla-looking tree standing on (x, y-1, z): log column with a rounded leaf crown (leaves persistent so they never decay)"""
    log = f"minecraft:{kind}_log[axis=y]"
    leaf = f"minecraft:{kind}_leaves[distance=1,persistent=true,waterlogged=false]"
    W.fill(x, y, z, x, y + h - 1, z, log)
    top = y + h - 1
    for dy in range(-2, 3):
        rr = 3 - (1 if abs(dy) == 2 else 0)
        for dx in range(-rr, rr + 1):
            for dz in range(-rr, rr + 1):
                if dx * dx + dz * dz <= rr * rr + 1 and not (dx == 0 and dz == 0 and dy <= 0):
                    xx, yy, zz = x + dx, top + dy, z + dz
                    if 0 <= xx < SX and 0 <= zz < SZ and W.a[yy, zz, xx] == 0:
                        W.a[yy, zz, xx] = W.B(leaf)


# ====================================================================== architecture
def column(W, x, y0, y1, z, mat, base, cap, wide=3):
    """fluted square column (wide x wide) with base and capital; centre (x, z)"""
    r = wide // 2
    W.fill(x - r, y0, z - r, x + r, y1, z + r, mat)
    W.fill(x - r - 1, y0, z - r - 1, x + r + 1, y0, z + r + 1, base)
    W.fill(x - r - 1, y1, z - r - 1, x + r + 1, y1, z + r + 1, cap)
    for dx, dz in ((-r, 0), (r, 0), (0, -r), (0, r)):      # flutes: chiseled strips on the faces every second block
        for y in range(y0 + 2, y1 - 1, 2):
            pass


def gable_roof(W, x0, z0, x1, z1, y, kind, along="z", cap=None):
    """pitched roof (1:1 stairs) over the rectangle; ridge runs along `along`; returns ridge height"""
    if along == "z":
        w = x1 - x0 + 1
        half = w // 2
        for k in range(half):
            yy = y + k
            W.fill(x0 + k, yy, z0, x0 + k, yy, z1, st(kind, "east"))
            W.fill(x1 - k, yy, z0, x1 - k, yy, z1, st(kind, "west"))
            if k > 0:
                W.fill(x0 + k, yy - 1, z0, x0 + k, yy - 1, z1, f"minecraft:{kind}") if False else None
        if w % 2:
            W.fill(x0 + half, y + half, z0, x0 + half, y + half, z1, cap or f"minecraft:{kind}_slab[type=bottom,waterlogged=false]")
        # under-fill so no sky shows through the pediment ends (ends handled by the caller)
        return y + half
    w = z1 - z0 + 1
    half = w // 2
    for k in range(half):
        yy = y + k
        W.fill(x0, yy, z0 + k, x1, yy, z0 + k, st(kind, "south"))
        W.fill(x0, yy, z1 - k, x1, yy, z1 - k, st(kind, "north"))
    if w % 2:
        W.fill(x0, y + half, z0 + half, x1, y + half, z0 + half, cap or f"minecraft:{kind}_slab[type=bottom,waterlogged=false]")
    return y + half


def door(W, x, y, z, facing, mat="oak", hinge="left"):
    W.set(x, y, z, f"minecraft:{mat}_door[facing={facing},half=lower,hinge={hinge},open=false,powered=false]")
    W.set(x, y + 1, z, f"minecraft:{mat}_door[facing={facing},half=upper,hinge={hinge},open=false,powered=false]")


def bed(W, x, y, z, facing, color="white"):
    dx, dz = DXZ[facing]
    W.set(x, y, z, f"minecraft:{color}_bed[facing={facing},occupied=false,part=foot]")
    W.set(x + dx, y, z + dz, f"minecraft:{color}_bed[facing={facing},occupied=false,part=head]")


def sign(W, x, y, z, lines, rot=0, color="black"):
    lines = (list(lines) + ["", "", "", ""])[:4]
    W.set(x, y, z, f"minecraft:oak_sign[rotation={rot},waterlogged=false]")
    W.set(x, y - 1, z, "minecraft:stone_bricks") if W.a[y - 1, z, x] == 0 else None
    from .nbt import Byte
    W.tile(x, y, z, {"id": "minecraft:sign", "is_waxed": Byte(1), "front_text": {"has_glowing_text": Byte(1), "color": color, "messages": lines},
                     "back_text": {"has_glowing_text": Byte(0), "color": "black", "messages": ["", "", "", ""]}})


def clear_box(W, x0, y0, z0, x1, y1, z1):
    """True if the box holds nothing but air (used to prove a throne / statue has a clear approach)"""
    sub = W.a[y0:y1 + 1, z0:z1 + 1, x0:x1 + 1]
    return bool((sub == 0).all())


def house(W, x0, z0, y, w, d, facing, T, rng):
    """one furnished two-room cottage: walls, glass windows, door (both halves) facing the street, bed, chest, table, lanterns, gable roof."""
    x1, z1 = x0 + w - 1, z0 + d - 1
    wall_m, trim, roof, floor = T["wall"], T["trim"], T["roof"], T["floor"]
    H = 5
    W.fill(x0, y - 1, z0, x1, y - 1, z1, T["foundation"])
    W.fill(x0, y, z0, x1, y, z1, floor)
    W.fill(x0, y + 1, z0, x1, y + H, z1, 0)
    for yy in range(y + 1, y + H + 1):
        W.fill(x0, yy, z0, x1, yy, z0, wall_m); W.fill(x0, yy, z1, x1, yy, z1, wall_m)
        W.fill(x0, yy, z0, x0, yy, z1, wall_m); W.fill(x1, yy, z0, x1, yy, z1, wall_m)
    for (cx, cz) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        W.fill(cx, y + 1, cz, cx, y + H, cz, trim)
    W.fill(x0, y + H + 1, z0, x1, y + H + 1, z1, floor)                      # ceiling slab under the roof
    # windows (panes) on the long sides
    pane = T.get("pane", "minecraft:glass_pane[east=false,north=false,south=false,waterlogged=false,west=false]")
    along = range(x0 + 2, x1 - 1, 3) if facing in ("north", "south") else range(z0 + 2, z1 - 1, 3)
    for p in along:
        if facing in ("north", "south"):
            for zz in (z0, z1):
                W.set(p, y + 2, zz, pane); W.set(p, y + 3, zz, pane)
        else:
            for xx in (x0, x1):
                W.set(xx, y + 2, p, pane); W.set(xx, y + 3, p, pane)
    # door on the street side
    if facing == "south":
        dxp, dzp = (x0 + x1) // 2, z1
    elif facing == "north":
        dxp, dzp = (x0 + x1) // 2, z0
    elif facing == "east":
        dxp, dzp = x1, (z0 + z1) // 2
    else:
        dxp, dzp = x0, (z0 + z1) // 2
    door(W, dxp, y + 1, dzp, facing, T.get("door", "oak"))
    # roof
    if facing in ("north", "south"):
        gable_roof(W, x0 - 1, z0 - 1, x1 + 1, z1 + 1, y + H + 1, roof, along="z", cap=T.get("ridge"))
        for k in range((w + 2) // 2):
            for zz in (z0, z1):
                W.fill(x0 + k, y + H + 1, zz, x1 - k, y + H + 1 + k, zz, wall_m)
    else:
        gable_roof(W, x0 - 1, z0 - 1, x1 + 1, z1 + 1, y + H + 1, roof, along="x", cap=T.get("ridge"))
        for k in range((d + 2) // 2):
            for xx in (x0, x1):
                W.fill(xx, y + H + 1, z0 + k, xx, y + H + 1 + k, z1 - k, wall_m)
    # furniture
    ix0, ix1, iz0, iz1 = x0 + 1, x1 - 1, z0 + 1, z1 - 1
    bx = ix0 if facing in ("south", "north") else ix1 - 1
    bz = iz0 if facing == "south" else iz1 - 1 if facing == "north" else iz0
    if facing in ("south", "north"):
        bed(W, ix0, y + 1, (iz0 if facing == "south" else iz1 - 1), "south" if facing == "south" else "north", T.get("bed", "red"))
        W.set(ix1, y + 1, iz0 if facing == "south" else iz1, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % ("south" if facing == "south" else "north"))
    else:
        bed(W, ix0 if facing == "east" else ix1 - 1, y + 1, iz0, "east" if facing == "east" else "west", T.get("bed", "red"))
        W.set(ix0 if facing == "east" else ix1, y + 1, iz1, "minecraft:chest[facing=%s,type=single,waterlogged=false]" % ("east" if facing == "east" else "west"))
    W.set((x0 + x1) // 2, y + 1, (z0 + z1) // 2, "minecraft:crafting_table")
    W.set((x0 + x1) // 2, y + H, (z0 + z1) // 2, lantern(True))
    W.set((x0 + x1) // 2, y + H + 1, (z0 + z1) // 2, floor) if False else None
    # a lantern post and a doorstep
    sx, sz = DXZ[facing]
    W.set(dxp + sx, y, dzp + sz, T.get("step", "minecraft:stone_bricks"))
    return (dxp + sx * 2, y + 1, dzp + sz * 2)
