"""(package copy of tools/hb_lightaudit.py logic, importable from the builders)  Lighting audit: every STANDABLE INTERIOR cell (2 air above, solid below, a solid block somewhere above = roofed) must be within 8 blocks (euclid) of a light source.
usage: hb_lightaudit.py <litematic> [--fix out.json]   prints the findings; --fix writes the list of lamp positions (x,y,z) that would fix them (greedy)."""
import sys, os, json
import numpy as np
from scipy.spatial import cKDTree

LIGHT = ("sea_lantern", "lantern", "soul_lantern", "glowstone", "torch", "wall_torch", "soul_torch", "campfire", "soul_campfire", "end_rod", "fire", "soul_fire", "lava",
         "shroomlight", "jack_o_lantern", "beacon", "ochre_froglight", "verdant_froglight", "pearlescent_froglight", "magma_block_x", "light", "redstone_torch_x", "candle_x", "furnace_x")
AIRS = {"air", "cave_air", "void_air"}
NONSOLID_END = ("_carpet", "_sign", "_wall_sign", "_banner", "_wall_banner", "_button", "_pressure_plate", "_torch", "_hanging_sign")
NONSOLID = AIRS | {"ladder", "vine", "short_grass", "tall_grass", "fern", "lever", "redstone_wire", "poppy", "dandelion", "allium", "azure_bluet", "cornflower", "oxeye_daisy", "wheat",
                   "carrots", "potatoes", "beetroots", "fire", "light", "snow", "lantern", "soul_lantern", "end_rod", "cobweb", "rail", "powered_rail", "detector_rail", "activator_rail",
                   "tripwire", "string", "water_x"}


def analyse(path, rad=8.0):
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import validate
    d, r, pal, a = validate.load_litematic(path)
    return analyse_arr(a, pal)


def analyse_banded(path, rad=8.0, band=96, ov=10):
    """memory-friendly audit of a big canvas: z bands with overlap"""
    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
    import validate
    d, r, pal, a = validate.load_litematic(path)
    nz = a.shape[1]; far_all = []; nc = nl = 0
    for z0 in range(0, nz, band):
        lo, hi = max(0, z0 - ov), min(nz, z0 + band + ov)
        cells, L, _, _, names, _ = analyse_arr(a[:, lo:hi, :], pal)
        far = far_cells(cells, L, rad)
        keep = lambda c: c[(c[:, 1] + lo >= z0) & (c[:, 1] + lo < z0 + band)]
        far = keep(far); far[:, 1] += lo
        far_all.append(far); nc += len(keep(cells)); nl += len(L)
    return np.concatenate(far_all) if far_all else np.zeros((0, 3), int), nc, nl


def analyse_arr(a, pal, rad=8.0):
    names = [n.split(":")[1] for n, p in pal]
    props = [p for n, p in pal]
    npal = len(names)
    light = np.zeros(npal + 1, bool); air = np.zeros(npal + 1, bool); ns = np.zeros(npal + 1, bool)
    for i, (n, p) in enumerate(zip(names, props)):
        if n in LIGHT:
            light[i] = True
        if n == "redstone_lamp" and p.get("lit") == "true":
            light[i] = True
        if n == "campfire" and p.get("lit") == "false":
            light[i] = False
        if n in ("furnace", "smoker", "blast_furnace") and p.get("lit") == "true":
            light[i] = True
        if n in AIRS:
            air[i] = True
        if n in NONSOLID or n.endswith(NONSOLID_END) or n.endswith("_door") or n.endswith("_fence_gate") or n.endswith("_trapdoor") and p.get("open") == "true":
            ns[i] = True
        if n.endswith("_stairs") or n.endswith("_slab") or n in ("water",):
            pass
    air[npal] = True; ns[npal] = True
    sy = a.shape[0]
    P = ns[a]
    # standable: feet cell passable, head passable, below solid (non-passable), floor not water/lava
    liq = np.zeros(npal + 1, bool)
    for i, n in enumerate(names):
        if n in ("water", "lava", "bubble_column", "kelp", "seagrass", "tall_seagrass"):
            liq[i] = True
    PL = P | liq[a]
    feet = P[1:-1]; head = P[2:]; below = ~PL[:-2]
    st = np.zeros_like(P); st[1:-1] = feet & head & below
    # roofed: any non-passable block above in the column
    leaf = np.zeros(npal + 1, bool)
    for i, n in enumerate(names):
        if n.endswith("_leaves") or n in ("vine", "cherry_leaves"):
            leaf[i] = True
    S = (~P) & ~leaf[a]
    cum = np.cumsum(S[::-1], axis=0)[::-1]
    roofed = np.zeros_like(P)
    HR = 16                                               # a ceiling within 16 blocks above counts as a roof (tall halls included)
    roofed[:-1] = (cum[1:] - np.concatenate([cum[HR + 1:], np.zeros((min(HR, cum.shape[0] - 1),) + cum.shape[1:], cum.dtype)])[:cum.shape[0] - 1]) > 0
    cells = np.argwhere(st & roofed)
    L = np.argwhere(light[a])
    return cells, L, a, P, names, pal


def far_cells(cells, L, rad=8.0):
    if len(cells) == 0:
        return cells
    if len(L) == 0:
        return cells
    t = cKDTree(L)
    dd, _ = t.query(cells, distance_upper_bound=rad + 1e-6)
    return cells[~np.isfinite(dd)]


BAD_FLOOR = ("stairs", "slab", "wall", "fence", "pane", "bars", "trapdoor", "chest", "barrel", "bed", "table", "lantern", "leaves", "glass", "door", "carpet", "sign", "banner", "rail",
             "hopper", "dispenser", "dropper", "lectern", "campfire", "furnace", "smoker", "anvil", "grindstone", "water", "lava", "farmland", "ice", "snow", "piston", "command", "lever",
             "button", "plate", "repeater", "comparator", "observer", "target", "cauldron", "head", "frame", "flower", "pot", "ender", "enchanting", "composter", "sapling", "vine", "redstone", "lamp", "note", "ice", "magma", "target", "soul")


BAD2 = ("stairs", "slab", "chest", "barrel", "bed", "door", "trapdoor", "water", "lava", "hopper", "dispenser", "dropper", "lectern", "furnace", "smoker", "anvil", "piston",
        "command", "lever", "button", "plate", "repeater", "comparator", "observer", "cauldron", "head", "frame", "pot", "enchanting", "composter", "rail", "sign", "banner", "bars",
        "fence", "wall", "lantern", "campfire", "note_block", "jukebox", "target", "grindstone", "table", "loom", "stonecutter", "ender", "vine", "sapling", "redstone", "lamp", "note", "ice", "glass", "leaves", "farmland", "magma", "soul")


def lightfix(W, rad=8.0, log=print):
    """embed sea lanterns in the floor (a flush white inlay: nothing is blocked, the nave stays clear) until every standable roofed cell is within `rad` of a light."""
    total = 0
    for it in range(4):
        cells, L, a, P, names, pal = analyse_arr(W.a, W.palette)
        far = far_cells(cells, L, rad)
        if it == 0:
            log("lightfix: %d standable roofed cells, %d lights, %d cells too far" % (len(cells), len(L), len(far)))
        if len(far) == 0:
            break
        bad = np.zeros(len(names) + 1, bool)
        for i, n in enumerate(names):
            if any(k in n for k in (BAD_FLOOR if it < 2 else BAD2)):
                bad[i] = True
        bad[len(names)] = True
        # candidate: any standable roofed cell whose floor block is a plain full block
        fl = cells.copy(); fl[:, 0] -= 1
        ok = ~bad[a[fl[:, 0], fl[:, 1], fl[:, 2]]]
        if it >= 2:
            ok &= np.array([names[a[c[0], c[1], c[2]]] in ("air", "cave_air") if a[c[0], c[1], c[2]] < len(names) else True for c in cells])
        cand = cells[ok]
        if len(cand) == 0:
            break
        ct = cKDTree(cand[:, ::-1][:, [2, 1, 0]] if False else cand)
        placed = []
        far_t = far.copy()
        remaining = np.ones(len(far_t), bool)
        order = np.arange(len(far_t))
        for i in order:
            if not remaining[i]:
                continue
            c = far_t[i]
            dd, j = ct.query(c, k=1, distance_upper_bound=6.0)
            if not np.isfinite(dd):
                continue                                   # no plain floor near: left for the report
            lamp = cand[j]
            placed.append(lamp)
            dist = np.sqrt(((far_t - lamp) ** 2).sum(1))
            remaining &= dist > rad - 0.6
        pal_i = W.B("minecraft:sea_lantern")
        for y, z, x in placed:
            W.a[y - 1, z, x] = pal_i
        total += len(placed)
        log("lightfix pass %d: %d floor lanterns placed" % (it + 1, len(placed)))
    cells, L, a, P, names, pal = analyse_arr(W.a, W.palette)
    far = far_cells(cells, L, rad)
    if len(far):                                                      # last resort (farms etc): a fence post with a lantern on it in place of the crop / feet cell
        fe = W.B("minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]"); lant = W.B("minecraft:lantern[hanging=false,waterlogged=false]")
        n = 0
        while len(far):
            y, z, x = far[0]
            if W.a[y + 2, z, x] == 0 and names[W.a[y + 1, z, x]] in ("air", "cave_air") if W.a[y + 1, z, x] < len(names) else False:
                W.a[y, z, x] = fe; W.a[y + 1, z, x] = lant; n += 1
            d = np.sqrt(((far - far[0]) ** 2).sum(1))
            far = far[d > rad - 1.5]
        log("lightfix: %d lantern posts placed (last resort)" % n)
        cells, L, a, P, names, pal = analyse_arr(W.a, W.palette)
        far = far_cells(cells, L, rad)
    log("lightfix result: %d standable roofed cells still more than %g from a light" % (len(far), rad))
    return total, far
