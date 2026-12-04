"""Blender (bpy) renders of the ACTUAL exported blocks of the Vanguard Exchange: reads the Anvil region files, meshes the real block states
(full cubes, slabs, stairs, carpets, thin doors / signs, crops ...) and renders an exterior view and cutaway views with Cycles.
usage: render_exchange_blender.py <region dir> <out dir> [exterior|ground|upper|all] [samples] [width]
Cutaways hide roofs / upper decks ONLY in the render scene (the exported world is never touched)."""
import sys, os, math, time
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import audit_exchange as AE
import make_renders as M
import bpy

BOX = (8344, 8543, 70, 106, 8606, 8785)           # world X0 X1 Y0 Y1 Z0 Z1 read from the save
EX0, EZ0 = 8400, 8640

OVR = {"waxed_weathered_cut_copper": (118, 168, 140), "waxed_weathered_cut_copper_slab": (118, 168, 140), "grass_block": (98, 152, 62), "dirt_path": (150, 120, 70),
       "polished_blackstone_bricks": (46, 44, 56), "polished_blackstone": (40, 38, 48), "deepslate_tiles": (52, 52, 60), "smooth_stone": (150, 150, 152),
       "light_blue_stained_glass": (120, 190, 235), "glass": (200, 225, 235), "bricks": (160, 85, 70), "dark_oak_planks": (70, 48, 28), "spruce_planks": (110, 80, 50),
       "gray_carpet": (80, 82, 90), "farmland": (95, 62, 38), "water": (55, 105, 225), "wheat": (205, 190, 80), "carrots": (230, 140, 40), "potatoes": (120, 160, 70),
       "beetroots": (170, 40, 60), "yellow_concrete": (240, 200, 40), "gray_concrete": (65, 68, 72), "stone_bricks": (125, 125, 130), "cherry_leaves": (240, 160, 190),
       "oak_leaves": (60, 130, 50), "dirt": (120, 85, 55), "stone": (125, 125, 125)}
EMIT = {"sea_lantern": 10.0, "lantern": 14.0, "campfire": 8.0, "glowstone": 10.0, "candle": 6.0}
GLASSES = ("glass", "light_blue_stained_glass")


def rgb(name):
    n = name.split(":", 1)[1]
    if n in OVR:
        c = OVR[n]
    else:
        c = M.colour(name)
    return tuple(((v / 255.0) ** 2.2) for v in c)


def boxes(n, pr):
    """list of (x0,y0,z0,x1,y1,z1) sub-boxes of the unit cell for the real block shape"""
    if n.endswith("_slab"):
        t = pr.get("type", "bottom")
        return [(0, 0, 0, 1, 1, 1)] if t == "double" else [(0, 0.5, 0, 1, 1, 1)] if t == "top" else [(0, 0, 0, 1, 0.5, 1)]
    if n.endswith("_stairs"):
        top = pr.get("half") == "top"; f = pr.get("facing", "north")
        base = (0, 0.5, 0, 1, 1, 1) if top else (0, 0, 0, 1, 0.5, 1)
        y0, y1 = (0, 0.5) if top else (0.5, 1)
        back = {"north": (0, y0, 0, 1, y1, 0.5), "south": (0, y0, 0.5, 1, y1, 1), "west": (0, y0, 0, 0.5, y1, 1), "east": (0.5, y0, 0, 1, y1, 1)}[f]
        return [base, back]
    if n.endswith("_carpet"):
        return [(0, 0, 0, 1, 0.0625, 1)]
    if n.endswith("_door"):
        f = pr.get("facing", "north"); op = pr.get("open") == "true"; hinge = pr.get("hinge", "left")
        d = {"north": 2, "south": 0, "east": 3, "west": 1}[f]
        if op:
            d = (d + (1 if hinge == "left" else 3)) % 4
        return [{0: (0, 0, 0, 1, 1, 0.1875), 1: (0.8125, 0, 0, 1, 1, 1), 2: (0, 0, 0.8125, 1, 1, 1), 3: (0, 0, 0, 0.1875, 1, 1)}[d]]
    if n.endswith("_trapdoor"):
        return [(0, 0, 0, 1, 0.1875, 1)] if pr.get("open") != "true" else [(0, 0, 0, 1, 1, 0.1875)]
    if n.endswith("_wall_sign"):
        f = pr.get("facing", "north")
        return [{"north": (0, 0.28, 0.875, 1, 0.78, 1), "south": (0, 0.28, 0, 1, 0.78, 0.125), "east": (0, 0.28, 0, 0.125, 0.78, 1), "west": (0.875, 0.28, 0, 1, 0.78, 1)}[f]]
    if n.endswith("_bed"):
        return [(0, 0, 0, 1, 0.5625, 1)]
    if n == "ladder":
        f = pr.get("facing", "north")
        return [{"north": (0, 0, 0.875, 1, 1, 1), "south": (0, 0, 0, 1, 1, 0.125), "east": (0, 0, 0, 0.125, 1, 1), "west": (0.875, 0, 0, 1, 1, 1)}[f]]
    if n in ("lantern",):
        return [(0.3, 0.45 if pr.get("hanging") == "true" else 0, 0.3, 0.7, 0.95 if pr.get("hanging") == "true" else 0.5, 0.7)]
    if n == "candle":
        return [(0.4, 0, 0.4, 0.6, 0.35, 0.6)]
    if n.startswith("potted_") or n == "flower_pot":
        return [(0.32, 0, 0.32, 0.68, 0.7, 0.68)]
    if n in ("wheat", "carrots", "potatoes", "beetroots"):
        return [(0.1, 0, 0.1, 0.9, 0.75, 0.9)]
    if n in ("poppy", "cornflower", "allium", "azure_bluet", "short_grass", "tall_grass", "fern"):
        return [(0.35, 0, 0.35, 0.65, 0.55, 0.65)]
    if n == "farmland":
        return [(0, 0, 0, 1, 0.9375, 1)]
    if n == "dirt_path":
        return [(0, 0, 0, 1, 0.9375, 1)]
    if n == "water":
        return [(0, 0, 0, 1, 0.875, 1)]
    if n in ("hopper",):
        return [(0, 0.625, 0, 1, 1, 1), (0.3, 0, 0.3, 0.7, 0.625, 0.7)]
    if n in ("cauldron", "water_cauldron"):
        return [(0, 0, 0, 1, 0.9, 1)]
    if n in ("bell", "lectern"):
        return [(0.1, 0, 0.1, 0.9, 0.9, 0.9)]
    if n in ("anvil",):
        return [(0.15, 0, 0.15, 0.85, 0.9, 0.85)]
    if n in ("brewing_stand",):
        return [(0.35, 0, 0.35, 0.65, 0.85, 0.65)]
    if n.endswith("_banner") or n.endswith("_button") or n.endswith("_wall_banner"):
        return [(0.3, 0.3, 0.3, 0.7, 0.7, 0.7)]
    return None


def load():
    a, pal = AE.read_world_box(sys.argv[1], *BOX)
    return a, pal


def build_meshes(a, pal, cut):
    """cut: function(ex, ey, ez, name) -> True if the block is hidden in this render scene"""
    X0, X1, Y0, Y1, Z0, Z1 = BOX
    Yn, Zn, Xn = a.shape
    names = [p[0] for p in pal]
    short = [p[0].split(":", 1)[1] for p in pal]
    cls = np.zeros(len(pal), np.int8)                 # 0 air, 1 opaque cube, 2 glass cube, 3 partial, 4 invisible
    for i, (nm, pr) in enumerate(pal):
        n = short[i]
        if n in ("air", "cave_air", "void_air", "light", "barrier"):
            cls[i] = 0
        elif n in GLASSES:
            cls[i] = 2
        elif boxes(n, pr) is not None:
            cls[i] = 3
        else:
            cls[i] = 1
    colors = np.array([rgb(n) for n in names], np.float32)
    emis = np.array([EMIT.get(short[i], 0.0) for i in range(len(pal))], np.float32)
    # apply the cut
    A = a.copy()
    ys, zs, xs = np.mgrid[0:Yn, 0:Zn, 0:Xn]
    hide = cut(xs + X0 - EX0, ys + Y0 - 76, zs + Z0 - EZ0)
    A[hide] = 0
    c = cls[A]
    solid = (c == 1)
    transp = (c == 0) | (c == 2) | (c == 3)
    quads = {"op": [], "gl": [], "em": []}

    def add(kind, verts, col, em):
        quads[kind].append((verts, col, em))

    faces = [((1, 0, 0), [(1, 0, 0), (1, 1, 0), (1, 1, 1), (1, 0, 1)], 0.82), ((-1, 0, 0), [(0, 0, 1), (0, 1, 1), (0, 1, 0), (0, 0, 0)], 0.82),
             ((0, 1, 0), [(0, 1, 0), (0, 1, 1), (1, 1, 1), (1, 1, 0)], 1.0), ((0, -1, 0), [(0, 0, 1), (0, 0, 0), (1, 0, 0), (1, 0, 1)], 0.5),
             ((0, 0, 1), [(1, 0, 1), (1, 1, 1), (0, 1, 1), (0, 0, 1)], 0.9), ((0, 0, -1), [(0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 0, 0)], 0.72)]
    out = {"op": ([], []), "gl": ([], []), "em": ([], [])}      # (verts list, colour list)
    # --- opaque + glass full cubes, vectorised face culling
    for kindmask, key in ((solid, "op"), ((c == 2), "gl")):
        for (d, quad, sh) in faces:
            dx, dy, dz = d
            nb = np.zeros_like(transp)
            ssl = [slice(None)] * 3
            src = [slice(None)] * 3; dst = [slice(None)] * 3
            # neighbour transparency in direction d
            nbt = np.ones_like(transp)                        # outside the box counts as transparent
            def sl(k, s):
                return slice(max(s, 0), Yn + min(s, 0)) if k == 0 else slice(max(s, 0), Zn + min(s, 0)) if k == 1 else slice(max(s, 0), Xn + min(s, 0))
            o = {0: dy, 1: dz, 2: dx}
            a_src = tuple(sl(k, o[k]) for k in range(3)); a_dst = tuple(sl(k, -o[k]) for k in range(3))
            t2 = (transp if key == "op" else (transp & (c != 2)))
            nbt[a_dst] = t2[a_src]
            m = kindmask & nbt
            yy, zz, xx = np.nonzero(m)
            if len(yy) == 0:
                continue
            ids = A[yy, zz, xx]
            col = colors[ids] * sh
            col = col * (0.93 + 0.07 * (((xx * 7 + yy * 13 + zz * 5) % 5) / 4.0))[:, None]       # per-block brightness variation
            q = np.array(quad, np.float32)                    # 4 x 3 (x,y,z)
            base = np.stack([xx + X0, yy + Y0, zz + Z0], 1).astype(np.float32)
            verts = base[:, None, :] + q[None, :, :]
            e = emis[ids]
            for kind, sel in (("op", e == 0), ("em", e > 0)) if key == "op" else (("gl", np.ones(len(ids), bool)),):
                if sel.any():
                    out[kind][0].append(verts[sel]); out[kind][1].append((col[sel], e[sel]))
    # --- partial blocks: python loop
    yy, zz, xx = np.nonzero(c == 3)
    pv, pc = [], []
    for y, z, x in zip(yy, zz, xx):
        idx = A[y, z, x]; nm = short[idx]; bx = boxes(nm, pal[idx][1])
        e = emis[idx]
        for (x0, y0, z0, x1, y1, z1) in bx:
            for (d, quad, sh) in faces:
                v = np.array(quad, np.float32)
                v = np.array([[x0 if q[0] == 0 else x1, y0 if q[1] == 0 else y1, z0 if q[2] == 0 else z1] for q in quad], np.float32) + np.array([x + X0, y + Y0, z + Z0], np.float32)
                kind = "em" if e > 0 else ("gl" if nm in GLASSES else "op")
                out[kind][0].append(v[None]); out[kind][1].append((np.array([colors[idx] * sh], np.float32), np.array([e], np.float32)))
    return out


def make_object(name, verts_list, cols_list, kind):
    if not verts_list:
        return None
    V = np.concatenate(verts_list, 0)                         # n x 4 x 3
    C = np.concatenate([c for c, e in cols_list], 0); E = np.concatenate([e for c, e in cols_list], 0)
    n = V.shape[0]
    mesh = bpy.data.meshes.new(name)
    mesh.vertices.add(n * 4)
    mesh.vertices.foreach_set("co", V.reshape(-1))
    mesh.loops.add(n * 4)
    mesh.loops.foreach_set("vertex_index", np.arange(n * 4, dtype=np.int32))
    mesh.polygons.add(n)
    mesh.polygons.foreach_set("loop_start", np.arange(n, dtype=np.int32) * 4)
    mesh.polygons.foreach_set("loop_total", np.full(n, 4, np.int32))
    mesh.update(calc_edges=True)
    ca = mesh.color_attributes.new("col", "FLOAT_COLOR", "CORNER")
    cc = np.repeat(C, 4, axis=0)
    rgba = np.concatenate([cc, np.ones((cc.shape[0], 1), np.float32)], 1)
    ca.data.foreach_set("color", rgba.reshape(-1))
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)
    mat = bpy.data.materials.new(name + "_mat"); mat.use_nodes = True
    nt = mat.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); att = nt.nodes.new("ShaderNodeVertexColor"); att.layer_name = "col"
    if kind == "op":
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled"); bsdf.inputs["Roughness"].default_value = 0.85
        nt.links.new(att.outputs["Color"], bsdf.inputs["Base Color"]); nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    elif kind == "em":
        em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 6.0
        nt.links.new(att.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    else:
        bsdf = nt.nodes.new("ShaderNodeBsdfGlass"); bsdf.inputs["IOR"].default_value = 1.05; bsdf.inputs["Roughness"].default_value = 0.05
        mix = nt.nodes.new("ShaderNodeMixShader"); tr = nt.nodes.new("ShaderNodeBsdfTransparent")
        nt.links.new(att.outputs["Color"], bsdf.inputs["Color"])
        mix.inputs["Fac"].default_value = 0.55
        nt.links.new(tr.outputs["BSDF"], mix.inputs[1]); nt.links.new(bsdf.outputs["BSDF"], mix.inputs[2]); nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    obj.data.materials.append(mat)
    return obj


def setup_scene(cam_loc, look_at, lens=None, ortho=None, res=(2000, 1300), samples=48, sun=(55, 38), sun_strength=4.0):
    sc = bpy.context.scene
    sc.render.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = samples
    sc.cycles.use_denoising = True
    sc.cycles.max_bounces = 6; sc.cycles.transparent_max_bounces = 8
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.film_transparent = False
    try:
        sc.view_settings.view_transform = 'AgX'; sc.view_settings.exposure = -0.9; sc.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        sc.view_settings.view_transform = 'Standard'; sc.view_settings.exposure = -1.0
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    bg = nt.nodes.new("ShaderNodeBackground"); wo = nt.nodes.new("ShaderNodeOutputWorld")
    sky = nt.nodes.new("ShaderNodeTexSky"); sky.sky_type = "MULTIPLE_SCATTERING" if hasattr(sky, "sky_type") else "NISHITA"
    try:
        sky.sun_elevation = math.radians(sun[0]); sky.sun_rotation = math.radians(sun[1]); sky.sun_disc = False
    except Exception:
        pass
    nt.links.new(sky.outputs["Color"], bg.inputs["Color"]); nt.links.new(bg.outputs["Background"], wo.inputs["Surface"])
    bg.inputs["Strength"].default_value = 0.6
    sd = bpy.data.lights.new("sun", "SUN"); sd.energy = sun_strength; sd.angle = math.radians(2.0)
    so = bpy.data.objects.new("sun", sd); bpy.context.collection.objects.link(so)
    so.rotation_euler = (math.radians(90 - sun[0]), 0, math.radians(sun[1] + 180))
    cd = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cd); bpy.context.collection.objects.link(co)
    co.location = cam_loc
    d = np.array(look_at) - np.array(cam_loc)
    yaw = math.atan2(d[0], -d[1]) if False else None
    from mathutils import Vector
    direction = Vector(look_at) - Vector(cam_loc)
    co.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
    if ortho:
        cd.type = "ORTHO"; cd.ortho_scale = ortho
    else:
        cd.lens = lens or 28
    sc.camera = co
    return sc


def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def to_blender(x, y, z):
    """Minecraft (x east, y up, z south) -> Blender (x east, y north = -z, z up)"""
    return (x, -z, y)


def swap_mesh_axes(objs):
    pass


def render(a, pal, out_png, cut, cam, look, samples, width, ortho=None, lens=28, sun=(55, 38)):
    clear()
    data = build_meshes(a, pal, cut)
    for kind in ("op", "em", "gl"):
        vl, cl = data[kind]
        if vl:
            # convert axes: (x, y, z)mc -> (x, -z, y)bl
            vl2 = [np.stack([v[..., 0], -v[..., 2], v[..., 1]], -1) for v in vl]
            # reversing the winding after the axis swap keeps normals outward
            vl2 = [v[:, ::-1, :] for v in vl2]
            make_object("mesh_" + kind, vl2, cl, kind)
    h = int(width * 0.65)
    setup_scene(to_blender(*cam), to_blender(*look), lens=lens, ortho=ortho, res=(width, h), samples=samples, sun=sun)
    bpy.context.scene.render.filepath = out_png
    t = time.time()
    bpy.ops.render.render(write_still=True)
    print("rendered", out_png, "%.0fs" % (time.time() - t), flush=True)


# --- cut functions (render scene only) -------------------------------------------------------------------------------------
FOOT = {"Q": (44, 79, 4, 26), "C": (4, 38, 4, 26), "F": (46, 81, 38, 66), "G": (16, 36, 38, 82)}


def cut_ground(ex, ey, ez):
    h = np.zeros(ex.shape, bool)
    for k, lim in (("Q", 5), ("C", 6), ("F", 7), ("G", 7)):
        x0, x1, z0, z1 = FOOT[k]
        h |= (ex >= x0 - 1) & (ex <= x1 + 1) & (ez >= z0 - 1) & (ez <= z1 + 1) & (ey >= lim)
    # chimneys / trees do not matter; leave them
    return h


def cut_upper(ex, ey, ez):
    h = np.zeros(ex.shape, bool)
    for k, lim in (("Q", 10), ("C", 12), ("F", 8), ("G", 99)):
        x0, x1, z0, z1 = FOOT[k]
        h |= (ex >= x0 - 1) & (ex <= x1 + 1) & (ez >= z0 - 1) & (ez <= z1 + 1) & (ey >= lim)
    return h


def cut_none(ex, ey, ez):
    return np.zeros(ex.shape, bool)


if __name__ == "__main__":
    reg, outdir = sys.argv[1], sys.argv[2]
    which = sys.argv[3] if len(sys.argv) > 3 else "all"
    samples = int(sys.argv[4]) if len(sys.argv) > 4 else 48
    width = int(sys.argv[5]) if len(sys.argv) > 5 else 2000
    os.makedirs(outdir, exist_ok=True)
    sys.argv = [sys.argv[0], reg]
    a, pal = load()
    cx, cz = EX0 + 46, EZ0 + 46
    if which in ("exterior", "all"):
        render(a, pal, os.path.join(outdir, "RIFTBREK_Vanguard_Exchange.png"), cut_none, (EX0 + 125, 76 + 78, EZ0 + 150), (cx - 6, 80, cz - 4), samples, width, lens=24)
    if which in ("ground", "all"):
        render(a, pal, os.path.join(outdir, "RIFTBREK_Vanguard_Exchange_Cutaway_ground.png"), cut_ground, (cx + 30, 76 + 190, cz + 36), (cx, 77, cz + 2), samples, width, ortho=None, lens=24, sun=(70, 20))
    if which in ("upper", "all"):
        render(a, pal, os.path.join(outdir, "RIFTBREK_Vanguard_Exchange_Cutaway_upper.png"), cut_upper, (cx + 30, 76 + 190, cz + 36), (cx, 80, cz + 2), samples, width, ortho=None, lens=24, sun=(70, 20))
