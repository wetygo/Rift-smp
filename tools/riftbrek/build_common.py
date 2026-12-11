"""Shared building helpers for the schematic."""
import math
import numpy as np
from . import layout as L
from .nbt import Byte, Long

GY = L.GY
GROUND_TOP = L.GROUND_TOP

# ---- materials ---------------------------------------------------------------------------
AIR = "minecraft:air"
BRK = "minecraft:polished_blackstone_bricks"
BRK2 = "minecraft:cracked_polished_blackstone_bricks"
PB = "minecraft:polished_blackstone"
DT = "minecraft:deepslate_tiles"
DB = "minecraft:deepslate_bricks"
CH = "minecraft:chiseled_polished_blackstone"
PU = "minecraft:purple_concrete"
BL = "minecraft:blue_concrete"
WH = "minecraft:white_concrete"
BK = "minecraft:black_concrete"
GLOW = "minecraft:crying_obsidian"
SEA = "minecraft:sea_lantern"
PG = "minecraft:purple_stained_glass"
BG = "minecraft:blue_stained_glass"
LG = "minecraft:light_blue_stained_glass"
TG = "minecraft:tinted_glass"
GLS = "minecraft:glass"
QZ = "minecraft:quartz_block"
SQZ = "minecraft:smooth_quartz"
AME = "minecraft:amethyst_block"
OBS = "minecraft:obsidian"
IB = "minecraft:iron_bars"
SLAB_BRK = "minecraft:polished_blackstone_brick_slab[type=bottom]"


def stairs(kind, facing, half="bottom"):
    return f"minecraft:{kind}_stairs[facing={facing},half={half},shape=straight,waterlogged=false]"


def cmdblock(W, x, y, z, command, kind="repeating", facing="up"):
    st = {"repeating": "repeating_command_block", "impulse": "command_block", "chain": "chain_command_block"}[kind]
    W.set(x, y, z, f"minecraft:{st}[conditional=false,facing={facing}]")
    W.tile(x, y, z, {"id": "minecraft:command_block", "Command": command, "auto": Byte(1), "TrackOutput": Byte(0),
                     "powered": Byte(0), "conditionMet": Byte(0), "SuccessCount": 0, "LastOutput": "",
                     "UpdateLastExecution": Byte(1), "LastExecution": Long(0)})


def sign(W, x, y, z, lines, rot=0, wall=None, wood="crimson", color="purple"):
    """standing sign (rot 0..15) or wall sign (wall='north'/..)."""
    lines = (list(lines) + ["", "", "", ""])[:4]
    if wall:
        W.set(x, y, z, f"minecraft:{wood}_wall_sign[facing={wall},waterlogged=false]")
    else:
        W.set(x, y, z, f"minecraft:{wood}_sign[rotation={rot},waterlogged=false]")
    face = {"has_glowing_text": Byte(1), "color": color, "messages": lines}
    back = {"has_glowing_text": Byte(0), "color": "black", "messages": ["", "", "", ""]}
    W.tile(x, y, z, {"id": "minecraft:sign", "is_waxed": Byte(1), "front_text": face, "back_text": back})


def chest(W, x, y, z, facing="north", items=None):
    W.set(x, y, z, f"minecraft:chest[facing={facing},type=single,waterlogged=false]")
    if items:
        W.tile(x, y, z, {"id": "minecraft:chest", "Items": [
            {"Slot": Byte(i), "id": nm, "count": c} for i, (nm, c) in enumerate(items)]})


def hopper(W, x, y, z, facing="down"):
    W.set(x, y, z, f"minecraft:hopper[facing={facing},enabled=true]")


def door_block(W, x, y, z, facing, hinge):
    W.set(x, y, z, f"minecraft:iron_door[facing={facing},half=lower,hinge={hinge},open=false,powered=false]")
    W.set(x, y + 1, z, f"minecraft:iron_door[facing={facing},half=upper,hinge={hinge},open=false,powered=false]")


GATES = []      # (tier, width, x, y, z) for the test report


def gate(W, tier, x, y, z, width=1, facing="north", frame=BRK, clear_z=(), clear_h=5):
    """OPEN ARCHWAY in a wall that runs along X (passage along Z). The tier locks are GONE: nothing here is gated any more
    (`tier` is only kept for the records). Opening y..y+3, lintel + glowing trim above."""
    assert width in L.DOOR_WIDTHS
    for cz in clear_z:                                       # open the wall behind / in front of the doorway plane
        W.fill(x, y, cz, x + width - 1, y + clear_h - 1, cz, AIR)
    W.fill(x - 1, y, z, x + width, y + 4, z, frame)         # frame / lintel row first
    W.fill(x, y, z, x + width - 1, y + 3, z, AIR)           # the open doorway (4 high)
    W.set(x - 1, y + 3, z, GLOW); W.set(x + width, y + 3, z, GLOW)
    W.fill(x, y + 4, z, x + width - 1, y + 4, z, frame)
    GATES.append((tier, width, x, y, z))


def lockgate(W, x, y, z, width=12, frame=BRK, clear_z=(), clear_h=6):
    """HQ perimeter gate with the LOCKDOWN PORTCULLIS: an open archway (4 high) with a repeating command block above it that drops iron bars into
    the opening while the lockdown is on and lifts them when it is lifted (riftbrek:lockdown/portcullis_w12 / _w6)."""
    assert width in (6, 12)
    for cz in clear_z:
        W.fill(x, y, cz, x + width - 1, y + clear_h - 1, cz, AIR)
    W.fill(x - 1, y, z, x + width, y + 6, z, frame)
    W.fill(x, y, z, x + width - 1, y + 3, z, AIR)
    W.set(x - 1, y + 3, z, GLOW); W.set(x + width, y + 3, z, GLOW)
    W.fill(x, y + 4, z, x + width - 1, y + 4, z, frame)
    cmdblock(W, x, y + 4, z, "function riftbrek:lockdown/portcullis_w%d" % width)
    sign(W, x + width // 2 - 1, y, z + 2, ["LOCKDOWN GATE", "bars drop when", "the HQ is sealed", ""], rot=0, color="red")
    GATES.append(("lock", width, x, y, z))


# ---- geometry helpers --------------------------------------------------------------------
def disk(W, cx, cz, r, y0, y1, b, hollow=False):
    xs = np.arange(max(0, cx - r), min(W.sx, cx + r + 1))
    zs = np.arange(max(0, cz - r), min(W.sz, cz + r + 1))
    X, Z = np.meshgrid(xs, zs)
    m = (X - cx) ** 2 + (Z - cz) ** 2 <= r * r + r
    if hollow:
        m &= ~((X - cx) ** 2 + (Z - cz) ** 2 <= (r - 1) ** 2 + (r - 1))
    bi = W.B(b)
    sub = W.a[y0:y1 + 1, zs[0]:zs[-1] + 1, xs[0]:xs[-1] + 1]
    sub[:, m] = bi


def spire(W, cx, cz, r0, y0, h, body=BK, edge=GLOW, tip=SEA):
    """square pyramid, glowing corner edges, lantern tip."""
    for t in range(h):
        r = max(0, int(round(r0 * (1 - t / h))))
        W.fill(cx - r, y0 + t, cz - r, cx + r, y0 + t, cz + r, body)
        if r > 0:
            for (ex, ez) in ((cx - r, cz - r), (cx - r, cz + r), (cx + r, cz - r), (cx + r, cz + r)):
                W.set(ex, y0 + t, ez, edge)
    W.set(cx, y0 + h, cz, tip)
    W.set(cx, y0 + h + 1, cz, "minecraft:lightning_rod[facing=up,powered=false,waterlogged=false]")


def merlons(W, x0, z0, x1, z1, y, b=BRK, step=2):
    """crenellation on the top perimeter (rect ring of 1-thick)."""
    for x in range(x0, x1 + 1, step * 2):
        W.fill(x, y, z0, min(x + step - 1, x1), y, z0, b)
        W.fill(x, y, z1, min(x + step - 1, x1), y, z1, b)
    for z in range(z0, z1 + 1, step * 2):
        W.fill(x0, y, z, x0, y, min(z + step - 1, z1), b)
        W.fill(x1, y, z, x1, y, min(z + step - 1, z1), b)


def windows_ring(W, x0, z0, x1, z1, y, h=3, glass=PG, step=5, wd=2, skip=()):
    """window slits around a rectangular facade at height y..y+h-1"""
    for x in range(x0 + 3, x1 - 2, step):
        for (z, _) in ((z0, 0), (z1, 1)):
            if any(a <= x <= b and zz == z for (a, b, zz) in skip):
                continue
            W.fill(x, y, z, x + wd - 1, y + h - 1, z, glass)
    for z in range(z0 + 3, z1 - 2, step):
        for x in (x0, x1):
            W.fill(x, y, z, x, y + h - 1, z + wd - 1, glass)


SHELLS = []     # every hollow multi-storey shell, for the furnishing pass
STAIRS = []      # (x0, z0, y0, floors) of every stairwell
FREE_XZ = set()   # (x, z) cells that room decoration must leave empty (stair lobbies)
NO_DECOR = []   # (x0, z0, x1, z1, y0, y1) boxes the room decoration pass must not touch (redstone halls)
PARTS = []      # every partition grid (x0, z0, x1, z1, floor y, pitch, kind) for the room decoration pass


def shell(W, x0, z0, x1, z1, floors, fh=10, wall=BRK, floor_b=DT, roof=BRK, thick=2, y0=None):
    """hollow multi-storey shell; storeys of height fh (air fh-1 + slab). returns top y."""
    y0 = GY if y0 is None else y0
    SHELLS.append(dict(x0=x0, z0=z0, x1=x1, z1=z1, floors=floors, fh=fh, y0=y0, thick=thick))
    top = y0 + floors * fh - 1
    W.fill(x0, y0, z0, x1, top, z1, wall)
    W.fill(x0 + thick, y0, z0 + thick, x1 - thick, top, z1 - thick, AIR)
    for f in range(floors):
        yy = y0 + f * fh + fh - 1
        W.fill(x0 + thick, yy, z0 + thick, x1 - thick, yy, z1 - thick, floor_b if f < floors - 1 else roof)
    return top


def lattice_lights(W, x0, z0, x1, z1, y, step=8, off=4, b=SEA):
    for x in range(x0 + off, x1, step):
        for z in range(z0 + off, z1, step):
            W.set(x, y, z, b)


def partitions(W, x0, z0, x1, z1, y, h=8, pitch=24, wall=BRK, gap=5, gh=5, kind=None):
    """internal partition walls on a grid with arch gaps (single storey at y..y+h-1)."""
    PARTS.append((x0, z0, x1, z1, y, pitch, kind, h))
    xs = list(range(x0 + pitch, x1 - 4, pitch))
    zs = list(range(z0 + pitch, z1 - 4, pitch))
    for x in xs:
        W.fill(x, y, z0 + 1, x, y + h - 1, z1 - 1, wall)
    for z in zs:
        W.fill(x0 + 1, y, z, x1 - 1, y + h - 1, z, wall)
    # door gaps
    for x in xs:
        for z in range(z0 + pitch // 2, z1 - 3, pitch):
            W.fill(x, y, z - gap // 2, x, y + gh - 1, z + gap // 2, AIR)
    for z in zs:
        for x in range(x0 + pitch // 2, x1 - 3, pitch):
            W.fill(x - gap // 2, y, z, x + gap // 2, y + gh - 1, z, AIR)


def ladder_shaft(W, x, z, y0, y1, facing="east"):
    """vertical ladder in cell (x,z) from y0..y1; attached to the block opposite of 'facing'."""
    W.fill(x, y0, z, x, y1, z, AIR)
    bx, bz = {"east": (x - 1, z), "west": (x + 1, z), "south": (x, z - 1), "north": (x, z + 1)}[facing]
    for y in range(y0, y1 + 1):
        W.set(x, y, z, f"minecraft:ladder[facing={facing},waterlogged=false]")
        if 0 <= bx < W.sx and 0 <= bz < W.sz and W.a[y, bz, bx] == 0:                # a ladder needs a block to hang on
            W.set(bx, y, bz, BRK)


def stairwell(W, x0, z0, y0, floors, fh, material="polished_blackstone_brick"):
    """Real walkable STAIRS between all floors (instead of a ladder): a 5-wide switchback in a walled well, x0..x0+4, z0..z0+n1+3, front (z0-1) open.
    Floor f stands at y0 + f*fh. Flight A (lanes x0..x0+1) rises toward +z, a landing, flight B (lanes x0+3..x0+4) rises back toward -z and leaves
    through a hole in the floor slab (the top step sits in the slab cell). Entry to every floor's flight A is at z0 (from z0-1)."""
    n1 = min(fh // 2 + 1, fh - 3); n2 = fh - n1               # (the landing needs 2 free blocks of headroom under the slab)
    depth = n1 + 3
    STAIRS.append((x0, z0, y0, floors, fh))
    st = lambda f_: f"minecraft:{material}_stairs[facing={f_},half=bottom,shape=straight,waterlogged=false]"
    for f in range(floors - 1):
        yf = y0 + f * fh
        W.fill(x0, yf, z0, x0 + 4, yf + fh - 2, z0 + depth, AIR)           # the well (the floor slab at yf+fh-1 stays)
        for i in range(n1):                                                  # flight A rising toward +z
            for x in (x0, x0 + 1):
                if i > 0:
                    W.fill(x, yf, z0 + i, x, yf + i - 1, z0 + i, BRK)
                W.set(x, yf + i, z0 + i, st("south"))
        for x in range(x0, x0 + 5):                                          # landing at yf + n1
            for z in (z0 + n1, z0 + n1 + 1):
                W.fill(x, yf, z, x, yf + n1 - 1, z, BRK)
        for i in range(n2):                                                  # flight B rising toward -z
            z = z0 + n1 - 1 - i
            for x in (x0 + 3, x0 + 4):
                W.set(x, yf + n1 + i - 1, z, BRK)                            # one block of support only: the exit of the flight below must stay free
                W.set(x, yf + n1 + i, z, st("north"))
        W.fill(x0 + 2, yf, z0, x0 + 2, yf + fh - 2, z0 + n1 - 1, BRK)       # divider between the flights
        ys = yf + fh - 1                                                     # slab cells over the last 3 steps of flight B
        for i in range(max(n2 - 4, 0), n2):                                   # one more hole cell than before: the step under the slab edge was unclimbable (live stair walk)
            z = z0 + n1 - 1 - i
            for x in (x0 + 3, x0 + 4):
                W.set(x, ys, z, st("north") if i == n2 - 1 else AIR)
        W.set(x0 + 2, yf + fh - 3, z0 + n1, "minecraft:lantern[hanging=true]")
    top = y0 + (floors - 1) * fh
    for f in range(floors):                                                    # a lobby in front of the well: opens the partition walls, keeps furniture out
        yf = y0 + f * fh
        W.fill(x0 - 2, yf, z0 - 1, x0 + 6, yf + fh - 2, z0 - 1, AIR)
    for x in range(x0 - 3, x0 + 8):
        for z in range(z0 - 4, z0 + depth + 2):
            FREE_XZ.add((x, z))
    W.fill(x0 - 1, y0, z0, x0 - 1, top + 3, z0 + depth + 1, BRK); W.fill(x0 + 5, y0, z0, x0 + 5, top + 3, z0 + depth + 1, BRK)
    W.fill(x0 - 1, y0, z0 + depth + 1, x0 + 5, top + 3, z0 + depth + 1, BRK)
    return (x0, z0 - 1)


def tree(W, x, z, kind="cherry", h=7):
    log = f"minecraft:{kind}_log[axis=y]"
    leaf = f"minecraft:{kind}_leaves[distance=1,persistent=true,waterlogged=false]"
    W.fill(x, GY, z, x, GY + h - 1, z, log)
    r = 3
    for dy in range(-1, 4):
        rr = r - (1 if dy >= 2 else 0) - (1 if dy == 3 else 0)
        for dx in range(-rr, rr + 1):
            for dz in range(-rr, rr + 1):
                if dx * dx + dz * dz <= rr * rr + 1 and not (dx == 0 and dz == 0 and dy < 2):
                    if W.a[GY + h - 2 + dy, z + dz, x + dx] == 0:
                        W.set(x + dx, GY + h - 2 + dy, z + dz, leaf)


def fix_dust(W, cells):
    """give every listed redstone dust cell the connection state vanilla would compute (region files are not block-updated on load).
    A dust cell connects to adjacent dust and to repeaters whose facing axis points at it; a lone connection also extends to the opposite side."""
    D = {"north": (0, -1), "south": (0, 1), "west": (-1, 0), "east": (1, 0)}
    opp = {"north": "south", "south": "north", "west": "east", "east": "west"}
    dust = set(cells)
    def kind(x, y, z):
        return W.get(x, y, z) if 0 <= x < W.sx and 0 <= z < W.sz else "minecraft:air"
    for (x, y, z) in cells:
        con = {}
        for d, (dx, dz) in D.items():
            nx, nz = x + dx, z + dz
            k = kind(nx, y, nz)
            c = False
            if (nx, y, nz) in dust:
                c = True
            elif k == "minecraft:repeater":
                st = W.palette[W.a[y, nz, nx]][1]
                c = st.get("facing") in (d, opp[d])
            con[d] = c
        n = [d for d in D if con[d]]
        if len(n) == 1:
            con[opp[n[0]]] = True
        props = {d: ("side" if con[d] else "none") for d in D}
        W.set(x, y, z, "minecraft:redstone_wire[east=%s,north=%s,power=0,south=%s,west=%s]" % (props["east"], props["north"], props["south"], props["west"]))


def walkable_shells(W, max_w=400):
    """make every hollow multi-storey shell enterable and climbable: door arches (3 x 4) in the middle of every wall at ground level, and a stairwell
    in the first interior corner for shells with more than one storey that have none yet"""
    n_door = n_stair = 0
    for sh in SHELLS:
        x0, z0, x1, z1, floors, fh, y0, th = sh["x0"], sh["z0"], sh["x1"], sh["z1"], sh["floors"], sh["fh"], sh["y0"], sh["thick"]
        w, d = x1 - x0, z1 - z0
        if w < 2 * th + 6 or d < 2 * th + 6:
            continue
        mx, mz = (x0 + x1) // 2 - 1, (z0 + z1) // 2 - 1
        for (ax, az, cut) in ((x0, mz, (x0, mz, x0 + th - 1, mz + 2)), (x1, mz, (x1 - th + 1, mz, x1, mz + 2)), (mx, z0, (mx, z0, mx + 2, z0 + th - 1)), (mx, z1, (mx, z1 - th + 1, mx + 2, z1))):
            if not (0 <= ax < W.sx and 0 <= az < W.sz):
                continue
            solid = W.a[y0 + 1, az, ax] != 0 and W.a[y0 - 1, az, ax] != 0
            opened = not solid and W.a[y0, az, ax] == 0 and W.a[y0 + 1, az, ax] == 0 and W.a[y0 - 1, az, ax] != 0     # an existing gate / archway
            if solid or opened:                                                     # solid wall with ground under it, or a gate that is already open
                if solid:
                    W.fill(cut[0], y0, cut[1], cut[2], y0 + 3, cut[3], AIR); n_door += 1
                H = y0 - GY
                if 0 < H <= 12:                                                     # raised plinth: a flight of steps down to the street in front of the door
                    out = (-1, 0) if ax == x0 else (1, 0) if ax == x1 else (0, -1) if az == z0 else (0, 1)
                    face = {(-1, 0): "east", (1, 0): "west", (0, -1): "south", (0, 1): "north"}[out]
                    cx_, cz_ = (cut[0] + cut[2]) // 2, (cut[1] + cut[3]) // 2
                    def col_top(k):
                        bx, bz = ((x0 - k) if out[0] < 0 else (x1 + k), cz_) if out[0] else (cx_, (z0 - k) if out[1] < 0 else (z1 + k))
                        if not (0 <= bx < W.sx and 0 <= bz < W.sz):
                            return GROUND_TOP
                        nz = np.nonzero(W.a[GROUND_TOP:y0 + 1, bz, bx])[0]
                        return GROUND_TOP + (int(nz.max()) if len(nz) else -1)
                    k_edge = next((k for k in range(1, 60) if col_top(k) < y0 - 1), None)
                    if k_edge is None:
                        continue
                    for j in range(H):
                        k = k_edge - H + j
                        by = y0 - 1 - j
                        if k < 1:
                            continue
                        for w_ in (-1, 0, 1):
                            if out[0]:
                                bx, bz = (x0 - k if out[0] < 0 else x1 + k), cz_ + w_
                            else:
                                bx, bz = cx_ + w_, (z0 - k if out[1] < 0 else z1 + k)
                            if by - 1 >= GROUND_TOP:
                                W.fill(bx, GROUND_TOP, bz, bx, by - 1, bz, BRK)
                            W.fill(bx, by + 1, bz, bx, by + 4, bz, AIR)
                            W.set(bx, by, bz, stairs("polished_blackstone_brick", face))
        if floors >= 2 and w >= 2 * th + 14 and d >= 2 * th + fh // 2 + 10:
            have = any(x0 <= sx_ <= x1 and z0 <= sz_ <= z1 and abs(sy_ - y0) < fh for (sx_, sz_, sy_, fl_, fh_) in STAIRS)
            if not have:
                stairwell(W, x0 + th + 2, z0 + th + 1, y0, floors, fh); n_stair += 1
    return n_door, n_stair
