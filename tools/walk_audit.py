"""Walkability audit of a built World: can a player walk from the street into EVERY interior floor?
standable cell = passable cell + passable head cell + solid support below (or a ladder);  moves: 4 neighbours at the same height, step up / down 1, climb ladders.
Interior = a standable cell with a solid block within 14 blocks above it.  Reports interior components that are NOT connected to the seed (sealed rooms / floors without stairs)."""
import sys, os, re
import numpy as np
from scipy import ndimage
sys.path.insert(0, os.path.dirname(__file__))

PASS_EXACT = {"air", "cave_air", "void_air", "ladder", "vine", "water", "lava_not", "snow", "short_grass", "tall_grass", "fern", "large_fern", "dead_bush", "lever", "redstone_wire",
              "tripwire", "string", "torch", "wall_torch", "redstone_torch", "redstone_wall_torch", "soul_torch", "soul_wall_torch", "lantern_x", "light", "fire", "cobweb_x", "moss_carpet",
              "glow_lichen", "sculk_vein", "hanging_roots", "weeping_vines", "twisting_vines", "kelp", "seagrass", "tall_seagrass", "sugar_cane", "wheat", "carrots", "potatoes", "beetroots",
              "melon_stem", "pumpkin_stem", "attached_melon_stem", "attached_pumpkin_stem", "sweet_berry_bush", "nether_sprouts", "crimson_roots", "warped_roots", "pink_petals", "leaf_litter",
              "bamboo_sapling", "end_rod_x", "redstone_wall_torch"}
PASS_SUFFIX = ("_carpet", "_sign", "_wall_sign", "_banner", "_wall_banner", "_button", "_pressure_plate", "_rail", "rail", "_sapling", "_door", "_trapdoor_open", "_roots", "_flower",
               "_tulip", "_orchid", "_bluet", "_dandelion", "_poppy", "_azalea_x", "_fungus", "_mushroom_x", "_head_x", "_wall_head", "_candle_x")
PASS_FLOWERS = ("dandelion", "poppy", "blue_orchid", "allium", "azure_bluet", "red_tulip", "orange_tulip", "white_tulip", "pink_tulip", "oxeye_daisy", "cornflower", "lily_of_the_valley",
                "wither_rose", "sunflower", "lilac", "rose_bush", "peony", "torchflower", "pitcher_plant", "brown_mushroom", "red_mushroom", "crimson_fungus", "warped_fungus", "lily_pad",
                "spore_blossom", "big_dripleaf_x", "small_dripleaf_x", "bell_x", "cobweb_x")


FLOATING = []
LAST = {}


def classify(palette):
    """-> (passable bool per palette idx, ladder bool, iron-door bool)"""
    n = len(palette)
    P = np.zeros(n, bool); LAD = np.zeros(n, bool)
    for i, (nm, props) in enumerate(palette):
        b = nm.split(":", 1)[1]
        if b == "ladder":
            LAD[i] = True; P[i] = True; continue
        if b == "iron_trapdoor":
            continue                                                 # cannot be opened by hand
        if b == "iron_door":
            P[i] = True                                              # (none left, kept for the audit of old files)
            continue
        if b.endswith("_trapdoor"):
            LAD[i] = True; continue                                  # wooden trapdoor: solid to stand on, but the player can open it and climb through
        if b in PASS_EXACT or b in PASS_FLOWERS or any(b.endswith(s) for s in PASS_SUFFIX) or b.endswith("_pane_x"):
            P[i] = True
        if b.endswith("_trapdoor") and props.get("open") == "true":
            P[i] = True
    return P, LAD


def audit(a, palette, seeds, y0, y1, min_cells=60, label=""):
    """a[y][z][x]; seeds = list of (x, y, z) outside standing cells.  returns list of unreachable interior components."""
    P, LAD = classify(palette)
    sub = a[y0:y1]
    pas = P[sub]
    lad = LAD[sub]
    # a ladder needs a solid block behind it (opposite of its facing); floating ladders are reported and do not count
    lad_ids = {}
    for i, (nm, props) in enumerate(palette):
        if nm == "minecraft:ladder":
            lad_ids.setdefault(props.get("facing", "north"), []).append(i)
    bad_ladders = 0
    for f, ids in lad_ids.items():
        m = np.isin(sub, ids)
        back = np.zeros_like(m)
        solid_ = ~pas
        if f == "east":    back[:, :, 1:] = solid_[:, :, :-1]
        elif f == "west":  back[:, :, :-1] = solid_[:, :, 1:]
        elif f == "south": back[:, 1:, :] = solid_[:, :-1, :]
        elif f == "north": back[:, :-1, :] = solid_[:, 1:, :]
        floating = m & ~back
        bad_ladders += int(floating.sum())
        if floating.any():
            ys, zs, xs = np.nonzero(floating)
            FLOATING.extend([(int(x), int(y) + y0, int(z)) for x, y, z in list(zip(xs, ys, zs))[:6]])
        lad &= ~floating
        pas = pas & ~floating                      # a floating ladder is no use as a passable cell either
    if bad_ladders:
        print("  FLOATING LADDER cells (no block behind):", bad_ladders)
    S2 = np.zeros_like(pas)
    S2[1:-1] = pas[1:-1] & pas[2:] & ~pas[:-2]
    S2 |= lad
    S = S2
    st = np.zeros((3, 3, 3), bool)
    st[1, 1, 1] = True
    for dz, dx in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        st[1, 1 + dz, 1 + dx] = True
        st[0, 1 + dz, 1 + dx] = True
        st[2, 1 + dz, 1 + dx] = True
    st[0, 1, 1] = True; st[2, 1, 1] = True
    lab, n = ndimage.label(S, structure=st)
    LAST.update(S=S, lab=lab, y0=y0)
    reach = set()
    for (x, y, z) in seeds:
        for dy in range(0, 4):
            yy = y - y0 + dy
            if 0 <= yy < S.shape[0] and lab[yy, z, x]:
                reach.add(int(lab[yy, z, x])); break
    if not reach:
        print("no seed standable", seeds)
    mainmask = np.isin(lab, list(reach))
    # interior: solid within 14 above
    solid = ~pas
    roof = np.zeros_like(solid)
    acc = np.zeros_like(solid)
    for k in range(1, 15):
        acc[:-k] |= solid[k:]
    interior = S & acc
    bad = interior & ~mainmask
    lb, nb = ndimage.label(bad, structure=st)
    out = []
    if nb:
        sizes = ndimage.sum(bad, lb, index=range(1, nb + 1))
        sl = ndimage.find_objects(lb)
        for i, (sz, s) in enumerate(zip(sizes, sl)):
            if sz >= min_cells:
                out.append((int(sz), (s[2].start, s[0].start + y0, s[1].start), (s[2].stop, s[0].stop + y0, s[1].stop)))
    out.sort(reverse=True)
    tot_int = int((interior).sum()); ok_int = int((interior & mainmask).sum())
    print("%s: interior standable cells %d, reachable %d (%.1f%%), unreachable components >=%d cells: %d" % (label, tot_int, ok_int, 100.0 * ok_int / max(tot_int, 1), min_cells, len(out)))
    return out, (tot_int, ok_int)


def leaks(a, palette, y0, y1):
    """underground air cells (y < ground) that touch water or lava: a flood / lava leak waiting to happen. returns list of (count, bbox)"""
    from scipy import ndimage
    fl = np.zeros(len(palette), bool); air = np.zeros(len(palette), bool)
    for i, (nm, props) in enumerate(palette):
        b = nm.split(":", 1)[1]
        if b in ("water", "lava", "bubble_column"):
            fl[i] = True
        if b in ("air", "cave_air", "void_air"):
            air[i] = True
    sub = a[y0:y1]
    F = fl[sub]; A = air[sub]
    touch = np.zeros_like(F)
    touch[1:] |= F[:-1]; touch[:-1] |= F[1:]
    touch[:, 1:] |= F[:, :-1]; touch[:, :-1] |= F[:, 1:]
    touch[:, :, 1:] |= F[:, :, :-1]; touch[:, :, :-1] |= F[:, :, 1:]
    bad = A & touch
    lab, n = ndimage.label(bad, structure=np.ones((3, 3, 3)))
    out = []
    if n:
        sizes = ndimage.sum(bad, lab, index=range(1, n + 1))
        for sz, s in zip(sizes, ndimage.find_objects(lab)):
            out.append((int(sz), (s[2].start, s[0].start + y0, s[1].start), (s[2].stop, s[0].stop + y0, s[1].stop)))
    out.sort(reverse=True)
    return out
