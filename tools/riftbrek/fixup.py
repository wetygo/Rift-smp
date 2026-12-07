"""Post-build clean-up shared by every builder / importer:
 * a wall banner or a standing sign whose supporting block is not solid gets a support block (otherwise it pops off as an item on the first block update)
 * a sign / banner block entity with no sign / banner block under it is dropped (the game logs 'Invalid block entity' for it)
operates on (a [y][z][x] palette ids, palette list of (name, props), tile list); returns (n_supports, n_tiles_dropped)"""
import numpy as np

SUPPORT = ("minecraft:polished_blackstone_bricks", {})
NOT_SOLID = ("air", "cave_air", "void_air", "light", "water", "lava", "short_grass", "tall_grass", "fern", "vine", "snow", "torch", "wall_torch", "lever",
             "ladder", "redstone_wire", "rail", "powered_rail")
NOT_SOLID_END = ("_carpet", "_sign", "_wall_sign", "_banner", "_wall_banner", "_button", "_pressure_plate", "_door", "_trapdoor", "_bed", "_slab", "_stairs",
                 "_fence", "_fence_gate", "_wall", "_pane", "glass_pane", "_head", "_skull", "_candle", "_lantern", "_rail")
FACE = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}


def _solid(name):
    s = name.split(":")[1]
    return not (s in NOT_SOLID or s.endswith(NOT_SOLID_END) or s.startswith("potted_"))


def fix(a, pal, tiles):
    names = [n for n, p in pal]
    sup = None
    supports = 0
    solid = np.array([_solid(n) for n in names])
    sy, sz, sx = a.shape
    for i, (n, p) in enumerate(pal):
        s = n.split(":")[1]
        if s.endswith("_wall_banner") or s.endswith("_wall_sign"):
            dx, dz = FACE.get(p.get("facing"), (0, 0))
            for (y, z, x) in zip(*np.nonzero(a == i)):
                bz, bx = z - dz, x - dx
                if 0 <= bz < sz and 0 <= bx < sx and not solid[a[y, bz, bx]]:
                    if sup is None:
                        sup = _pid(pal, SUPPORT); solid = np.append(solid, True) if sup >= len(solid) else solid
                    a[y, bz, bx] = sup; supports += 1
        elif (s.endswith("_sign") and not s.endswith(("_wall_sign", "_hanging_sign"))) or (s.endswith("_banner") and not s.endswith("_wall_banner")):
            for (y, z, x) in zip(*np.nonzero(a == i)):
                if y > 0 and not solid[a[y - 1, z, x]]:
                    if sup is None:
                        sup = _pid(pal, SUPPORT); solid = np.append(solid, True) if sup >= len(solid) else solid
                    a[y - 1, z, x] = sup; supports += 1
    dropped = 0
    keep = []
    for t in tiles:
        tid = t["id"].split(":")[1]
        x, y, z = t["x"], t["y"], t["z"]
        if tid in ("sign", "banner") and 0 <= y < sy and 0 <= z < sz and 0 <= x < sx:
            n = pal[a[y, z, x]][0].split(":")[1]
            if tid not in n.replace("wall_", "").replace("hanging_", ""):
                dropped += 1; continue
        keep.append(t)
    tiles[:] = keep
    return supports, dropped


def _pid(pal, entry):
    for i, (n, p) in enumerate(pal):
        if n == entry[0] and p == entry[1]:
            return i
    pal.append((entry[0], dict(entry[1])))
    return len(pal) - 1
