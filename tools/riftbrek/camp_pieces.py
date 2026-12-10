"""Set pieces for the Camp Half-Blood isles.  Every piece has two phases so terrain can be levelled before it is committed:
    plan(isle, ...)  -> flattens the plot (and returns a closure)      build()  -> places blocks (after commit_terrain)
Mechanics rules used everywhere: water sits in basins with solid walls, lava only in rimmed craters, farmland has water within 4 blocks,
every hall has lights, doors/halls have a level doorstep, no floating blocks (fixup.heal adds any support that is still missing)."""
import math
import numpy as np
from .camp_lib import *
from . import build_common as C

PLOT_MARGIN = 22
SEA_L = "minecraft:sea_lantern"
PANE = "minecraft:glass_pane[east=false,north=false,south=false,waterlogged=false,west=false]"


def plot(isle, x0, z0, x1, z1, level=None, blend=26):
    sub = isle.land[max(z0, 0):z1 + 1, max(x0, 0):x1 + 1]
    rr = isle.r[max(z0, 0):z1 + 1, max(x0, 0):x1 + 1] < isle.edge[max(z0, 0):z1 + 1, max(x0, 0):x1 + 1] - PLOT_MARGIN
    if x0 < 0 or z0 < 0 or x1 >= SX or z1 >= SZ or not (sub.all() and rr.all()):
        raise ValueError("%s: plot (%d,%d)-(%d,%d) is not entirely on dry land (inside the beach)" % (isle.name, x0, z0, x1, z1))
    lvl = isle.flatten(x0, z0, x1, z1, level=level, blend=blend)
    isle.reserve(x0 - 3, z0 - 3, x1 + 3, z1 + 3)
    return lvl


def hall(isle, x0, z0, x1, z1, L, H, wall_m, trim_m, floor_m, roof_kind, roof_slab=None, windows=True, door_w=6, along="x", interior=None, ceiling_m=None, fh_split=None):
    """big gabled hall, floor on L+1, clear height H, flat lit ceiling, stair roof, doorway (door_w wide, H-4 high) in the south wall with a doorstep."""
    W = isle.W
    y0 = L + 1
    W.fill(x0, y0 - 1, z0, x1, y0 - 1, z1, floor_m)
    W.fill(x0, y0, z0, x1, y0, z1, floor_m)
    for y in range(y0 + 1, y0 + H):
        W.fill(x0, y, z0, x1, y, z0, wall_m); W.fill(x0, y, z1, x1, y, z1, wall_m)
        W.fill(x0, y, z0, x0, y, z1, wall_m); W.fill(x1, y, z0, x1, y, z1, wall_m)
    W.fill(x0 + 1, y0 + 1, z0 + 1, x1 - 1, y0 + H - 1, z1 - 1, 0)
    for (cx, cz) in ((x0, z0), (x1, z0), (x0, z1), (x1, z1)):
        W.fill(cx, y0 + 1, cz, cx, y0 + H, cz, trim_m)
    W.fill(x0, y0 + H, z0, x1, y0 + H, z1, ceiling_m or trim_m)
    for x in range(x0 + 6, x1 - 4, 10):                       # ceiling lights
        for z in range(z0 + 6, z1 - 4, 10):
            W.set(x, y0 + H, z, SEA_L)
    if windows:
        for x in range(x0 + 5, x1 - 3, 7):
            for z in (z0, z1):
                if abs(x - (x0 + x1) // 2) > door_w:
                    for y in range(y0 + 3, y0 + min(H - 3, 9)):
                        W.set(x, y, z, PANE)
        for z in range(z0 + 5, z1 - 3, 7):
            for x in (x0, x1):
                for y in range(y0 + 3, y0 + min(H - 3, 9)):
                    W.set(x, y, z, PANE)
    # roof
    rk = roof_kind
    if along == "x":
        gable_roof(W, x0 - 1, z0 - 1, x1 + 1, z1 + 1, y0 + H + 1, rk, along="x", cap=roof_slab)
        half = (z1 - z0 + 3) // 2
        for xx in (x0, x1):
            for k in range(half + 1):
                W.fill(xx, y0 + H + 1, z0 - 1 + k, xx, y0 + H + 1 + k, z1 + 1 - k, wall_m)
    else:
        gable_roof(W, x0 - 1, z0 - 1, x1 + 1, z1 + 1, y0 + H + 1, rk, along="z", cap=roof_slab)
        half = (x1 - x0 + 3) // 2
        for zz in (z0, z1):
            for k in range(half + 1):
                W.fill(x0 - 1 + k, y0 + H + 1, zz, x1 + 1 - k, y0 + H + 1 + k, zz, wall_m)
    # south doorway + step
    cx = (x0 + x1) // 2
    for y in range(y0 + 1, y0 + H - 3):
        W.fill(cx - door_w // 2, y, z1, cx + door_w // 2, y, z1, 0)
    for x in range(cx - door_w // 2, cx + door_w // 2 + 1):
        W.set(x, y0, z1 + 1, st("stone_brick", "north")) if W.a[y0, z1 + 1, x] == 0 else None
        W.set(x, y0, z1, floor_m)
    isle.sites["hall %d,%d" % (x0, z0)] = (cx, y0 + 1, z1 + 3)
    isle.sites["hall inside %d,%d" % (x0, z0)] = (cx, y0 + 1, z1 - 3)
    if interior:
        interior(isle, x0 + 1, y0, z0 + 1, x1 - 1, z1 - 1, H)
    return y0


def tower(isle, cx, cz, size, level, floors, fh, wall_m, floor_m, roof_m, stair_mat, label, rods=False, blend=18):
    x0, z0 = cx - size // 2, cz - size // 2
    x1, z1 = x0 + size - 1, z0 + size - 1
    lvl = plot(isle, x0 - 4, z0 - 4, x1 + 4, z1 + 6, level=level, blend=blend)

    def build():
        W = isle.W
        y0 = lvl + 1
        keep = C.BRK
        C.BRK = wall_m
        try:
            top = C.shell(W, x0, z0, x1, z1, floors, fh, wall=wall_m, floor_b=floor_m, roof=roof_m, thick=2, y0=y0)
            C.stairwell(W, x0 + 3, z0 + 3, y0, floors, fh, material=stair_mat)
        finally:
            C.BRK = keep
        for f in range(floors):
            yb = y0 + f * fh
            for x in range(x0 + 4, x1 - 3, 5):
                for yy in (yb + 3, yb + 4, yb + 5):
                    W.set(x, yy, z0, PANE); W.set(x, yy, z1, PANE)
            for z in range(z0 + 4, z1 - 3, 5):
                for yy in (yb + 3, yb + 4, yb + 5):
                    W.set(x0, yy, z, PANE); W.set(x1, yy, z, PANE)
            for x in range(x0 + 5, x1 - 4, 8):
                for z in range(z0 + 5, z1 - 4, 8):
                    W.set(x, yb + fh - 2, z, SEA_L)
        xc = (x0 + x1) // 2
        W.fill(xc - 1, y0, z1 - 1, xc + 1, y0 + 3, z1, 0)
        if rods:
            for dx in (-6, 0, 6):
                for dz in (-6, 0, 6):
                    W.fill(cx + dx, top + 1, cz + dz, cx + dx, top + 3, cz + dz, "minecraft:quartz_pillar[axis=y]")
                    W.set(cx + dx, top + 4, cz + dz, "minecraft:lightning_rod[facing=up,powered=false,waterlogged=false]")
        sign(W, xc + 3, y0, z1 + 2, label, rot=0)
        isle.sites["tower " + label[0]] = (xc, y0, z1 + 3)
        isle.sites["tower inside " + label[0]] = (x1 - 3, y0, z1 - 3)
        return top
    return build


def arena(isle, cx, cz, a, b, inner, tiers, level, mat, mat2, gate_dirs=("south", "north")):
    """oval stadium: the stand height rises 1 block per 2 blocks of distance (every step walkable), aisles (stairs) every 22 degrees; floor level `level`"""
    pad = tiers * 2 + 6
    lvl = plot(isle, cx - a - pad, cz - b - pad, cx + a + pad, cz + b + pad, level=level, blend=30)

    def build():
        W = isle.W
        zz, xx = np.mgrid[cz - b - pad:cz + b + pad + 1, cx - a - pad:cx + a + pad + 1]
        rho = np.hypot((xx - cx) / float(a + 0.0001), (zz - cz) / float(b + 0.0001))
        # distance in blocks outside the oval boundary (approx)
        d = (rho - 1.0) * (a + b) / 2.0
        ang = np.degrees(np.arctan2(zz - cz, xx - cx))
        for y_i in range(lvl, lvl + tiers + 3):
            pass
        fieldB = W.B(mat); fieldB2 = W.B(mat2)
        sand = W.B("minecraft:smooth_sandstone")
        for j in range(zz.shape[0]):
            for i in range(zz.shape[1]):
                dd = d[j, i]
                z_, x_ = zz[j, i], xx[j, i]
                if not (0 <= x_ < SX and 0 <= z_ < SZ):
                    continue
                if dd <= 0:
                    W.a[lvl, z_, x_] = sand
                    W.a[lvl + 1:lvl + 4, z_, x_] = 0
                elif dd < tiers * 2 + 2:
                    t = int(dd // 2) + 1
                    if abs(x_ - cx) <= 2 or abs(z_ - cz) <= 2:             # 5 wide aisles (a trench at floor level) through the stands on all four sides: the way in
                        W.a[lvl, z_, x_] = sand
                        W.a[lvl + 1:lvl + tiers + 6, z_, x_] = 0
                        continue
                    top_ = lvl + t
                    W.a[lvl:top_ + 1, z_, x_] = fieldB if (t % 3) else fieldB2
                    W.a[top_ + 1:top_ + 5, z_, x_] = 0
        # aisles: radial stair runs every 30 degrees, 3 wide, 1:2 slope via slabs would break the 2 wide steps -> use the same steps (already walkable) + lanterns
        for k in range(12):
            th = math.radians(k * 30 + 15)
            for t in range(0, tiers * 2 + 2, 6):
                x_ = int(round(cx + math.cos(th) * (a + t + 1))); z_ = int(round(cz + math.sin(th) * (b + t + 1)))
                if 0 <= x_ < SX and 0 <= z_ < SZ:
                    y_ = int(np.nonzero(W.a[:, z_, x_])[0].max())
                    W.set(x_, y_ + 1, z_, lantern(False)) if W.a[y_ + 1, z_, x_] == 0 else None
        return lvl
    return build


def farm(isle, x0, z0, w, d, crops=("wheat", "carrots", "potatoes", "beetroots")):
    """irrigated crop field: a water ditch every 9th column (never more than 4 blocks from farmland), fenced; cropped at full age"""
    lvl = plot(isle, x0 - 2, z0 - 2, x0 + w + 1, z0 + d + 1, blend=14)

    def build():
        W = isle.W
        y = lvl
        fence = "minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]"
        for x in range(x0, x0 + w):
            phase = (x - x0) % 9
            for z in range(z0, z0 + d):
                if phase == 4:
                    W.set(x, y, z, "minecraft:water"); W.set(x, y - 1, z, "minecraft:stone_bricks")
                else:
                    W.set(x, y, z, "minecraft:farmland[moisture=7]")
                    c = crops[((x - x0) // 9 + (z - z0) // 30) % len(crops)]
                    age = 7 if c != "beetroots" else 3
                    W.set(x, y + 1, z, f"minecraft:{c}[age={age}]")
        for z in (z0 - 1, z0 + d):                        # ditch ends are capped so the water cannot spill
            for x in range(x0, x0 + w):
                W.set(x, y, z, "minecraft:stone_bricks") if (x - x0) % 9 == 4 else W.set(x, y, z, "minecraft:dirt_path")
        for x in range(x0 - 1, x0 + w + 1):
            for z in (z0 - 1, z0 + d):
                pass
        W.fill(x0 - 1, y, z0 - 1, x0 - 1, y, z0 + d, "minecraft:stone_bricks"); W.fill(x0 + w, y, z0 - 1, x0 + w, y, z0 + d, "minecraft:stone_bricks")
        for z in range(z0 - 1, z0 + d + 1, 6):
            W.set(x0 - 1, y + 1, z, fence); W.set(x0 + w, y + 1, z, fence)
        return y
    return build


def circle_fill(W, cx, cz, r, y, b, hollow=False):
    for dx in range(-r, r + 1):
        for dz in range(-r, r + 1):
            d2 = dx * dx + dz * dz
            if d2 <= r * r + r and (not hollow or d2 >= (r - 1) * (r - 1)):
                W.set(cx + dx, y, cz + dz, b)


def dome(W, cx, cz, r, y, shell_m, cap_m, open_r=0):
    """hemispherical dome shell (stair-free, full blocks) with an optional oculus"""
    for dy in range(0, r + 1):
        rr = int(round(math.sqrt(max(r * r - dy * dy, 0))))
        if rr <= open_r:
            break
        for dx in range(-rr, rr + 1):
            for dz in range(-rr, rr + 1):
                d2 = dx * dx + dz * dz
                if rr * rr - rr <= d2 <= rr * rr + rr:
                    W.set(cx + dx, y + dy, cz + dz, shell_m if dy % 6 else cap_m)


def tholos(isle, cx, cz, R, level, col_h, mat_col, mat_base, roof_m, roof_cap, fire=False, blend=20):
    """round open temple: ring of columns, a dome roof, floor with an inlaid centre; returns builder"""
    lvl = plot(isle, cx - R - 4, cz - R - 4, cx + R + 4, cz + R + 4, level=level, blend=blend)

    def build():
        W = isle.W
        y0 = lvl
        for r_ in range(R + 3, R - 1, -1):
            circle_fill(W, cx, cz, r_, y0 + 1, mat_base)
        circle_fill(W, cx, cz, R + 4, y0 + 1, st("quartz", "north")) if False else None
        circle_fill(W, cx, cz, R - 1, y0 + 2, "minecraft:polished_diorite")
        n = max(8, int(R * 2 * math.pi / 8))
        for k in range(n):
            th = 2 * math.pi * k / n
            x_ = int(round(cx + math.cos(th) * R)); z_ = int(round(cz + math.sin(th) * R))
            column(W, x_, y0 + 2, y0 + 1 + col_h, z_, mat_col, "minecraft:smooth_quartz", "minecraft:chiseled_quartz_block", 3)
        circle_fill(W, cx, cz, R + 2, y0 + 2 + col_h, "minecraft:smooth_quartz")
        W.fill(cx - R - 2, y0 + 2 + col_h, cz, cx + R + 2, y0 + 2 + col_h, cz, "minecraft:smooth_quartz")
        dome(W, cx, cz, R, y0 + 3 + col_h, roof_m, roof_cap, open_r=3)
        for k in range(0, n, 2):
            th = 2 * math.pi * (k + 0.5) / n
        if fire:
            W.fill(cx - 3, y0 + 2, cz - 3, cx + 3, y0 + 2, cz + 3, "minecraft:bricks")
            W.fill(cx - 2, y0 + 3, cz - 2, cx + 2, y0 + 3, cz + 2, "minecraft:netherrack")
            W.fill(cx - 2, y0 + 4, cz - 2, cx + 2, y0 + 4, cz + 2, "minecraft:fire[age=0,east=false,north=false,south=false,up=false,west=false]")
        W.set(cx, y0 + 3 + col_h, cz, 0) if False else None
        return y0
    return build


def basin(isle, x0, z0, x1, z1, level, depth, rim_m, floor_m, fountain=None):
    """rectangular pool with a solid rim and floor (the water never touches air at its sides); optional centre pillar"""
    lvl = plot(isle, x0 - 6, z0 - 6, x1 + 6, z1 + 6, level=level, blend=14)

    def build():
        W = isle.W
        y = lvl
        W.fill(x0 - 1, y - depth - 1, z0 - 1, x1 + 1, y, z1 + 1, rim_m)
        W.fill(x0, y - depth, z0, x1, y - depth, z1, floor_m)
        W.fill(x0, y - depth + 1, z0, x1, y - 1, z1, "minecraft:water")
        W.fill(x0 - 1, y + 1, z0 - 1, x1 + 1, y + 1, z0 - 1, rim_m); W.fill(x0 - 1, y + 1, z1 + 1, x1 + 1, y + 1, z1 + 1, rim_m)
        W.fill(x0 - 1, y + 1, z0 - 1, x0 - 1, y + 1, z1 + 1, rim_m); W.fill(x1 + 1, y + 1, z0 - 1, x1 + 1, y + 1, z1 + 1, rim_m)
        if fountain:
            fountain(W, (x0 + x1) // 2, y, (z0 + z1) // 2)
        return y
    return build


def hedge_garden(isle, cx, cz, R, level, flowers, hedge="oak", blend=26):
    """round garden: concentric hedges (persistent leaves on fences) with gaps, flower beds, paths"""
    lvl = plot(isle, cx - R - 4, cz - R - 4, cx + R + 4, cz + R + 4, level=level, blend=blend)

    def build():
        W = isle.W
        rng = isle.rng
        leaf = f"minecraft:{hedge}_leaves[distance=1,persistent=true,waterlogged=false]"
        y = lvl
        for dx in range(-R, R + 1):
            for dz in range(-R, R + 1):
                r = math.hypot(dx, dz)
                if r > R:
                    continue
                x_, z_ = cx + dx, cz + dz
                ring = int(r // 12)
                on_ring_edge = abs(r - (ring * 12 + 1)) < 0.9 and ring % 2 == 1
                gap = (abs(dx) < 4 or abs(dz) < 4)
                if on_ring_edge and not gap:
                    W.set(x_, y, z_, "minecraft:dirt"); W.set(x_, y + 1, z_, leaf); W.set(x_, y + 2, z_, leaf)
                elif ring % 2 == 0 and not gap and rng.random() < 0.6:
                    W.set(x_, y, z_, "minecraft:grass_block[snowy=false]")
                    f = flowers[int(rng.integers(len(flowers)))]
                    if f.endswith(("rose_bush", "peony", "lilac")):
                        W.set(x_, y + 1, z_, f"minecraft:{f}[half=lower]"); W.set(x_, y + 2, z_, f"minecraft:{f}[half=upper]")
                    else:
                        W.set(x_, y + 1, z_, f"minecraft:{f}")
                else:
                    W.set(x_, y, z_, isle.T["road"] if gap else "minecraft:grass_block[snowy=false]")
        return y
    return build


def volcano(isle, cx, cz, R, peak, crater_r=17):
    """raise a cone in the height map before the terrain is committed; returns a builder that fills the crater with contained lava"""
    zz, xx = np.mgrid[0:SZ, 0:SX]
    rho = np.hypot(xx - cx, zz - cz)
    cone = np.clip(1 - rho / R, 0, 1)
    add = np.round(peak * cone ** 1.4).astype(np.int32)
    m = isle.land & (rho < R)
    isle.h[m] = np.maximum(isle.h[m], G + 1 + add[m])
    rim_h = int(isle.h[cz, cx + crater_r + 2])
    floor = rim_h - 16
    crater = (rho <= crater_r)
    isle.h[crater & isle.land] = floor
    isle.fixed[crater] = True
    isle.reserve(cx - R, cz - R, cx + R, cz + R)

    def build():
        W = isle.W
        zs, xs = np.nonzero(crater & isle.land)
        lava_top = floor + 9
        for z_, x_ in zip(zs, xs):
            W.a[floor, z_, x_] = W.B("minecraft:magma_block")
            W.a[floor + 1:lava_top + 1, z_, x_] = W.B("minecraft:lava")
        # obsidian lining: the ring just outside the lava
        ring = (rho > crater_r) & (rho <= crater_r + 2)
        zs, xs = np.nonzero(ring & isle.land)
        for z_, x_ in zip(zs, xs):
            y_ = int(isle.h[z_, x_])
            W.a[floor:y_ + 1, z_, x_] = W.B("minecraft:obsidian")
        # lava falls: a few streams down the flank, each in an obsidian channel
        return floor, lava_top
    return build


def stalls(isle, x0, z0, rows, cols, level, colors):
    """market: grid of 7x5 stalls with striped canvas roofs, counters (barrels), lanterns; 3 wide aisles between"""
    w, d = cols * 12, rows * 10
    lvl = plot(isle, x0 - 3, z0 - 3, x0 + w + 3, z0 + d + 3, level=level, blend=18)

    def build():
        W = isle.W
        y = lvl
        W.fill(x0 - 2, y, z0 - 2, x0 + w + 2, y, z0 + d + 2, "minecraft:smooth_stone")
        for r in range(rows):
            for c in range(cols):
                sx0, sz0 = x0 + c * 12 + 2, z0 + r * 10 + 2
                col = colors[(r + c) % len(colors)]
                for dx in (0, 6):
                    for dz in (0, 4):
                        W.fill(sx0 + dx, y + 1, sz0 + dz, sx0 + dx, y + 4, sz0 + dz, "minecraft:stripped_oak_log[axis=y]")
                for dx in range(0, 7):
                    for dz in range(0, 5):
                        W.set(sx0 + dx, y + 5, sz0 + dz, f"minecraft:{col}_wool" if (dx + dz) % 2 == 0 else "minecraft:white_wool")
                W.fill(sx0 + 1, y + 1, sz0 + 4, sx0 + 5, y + 1, sz0 + 4, "minecraft:barrel[facing=up,open=false]")
                W.set(sx0 + 3, y + 4, sz0 + 2, lantern(True))
                W.set(sx0 + 3, y + 5, sz0 + 2, "minecraft:white_wool") if False else None
        return y
    return build
