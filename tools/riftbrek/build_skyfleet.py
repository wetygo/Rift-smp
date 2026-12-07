"""SKY FLEET: 8 Airlander-10 docks (4 cargo + 4 warship); each has a mooring tower with a working dual bubble-column elevator
(soul sand = UP, magma = DOWN, open warped fence-gate landings at ground, the Y180 bolt-line level and the dock deck), a glass gangway to the ship,
and (cargo) a hopper chute from the deck down to the ground.

Nothing is placed into furnished space: every dock is TWO extra regions of the master -
  * a tower region over a clear lawn pad (auto-detected on the real HQ blocks), and
  * an air-space region (y >= 234) holding the gangway and the ship, only where the HQ is empty at that height.
World frame: ground top = world y 76 (a player stands at 77); local y = world y + 64; HQ-local x / z = world - 8192.
Tower faces EAST: d = x - (tx-2) is the depth (0 back wall .. 4 front), l = z - (tz-2) the lateral index (0..4).
  d=2: l=1 UP shaft (soul sand), l=3 DOWN shaft (magma).  Landings are open on d=3..4, l=1..3 at world y 77 / 181 / 237.
"""
import json, os
import numpy as np
from .world import World
from . import build_common as C

HERE = os.path.dirname(os.path.abspath(__file__))
GROUND = 76
LAND_G, LAND_B = 77, 181                     # standing y of the ground landing and of the bolt-line deck (y180) landing
YLO = 76
HQ = 8192
DECK_WARSHIP = 236                           # warships ride over the HQ interior (nothing built higher than y 229 under them)
DECK_CARGO = 251                             # cargo ships hang over the Mega Building: roof deck y237, parapet y239 -> hull bottom y250 = 10 clear


class Lv:
    """vertical levels of one dock; the hull voxel y=0 sits at world deck-2 (gondola floor = deck floor)"""
    def __init__(self, deck):
        self.deck = deck; self.land = deck + 1; self.water_top = deck + 2; self.top = deck + 4
        self.yhi = deck + 7; self.hull_y0 = deck - 2; self.hy0 = deck - 2; self.hy1 = deck - 2 + 36

FRAME = "minecraft:polished_deepslate"
TRIM = "minecraft:purple_concrete"
GLASS = "minecraft:tinted_glass"
LAMP = "minecraft:sea_lantern"
TILE = "minecraft:deepslate_tiles"
AIR = "minecraft:air"
WATER = "minecraft:water[level=0]"
GATE = "minecraft:warped_fence_gate[facing=east,open=true,powered=false,in_wall=false]"

CARGO_NAMES = ["CARGO-1 HAULER", "CARGO-2 HAULER", "CARGO-3 HAULER", "CARGO-4 HAULER"]
WAR_NAMES = ["WARSHIP-1 LANCE", "WARSHIP-2 BASTION", "WARSHIP-3 TALON", "WARSHIP-4 AEGIS"]

_HULL = None


def hull():
    """the supplied Airlander 10, made exactly left/right symmetric: where the two halves differ (gondola furniture, a few stairs) the west half is mirrored onto
    the east half.  The black lettering already exists on both sides (rotated copy) and is left alone."""
    global _HULL
    if _HULL is None:
        a = np.load(os.path.join(HERE, "airlander_vox.npz"))["arr"].copy()
        pal = [(n, dict(p)) for n, p in json.load(open(os.path.join(HERE, "airlander_pal.json")))]
        names = [n.split(":")[1] for n, p in pal]
        idx = {}
        for i, (n, p) in enumerate(pal):
            idx[(n, tuple(sorted(p.items())))] = i
        def pid(n, p):
            k = (n, tuple(sorted(p.items())))
            if k not in idx:
                pal.append((n, dict(p))); idx[k] = len(pal) - 1
            return idx[k]
        letters = {"black_concrete", "white_concrete"}
        for y, z, x in zip(*np.nonzero(a[:, :, :32])):
            if x == 31:
                continue
            west, east = a[y, z, x], a[y, z, 62 - x]
            nw, ne = names[west], names[east]
            if west == 0 and east == 0:
                continue
            mw = mirror_props(pal[west][0], pal[west][1]) if west else None
            if nw in letters and ne in letters:
                continue
            if west == 0 or pal[east] != (pal[west][0], mw):
                a[y, z, 62 - x] = pid(pal[west][0], mw)
        for y, z, x in zip(*np.nonzero(a[:, :, 32:])):                      # cells that exist only on the east side
            x += 32
            if a[y, z, 62 - x] == 0 and not (names[a[y, z, x]] in letters):
                a[y, z, x] = 0
        _HULL = (a, pal)
    return _HULL


# ------------------------------------------------------------------------------------------------------------------------------------
# east/west mirror of a region (the docks are laid out symmetrically about the HQ centre line, x HQ-local 383.5)
# ------------------------------------------------------------------------------------------------------------------------------------
_SWAP = {"east": "west", "west": "east"}
_SHAPE = {"inner_left": "inner_right", "inner_right": "inner_left", "outer_left": "outer_right", "outer_right": "outer_left"}
_LR = {"left": "right", "right": "left"}


def mirror_props(name, pr):
    q = dict(pr)
    for k in ("facing",):
        if k in q and q[k] in _SWAP:
            q[k] = _SWAP[q[k]]
    if "rotation" in q:
        q["rotation"] = str((16 - int(q["rotation"])) % 16)
    if "shape" in q and q["shape"] in _SHAPE:
        q["shape"] = _SHAPE[q["shape"]]
    if "hinge" in q:
        q["hinge"] = _LR[q["hinge"]]
    if "type" in q and q["type"] in _LR and name.endswith("chest"):
        q["type"] = _LR[q["type"]]
    if "east" in q and "west" in q:
        q["east"], q["west"] = q["west"], q["east"]
    if q.get("face") == "wall" and "facing" in pr:
        pass
    return q


def mirror_world(W):
    """left-right mirror (x -> sx-1-x) with block-state properties and block entities mirrored too"""
    M = World(W.sx, W.sy, W.sz)
    remap = np.zeros(len(W.palette), np.uint16)
    for i, (n, pr) in enumerate(W.palette):
        remap[i] = 0 if n == "minecraft:air" else M.B(_st(n, mirror_props(n, pr)))
    M.a[:] = remap[W.a[:, :, ::-1]]
    for t in W.tiles:
        t2 = dict(t); t2["x"] = W.sx - 1 - t["x"]
        M.tile(t2["x"], t2["y"], t2["z"], {k: v for k, v in t2.items() if k not in ("x", "y", "z")})
    return M


# ------------------------------------------------------------------------------------------------------------------------------------
# site detection on the HQ blocks
# ------------------------------------------------------------------------------------------------------------------------------------
def column_tops(arr, air_ids):
    """arr (y,z,x) of palette ids -> highest non-air local y per column (-1 if none)"""
    solid = ~np.isin(arr, list(air_ids))
    top = solid.shape[0] - 1 - np.argmax(solid[::-1], axis=0)
    return np.where(solid.any(axis=0), top, -1)


def detect_sites(top, gt_local):
    """Symmetric layout about the HQ centre line (HQ-local x 383.5): 2 cargo + 2 warship docks are auto-detected on the EAST side, and each is mirrored to the
    WEST side (cargo ships hang over the Mega Building roof / the west ward, warships over the HQ).  A pad = 13x13 columns whose highest block is the ground layer;
    the ship footprint (55 x 92) must have nothing higher than the limit under it (cargo: Y 239, warship: Y 229; spire included) - on BOTH sides."""
    clear = (top <= gt_local)
    S = np.pad((~clear).astype(np.int32).cumsum(0).cumsum(1), ((1, 0), (1, 0)))
    n = top.shape[0]

    def box_clear(x0, x1, z0, z1):
        if x0 < 0 or z0 < 0 or x1 > n - 1 or z1 > n - 1:
            return False
        return S[z1 + 1, x1 + 1] - S[z0, x1 + 1] - S[z1 + 1, x0] + S[z0, x0] == 0

    def hull_ok(x0, x1, z0, z1, limit):                        # inclusive HQ-local footprint; the part outside the canvas (x < 0 / x > n-1) is checked by the caller's knowledge of the wards
        if z0 < 0 or z1 > n - 1:
            return False
        xa, xb = max(x0, 0), min(x1, n - 1)
        return bool((top[z0:z1 + 1, xa:xb + 1] <= limit).all()) if xa <= xb else True

    sites, used = [], []
    C = n - 1                                                   # mirror: x -> 767 - x

    def pick(role, name_e, name_w, tx_t, tz_t, xr, zr):
        best = None
        lim = gt_local + ((239 if role == "cargo" else 229) - GROUND)
        for tz in range(max(zr[0], 8), zr[1] + 1, 2):
            for tx in range(xr[0], xr[1] + 1, 2):
                txm = C - tx
                if not (box_clear(tx - 6, tx + 12, tz - 7, tz + 6) and box_clear(txm - 12, txm + 6, tz - 7, tz + 6)):
                    continue
                he = (tx + 10, tx + 64, tz - 65, tz + 26)
                hw = (C - he[1], C - he[0], he[2], he[3])
                if he[1] > n - 1 or hw[0] < 0 or not (hull_ok(*he, lim) and hull_ok(*hw, lim)):
                    continue
                if any(not (b[1] + 4 < u[0] or b[0] - 4 > u[1] or b[3] + 4 < u[2] or b[2] - 4 > u[3]) for b in (he, hw) for u in used):
                    continue
                d = (tx - tx_t) ** 2 + (tz - tz_t) ** 2
                if best is None or d < best[0]:
                    best = (d, tx, tz, he, hw)
        assert best, "no symmetric pad for " + name_e
        _, tx, tz, he, hw = best
        used.extend([he, hw])
        sites.append(dict(role=role, name=name_e, tx=int(tx), tz=int(tz), dir=1, hx0=int(tx + 6), hz0=int(tz - 65)))
        sites.append(dict(role=role, name=name_w, tx=int(C - tx), tz=int(tz), dir=-1, hx0=int(C - tx - 6), hz0=int(tz - 65)))

    pick("cargo", CARGO_NAMES[0], CARGO_NAMES[2], 8885 - HQ, 8300 - HQ, (8780 - HQ, 8885 - HQ), (8260 - HQ, 8340 - HQ))
    pick("cargo", CARGO_NAMES[1], CARGO_NAMES[3], 8885 - HQ, 8560 - HQ, (8780 - HQ, 8885 - HQ), (8500 - HQ, 8640 - HQ))
    pick("warship", WAR_NAMES[0], WAR_NAMES[2], 8660 - HQ, 8430 - HQ, (8600 - HQ, 8770 - HQ), (8330 - HQ, 8520 - HQ))
    pick("warship", WAR_NAMES[1], WAR_NAMES[3], 8660 - HQ, 8720 - HQ, (8600 - HQ, 8770 - HQ), (8620 - HQ, 8840 - HQ))
    order = {"CARGO-1": 0, "CARGO-2": 1, "CARGO-3": 2, "CARGO-4": 3, "WARSHIP-1": 4, "WARSHIP-2": 5, "WARSHIP-3": 6, "WARSHIP-4": 7}
    sites.sort(key=lambda t: order[t["name"].split()[0]])
    return sites


# ------------------------------------------------------------------------------------------------------------------------------------
# tower region:  local x 0..10 = world tx-2..tx+8,  local z 0..5 = world tz-3..tz+2 (z0 = chute lane),  local y 0 = world 76
# ------------------------------------------------------------------------------------------------------------------------------------
TZ0 = 1                         # tower l=0 -> local z 1


def build_tower(role, name, beam, lv, ground, post=None):
    LAND_D, DECK_Y, WATER_TOP, TOP_Y = lv.land, lv.deck, lv.water_top, lv.top
    W = World(11, lv.yhi - YLO + 1, 6)
    wy = lambda y: y - YLO
    zz = lambda l: l + TZ0
    for xx in range(11):                                                         # ground layer (world 76): keep whatever the HQ has there
        for zz_ in range(6):
            W.set(xx, 0, zz_, ground(xx, zz_))
    W.fill(0, 0, TZ0, 4, 0, TZ0 + 4, TILE)                                      # tower floor
    for y in range(YLO + 1, TOP_Y + 1):
        ly = wy(y)
        for d in range(5):
            for l in range(5):
                if d in (0, 4) and l in (0, 4):
                    b = TRIM if y % 8 == 0 else FRAME
                elif d == 0 or l in (0, 4):
                    b = LAMP if y % 12 == 0 else GLASS
                elif d == 1:
                    b = FRAME if l == 2 else (LAMP if y % 12 == 6 else GLASS)
                elif d == 2:
                    b = FRAME if l == 2 else WATER
                elif d == 3:
                    b = FRAME if l in (1, 3) else (AIR if l == 2 else GLASS)
                else:
                    b = GLASS
                W.set(d, ly, zz(l), b)
    for yl in (LAND_G, LAND_B, LAND_D):                                         # landings: floor, 2-high walkway, and per shaft  water | gate | gate  (x2 high)
        for d in (3, 4):
            for l in (1, 2, 3):
                W.set(d, wy(yl - 1), zz(l), TILE)
                W.set(d, wy(yl), zz(l), AIR); W.set(d, wy(yl + 1), zz(l), AIR)
        for l in (1, 3):
            for d in (3, 4):
                for dy in (0, 1):
                    W.set(d, wy(yl + dy), zz(l), GATE)
        for l in (0, 4):
            W.set(4, wy(yl), zz(l), FRAME); W.set(4, wy(yl + 1), zz(l), FRAME)
        for d in (3, 4):                                                        # a solid block above the entrance (lintel)
            for l in (1, 2, 3):
                W.set(d, wy(yl + 2), zz(l), TRIM if d == 4 else FRAME)
    # shafts
    W.set(2, wy(GROUND), zz(1), "minecraft:soul_sand"); W.set(2, wy(GROUND), zz(3), "minecraft:magma_block")
    # a bubble column only forms from a scheduled tick (soul sand / magma notice the water above them); a freshly exported chunk has none, so the
    # column blocks themselves are saved: drag=false pushes UP, drag=true drags DOWN
    for y in range(LAND_G, WATER_TOP + 1):
        W.set(2, wy(y), zz(1), "minecraft:bubble_column[drag=false]"); W.set(2, wy(y), zz(3), "minecraft:bubble_column[drag=true]")
    for y in range(WATER_TOP + 1, TOP_Y):
        W.set(2, wy(y), zz(1), AIR); W.set(2, wy(y), zz(3), AIR)
    # cap, beacon marker (the beam takes the colour of the glass on top)
    W.fill(0, wy(TOP_Y), TZ0, 4, wy(TOP_Y), TZ0 + 4, TILE)
    W.fill(1, wy(TOP_Y), zz(1), 3, wy(TOP_Y), zz(3), "minecraft:iron_block")
    W.set(2, wy(TOP_Y + 1), zz(2), "minecraft:beacon")
    W.set(2, wy(TOP_Y + 2), zz(2), "minecraft:%s_stained_glass" % beam)
    # ground apron in front of the entrance
    W.fill(5, 0, zz(1), 7, 0, zz(3), TILE); W.set(7, 0, zz(2), LAMP)
    # bolt-line level: enclosed balcony 4 long
    for dx in range(5, 9):
        for l in (1, 2, 3):
            W.set(dx, wy(LAND_B - 1), zz(l), TILE); W.set(dx, wy(LAND_B + 2), zz(l), GLASS)
        for l in (0, 4):
            for y in (LAND_B, LAND_B + 1):
                W.set(dx, wy(y), zz(l), GLASS)
            W.set(dx, wy(LAND_B - 1), zz(l), FRAME)
    for l in range(5):
        for y in (LAND_B, LAND_B + 1):
            W.set(9, wy(y), zz(l), GLASS)
    # deck apron toward the gangway: floor y236, glass sides y237-238, roof y239 (same section as the gangway)
    for dx in range(5, 11):
        for l in (1, 2, 3):
            W.set(dx, wy(DECK_Y), zz(l), TILE); W.set(dx, wy(DECK_Y + 3), zz(l), GLASS)
            W.set(dx, wy(DECK_Y + 1), zz(l), AIR); W.set(dx, wy(DECK_Y + 2), zz(l), AIR)
        for l in (0, 4):
            W.set(dx, wy(DECK_Y), zz(l), FRAME); W.set(dx, wy(DECK_Y + 3), zz(l), FRAME)
            W.set(dx, wy(DECK_Y + 1), zz(l), GLASS); W.set(dx, wy(DECK_Y + 2), zz(l), GLASS)
        if dx % 4 == 1:
            W.set(dx, wy(DECK_Y + 3), zz(2), LAMP)
    # signs on the front: ground and deck
    for y in (LAND_G + 1, LAND_D):
        C.sign(W, 5, wy(y), zz(0), ["SKY DOCK", name, "bubble elevator", "UP: right shaft"], wall="east", wood="warped", color="light_blue")
    if post:                                                                   # BAT mail post on the ground apron (data-pack router, see mail/post_<code>)
        px, pz = 7, zz(3)
        C.cmdblock(W, px, 0, pz, "function riftbrek:mail/post_%s" % post.lower(), "repeating")
        W.set(px, 1, pz, "minecraft:dispenser[facing=south,triggered=false]"); W.tile(px, 1, pz, dict(id="minecraft:dispenser", Items=[]))
        W.set(px, 2, pz, "minecraft:polished_blackstone_bricks"); W.set(px, 3, pz, LAMP)
        C.sign(W, px, 2, pz + 1, ["MAIL POST", post, "book title =", "destination code"], wall="south", wood="warped", color="light_blue")
    # cargo chute lane (local z 0 = world tz-3): hopper column from the deck to the ground, loaded from a barrel in the deck apron wall
    if role == "cargo":
        cx = 6
        W.set(cx, wy(LAND_D), zz(0), "minecraft:barrel[facing=up,open=false]")       # CARGO IN barrel in the wall (reachable from the apron)
        W.tile(cx, wy(LAND_D), zz(0), dict(id="minecraft:barrel", Items=[]))
        W.set(cx, wy(DECK_Y), zz(0), "minecraft:hopper[facing=north,enabled=true]")  # barrel above -> hopper -> chute lane
        W.tile(cx, wy(DECK_Y), zz(0), dict(id="minecraft:hopper", Items=[]))
        for y in range(DECK_Y, GROUND - 1, -1):
            W.set(cx, wy(y), 0, "minecraft:hopper[facing=down,enabled=true]")
            W.tile(cx, wy(y), 0, dict(id="minecraft:hopper", Items=[]))
    ensure_block_entities(W)
    return W


# ------------------------------------------------------------------------------------------------------------------------------------
# ship region.  local x 0 = world tx+9, local y 0 = world 234, local z 0 = hz0.  hull voxel x -> local x-3 (hx0 = tx+6)
# ------------------------------------------------------------------------------------------------------------------------------------
def livery(short, props, y, z):
    """brand livery: purple upper hull, black belly, light-blue bands every 16 blocks along the ship, light-blue gondola (the original lettering stays black)"""
    if short == "white_concrete":
        if z % 16 in (0, 1):
            return "light_blue_concrete"
        return "purple_concrete" if y >= 12 else "black_concrete"
    if short == "smooth_quartz":
        return "light_blue_concrete"
    if short in ("smooth_quartz_slab", "smooth_quartz_stairs"):
        return short.replace("smooth_quartz", "purpur")
    return short


SKIP = set()                         # nothing of the original ship is dropped any more (banners, the WC sign, the cabin furniture, the empty command blocks all stay)
BOX0 = (-28, -14, -88)               # world coordinates of hull voxel (x 0, y 0, z 0) in the supplied Airlander 10 world save


def _st(n, p):
    return n if not p else n + "[" + ",".join("%s=%s" % kv for kv in sorted(p.items())) + "]"


def build_ship(role, name, lv):
    """the dock end of a flying ship: the glass gangway from the tower ends in a lit bay with a viewing window; the ship itself is a moving display-entity
    model (data pack, fleet/*) that parks exactly where the old static hull stood and shuttles back and forth from there"""
    W = World(56, lv.hy1 - lv.hy0 + 1, 95)
    zc = 65
    for lx in range(0, 15):
        for z in range(zc - 2, zc + 3):
            if abs(z - zc) <= 1:
                W.set(lx, 2, z, TILE); W.set(lx, 3, z, AIR); W.set(lx, 4, z, AIR); W.set(lx, 5, z, GLASS)
            else:
                W.set(lx, 2, z, FRAME); W.set(lx, 3, z, GLASS); W.set(lx, 4, z, GLASS); W.set(lx, 5, z, FRAME)
        if lx % 4 == 1:
            W.set(lx, 5, zc, LAMP)
    for z in range(zc - 2, zc + 3):                                              # end of the gangway: a glass wall (the ship is NOT solid - it is a flying model)
        for y in (2, 3, 4, 5):
            W.set(15, y, z, GLASS if y > 2 else FRAME)
    W.set(15, 3, zc, LAMP)
    W.set(14, 5, zc, LAMP)
    ensure_block_entities(W)
    return W


def build_ship_static(role, name, lv):
    a, pal = hull()
    sy, sz, sx = a.shape
    W = World(56, lv.hy1 - lv.hy0 + 1, 95)
    LX = lambda i: i - 3
    zc = 65
    cargo = role == "cargo"
    for y, z, x in zip(*np.nonzero(a)):
        n, p = pal[a[y, z, x]]
        if n in SKIP:
            continue
        short = n.split(":")[1]
        n = "minecraft:" + livery(short, p, int(y), int(z))                    # brand colours: purple / light blue / black (same shapes, only the block colours)
        W.set(LX(x), y, z, _st(n, p))
    # --- block entities for every block that needs one, taken from the FINAL blocks (the hull was made symmetric, so the original coordinates no longer apply)
    for i_, (nm_, pr_) in enumerate(W.palette):
        sh_ = nm_.split(":")[1]
        for (y_, z_, x_) in zip(*np.nonzero(W.a == i_)):
            x_, y_, z_ = int(x_), int(y_), int(z_)
            if sh_.endswith("_wall_sign") or sh_.endswith("_sign"):
                W.tile(x_, y_, z_, dict(id="minecraft:sign", is_waxed=C.Byte(1), front_text=dict(has_glowing_text=C.Byte(1), color="blue", messages=["", "WC", "", ""]),
                                        back_text=dict(has_glowing_text=C.Byte(0), color="black", messages=["", "", "", ""])))
            elif sh_.endswith("banner"):
                W.tile(x_, y_, z_, dict(id="minecraft:banner", patterns=[]))
            elif sh_.endswith("command_block"):
                W.tile(x_, y_, z_, dict(id="minecraft:command_block", Command="", auto=C.Byte(0), TrackOutput=C.Byte(1), powered=C.Byte(0), conditionMet=C.Byte(0),
                                        SuccessCount=0, LastOutput="", UpdateLastExecution=C.Byte(1), LastExecution=C.Long(0)))
            elif sh_ in ("furnace", "shulker_box") or sh_.endswith("_shulker_box"):
                W.tile(x_, y_, z_, dict(id="minecraft:shulker_box" if "shulker" in sh_ else "minecraft:furnace", Items=[]))
    # --- gangway: local x 0..13 (world tx+9..tx+22), floor y2 (=236), clear 2, glass walls z 63/67, roof y5
    for lx in range(0, 15):
        for z in range(zc - 2, zc + 3):
            if abs(z - zc) <= 1:
                W.set(lx, 2, z, TILE); W.set(lx, 3, z, AIR); W.set(lx, 4, z, AIR); W.set(lx, 5, z, GLASS)
            else:
                W.set(lx, 2, z, FRAME); W.set(lx, 3, z, GLASS); W.set(lx, 4, z, GLASS); W.set(lx, 5, z, FRAME)
        if lx % 4 == 1:
            W.set(lx, 5, zc, LAMP)
    # --- boarding tunnel through the hull belly to the gondola door: hull x 17..28 -> local 14..25, door in the gondola glass at hull x 29 -> local 26
    for lx in range(14, 26):
        for z in range(zc - 2, zc + 3):
            if abs(z - zc) <= 1:
                W.set(lx, 2, z, TILE); W.set(lx, 3, z, AIR); W.set(lx, 4, z, AIR)
                if W.get(lx, 5, z) == AIR:
                    W.set(lx, 5, z, GLASS)
            else:
                W.set(lx, 2, z, FRAME)
                for y in (3, 4):
                    W.set(lx, y, z, GLASS)
                W.set(lx, 5, z, GLASS if W.get(lx, 5, z) == AIR else W.get(lx, 5, z))
    W.set(26, 3, zc, AIR); W.set(26, 4, zc, AIR)
    # --- role extras
    if cargo:
        for (cx, cz) in ((26, 36), (26, 52), (36, 36), (36, 52)):               # freight pods under the keel flanks
            for dx in range(3):
                for dz in range(3):
                    for dy in range(1, 4):
                        lx, z = LX(cx + dx), cz + dz
                        if W.get(lx, dy, z) == AIR:
                            W.set(lx, dy, z, "minecraft:black_concrete" if dy < 3 else "minecraft:barrel[facing=up,open=false]")
        solid = (W.a != 0)
        for zrow in (12, 78):                                                    # amber nav lights hugging both flanks + yellow marker rails
            for yrow in (9, 20):
                xs = np.nonzero(solid[yrow, zrow, :])[0]
                if len(xs):
                    for x in (int(xs.min()) - 1, int(xs.max()) + 1):
                        if 0 <= x < W.sx and W.a[yrow, zrow, x] == 0:
                            W.set(x, yrow, zrow, "minecraft:sea_lantern")
        for z in range(10, 84, 8):
            for yrow in (9,):
                xs = np.nonzero(solid[yrow, z, :])[0]
                if len(xs):
                    for x in (int(xs.min()) - 1, int(xs.max()) + 1):
                        if 0 <= x < W.sx and W.a[yrow, z, x] == 0:
                            W.set(x, yrow, z, "minecraft:light_blue_stained_glass")
    else:
        solid = (W.a != 0)
        for yrow in (10, 17):                                                    # dark-prismarine + obsidian armour belts hugging the envelope (added, nothing replaced)
            for z in range(10, 86):
                xs = np.nonzero(solid[yrow, z, :])[0]
                if len(xs):
                    for x in (int(xs.min()) - 1, int(xs.max()) + 1):
                        if 0 <= x < W.sx and W.a[yrow, z, x] == 0:
                            W.set(x, yrow, z, "minecraft:crying_obsidian" if z % 2 else "minecraft:obsidian")
        # broadsides: dispenser rows on both flanks of the envelope, TNT + fire charges, a button on top of each
        solid = (W.a != 0)
        for yrow in (12, 15):
            for z in range(14, 80, 6):
                xs = np.nonzero(solid[yrow, z, :])[0]
                if len(xs) == 0:
                    continue
                for (x, face) in ((int(xs.min()) - 1, "west"), (int(xs.max()) + 1, "east")):
                    if 0 <= x < W.sx and W.a[yrow, z, x] == 0 and W.a[yrow + 1, z, x] == 0:          # only where its button fits
                        W.set(x, yrow, z, "minecraft:dispenser[facing=%s,triggered=false]" % face)
                        W.tile(x, yrow, z, dict(id="minecraft:dispenser", Items=[dict(Slot=C.Byte(0), id="minecraft:tnt", count=64),
                                                                             dict(Slot=C.Byte(1), id="minecraft:fire_charge", count=64)]))
                        W.set(x, yrow + 1, z, "minecraft:stone_button[face=floor,facing=north,powered=false]")
    ensure_block_entities(W)
    return W


BE_IDS = {"furnace", "smoker", "blast_furnace", "hopper", "barrel", "dispenser", "dropper", "chest", "shulker_box"}


def ensure_block_entities(W):
    """a hopper / furnace / barrel / dispenser saved without a block entity gets no ticker when its chunk loads"""
    ids = {i: n.split(":")[1] for i, (n, p) in enumerate(W.palette) if n.split(":")[1] in BE_IDS}
    for i, bid in ids.items():
        for (y, z, x) in zip(*np.nonzero(W.a == i)):
            if (int(x), int(y), int(z)) not in W.tile_pos:
                W.tile(int(x), int(y), int(z), dict(id="minecraft:" + bid, Items=[]))


def regions(top, gt_local, groundfn):
    """returns (sites, [(name, World, (x, y, z) HQ-local position)]) - east docks built facing east, west docks are their exact left/right mirror"""
    sites = detect_sites(top, gt_local)
    out = []
    C = top.shape[0] - 1
    for i, s in enumerate(sites):
        east = s["dir"] == 1
        beam = "light_blue" if s["role"] == "cargo" else "purple"
        lv = Lv(DECK_CARGO if s["role"] == "cargo" else DECK_WARSHIP)
        tx_e = s["tx"] if east else C - s["tx"]                      # the east twin's tower centre (everything is built for the east side first)
        if east:
            gf = (lambda tx_, tz_: (lambda xx, zz: groundfn(tx_ - 2 + xx + HQ, tz_ - 3 + zz + HQ)))(tx_e, s["tz"])
        else:                                                         # built facing east, then mirrored: local xx lands on world x (west tower x0 + 10 - xx)
            x0w = C - (tx_e - 2 + 10)
            gf = (lambda x0_, tz_: (lambda xx, zz: groundfn(x0_ + 10 - xx + HQ, tz_ - 3 + zz + HQ)))(x0w, s["tz"])
        code = ("CARGO%d" % (i + 1)) if s["role"] == "cargo" else ("WARSHIP%d" % (i - 3))
        T = build_tower(s["role"], s["name"], beam, lv, gf, post=code)
        Sh = build_ship(s["role"], s["name"], lv)
        tx0, sx0 = tx_e - 2, tx_e + 9                                 # HQ-local x of the tower / ship regions (east)
        if not east:
            T = mirror_world(T); Sh = mirror_world(Sh)
            tx0, sx0 = C - (tx_e - 2 + 10), C - (tx_e + 9 + 55)
        out.append(("Sky Dock %d tower - %s" % (i + 1, s["name"]), T, (tx0, YLO + 64, s["tz"] - 3)))
        out.append(("Sky Dock %d ship - %s" % (i + 1, s["name"]), Sh, (sx0, lv.hy0 + 64, s["hz0"])))
        d = s["dir"]
        s["post"] = dict(code=code, disp=[s["tx"] + d * 5 + HQ, GROUND + 1, s["tz"] + 1 + HQ], cb=[s["tx"] + d * 5 + HQ, GROUND, s["tz"] + 1 + HQ])
        s["foot"] = [s["tx"] + d * 4 + HQ, s["tz"] - 3 + HQ]
        s["deck_y"] = lv.deck; s["land_y"] = lv.land
        s["tower_box_world"] = [tx0 + HQ, YLO, s["tz"] - 3 + HQ, tx0 + 10 + HQ, lv.yhi, s["tz"] + 2 + HQ]
        s["ship_box_world"] = [sx0 + HQ, lv.hy0, s["hz0"] + HQ, sx0 + 55 + HQ, lv.hy1, s["hz0"] + 94 + HQ]
        s["beam"] = beam
        # --- flying: the ship parks at the old hull position and shuttles back and forth along z (its own bow axis; bow = +z) over the longest clear lane
        hxa, hxb = (tx_e + 10, tx_e + 64) if east else (C - (tx_e + 64), C - (tx_e + 10))
        lim = gt_local + ((238 if s["role"] == "cargo" else 224) - GROUND)
        def clear_len(zs, step):
            n = 0; z = zs
            while 0 <= z <= C and n < 170 and (top[z, hxa:hxb + 1] <= lim).all():
                n += 1; z += step
            return n
        lp, lm = clear_len(s["hz0"] + 92, 1), clear_len(s["hz0"] - 1, -1)
        s["lane_dir"] = 1 if lp >= lm else -1
        s["lane_len"] = int(min(max(lp, lm), 160) // 4 * 4)
        s["dock_pos"] = [(tx_e + 37 if east else C - (tx_e + 37)) + HQ + 0.5, lv.deck - 1, s["hz0"] + 45 + HQ + 0.5]
    return sites, out


# ------------------------------------------------------------------------------------------------------------------------------------
# CARGO BUS: from the bottom of every cargo chute, a hopper line through the 4-block STONE band under the lawn (world y 72..75) to the side of
# the existing Sorter-A intake column (x 8752, z 8665).  Only natural stone cells are replaced, so nothing built is touched.
# ------------------------------------------------------------------------------------------------------------------------------------
SINK = (8752, 8665)                  # existing Sorter-A intake hopper column (world x, z); hoppers at every y from 39 to 77
BUS_Y = (72, 75)
DIRS = {"east": (1, 0), "west": (-1, 0), "south": (0, 1), "north": (0, -1)}


CROSSABLE = {"minecraft:air", "minecraft:deepslate", "minecraft:deepslate_bricks", "minecraft:blackstone", "minecraft:polished_blackstone", "minecraft:cave_air"}


def plan_bus(blk, origin, sources):
    """blk: (y,z,x) array of block names (strings) covering the box; origin = world (x, y, z) of blk[0,0,0]; sources = chute foot (x, z) at y 75.
    Cheapest route (Dijkstra): natural stone cells cost 1; the top row (y 75) of a highway tunnel or wall may be crossed at cost 4 per cell.
    returns dict {(x, y, z): facing}"""
    import heapq
    ox, oy, oz = origin
    Y, Z, X = blk.shape

    def cost(x, y, z):
        i, j, k = y - oy, z - oz, x - ox
        if not (0 <= i < Y and 0 <= j < Z and 0 <= k < X) or not (BUS_Y[0] <= y <= BUS_Y[1]):
            return None
        n = blk[i, j, k]
        if n == "minecraft:stone":
            return 1
        if y == 75 and n in CROSSABLE:
            return 4
        return None

    def is_sink_side(x, y, z):
        return BUS_Y[0] <= y <= BUS_Y[1] and any((x + dx, z + dz) == SINK for (dx, dz) in DIRS.values())

    bus = {}
    reserved = {(sx_, 75, sz_) for (sx_, sz_) in sources}                  # a chute foot belongs to its own line: no other line may run through it
    for (sx, sz) in sorted(sources, key=lambda s_: -(abs(s_[0] - SINK[0]) + abs(s_[1] - SINK[1]))):
        start = (sx, 75, sz)
        assert cost(*start) is not None, "chute foot is not buildable: %s" % (start,)
        dist = {start: 0}; prev = {start: None}
        pq = [(0, start)]; goal = join = None
        while pq:
            d, c = heapq.heappop(pq)
            if d > dist.get(c, 1e9):
                continue
            x, y, z = c
            if is_sink_side(x, y, z):
                goal = c; break
            for f, (dx, dz) in DIRS.items():                    # join an existing line from its side or back (never head-on)
                n = (x + dx, y, z + dz)
                if n in bus and c != start and (-DIRS[bus[n]][0], -DIRS[bus[n]][1]) != (dx, dz) and bus[n] != "down":
                    goal, join = c, n; break
            if goal:
                break
            for n in [(x + dx, y, z + dz) for (dx, dz) in DIRS.values()] + [(x, y - 1, z)]:
                if n in bus or (n in reserved and n != start):
                    continue
                w = cost(*n)
                if w is None:
                    continue
                nd = d + w
                if nd < dist.get(n, 1e9):
                    dist[n] = nd; prev[n] = c; heapq.heappush(pq, (nd, n))
        assert goal, "no route for chute at %s" % ((sx, sz),)
        chain = []; c = goal
        while c is not None:
            chain.append(c); c = prev[c]
        chain.reverse()
        for i, c in enumerate(chain):
            if i + 1 < len(chain):
                n = chain[i + 1]
                f = "down" if n[1] < c[1] else [k for k, (dx, dz) in DIRS.items() if (c[0] + dx, c[2] + dz) == (n[0], n[2])][0]
            elif join is not None:
                f = [k for k, (dx, dz) in DIRS.items() if (c[0] + dx, c[2] + dz) == (join[0], join[2])][0]
            else:
                f = [k for k, (dx, dz) in DIRS.items() if (c[0] + dx, c[2] + dz) == SINK][0]
            bus[c] = f
    return bus


def bus_region(arr, pal, hq_tiles, sites):
    """arr (y,z,x) / pal: the decoded HQ region (local y).  Returns (World, HQ-local position, bus dict, chute feet) - a 4-layer copy of the HQ blocks
    with the hopper line written over natural stone only."""
    srcs = [tuple(s["foot"]) for s in sites if s["role"] == "cargo"]
    x0 = min(SINK[0] - 1, min(x for x, z in srcs) - 1); x1 = max(x for x, z in srcs) + 1
    z0 = min(z for x, z in srcs) - 1; z1 = max(SINK[1], max(z for x, z in srcs)) + 1
    ly = lambda y: y + 64
    sub = arr[ly(71):ly(75) + 1, z0 - HQ:z1 - HQ + 1, x0 - HQ:x1 - HQ + 1]
    names = np.array([n for n, p in pal])[sub]
    bus = plan_bus(names, (x0, 71, z0), srcs)
    W = World(x1 - x0 + 1, 4, z1 - z0 + 1)
    layer = sub[1:]                                                   # y 72..75
    remap = np.zeros(len(pal), np.uint16)
    for i, (n, p) in enumerate(pal):
        remap[i] = 0 if n == "minecraft:air" else W.B(_st(n, p))
    W.a[:] = remap[layer]
    for (x, y, z), f in bus.items():
        W.set(x - x0, y - 72, z - z0, "minecraft:hopper[facing=%s,enabled=true]" % f)
        W.tile(x - x0, y - 72, z - z0, dict(id="minecraft:hopper", Items=[]))
    for t in hq_tiles:
        wy_ = t["y"] - 64
        if 72 <= wy_ <= 75 and x0 <= t["x"] + HQ <= x1 and z0 <= t["z"] + HQ <= z1 and (t["x"] + HQ - x0, wy_ - 72, t["z"] + HQ - z0) not in W.tile_pos:
            d = dict(t); d["x"] = t["x"] + HQ - x0; d["y"] = wy_ - 72; d["z"] = t["z"] + HQ - z0
            W.tile(d["x"], d["y"], d["z"], d)
    return W, (x0 - HQ, 72 + 64, z0 - HQ), bus, srcs
