"""BAT-style retrofits that touch ONLY wall material and air next to existing windows (nothing furnished is bulldozed):

  LAVA PRIVACY WINDOWS.  The facade windows of the wings are one glass layer in front of a solid wall; the wall behind a safe window is opened up into
  glass / lava channel / glass, a switchable lava curtain:
    * the wall layer right behind the glass becomes an empty channel, the layer behind that becomes glass (same colour),
    * the wall block above the channel becomes a DISPENSER (facing down) loaded with one lava bucket,
    * a stone BUTTON is mounted on the inner face of the wall block next to it - pressing it powers the dispenser: the first press places lava at the
      top of the channel (it flows down and fills it), the next press the dispenser (now holding an empty bucket) picks the lava source up again.
    * the data-pack lockdown functions can drop / lift every curtain at once (privacy/lava_all_on, privacy/lava_all_off).
  A window is only used when (auto-detected, no coordinates by hand): it is a clean rectangle <= 3 wide and <= 6 high, the wall around the channel is solid,
  the button cell is empty air, and NOTHING flammable (carpet, wool, planks, bookshelves ...) stands within 3 blocks on the room side.
"""
import re
import numpy as np
from .world import World

WOODS = "oak|spruce|birch|jungle|acacia|dark_oak|mangrove|cherry|pale_oak|bamboo"
FLAMMABLE = re.compile(r"(_wool|_carpet|_banner|_wall_banner|bookshelf|hay_block|leaves|scaffolding|^bamboo|vine|dried_kelp_block|azalea|cobweb|tnt|"
                       r"^(%s)_(planks|log|wood|stairs|slab|fence|fence_gate|door|trapdoor|sign|wall_sign|hanging_sign|wall_hanging_sign|button|pressure_plate|mosaic.*)$|"
                       r"^stripped_(%s)_(log|wood)$|^(white|orange|magenta|light_blue|yellow|lime|pink|gray|light_gray|cyan|purple|blue|brown|green|red|black)_bed$|"
                       r"^(moss_carpet|moss_block|pale_moss.*|grass_block_never)$|painting|item_frame|armor_stand|candle)" % (WOODS, WOODS))


def flammable(n):
    n = n.split(":")[1]
    return bool(FLAMMABLE.search(n))


def is_glass(n):
    n = n.split(":")[1]
    return n.endswith("glass") and "pane" not in n


def find_windows(names, origin, centre):
    """names (y,z,x) of block names; origin = world (x, y, z) of names[0,0,0]; centre = world (x, z) of the building (the room side of a window is the side facing it).
    returns [dict(axis, u_mid, v0, v1, y0, y1, dir, ...)] in WORLD coordinates"""
    Y, Z, X = names.shape
    ox, oy, oz = origin
    gl = np.vectorize(is_glass)(names) if names.size < 3e6 else None
    if gl is None:
        uniq = {n: is_glass(n) for n in np.unique(names)}
        gl = np.vectorize(uniq.get)(names)
    air = np.isin(names, ["minecraft:air", "minecraft:cave_air", "minecraft:light"])
    flam = np.zeros(names.shape, bool)
    for n in np.unique(names):
        if flammable(n):
            flam |= (names == n)
    solid_ok = ~air & ~gl & ~flam
    out = []
    for axis in ("x", "z"):
        G = gl if axis == "x" else np.swapaxes(gl, 1, 2)            # depth axis last
        A = air if axis == "x" else np.swapaxes(air, 1, 2)
        S = solid_ok if axis == "x" else np.swapaxes(solid_ok, 1, 2)
        F = flam if axis == "x" else np.swapaxes(flam, 1, 2)
        N = names if axis == "x" else np.swapaxes(names, 1, 2)
        Yd, Vd, Ud = G.shape
        run = np.zeros(G.shape, bool)                               # a one-layer glass facade: glass with no glass in front / behind
        run[:, :, 1:Ud - 1] = G[:, :, 1:Ud - 1] & ~G[:, :, 0:Ud - 2] & ~G[:, :, 2:Ud]
        for u0 in np.nonzero(run.any(axis=(0, 1)))[0]:
            comp = set(zip(*[c.tolist() for c in np.nonzero(run[:, :, u0])]))
            while comp:
                y, v = next(iter(comp))
                v0 = v
                while (y, v0 - 1) in comp: v0 -= 1
                v1 = v
                while (y, v1 + 1) in comp: v1 += 1
                y0 = y
                while all((y0 - 1, vv) in comp for vv in range(v0, v1 + 1)): y0 -= 1
                y1 = y
                while all((y1 + 1, vv) in comp for vv in range(v0, v1 + 1)): y1 += 1
                cells = {(yy, vv) for yy in range(y0, y1 + 1) for vv in range(v0, v1 + 1)}
                full = cells <= comp
                comp -= cells
                if not full or (v1 - v0 + 1) > 3 or (y1 - y0 + 1) > 6:
                    continue
                cu = (centre[0] - ox) if axis == "x" else (centre[1] - oz)     # the room side is the side facing the building centre
                d = 1 if cu > u0 else -1
                u_mid, u_in, u_btn = u0 + d, u0 + 2 * d, u0 + 3 * d
                yt = y1 + 1
                if yt + 2 >= Yd or y0 - 1 < 0 or not (0 <= u_btn < Ud) or v0 - 1 < 0 or v1 + 1 >= Vd:
                    continue
                vc = (v0 + v1) // 2
                rng = range(v0, v1 + 1)
                ok = all(S[yy, vv, u_mid] and S[yy, vv, u_in] and A[yy, vv, u_btn] for yy in range(y0, y1 + 1) for vv in rng)   # wall behind = solid, room behind that = air
                ok = ok and S[yt, vc, u_mid] and S[yt, vc, u_in] and A[yt, vc, u_btn]
                ok = ok and all(S[y0 - 1, vv, u_mid] and S[y0 - 1, vv, u_in] for vv in rng)
                ok = ok and all(S[yy, v0 - 1, u_mid] and S[yy, v1 + 1, u_mid] and S[yy, v0 - 1, u_in] and S[yy, v1 + 1, u_in] for yy in range(y0, y1 + 1))
                ok = ok and all(S[yt, vv, u_mid] for vv in rng)
                if not ok:
                    continue
                ua, ub = sorted((u_btn, u_btn + 3 * d))
                ua, ub = max(ua, 0), min(ub, Ud - 1)
                if F[max(y0 - 2, 0):min(yt + 5, Yd), max(v0 - 3, 0):min(v1 + 4, Vd), ua:ub + 1].any():
                    continue                                               # something flammable within 3 blocks on the room side
                def W(u, v, y):
                    return tuple(int(t) for t in ((ox + u, oy + y, oz + v) if axis == "x" else (ox + v, oy + y, oz + u)))
                w = dict(axis=axis, d=d, u_mid=int(u_mid), u_in=int(u_in), u_btn=int(u_btn), v0=int(v0), v1=int(v1), vc=int(vc), y0=int(y0), y1=int(y1), yt=int(yt))
                w["disp"] = W(u_mid, vc, yt)
                w["btn"] = W(u_btn, vc, yt)
                w["facing"] = ("east" if d > 0 else "west") if axis == "x" else ("south" if d > 0 else "north")
                w["channel"] = [W(u_mid, vv, yy) for yy in range(y0, y1 + 1) for vv in rng]
                w["inner"] = [W(u_in, vv, yy) for yy in range(y0, y1 + 1) for vv in rng]
                w["glass"] = str(N[y0, v0, u0])
                w["wall_block"] = W(u_in, vc, yt)
                out.append(w)
    return out


def spread(wins, n):
    """pick at most n windows spread over the building (sorted by floor, then around the perimeter)"""
    if len(wins) <= n:
        return wins
    wins = sorted(wins, key=lambda w: (w["disp"][1], w["disp"][0], w["disp"][2]))
    idx = np.linspace(0, len(wins) - 1, n).round().astype(int)
    return [wins[i] for i in sorted(set(idx.tolist()))]


def apply(arr, pal, tiles, box, wins, HQ=8192):
    """returns (World region, HQ-local position, tile list) - a copy of the HQ blocks inside box (x0,x1,y0,y1,z0,z1 world) with the windows converted"""
    x0, x1, y0, y1, z0, z1 = box
    ly = lambda y: y + 64
    sub = arr[ly(y0):ly(y1) + 1, z0 - HQ:z1 - HQ + 1, x0 - HQ:x1 - HQ + 1]
    W = World(x1 - x0 + 1, y1 - y0 + 1, z1 - z0 + 1)
    remap = np.zeros(len(pal), np.uint16)
    from .build_skyfleet import _st
    for i, (n, p) in enumerate(pal):
        remap[i] = 0 if n == "minecraft:air" else W.B(_st(n, p))
    W.a[:] = remap[sub]
    for t in tiles:
        wy = t["y"] - 64
        if y0 <= wy <= y1 and x0 <= t["x"] + HQ <= x1 and z0 <= t["z"] + HQ <= z1:
            d = dict(t); d["x"] = t["x"] + HQ - x0; d["y"] = wy - y0; d["z"] = t["z"] + HQ - z0
            W.tile(d["x"], d["y"], d["z"], d)
    from .nbt import Byte
    for w in wins:
        for (x, y, z) in w["channel"]:
            W.set(x - x0, y - y0, z - z0, "minecraft:air")
        for (x, y, z) in w["inner"]:
            W.set(x - x0, y - y0, z - z0, w["glass"])
        x, y, z = w["disp"]
        W.set(x - x0, y - y0, z - z0, "minecraft:dispenser[facing=down,triggered=false]")
        W.tile(x - x0, y - y0, z - z0, dict(id="minecraft:dispenser", Items=[dict(Slot=Byte(0), id="minecraft:lava_bucket", count=1)]))
        x, y, z = w["btn"]
        W.set(x - x0, y - y0, z - z0, "minecraft:polished_blackstone_button[face=wall,facing=%s,powered=false]" % w["facing"])
    return W, (x0 - HQ, ly(y0), z0 - HQ)


def kiosk_site(top, gt_local, bx, target, HQ=8192):
    """a clear 5x6 lawn patch next to the building box (or near target when bx is None) closest to target; returns HQ-world (x, z) of the post pillar"""
    clear = (top <= gt_local)
    S = np.pad((~clear).astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))

    def ok(x, z):                                           # HQ-local pillar position; box x-2..x+2, z-2..z+3
        x0, x1, z0, z1 = x - 2, x + 2, z - 2, z + 3
        if x0 < 0 or z0 < 0 or x1 >= top.shape[1] or z1 >= top.shape[0]:
            return False
        return S[z1 + 1, x1 + 1] - S[z0, x1 + 1] - S[z1 + 1, x0] + S[z0, x0] == 0
    best = None
    for z in range(8, top.shape[0] - 8):
        for x in range(8, top.shape[1] - 8):
            if bx is not None:
                gx, gz = x + HQ, z + HQ
                dx = max(bx[0] - gx, 0, gx - bx[1]); dz = max(bx[2] - gz, 0, gz - bx[3])
                if max(dx, dz) < 3 or max(dx, dz) > 10:        # 3..10 blocks outside the building
                    continue
            d = (x + HQ - target[0]) ** 2 + (z + HQ - target[1]) ** 2
            if (best is None or d < best[0]) and ok(x, z):
                best = (d, x + HQ, z + HQ)
    assert best, "no kiosk site"
    return best[1], best[2]


def post_region(arr, pal, tiles, px, pz, code, label, HQ=8192):
    """BAT mail post: repeating command block under a dispenser (the mailbox), a lit pillar and a sign.  A copy of the HQ blocks in its 5x6x5 box + the post."""
    from .build_skyfleet import _st
    from . import build_common as C
    x0, x1, z0, z1, y0, y1 = px - 2, px + 2, pz - 2, pz + 3, 76, 80
    ly = lambda y: y + 64
    sub = arr[ly(y0):ly(y1) + 1, z0 - HQ:z1 - HQ + 1, x0 - HQ:x1 - HQ + 1]
    W = World(x1 - x0 + 1, y1 - y0 + 1, z1 - z0 + 1)
    remap = np.zeros(len(pal), np.uint16)
    for i, (n, p) in enumerate(pal):
        remap[i] = 0 if n == "minecraft:air" else W.B(_st(n, p))
    W.a[:] = remap[sub]
    for t in tiles:
        wy = t["y"] - 64
        if y0 <= wy <= y1 and x0 <= t["x"] + HQ <= x1 and z0 <= t["z"] + HQ <= z1:
            d = dict(t); d["x"] = t["x"] + HQ - x0; d["y"] = wy - y0; d["z"] = t["z"] + HQ - z0
            W.tile(d["x"], d["y"], d["z"], d)
    cx, cz = px - x0, pz - z0
    C.cmdblock(W, cx, 0, cz, "function riftbrek:mail/post_%s" % code.lower(), "repeating")
    W.set(cx, 1, cz, "minecraft:dispenser[facing=south,triggered=false]"); W.tile(cx, 1, cz, dict(id="minecraft:dispenser", Items=[]))
    W.set(cx, 2, cz, "minecraft:polished_blackstone_bricks"); W.set(cx, 3, cz, "minecraft:sea_lantern")
    C.sign(W, cx, 2, cz + 1, ["MAIL POST", label, "book title =", "destination code"], wall="south", wood="warped", color="light_blue")
    return W, (x0 - HQ, ly(y0), z0 - HQ), dict(code=code, label=label, disp=[px, 77, pz], cb=[px, 76, pz])
