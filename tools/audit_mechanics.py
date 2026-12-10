"""Vanilla-mechanics audit of a litematic: unsupported attachables (pop off on the first update), fluid leaks, falling blocks over air,
wrongly joined stairs/bars/fences. usage: audit_mechanics.py <litematic> [more...]"""
import sys, os, numpy as np, collections
sys.path.insert(0, os.path.dirname(__file__))
import validate
from riftbrek import fixup

def shift(a, dy, dz, dx, fill):
    out = np.full_like(a, fill)
    sy, sz, sx = a.shape
    ys = slice(max(dy, 0), sy + min(dy, 0)); yd = slice(max(-dy, 0), sy + min(-dy, 0))
    zs = slice(max(dz, 0), sz + min(dz, 0)); zd = slice(max(-dz, 0), sz + min(-dz, 0))
    xs = slice(max(dx, 0), sx + min(dx, 0)); xd = slice(max(-dx, 0), sx + min(-dx, 0))
    out[ys, zs, xs] = a[yd, zd, xd]
    return out          # out[y,z,x] = a[y-dy, z-dz, x-dx]

def audit(path):
    d, r, pal, a = validate.load_litematic(path)
    P = len(pal)
    names = [n.split(":")[1] for n, p in pal]
    props = [p for n, p in pal]
    def mask(pred): return np.array([pred(n, p) for n, p in zip(names, props)] + [False])
    full = np.array([fixup._full(n) for n, p in pal] + [False])
    air = np.array([n in ("air", "cave_air", "void_air") for n in names] + [True])
    fluid = np.array([n in ("water", "lava") for n in names] + [False])
    A = a.astype(np.int64)
    below = shift(A, 1, 0, 0, P)            # block under
    res = collections.OrderedDict()
    def report(label, m, hint=""):
        n = int(m.sum())
        if n:
            ys, zs, xs = np.nonzero(m)
            res[label] = (n, [(int(x), int(y), int(z)) for y, z, x in list(zip(ys, zs, xs))[:3]])
    # support below
    needs_floor = mask(lambda n, p: n in ("redstone_wire", "repeater", "comparator", "rail", "powered_rail", "detector_rail", "activator_rail", "stone_pressure_plate", "light_weighted_pressure_plate", "heavy_weighted_pressure_plate") or n.endswith(("_carpet", "_pressure_plate")))
    solid_top = full | mask(lambda n, p: n.endswith("_slab") and p.get("type") == "top") | mask(lambda n, p: n.endswith("_stairs") and p.get("half") == "top") | mask(lambda n, p: n in ("hopper", "chest", "barrel", "furnace", "blast_furnace", "smoker", "glowstone", "sea_lantern", "soul_sand", "mud", "composter", "ender_chest", "trapped_chest", "cauldron", "water_cauldron", "lava_cauldron", "glass", "ice", "packed_ice", "blue_ice") or n.endswith(("_glass", "_slab", "_stairs", "_wall", "_fence", "_shulker_box", "_leaves", "_bed")))
    report("rail/wire/carpet/plate over nothing (pops off)", needs_floor[A] & ~solid_top[below])
    # ladders / wall torches / buttons / levers: back support
    for nm_, items in (("ladder", ("ladder",)), ("wall torch", ("wall_torch", "redstone_wall_torch", "soul_wall_torch")), ("button/lever on wall", ())):
        bad = 0; ex = []
        for i in range(P):
            n = names[i]
            ok_kind = n in items if items else (n.endswith("_button") or n == "lever")
            if not ok_kind:
                continue
            f = props[i].get("facing"); face = props[i].get("face", "wall")
            if not items:
                if face == "floor": dy, dz, dx = 1, 0, 0
                elif face == "ceiling": dy, dz, dx = -1, 0, 0
                else:
                    dz, dx = {"north": (-1, 0), "south": (1, 0), "east": (0, 1), "west": (0, -1)}.get(f, (0, 0)); dy = 0
            else:
                dz, dx = {"north": (-1, 0), "south": (1, 0), "east": (0, 1), "west": (0, -1)}.get(f, (0, 0)); dy = 0
            m = (A == i)
            if not m.any(): continue
            sup = shift(A, dy, dz, dx, P)           # block the attachable leans on
            mm = m & ~full[sup]
            c = int(mm.sum())
            if c:
                bad += c; ys, zs, xs = np.nonzero(mm); ex += [(int(x), int(y), int(z)) for y, z, x in list(zip(ys, zs, xs))[:2]]
        if bad: res[nm_ + " with no solid block behind it (pops off)"] = (bad, ex[:3])
    # fluids leaking sideways / down into air
    leak = np.zeros(A.shape, bool)
    for (dy, dz, dx) in ((1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        leak |= fluid[A] & air[shift(A, dy, dz, dx, P if dy else P)]
    # source cells that touch air below/sides (flow) - ignore outermost boundary
    leak[0, :, :] = leak[-1, :, :] = False; leak[:, 0, :] = leak[:, -1, :] = False; leak[:, :, 0] = leak[:, :, -1] = False
    report("water/lava source touching air at side/below (will flow)", leak)
    grav = mask(lambda n, p: n in ("sand", "red_sand", "gravel", "anvil", "chipped_anvil", "damaged_anvil", "dragon_egg") or n.endswith("_concrete_powder"))
    report("falling block over air (drops on first update)", grav[A] & air[below])
    # stairs shape check
    pal2 = [(n, dict(p)) for n, p in pal]; A2 = a.copy()
    st, co = fixup.connect(A2, pal2)
    if st or co: res["stairs not joined / bars-panes-fences-walls not connected"] = (st + co, [])
    return res

if __name__ == "__main__":
    for f in sys.argv[1:]:
        print("==", os.path.basename(f), flush=True)
        for k, (n, ex) in audit(f).items():
            print("  %7d  %s   e.g. %s" % (n, k, ex[:2]), flush=True)
