"""3D (oblique) renders and floor plans of every city, the HQ, the Pipeline wall and the ice boat highways, straight from the .litematic files.
usage: make_renders.py <outdir> <name> <litematic> [ground_y_first_air]   (name: city key; ground_y defaults to the new frame, 141)
Outputs per place:  RENDER_<name>_3D.png (whole place, oblique), RENDER_<name>_3D_centre.png (close-up), PLAN_<name>_ground.png / PLAN_<name>_upper.png (+ centre close-ups)."""
import sys, os, zlib
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate

COLORS = {"white": (235, 235, 240), "orange": (230, 130, 40), "magenta": (190, 70, 200), "light_blue": (110, 180, 230), "yellow": (240, 215, 60), "lime": (130, 200, 40),
          "pink": (240, 150, 190), "gray": (80, 85, 90), "light_gray": (150, 150, 155), "cyan": (30, 150, 160), "purple": (130, 50, 170), "blue": (50, 70, 170),
          "brown": (110, 70, 40), "green": (80, 110, 40), "red": (170, 45, 40), "black": (25, 25, 30)}
WOOD = {"oak": (170, 135, 80), "spruce": (95, 65, 40), "birch": (210, 200, 140), "jungle": (160, 110, 75), "acacia": (170, 90, 50), "dark_oak": (65, 45, 25),
        "mangrove": (120, 55, 50), "cherry": (230, 170, 180), "bamboo": (200, 190, 80), "crimson": (140, 50, 80), "warped": (40, 130, 120), "pale_oak": (225, 215, 205)}
BASE = {"grass_block": (80, 140, 60), "dirt": (120, 85, 55), "stone": (125, 125, 125), "cobblestone": (110, 110, 110), "deepslate": (70, 70, 78), "water": (50, 100, 220),
        "lava": (240, 110, 20), "sand": (225, 210, 150), "sandstone": (220, 200, 140), "snow_block": (245, 250, 250), "ice": (150, 190, 240), "packed_ice": (140, 175, 235),
        "blue_ice": (100, 160, 255), "obsidian": (25, 15, 40), "gold_block": (250, 210, 60), "iron_block": (210, 210, 215), "sea_lantern": (210, 240, 235),
        "quartz_block": (235, 230, 220), "glowstone": (240, 200, 110), "mycelium": (110, 90, 105), "netherrack": (110, 50, 50), "magma_block": (200, 80, 20),
        "purpur_block": (170, 120, 170), "end_stone": (220, 220, 160), "bookshelf": (150, 110, 70), "redstone_lamp": (200, 150, 80), "hay_block": (210, 180, 60),
        "tinted_glass": (80, 60, 100), "glass": (190, 220, 235), "iron_bars": (150, 150, 160), "farmland": (110, 70, 40), "mushroom_stem": (225, 215, 195),
        "red_mushroom_block": (190, 40, 40), "brown_mushroom_block": (150, 105, 70), "stone_bricks": (125, 125, 130), "deepslate_tiles": (60, 60, 70),
        "deepslate_bricks": (55, 55, 62), "polished_blackstone_bricks": (52, 48, 60), "polished_blackstone": (44, 42, 50), "blackstone": (32, 30, 36), "bedrock": (60, 60, 60)}


def colour(name):
    n = name.split(":")[1]
    if n in BASE:
        return BASE[n]
    for w, c in WOOD.items():
        if n.startswith(w + "_"):
            return c if ("leaves" not in n) else (50, 120, 50) if w not in ("cherry",) else (240, 150, 190)
    if "leaves" in n:
        return (50, 120, 50)
    best = None
    for k in sorted(COLORS, key=len, reverse=True):
        if n.startswith(k + "_") or ("_" + k + "_") in n:
            best = COLORS[k]; break
    if best:
        if "glass" in n:
            return tuple(int(0.5 * v + 110) for v in best)
        return best
    if "sandstone" in n: return (220, 200, 140)
    if "copper" in n: return (190, 110, 80)
    if "prismarine" in n: return (80, 150, 140)
    if "terracotta" in n: return (160, 95, 70)
    if "basalt" in n: return (70, 70, 75)
    if "quartz" in n: return (235, 230, 220)
    if "brick" in n: return (150, 85, 70)
    if "stone" in n or "tuff" in n or "andesite" in n or "diorite" in n or "granite" in n: return (125, 125, 125)
    h = zlib.crc32(n.encode())
    return (90 + (h & 0x3F), 90 + ((h >> 6) & 0x3F), 90 + ((h >> 12) & 0x3F))


def lut_for(pal):
    return np.array([colour(p[0]) for p in pal] + [(0, 0, 0)], dtype=np.uint8)


def oblique(a, lut, y0, y1, x0, x1, z0, z1, sc=2, path=None, title=""):
    """cabinet-oblique render of the box (painter's order far -> near); top faces light, front faces darker; fog by height"""
    sub = a[y0:y1, z0:z1, x0:x1]
    H, Z, X = sub.shape
    U, V = X + Z // 2 + 8, H + Z // 2 + 8
    canvas = np.zeros((V, U, 3), dtype=np.uint8); canvas[:] = (18, 22, 40)
    solid = sub != 0
    above_air = np.ones_like(solid)
    above_air[:-1] = ~solid[1:]
    for z in range(Z):
        sl = sub[:, z, :]
        ys, xs = np.nonzero(sl != 0)
        if len(ys) == 0:
            continue
        top = above_air[ys, z, xs]
        c = lut[sl[ys, xs]].astype(np.float32)
        shade = np.where(top, 1.0, 0.62) * (0.62 + 0.38 * (ys / max(H - 1, 1)))
        c = 255.0 * (c / 255.0) ** 0.72 * shade[:, None]
        u = xs + (Z - z) // 2
        v = V - 1 - (ys + (Z - z) // 2) - 4
        canvas[v, u] = np.clip(c, 0, 255).astype(np.uint8)
    im = Image.fromarray(canvas).resize((U * sc, V * sc), Image.NEAREST)
    if title:
        d = ImageDraw.Draw(im); d.rectangle([0, 0, 900, 22], fill=(0, 0, 0)); d.text((6, 5), title, fill=(255, 255, 255))
    if path:
        im.save(path, optimize=True)
    return im


def plan(a, lut, y, x0, x1, z0, z1, sc, path, title="", grid=64, origin=(0, 0)):
    """floor plan: the block at height y (walls, furniture, doors = gaps); empty cells show the floor below, dimmed"""
    cur = a[y, z0:z1, x0:x1]; below = a[y - 1, z0:z1, x0:x1]
    img = lut[cur].astype(np.float32)
    fl = (cur == 0)
    img[fl] = lut[below][fl].astype(np.float32) * 0.55 + np.array([30, 30, 30])
    img[fl & (below == 0)] = (12, 14, 24)
    img = np.clip(img, 0, 255).astype(np.uint8)
    im = Image.fromarray(img).resize((img.shape[1] * sc, img.shape[0] * sc), Image.NEAREST).convert("RGB")
    d = ImageDraw.Draw(im)
    for gx in range((x0 // grid + 1) * grid, x1, grid):
        d.line([((gx - x0) * sc, 0), ((gx - x0) * sc, im.size[1])], fill=(255, 255, 255), width=1)
        d.text(((gx - x0) * sc + 2, 12), "X %d" % (origin[0] + gx), fill=(255, 255, 120))
    for gz in range((z0 // grid + 1) * grid, z1, grid):
        d.line([(0, (gz - z0) * sc), (im.size[0], (gz - z0) * sc)], fill=(255, 255, 255), width=1)
        d.text((2, (gz - z0) * sc + 2), "Z %d" % (origin[1] + gz), fill=(255, 255, 120))
    d.rectangle([0, 0, 1100, 14], fill=(0, 0, 0)); d.text((4, 2), title, fill=(255, 255, 255))
    im.save(path, optimize=True)


def render_place(out, name, lit, gy=141, origin=(0, 0), title=None, wide=True):
    d, r, pal, a = validate.load_litematic(lit)
    lut = lut_for(pal)
    sy, sz, sx = a.shape
    T = title or name
    top = int(np.nonzero(a.any(axis=(1, 2)))[0].max()) + 1
    oblique(a, lut, gy - 4, min(top, gy + 130), 0, sx, 0, sz, 2 if sx <= 800 else 1, os.path.join(out, "RENDER_%s_3D.png" % name), "%s - 3D view (from the south-west, high)" % T)
    cx, cz = sx // 2, sz // 2
    h = 140
    oblique(a, lut, gy - 4, min(top, gy + 150), max(cx - h, 0), min(cx + h, sx), max(cz - h, 0), min(cz + h, sz), 4, os.path.join(out, "RENDER_%s_3D_centre.png" % name), "%s - centre close-up" % T)
    sc = 2 if sx <= 800 else 1
    plan(a, lut, gy, 0, sx, 0, sz, sc, os.path.join(out, "PLAN_%s_ground.png" % name), "%s - ground floor plan (walls = coloured blocks, gaps = doors, dim = floor)" % T, 64, origin)
    plan(a, lut, gy + 6, 0, sx, 0, sz, sc, os.path.join(out, "PLAN_%s_upper.png" % name), "%s - upper floor plan (y +6)" % T, 64, origin)
    plan(a, lut, gy, max(cx - 128, 0), min(cx + 128, sx), max(cz - 128, 0), min(cz + 128, sz), 6, os.path.join(out, "PLAN_%s_ground_centre.png" % name), "%s - ground floor, centre 256 x 256" % T, 32, origin)
    plan(a, lut, gy + 5, max(cx - 128, 0), min(cx + 128, sx), max(cz - 128, 0), min(cz + 128, sz), 6, os.path.join(out, "PLAN_%s_landmark_floor_centre.png" % name), "%s - landmark floor (y +5, above the plinth), centre 256 x 256" % T, 32, origin)
    return a, lut


def render_hq(out, lit, gy=141):
    """HQ: 3D, castle floor plans (7 floors, floor 3 = ROYAL), U1 Distribution Centre, U14..U18 living floors"""
    d, r, pal, a = validate.load_litematic(lit)
    lut = lut_for(pal)
    sy, sz, sx = a.shape
    oblique(a, lut, gy - 4, gy + 130, 0, sx, 0, sz, 2, os.path.join(out, "RENDER_HQ_3D.png"), "RIFTBREK Vanguard HQ - 3D view")
    oblique(a, lut, gy - 4, gy + 230, 250, 520, 150, 400, 4, os.path.join(out, "RENDER_HQ_castle_3D.png"), "Royal Castle - 3D close-up")
    plan(a, lut, gy, 0, sx, 0, sz, 2, os.path.join(out, "PLAN_HQ_ground.png"), "HQ ground plan", 64, (8192, 8192))
    for f in range(7):
        plan(a, lut, gy + 12 * f + 1, 280, 488, 168, 376, 5, os.path.join(out, "PLAN_HQ_castle_floor%d.png" % (f + 1)),
             "Royal Castle - floor %d%s (y %d)" % (f + 1, "  = THE ROYAL FLOOR" if f == 2 else "", gy + 12 * f + 1 - 64), 32, (8192, 8192))
    from riftbrek import layout as L
    fy = L.GROUND_TOP - 6
    plan(a, lut, fy + 1, 290, 480, 290, 480, 6, os.path.join(out, "PLAN_HQ_U1_distribution_centre.png"), "U1 ICE BOAT HIGHWAY DISTRIBUTION CENTRE (y 71)", 32, (8192, 8192))
    plan(a, lut, fy + 1, 0, sx, 0, sz, 2, os.path.join(out, "PLAN_HQ_U1_whole.png"), "U1 under the HQ: highways, hall, service ring", 64, (8192, 8192))
    for i, nm in enumerate(["UNSTABLES", "ABSTRACTERS", "VEIL", "ARCHIVIST", "WILDCARDS"]):
        y = L.level_floor(13 + i) + 1
        plan(a, lut, y, 90, 680, 90, 680, 2, os.path.join(out, "PLAN_HQ_U%d_living_%s.png" % (14 + i, nm.lower())), "U%d LIVING QUARTERS - %s (y %d)" % (14 + i, nm, y - 64), 64, (8192, 8192))
    for k, nm in ((2, "B1 security"), (6, "B5 sorter A"), (8, "B7 industry"), (9, "B8 transport")):
        y = L.level_floor(k) + 1
        plan(a, lut, y, 0, sx, 0, sz, 2, os.path.join(out, "PLAN_HQ_U%d_%s.png" % (k + 1, nm.split()[0].lower() + "_" + nm.split()[1])), "U%d (old %s) plan, y %d" % (k + 1, nm, y - 64), 64, (8192, 8192))


def render_pipeline(out, lit):
    """the Pipeline wall: whole-ring top view, a gatehouse in 3D + plan, a tower in 3D"""
    import export_sparse as es
    regs = es.load(lit, 0)
    LX, LZ = 16816, 12144
    sc = 16
    top = np.zeros((LZ // sc + 1, LX // sc + 1, 3), np.uint8); top[:] = (25, 60, 35)
    names = {}
    for (name, pal, a, px, py, pz, tiles) in regs:
        lut = lut_for(pal)
        sub = a[130:240]
        nz = sub != 0
        hh = np.where(nz.any(axis=0), 110 - np.argmax(nz[::-1], axis=0), 0)
        zi, xi = np.indices(hh.shape)
        blk = sub[np.clip(hh - 1, 0, 109), zi, xi]
        c = lut[blk]
        sz_, sx_ = hh.shape
        ys = (np.arange(sz_) + pz) // sc; xs = (np.arange(sx_) + px) // sc
        top[np.ix_(ys, xs)] = np.where((hh > 0)[..., None], c, top[np.ix_(ys, xs)])
        names[name] = (a, pal, px, pz)
    im = Image.fromarray(top).resize((top.shape[1] * 1, top.shape[0] * 1), Image.NEAREST)
    d = ImageDraw.Draw(im)
    P0 = (-2736, -624)
    px_ = lambda X, Z: ((X - P0[0]) / sc, (Z - P0[1]) / sc)
    d.rectangle([px_(-2736, -624), px_(14079, 11519)], outline=(190, 120, 255), width=5)          # the wall (drawn 5 px thick so it can be seen)
    from riftbrek import build_highway as H
    for (axis, c, a0, a1, nm) in H.TRUNKS:
        (x0_, y0_), (x1_, y1_) = (px_(a0, c), px_(a1, c)) if axis == "x" else (px_(c, a0), px_(c, a1))
        d.line([(x0_, y0_), (x1_, y1_)], fill=(90, 190, 255), width=2)
    for nm, (bx0, bz0, bx1, bz1) in list(H.BOXES.items()) + [("hq", (8192, 8192, 8959, 8959))]:
        d.rectangle([px_(bx0, bz0), px_(bx1, bz1)], outline=(255, 200, 80), width=1)
        d.text(px_(bx0 + 20, bz0 + 20), nm.upper(), fill=(255, 230, 150))
    for (gx, gz, lab) in ((5666, -621, "N GATE"), (5666, 11516, "S GATE"), (-2733, 5442, "W GATE"), (14076, 5442, "E GATE")):
        d.ellipse([px_(gx - 120, gz - 120), px_(gx + 120, gz + 120)], outline=(255, 80, 80), width=2); d.text(px_(gx + 150, gz + 40), lab, fill=(255, 150, 150))
    d.rectangle([0, 0, 760, 14], fill=(0, 0, 0)); d.text((4, 2), "THE PIPELINE - whole ring (purple), cities (gold), ice boat highways (blue); X -2736..14079, Z -624..11519; 1 px = 16 blocks", fill=(255, 255, 255))
    im.save(os.path.join(out, "PLAN_PIPELINE_whole_ring.png"), optimize=True)
    a, pal, px, pz = names["Pipeline North"]
    lut = lut_for(pal)
    gx = LX // 2 - 6
    oblique(a, lut, 136, 240, gx - 90, gx + 90, 0, 16, 8, os.path.join(out, "RENDER_PIPELINE_north_gate_3D.png"), "THE PIPELINE - north gatehouse (3D)")
    plan(a, lut, 142, gx - 40, gx + 40, 0, 16, 16, os.path.join(out, "PLAN_PIPELINE_north_gate_ground.png"), "THE PIPELINE - north gatehouse, ground plan", 16, (-2736, -624))
    plan(a, lut, 212, gx - 120, gx + 120, 0, 16, 6, os.path.join(out, "PLAN_PIPELINE_north_wall_deck.png"), "THE PIPELINE - wall top (deck + rail line + towers), north side", 32, (-2736, -624))
    oblique(a, lut, 136, 255, 60, 140, 0, 16, 8, os.path.join(out, "RENDER_PIPELINE_tower_3D.png"), "THE PIPELINE - corner tower + wall (3D)")
    for fl in (142, 150, 159, 168):
        plan(a, lut, fl, 0, 40, 0, 16, 16, os.path.join(out, "PLAN_PIPELINE_corner_tower_y%d.png" % (fl - 64)), "THE PIPELINE - corner tower floor plan (y %d)" % (fl - 64), 8, (-2736, -624))


def render_highways(out, lit):
    import export_sparse as es
    regs = es.load(lit, 0)
    from riftbrek import layout as L
    fy = L.GROUND_TOP - 6
    for (name, pal, a, px, py, pz, tiles) in regs[:1]:
        lut = lut_for(pal)
        sz_, sx_ = a.shape[1], a.shape[2]
        oblique(a, lut, fy - 1, L.GROUND_TOP, 0, min(sx_, 96), 12, 18, 16, os.path.join(out, "RENDER_HIGHWAY_tunnel_3D.png"), "Ice boat highway - tunnel (3D cut-away: blue ice lane, walkways, lanterns)")
        oblique(a, lut, fy - 1, L.GROUND_TOP + 8, 0, min(sx_, 128), 0, min(sz_, 32), 8, os.path.join(out, "RENDER_HIGHWAY_surface_3D.png"), "Ice boat highway - surface boulevard above the buried tunnel")
        plan(a, lut, fy + 1, 0, min(sx_, 256), 0, min(sz_, 64), 6, os.path.join(out, "PLAN_HIGHWAY_tunnel.png"), "Ice boat highway tunnel plan (blue ice lane, walkways, lanterns)", 32, (px, pz))


if __name__ == "__main__":
    out, name, lit = sys.argv[1:4]
    gy = int(sys.argv[4]) if len(sys.argv) > 4 else 141
    ox = int(sys.argv[5]) if len(sys.argv) > 5 else 0
    oz = int(sys.argv[6]) if len(sys.argv) > 6 else 0
    os.makedirs(out, exist_ok=True)
    render_place(out, name, lit, gy, (ox, oz))
    print("rendered", name)
