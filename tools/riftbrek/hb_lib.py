"""HALF-BLOODS DISTRICT + TWELVE OLYMPIAN ISLES (spec 05_OLYMPIAN_ISLES) - shared layout and the floating isle class.

World frame (same as every other build): local y = world y + 64, ground top block = local 140 (world 76).
  * Half-Bloods district: 768 x 384 x 768 canvas, origin world (5296, 14016), centre (5680, 14400); Mount Olympus tower in the middle.
  * Hub terrace: ring around the tower at floor F9 (stand y 245); twelve gates, twelve straight bridges (deck block y 244) to the isles.
  * Twelve isles: 320 x 384 x 320 canvases floating at DECK_Y = 244 (world 180), centres on a ring of radius 820 around the district centre.
Proposed sizes are documented as adjusted in docs/HALF_BLOODS.md (isles are far larger than the 64 x 64 proposal because the owner asked for gigantic isles)."""
import math
import numpy as np
from scipy import ndimage
from . import camp_lib as CL
from . import camp_pieces as CP
from . import camp_temple as CT
from . import camp_gods as CG
from .camp_lib import Isle, G

ISLE = 320
DECK_Y = 244                      # block row of every deck / isle surface / hub terrace (stand on y 245 = floor F9)
DIST = dict(x=5296, z=14016, size=768, cx=5680, cz=14400)
R_RING = 820
ORDER = ["zeus", "hera", "poseidon", "demeter", "athena", "apollo", "artemis", "ares", "hephaestus", "aphrodite", "hermes", "dionysus"]
NAME = {"zeus": "Thunderpeak", "hera": "Crown of Olympus", "poseidon": "Tideheart", "demeter": "Golden Harvest", "athena": "Wisdom's Reach", "apollo": "Sunspire",
        "artemis": "Moonwood", "ares": "Ironcrest", "hephaestus": "Forgeheart", "aphrodite": "Roseglass", "hermes": "Crossroads", "dionysus": "Festival Isle"}


def isle_centre(god):
    k = ORDER.index(god)
    th = math.radians(-75 + 30 * k)
    return DIST["cx"] + R_RING * math.cos(th), DIST["cz"] + R_RING * math.sin(th)


def isle_origin(god):
    cx, cz = isle_centre(god)
    return int(round((cx - ISLE / 2) / 16.0)) * 16, int(round((cz - ISLE / 2) / 16.0)) * 16


def arrival_side(god):
    """the side of the isle that faces the hub"""
    ox, oz = isle_origin(god)
    dx, dz = DIST["cx"] - (ox + ISLE / 2), DIST["cz"] - (oz + ISLE / 2)
    if abs(dx) > abs(dz):
        return "east" if dx > 0 else "west"
    return "south" if dz > 0 else "north"


def hub_gate(god):
    """world (x, z) where the bridge leaves the hub terrace (the terrace is a square ring, half-width 156 around the tower)"""
    k = ORDER.index(god)
    th = math.radians(-75 + 30 * k)
    ux, uz = math.cos(th), math.sin(th)
    t = 156.0 / max(abs(ux), abs(uz))
    return DIST["cx"] + ux * t, DIST["cz"] + uz * t


def landing(god):
    """world (x, z) of the centre of the arrival platform on the isle (its rim, hub side)"""
    ox, oz = isle_origin(god)
    s = arrival_side(god)
    c = ISLE // 2
    return {"north": (ox + c, oz), "south": (ox + c, oz + ISLE), "west": (ox, oz + c), "east": (ox + ISLE, oz + c)}[s]


def patch_sizes(size):
    """camp_* modules read SX / SZ / C0 as module globals: point them at the isle canvas size"""
    for m in (CL, CP, CT, CG):
        m.SX = m.SZ = size
        m.C0 = size // 2
    try:
        from . import camp_special as CS
        CS.SX = CS.SZ = size; CS.C0 = size // 2
    except Exception:
        pass


class FloatIsle(Isle):
    """a floating island: flat-ish top at DECK_Y, rock underside, no water, parapet round the rim"""
    RADIUS = 150

    def shape(self, hill=5):
        size = CL.SX
        z, x = np.mgrid[0:size, 0:size].astype(np.float32)
        c = size // 2
        dx, dz = x - c, z - c
        r = np.hypot(dx, dz); ang = np.arctan2(dz, dx)
        ph = self.rng.random(4) * 6.28
        edge = self.RADIUS - 8 + 7 * (np.sin(3 * ang + ph[0]) * 0.6 + np.sin(5 * ang + ph[1]) * 0.4)
        self.edge = edge; self.r = r
        self.land = r < edge
        noise = ndimage.gaussian_filter(self.rng.standard_normal((size, size)).astype(np.float32), 18)
        noise = noise / (np.abs(noise).max() + 1e-6)
        hh = DECK_Y + np.round(hill * noise * np.clip((edge - r) / 40.0, 0, 1)).astype(np.int32)
        hh[(edge - r) < 3] = DECK_Y
        self.h = np.where(self.land, hh, DECK_Y).astype(np.int32)

    def commit_terrain(self):
        W, T = self.W, self.T
        a = W.a
        size = CL.SX
        land, h = self.land, self.h
        stone = W.B(T.get("stone", "minecraft:stone")); sub = W.B(T["sub"]); top = W.B(T["top"])
        r = self.r; edge = self.edge
        depth = np.where(land, np.round(56 * np.clip(1 - (r / edge) ** 2, 0, 1) ** 0.7).astype(np.int32) + 8, 0)
        wob = ndimage.gaussian_filter(self.rng.standard_normal((size, size)).astype(np.float32), 4)
        depth = np.where(land, np.maximum(depth + np.round(wob * 5).astype(np.int32), 6), 0)
        bottom = h - depth
        zs, xs = np.nonzero(land)
        hv = h[zs, xs]; bv = bottom[zs, xs]
        for y in range(int(bv.min()), int(hv.max()) + 1):
            m = (bv <= y) & (hv >= y)
            a[y, zs[m], xs[m]] = stone
        for k in (1, 2, 3):
            a[hv - k, zs, xs] = sub
        a[hv, zs, xs] = top
        # rock skirt: darker deepslate on the lowest third
        for y in range(int(bv.min()), int(bv.min()) + 20):
            m = (bv <= y) & (bv + 14 >= y) & (hv >= y)
            a[y, zs[m], xs[m]] = W.B("minecraft:deepslate")
        # parapet along the rim (the arrival gap is opened by the builder)
        rim = land & (r >= edge - 2.2)
        zs2, xs2 = np.nonzero(rim)
        for z_, x_ in zip(zs2, xs2):
            y_ = int(h[z_, x_])
            a[y_ + 1, z_, x_] = W.B(CL.wall("quartz"))
            if (x_ + z_) % 12 == 0:
                a[y_ + 2, z_, x_] = W.B(CL.lantern(False))
        self.rim = rim
        self.bottom = bottom
        self.moat_r = float(self.RADIUS)
        self.moat = np.zeros_like(land)
