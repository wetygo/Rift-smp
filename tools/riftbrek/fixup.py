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
    global LAST_CONNECT
    global LAST_HEAL
    LAST_HEAL = heal(a, pal)
    LAST_CONNECT = connect(a, pal)
    return supports, dropped


LAST_CONNECT = (0, 0)
LAST_HEAL = {}
SEAL = {"water": ("minecraft:polished_blackstone_bricks", {}), "lava": ("minecraft:polished_blackstone_bricks", {})}
DIRS = (("east", 1, 0), ("west", -1, 0), ("south", 0, 1), ("north", 0, -1))
NOT_FULL_EXACT = {"chest", "ender_chest", "trapped_chest", "hopper", "cauldron", "composter", "brewing_stand", "enchanting_table", "lectern", "bell", "lantern",
                  "soul_lantern", "chain", "end_rod", "campfire", "soul_campfire", "anvil", "grindstone", "stonecutter", "daylight_detector", "sculk_sensor", "lightning_rod",
                  "scaffolding", "cake", "dragon_egg", "turtle_egg", "sea_pickle", "cactus", "barrier", "pumpkin", "melon", "beacon", "conduit", "chorus_plant",
                  "chorus_flower", "light", "air", "cave_air", "void_air", "water", "lava", "snow", "cobweb", "ladder", "lever", "tripwire", "tripwire_hook", "repeater",
                  "comparator", "redstone_wire", "redstone_torch", "redstone_wall_torch", "torch", "wall_torch", "soul_torch", "soul_wall_torch", "vine", "short_grass",
                  "tall_grass", "fern", "large_fern", "bamboo", "bamboo_sapling", "frogspawn", "decorated_pot", "end_portal_frame", "glow_lichen", "sculk_vein",
                  "bubble_column", "piston_head", "moving_piston", "item_frame", "glow_item_frame", "painting", "spawner", "trial_spawner", "vault", "heavy_core",
                  "lightning_rod", "hanging_roots", "weeping_vines", "twisting_vines", "kelp", "kelp_plant", "seagrass", "tall_seagrass", "sweet_berry_bush", "cocoa",
                  "nether_wart", "wheat", "carrots", "potatoes", "beetroots", "pitcher_crop", "torchflower_crop", "sugar_cane", "farmland", "dirt_path", "soul_sand_x"}
NOT_FULL_END = ("_glass_pane", "_leaves", "_shulker_box", "_banner", "_wall_banner", "_sign", "_wall_sign", "_hanging_sign", "_wall_hanging_sign", "_candle",
                "_candle_cake", "_carpet", "_button", "_pressure_plate", "_door", "_trapdoor", "_slab", "_stairs", "_fence", "_fence_gate", "_wall", "_pane", "_bed",
                "_head", "_skull", "_wall_head", "_wall_skull", "_rail", "_cluster", "_bud", "_sapling", "_roots", "_sprouts", "_fungus", "_flower", "_tulip", "_pot",
                "_dripstone", "_bars", "_coral", "_coral_fan", "_coral_wall_fan", "_banner", "_lichen", "_vines", "_stem", "_attached_stem", "_leaf_litter", "_petals")
NOT_FULL_START = ("potted_",)


def _full(name):
    s = name.split(":")[1]
    if s in NOT_FULL_EXACT or s.endswith(NOT_FULL_END) or s.startswith(NOT_FULL_START):
        return False
    if s in ("iron_bars", "mushroom_stem"):
        return s == "mushroom_stem"
    return True


def _stair_dirs():
    return {"north": 0, "east": 1, "south": 2, "west": 3}


def connect(a, pal):
    """Vanilla recomputes stair shapes and fence / wall / pane / iron-bar connections on every neighbour update, but a world written straight to
    region files never gets those updates: every stair stays 'straight' and every bar / pane / fence stays a lone post (gaps and holes).
    This applies the vanilla rules once: returns (stairs_changed, connectables_changed)."""
    sy, sz, sx = a.shape
    P = len(pal)
    base = [n.split(":")[1] for n, p in pal]
    full = np.array([_full(n) for n, p in pal] + [False])
    is_stair = np.array([b.endswith("_stairs") for b in base] + [False])
    is_pane = np.array([b.endswith("_pane") or b == "iron_bars" for b in base] + [False])
    is_wall = np.array([b.endswith("_wall") and "sign" not in b and "banner" not in b for b in base] + [False])
    is_fence = np.array([b.endswith("_fence") for b in base] + [False])
    is_gate = np.array([b.endswith("_fence_gate") for b in base] + [False])
    fgroup = np.array([("nether" if b.startswith("nether_brick") else "wood") if b.endswith("_fence") else "" for b in base] + [""])
    sfac = np.array([{"north": 0, "east": 1, "south": 2, "west": 3}.get(p.get("facing"), -1) if b.endswith("_stairs") else -1 for b, (n, p) in zip(base, pal)] + [-1])
    shalf = np.array([1 if (p.get("half") == "top") else 0 for n, p in pal] + [0])
    gate_axis = np.array([(0 if p.get("facing") in ("east", "west") else 1) if b.endswith("_fence_gate") else -1 for b, (n, p) in zip(base, pal)] + [-1])   # 0 = swings along x
    todo = [i for i in range(P) if is_stair[i] or is_pane[i] or is_wall[i] or is_fence[i]]
    n_st = n_co = 0

    def nb(ys, zs, xs, dx, dz):
        x2, z2 = xs + dx, zs + dz
        ok = (x2 >= 0) & (x2 < sx) & (z2 >= 0) & (z2 < sz)
        ids = np.full(ys.shape, P, dtype=np.int64)
        ids[ok] = a[ys[ok], z2[ok], x2[ok]]
        return ids

    newpal = {}

    def pid(name, props):
        key = (name, tuple(sorted(props.items())))
        if key not in newpal:
            for i, (n, p) in enumerate(pal):
                if n == name and p == props:
                    newpal[key] = i; break
            else:
                pal.append((name, dict(props))); newpal[key] = len(pal) - 1
        return newpal[key]

    updates = []
    for i in todo:
        ys, zs, xs = np.nonzero(a == i)
        if len(ys) == 0:
            continue
        name, props = pal[i]
        if is_stair[i]:
            f = sfac[i]; h = shalf[i]
            shape = np.array(["straight"] * len(ys), dtype=object)
            dx, dz = {0: (0, -1), 1: (1, 0), 2: (0, 1), 3: (-1, 0)}[f]
            ccw = (f + 3) % 4                                       # counter-clockwise of facing (north -> west)
            def vec(d): return {0: (0, -1), 1: (1, 0), 2: (0, 1), 3: (-1, 0)}[d]
            front = nb(ys, zs, xs, dx, dz); back = nb(ys, zs, xs, -dx, -dz)
            def can_take(face_d):
                o = nb(ys, zs, xs, *vec(face_d))
                return ~(is_stair[o] & (sfac[o] == f) & (shalf[o] == h))
            fs = is_stair[front] & (shalf[front] == h) & (sfac[front] % 2 != f % 2) & (sfac[front] >= 0)
            fs &= np.array([True] * len(ys))
            # outer corner: front stair turns away; require can_take(opposite of front's facing)
            for d2 in range(4):
                m = fs & (sfac[front] == d2)
                if not m.any():
                    continue
                ct = can_take((d2 + 2) % 4)
                mm = m & ct
                shape[mm] = "outer_left" if d2 == ccw else "outer_right"
            bs = is_stair[back] & (shalf[back] == h) & (sfac[back] % 2 != f % 2) & (sfac[back] >= 0) & (shape == "straight")
            for d3 in range(4):
                m = bs & (sfac[back] == d3)
                if not m.any():
                    continue
                ct = can_take(d3)
                mm = m & ct
                shape[mm] = "inner_left" if d3 == ccw else "inner_right"
            for sh in set(shape.tolist()):
                m = shape == sh
                if sh != props.get("shape", "straight"):
                    np_ = dict(props); np_["shape"] = sh
                    updates.append((ys[m], zs[m], xs[m], pid(name, np_))); n_st += int(m.sum())
            continue
        conn = {}
        for dn, dx, dz in DIRS:
            o = nb(ys, zs, xs, dx, dz)
            ax = 0 if dn in ("east", "west") else 1
            if is_fence[i]:
                c = full[o] | (is_fence[o] & (fgroup[o] == fgroup[i])) | (is_gate[o] & (gate_axis[o] != ax))
            elif is_pane[i]:
                c = full[o] | is_pane[o] | is_wall[o]
            else:
                c = full[o] | is_pane[o] | is_wall[o] | (is_gate[o] & (gate_axis[o] != ax))
            conn[dn] = c
        above = np.full(ys.shape, P, dtype=np.int64)
        ok = ys + 1 < sy
        above[ok] = a[ys[ok] + 1, zs[ok], xs[ok]]
        keys = [tuple()] * len(ys)
        if is_wall[i]:
            tall = full[above] | is_wall[above]
            ew = conn["east"] & conn["west"] & ~conn["north"] & ~conn["south"]
            ns = conn["north"] & conn["south"] & ~conn["east"] & ~conn["west"]
            up = ~(ew | ns) | is_wall[above] | full[above]
            cols = [("up", up)] + [(dn, np.where(conn[dn], np.where(tall, 2, 1), 0)) for dn, _, _ in DIRS]
            lab = {0: "none", 1: "low", 2: "tall"}
        else:
            cols = [(dn, conn[dn]) for dn, _, _ in DIRS]
        code = np.zeros(len(ys), dtype=np.int64)
        for k, (nm_, arr) in enumerate(cols):
            code = code * 3 + arr.astype(np.int64)
        for cv in np.unique(code):
            m = code == cv
            np_ = dict(props); v = int(cv)
            vals = []
            for k in range(len(cols) - 1, -1, -1):
                vals.append(v % 3); v //= 3
            vals = vals[::-1]
            for (nm_, _), val in zip(cols, vals):
                if is_wall[i] and nm_ != "up":
                    np_[nm_] = lab[val]
                else:
                    np_[nm_] = "true" if val else "false"
            if np_ != props:
                updates.append((ys[m], zs[m], xs[m], pid(name, np_))); n_co += int(m.sum())
    for ys, zs, xs, nid in updates:
        a[ys, zs, xs] = nid
    return n_st, n_co


def _pid(pal, entry):
    for i, (n, p) in enumerate(pal):
        if n == entry[0] and p == entry[1]:
            return i
    pal.append((entry[0], dict(entry[1])))
    return len(pal) - 1


def _shift(a, dy, dz, dx, fill):
    """out[y,z,x] = a[y-dy, z-dz, x-dx]"""
    out = np.full_like(a, fill)
    sy, sz, sx = a.shape
    ys = slice(max(dy, 0), sy + min(dy, 0)); yd = slice(max(-dy, 0), sy + min(-dy, 0))
    zs = slice(max(dz, 0), sz + min(dz, 0)); zd = slice(max(-dz, 0), sz + min(-dz, 0))
    xs = slice(max(dx, 0), sx + min(dx, 0)); xd = slice(max(-dx, 0), sx + min(-dx, 0))
    out[ys, zs, xs] = a[yd, zd, xd]
    return out


def heal(a, pal):
    """Vanilla mechanics a static world file would otherwise break on the first block update:
    * rails / redstone / carpets / plates over thin air, falling blocks (anvil, sand, gravel, concrete powder) over air -> a solid block under them
    * ladders / wall torches / buttons / levers with nothing behind them -> a solid block behind them
    * water / lava sources that touch air at the side or underneath (they would flow out) -> the air cell becomes a wall block
    returns a dict of counts.  (sparse: only the candidate cells are looked at)"""
    P = len(pal)
    names = [n.split(":")[1] for n, p in pal]
    props = [p for n, p in pal]
    sup = _pid(pal, SUPPORT)
    N = len(pal)
    full = np.array([_full(n) for n, p in pal] + [False])
    air = np.array([n in ("air", "cave_air", "void_air") for n in names] + [False] * (N - P) + [True])
    fluid = np.array([n in ("water", "lava") for n in names] + [False] * (N - P + 1))
    names = names + ["x"] * (N - P); props = props + [{}] * (N - P)
    sy, sz, sx = a.shape
    stat = {"floor": 0, "behind": 0, "seal": 0}

    def at(y, z, x):
        ok = (y >= 0) & (y < sy) & (z >= 0) & (z < sz) & (x >= 0) & (x < sx)
        r = np.full(y.shape, N, dtype=np.int64)       # N = "outside" (counts as air-free: never healed)
        r[ok] = a[y[ok], z[ok], x[ok]]
        return r
    needs = np.array([(n in ("redstone_wire", "repeater", "comparator", "rail", "powered_rail", "detector_rail", "activator_rail", "stone_pressure_plate",
                             "light_weighted_pressure_plate", "heavy_weighted_pressure_plate", "anvil", "chipped_anvil", "damaged_anvil", "sand", "red_sand", "gravel", "dragon_egg")
                      or n.endswith(("_carpet", "_pressure_plate", "_concrete_powder"))) for n in names] + [False])
    DIR = {"north": (1, 0), "south": (-1, 0), "east": (0, -1), "west": (0, 1)}      # the cell a thing facing X leans on is the opposite side
    attach_off = {}
    for i in range(N):
        n = names[i]
        if n in ("ladder", "wall_torch", "redstone_wall_torch", "soul_wall_torch") or n.endswith("_button") or n == "lever":
            face = props[i].get("face", "wall")
            if face == "floor": attach_off[i] = (-1, 0, 0)
            elif face == "ceiling": attach_off[i] = (1, 0, 0)
            else:
                dz, dx = DIR.get(props[i].get("facing"), (0, 0)); attach_off[i] = (0, dz, dx)      # cell the thing leans on = pos + this
    att = np.zeros(N + 1, bool); att[list(attach_off)] = True
    cand = needs | att | fluid
    ys, zs, xs = np.nonzero(cand[a])
    ids = a[ys, zs, xs].astype(np.int64)
    # 1. floor support
    m = needs[ids]
    if m.any():
        b = at(ys[m] - 1, zs[m], xs[m])
        bad = air[b]
        for y, z, x in zip(ys[m][bad], zs[m][bad], xs[m][bad]):
            a[y - 1, z, x] = sup; stat["floor"] += 1
    # 2. behind support
    for i, off in attach_off.items():
        mm = ids == i
        if not mm.any():
            continue
        yy, zz, xx = ys[mm], zs[mm], xs[mm]
        b = at(yy + off[0], zz + off[1], xx + off[2])
        bad = air[b]
        for y, z, x in zip(yy[bad], zz[bad], xx[bad]):
            a[y + off[0], z + off[1], x + off[2]] = sup; stat["behind"] += 1
    # 3. fluids
    m = fluid[ids]
    if m.any():
        yy, zz, xx = ys[m], zs[m], xs[m]
        for (dy, dz, dx) in ((-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
            b = at(yy + dy, zz + dz, xx + dx)
            bad = air[b] & (yy > 0) & (yy < sy - 1) & (zz > 0) & (zz < sz - 1) & (xx > 0) & (xx < sx - 1)
            for y, z, x in zip(yy[bad] + dy, zz[bad] + dz, xx[bad] + dx):
                if air[a[y, z, x]]:
                    a[y, z, x] = sup; stat["seal"] += 1
    # buttons / levers leaning on a door or trapdoor (never legal in vanilla): slide them sideways onto the solid frame next to the door
    for i, off in attach_off.items():
        if not (names[i].endswith("_button") or names[i] == "lever") or off[0] != 0:
            continue
        mm = a == i
        if not mm.any():
            continue
        ys, zs, xs = np.nonzero(mm)
        b = at(ys + off[0], zs + off[1], xs + off[2])
        isdoor = np.array([n.endswith(("_door", "_trapdoor")) for n in names] + [False] * 2)
        for y, z, x in zip(ys[isdoor[b]], zs[isdoor[b]], xs[isdoor[b]]):
            for (lz, lx) in ((0, 1), (0, -1)) if off[1] != 0 else ((1, 0), (-1, 0)):
                z2, x2 = z + lz, x + lx
                if 0 <= z2 < sz and 0 <= x2 < sx and air[a[y, z2, x2]] and full[a[y + off[0], z2 + off[1], x2 + off[2]]]:
                    a[y, z2, x2] = a[y, z, x]; a[y, z, x] = int(np.nonzero(air[:N])[0][0]) if air[:N].any() else 0
                    stat["behind"] += 1
                    break
    stat["doors"] = _doors(a, pal)
    return stat


def _doors(a, pal):
    """a door half without its other half pops off as an item: complete the pair (props copied, half flipped)"""
    n = 0
    sy = a.shape[0]
    for i, (name, props) in enumerate(list(pal)):
        if not name.endswith("_door") or props.get("half") not in ("lower", "upper"):
            continue
        ys, zs, xs = np.nonzero(a == i)
        lower = props["half"] == "lower"
        other = dict(props); other["half"] = "upper" if lower else "lower"
        oid = None
        for y, z, x in zip(ys, zs, xs):
            y2 = y + 1 if lower else y - 1
            if 0 <= y2 < sy:
                t = pal[a[y2, z, x]][0]
                if t in ("minecraft:air", "minecraft:cave_air"):
                    if oid is None:
                        oid = _pid(pal, (name, other))
                    a[y2, z, x] = oid; n += 1
    return n
