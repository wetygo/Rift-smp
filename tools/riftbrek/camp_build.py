"""CAMP HALF-BLOOD - builds one isle (or the Commons / Arrival / Harbor isle) as a 960 x 384 x 960 litematic.
usage:  python -m riftbrek.camp_build <isle-id> <out-dir>          (ids: zeus hera poseidon demeter athena apollo artemis ares aphrodite hephaestus hermes hestia arrival commons harbor)"""
import os, sys, json, math
import numpy as np
from .camp_lib import *
from . import camp_lib as CL
from .camp_temple import build_temple
from .camp_gods import plan_god
from . import build_common as C

GODS = ["zeus", "hera", "poseidon", "demeter", "athena", "apollo", "artemis", "ares", "aphrodite", "hephaestus", "hermes", "hestia"]
# grid: 5 columns x 3 rows of isles (canvas corners are multiples of 16), x corners / z corners in world blocks
COLX = [2192, 3696, 5200, 6704, 8208]
ROWZ = [12592, 13904, 15216]
LAYOUT = {
    "zeus": (0, 0), "hera": (1, 0), "arrival": (2, 0), "poseidon": (3, 0), "demeter": (4, 0),
    "athena": (0, 1), "apollo": (1, 1), "commons": (2, 1), "artemis": (3, 1), "ares": (4, 1),
    "aphrodite": (0, 2), "hephaestus": (1, 2), "harbor": (2, 2), "hermes": (3, 2), "hestia": (4, 2),
}
TITLE = {"zeus": "ISLE OF ZEUS", "hera": "ISLE OF HERA", "poseidon": "ISLE OF POSEIDON", "demeter": "ISLE OF DEMETER", "athena": "ISLE OF ATHENA", "apollo": "ISLE OF APOLLO",
         "artemis": "ISLE OF ARTEMIS", "ares": "ISLE OF ARES", "aphrodite": "ISLE OF APHRODITE", "hephaestus": "ISLE OF HEPHAESTUS", "hermes": "ISLE OF HERMES",
         "hestia": "ISLE OF HESTIA", "arrival": "CAMP HALF-BLOOD - ARRIVAL", "commons": "CAMP HALF-BLOOD - THE COMMONS", "harbor": "CAMP HALF-BLOOD - HARBOR"}

QZ_ = "minecraft:quartz_block"
MARBLE = dict(col="minecraft:quartz_pillar[axis=y]", base="minecraft:smooth_quartz", cap="minecraft:chiseled_quartz_block", beam="minecraft:smooth_quartz",
              floor="minecraft:smooth_quartz", inner_floor="minecraft:polished_diorite", steps="minecraft:quartz_block", stair="quartz", wall="minecraft:quartz_bricks",
              trim="minecraft:chiseled_quartz_block", roof_kind="quartz", altar="minecraft:chiseled_quartz_block", gold="minecraft:gold_block", skin="minecraft:white_concrete",
              hair="minecraft:gray_concrete", throne="minecraft:smooth_quartz", robe="minecraft:white_concrete", carpet_block="minecraft:purple_concrete", emblem=("", ""), scale=1.6)


def god_pal(**kw):
    p = dict(MARBLE); p.update(kw); return p


PAL = {
    "dionysus": god_pal(robe="minecraft:purple_concrete", carpet_block="minecraft:purple_concrete", wall="minecraft:purpur_block", roof_kind="purpur", throne="minecraft:purpur_block", hair="minecraft:brown_concrete"),
    "zeus": god_pal(wall="minecraft:quartz_bricks", robe="minecraft:light_blue_concrete", carpet_block="minecraft:yellow_concrete", roof_kind="smooth_quartz", throne="minecraft:smooth_quartz", hair="minecraft:white_concrete"),
    "hera": god_pal(robe="minecraft:purple_concrete", carpet_block="minecraft:magenta_concrete", roof_kind="purpur", wall="minecraft:purpur_block", throne="minecraft:purpur_block", hair="minecraft:brown_concrete"),
    "poseidon": god_pal(col="minecraft:prismarine_bricks", base="minecraft:dark_prismarine", cap="minecraft:sea_lantern", beam="minecraft:prismarine_bricks", floor="minecraft:prismarine_bricks", inner_floor="minecraft:dark_prismarine",
                        steps="minecraft:prismarine_bricks", stair="prismarine_brick", wall="minecraft:prismarine_bricks", trim="minecraft:dark_prismarine", roof_kind="prismarine_brick", robe="minecraft:cyan_concrete",
                        carpet_block="minecraft:blue_concrete", throne="minecraft:prismarine_bricks", hair="minecraft:cyan_concrete", altar="minecraft:sea_lantern"),
    "demeter": god_pal(col="minecraft:stripped_birch_log[axis=y]", wall="minecraft:smooth_sandstone", roof_kind="smooth_sandstone", robe="minecraft:orange_concrete", carpet_block="minecraft:green_concrete", base="minecraft:smooth_sandstone",
                       cap="minecraft:cut_sandstone", beam="minecraft:cut_sandstone", floor="minecraft:smooth_sandstone", steps="minecraft:sandstone", stair="sandstone", throne="minecraft:cut_sandstone", hair="minecraft:yellow_concrete"),
    "athena": god_pal(robe="minecraft:gray_concrete", carpet_block="minecraft:light_gray_concrete", wall="minecraft:stone_bricks", roof_kind="stone_brick", beam="minecraft:stone_bricks", throne="minecraft:stone_bricks", hair="minecraft:black_concrete"),
    "apollo": god_pal(robe="minecraft:yellow_concrete", carpet_block="minecraft:orange_concrete", wall="minecraft:quartz_bricks", roof_kind="smooth_quartz", gold="minecraft:gold_block", hair="minecraft:yellow_concrete", throne="minecraft:gold_block"),
    "artemis": god_pal(col="minecraft:stripped_spruce_log[axis=y]", wall="minecraft:spruce_planks", base="minecraft:stone_bricks", cap="minecraft:stripped_spruce_wood", beam="minecraft:spruce_planks", floor="minecraft:spruce_planks",
                       inner_floor="minecraft:stripped_spruce_log[axis=y]", steps="minecraft:stone_bricks", stair="stone_brick", roof_kind="spruce", robe="minecraft:green_concrete", carpet_block="minecraft:lime_concrete",
                       throne="minecraft:spruce_planks", hair="minecraft:brown_concrete", altar="minecraft:stone_bricks"),
    "ares": god_pal(col="minecraft:polished_blackstone_bricks", base="minecraft:blackstone", cap="minecraft:gilded_blackstone", beam="minecraft:polished_blackstone_bricks", floor="minecraft:polished_blackstone",
                    inner_floor="minecraft:polished_blackstone_bricks", steps="minecraft:blackstone", stair="polished_blackstone_brick", wall="minecraft:polished_blackstone_bricks", trim="minecraft:red_nether_bricks", roof_kind="nether_brick",
                    robe="minecraft:red_concrete", carpet_block="minecraft:red_concrete", throne="minecraft:polished_blackstone_bricks", hair="minecraft:black_concrete", altar="minecraft:red_nether_bricks"),
    "aphrodite": god_pal(robe="minecraft:pink_concrete", carpet_block="minecraft:pink_concrete", wall="minecraft:quartz_bricks", roof_kind="smooth_quartz", throne="minecraft:pink_concrete", hair="minecraft:pink_concrete"),
    "hephaestus": god_pal(col="minecraft:deepslate_bricks", base="minecraft:blackstone", cap="minecraft:copper_block", beam="minecraft:deepslate_bricks", floor="minecraft:polished_deepslate", inner_floor="minecraft:polished_deepslate",
                          steps="minecraft:deepslate_bricks", stair="deepslate_brick", wall="minecraft:deepslate_bricks", trim="minecraft:cut_copper", roof_kind="deepslate_brick", robe="minecraft:orange_concrete", carpet_block="minecraft:orange_concrete",
                          throne="minecraft:deepslate_bricks", hair="minecraft:black_concrete", altar="minecraft:copper_block"),
    "hermes": god_pal(robe="minecraft:white_concrete", carpet_block="minecraft:light_blue_concrete", roof_kind="smooth_quartz", throne="minecraft:smooth_quartz", hair="minecraft:brown_concrete", wall="minecraft:quartz_bricks"),
    "hestia": god_pal(robe="minecraft:red_concrete", carpet_block="minecraft:orange_concrete", wall="minecraft:bricks", roof_kind="brick", col="minecraft:smooth_quartz", steps="minecraft:bricks", stair="brick", beam="minecraft:bricks",
                      throne="minecraft:bricks", hair="minecraft:brown_concrete", altar="minecraft:bricks"),
}

THEME = {
    "dionysus": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:purpur_block", wall="minecraft:white_concrete", trim="minecraft:purple_concrete", roof="minecraft:purple_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:stone_bricks", hill=12, trees=("oak", "cherry")),
    "zeus": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:smooth_quartz", wall="minecraft:quartz_bricks", trim="minecraft:quartz_pillar[axis=y]", roof="minecraft:light_blue_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:stone_bricks", hill=22, trees=("oak", "birch")),
    "hera": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:purpur_block", wall="minecraft:white_concrete", trim="minecraft:purple_concrete", roof="minecraft:purple_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:stone_bricks", hill=16, trees=("cherry", "oak")),
    "poseidon": dict(top="minecraft:sand", sub="minecraft:sandstone", road="minecraft:prismarine_bricks", wall="minecraft:white_concrete", trim="minecraft:prismarine_bricks", roof="minecraft:cyan_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:prismarine_bricks", hill=12, trees=("jungle",), beach="minecraft:sand"),
    "demeter": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:dirt_path", wall="minecraft:smooth_sandstone", trim="minecraft:stripped_oak_log[axis=y]", roof="minecraft:orange_terracotta", floor="minecraft:oak_planks", foundation="minecraft:cobblestone", hill=14, trees=("oak", "birch")),
    "athena": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:stone_bricks", wall="minecraft:white_concrete", trim="minecraft:stone_bricks", roof="minecraft:gray_concrete", floor="minecraft:polished_andesite", foundation="minecraft:stone_bricks", hill=24, trees=("oak", "dark_oak")),
    "apollo": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:smooth_sandstone", wall="minecraft:white_concrete", trim="minecraft:gold_block", roof="minecraft:yellow_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:stone_bricks", hill=18, trees=("oak", "acacia")),
    "artemis": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:coarse_dirt", wall="minecraft:spruce_planks", trim="minecraft:stripped_spruce_log[axis=y]", roof="minecraft:spruce", floor="minecraft:spruce_planks", foundation="minecraft:cobblestone", hill=26, trees=("spruce", "spruce", "dark_oak"), moat=70),
    "ares": dict(top="minecraft:coarse_dirt", sub="minecraft:dirt", road="minecraft:polished_blackstone_bricks", wall="minecraft:red_concrete", trim="minecraft:polished_blackstone_bricks", roof="minecraft:black_concrete", floor="minecraft:polished_blackstone", foundation="minecraft:blackstone", hill=16, trees=("dark_oak",)),
    "aphrodite": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:pink_concrete", wall="minecraft:white_concrete", trim="minecraft:pink_concrete", roof="minecraft:pink_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:stone_bricks", hill=14, trees=("cherry", "cherry", "oak")),
    "hephaestus": dict(top="minecraft:coarse_dirt", sub="minecraft:stone", road="minecraft:polished_basalt[axis=y]", wall="minecraft:deepslate_bricks", trim="minecraft:cut_copper", roof="minecraft:black_concrete", floor="minecraft:polished_deepslate", foundation="minecraft:blackstone", hill=30, trees=("dark_oak",), stone="minecraft:deepslate"),
    "hermes": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:smooth_stone", wall="minecraft:white_concrete", trim="minecraft:light_blue_concrete", roof="minecraft:light_blue_concrete", floor="minecraft:smooth_quartz", foundation="minecraft:stone_bricks", hill=12, trees=("oak", "birch")),
    "hestia": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:bricks", wall="minecraft:white_terracotta", trim="minecraft:stripped_oak_log[axis=y]", roof="minecraft:red_terracotta", floor="minecraft:oak_planks", foundation="minecraft:bricks", hill=14, trees=("oak", "birch")),
    "arrival": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:stone_bricks", wall="minecraft:white_concrete", trim="minecraft:stripped_oak_log[axis=y]", roof="minecraft:orange_terracotta", floor="minecraft:oak_planks", foundation="minecraft:cobblestone", hill=26, trees=("oak", "pine_x")),
    "commons": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:stone_bricks", wall="minecraft:white_concrete", trim="minecraft:stripped_oak_log[axis=y]", roof="minecraft:orange_terracotta", floor="minecraft:oak_planks", foundation="minecraft:cobblestone", hill=10, trees=("oak", "birch")),
    "harbor": dict(top="minecraft:grass_block[snowy=false]", sub="minecraft:dirt", road="minecraft:stone_bricks", wall="minecraft:white_concrete", trim="minecraft:stripped_oak_log[axis=y]", roof="minecraft:blue_terracotta", floor="minecraft:oak_planks", foundation="minecraft:cobblestone", hill=8, trees=("oak", "birch")),
}
for g, t in THEME.items():
    t.setdefault("moat", 70); t.setdefault("pane", "minecraft:glass_pane[east=false,north=false,south=false,waterlogged=false,west=false]")
    t["roof"] = t["roof"].replace("minecraft:", "")
    if "_" not in t["roof"] or t["roof"].endswith(("concrete", "terracotta")):
        pass


# ---------------------------------------------------------------------- shared pieces
def roof_kind_for(T):
    """house roofs need a stair-able material: stairs exist for planks / bricks / stone, not for concrete: pick by theme"""
    return {"light_blue_concrete": "stone_brick", "purple_concrete": "purpur", "cyan_concrete": "prismarine_brick", "orange_terracotta": "brick", "gray_concrete": "stone_brick",
            "yellow_concrete": "sandstone", "spruce": "spruce_planks", "black_concrete": "polished_blackstone_brick", "pink_concrete": "cherry_planks", "red_terracotta": "brick",
            "blue_terracotta": "stone_brick"}.get(T["roof"], "stone_brick")


def stair_name(kind):
    return kind.replace("_planks", "")


def plan_district(isle, rows, x_lo, x_hi, z_lo, z_hi, skip_p=0.14, avoid=()):
    """lay out street rows and house plots; flatten each plot; returns plots [(x0,z0,w,d,facing,level)] and streets"""
    rng = isle.rng
    plots, streets = [], []
    for zs in rows:
        streets.append(((x_lo, zs), (x_hi, zs)))
        for side in (-1, 1):
            x = x_lo
            while x < x_hi - 20:
                w, d = int(rng.integers(11, 16)), int(rng.integers(9, 13))
                if side < 0:
                    z0 = zs - 5 - d; facing = "south"
                else:
                    z0 = zs + 5; facing = "north"
                x0 = x
                ok = isle.free(x0, z0, x0 + w - 1, z0 + d - 1, pad=2) and not any(a[0] - 3 <= x0 + w and x0 <= a[2] + 3 and a[1] - 3 <= z0 + d and z0 <= a[3] + 3 for a in avoid)
                if ok and rng.random() > skip_p:
                    lvl = isle.flatten(x0, z0, x0 + w - 1, z0 + d - 1, blend=7)
                    isle.reserve(x0 - 1, z0 - 1, x0 + w, z0 + d)
                    plots.append((x0, z0, w, d, facing, lvl))
                x += w + int(rng.integers(3, 6))
    return plots, streets


def build_district(isle, plots, streets):
    W, T = isle.W, isle.T
    rk = roof_kind_for(T)
    T2 = dict(T); T2["roof"] = rk; T2["ridge"] = f"minecraft:{rk}_slab[type=bottom,waterlogged=false]" if rk not in ("cherry_planks", "spruce_planks") else None
    T2["roof"] = stair_name(rk)
    if T2["ridge"] is None:
        T2["ridge"] = f"minecraft:{T2['roof']}_slab[type=bottom,waterlogged=false]"
    n = 0
    for (x0, z0, w, d, facing, lvl) in plots:
        isle.doors.append(house(W, x0, z0, lvl + 1, w, d, facing, T2, isle.rng)); n += 1
    for (a, b) in streets:
        isle.road([a, b], width=7)
    # street lanterns
    for (a, b) in streets:
        for x in range(a[0] + 8, b[0] - 8, 24):
            z = a[1] - 4
            if 0 <= x < SX and isle.land[z, x]:
                y = int(isle.h[z, x])
                W.fill(x, y + 1, z, x, y + 3, z, wall("stone_brick")); W.set(x, y + 4, z, lantern(False))
    return n


def isle_common(god, seed):
    T = THEME[god]
    isle = Isle(god, seed, T)
    isle.shape(radius=372 + (seed % 7) * 3, rough=24, hill=T["hill"], hill_wave=60)
    return isle


def avenue(isle, x, z_from, z_to, width=19):
    pts = [(x, z_from), (x, z_to)]
    isle.road(pts, width=width, mat=isle.T["road"])
    W = isle.W
    for z in range(min(z_from, z_to) + 6, max(z_from, z_to), 20):
        for dx in (-(width // 2) - 1, width // 2 + 1):
            xx = x + dx
            if isle.land[z, xx]:
                y = int(isle.h[z, xx])
                W.fill(xx, y + 1, z, xx, y + 4, z, wall("quartz") if False else wall("stone_brick")); W.set(xx, y + 5, z, lantern(False))


def causeways(isle, dirs, off=None):
    """moat crossings: a 15 wide marble causeway from the shore to the canvas edge in each requested direction (deck y = 140, flush with the beach)"""
    W = isle.W
    off = off or {}
    deck = W.B("minecraft:smooth_quartz"); edge = W.B("minecraft:quartz_slab[type=bottom,waterlogged=false]")
    wallb = W.B(wall("quartz"))
    for dname in dirs:
        o = off.get(dname, 0)
        for t in range(0, SX // 2 + 2):
            r = t
            for w in range(-7, 8):
                if dname == "north": x, z = C0 + o + w, C0 - r
                elif dname == "south": x, z = C0 + o + w, C0 + r
                elif dname == "west": x, z = C0 - r, C0 + o + w
                else: x, z = C0 + r, C0 + o + w
                if not (0 <= x < SX and 0 <= z < SZ):
                    continue
                if isle.land[z, x]:
                    # on land the causeway is just a paved road: keep the terrain level
                    if abs(w) <= 5:
                        W.a[isle.h[z, x], z, x] = deck
                    continue
                # over the moat / quay: deck at G (140), cut the quay rim open
                for y in range(FLOOR_Y, G):
                    if W.a[y, z, x] == 0:
                        W.a[y, z, x] = W.B("minecraft:stone_bricks") if y < G - 1 else W.B("minecraft:stone_bricks")
                W.a[G, z, x] = deck
                W.a[G + 1:G + 4, z, x] = 0
            # railings on both edges (only where the causeway crosses water / quay)
        for t in range(0, SX // 2 + 2):
            for w in (-8, 8):
                if dname == "north": x, z = C0 + o + w, C0 - t
                elif dname == "south": x, z = C0 + o + w, C0 + t
                elif dname == "west": x, z = C0 - t, C0 + o + w
                else: x, z = C0 + t, C0 + o + w
                if 0 <= x < SX and 0 <= z < SZ and not isle.land[z, x]:
                    W.a[G, z, x] = deck
                    W.a[G + 1, z, x] = wallb
                    if t % 16 == 0:
                        W.a[G + 2, z, x] = W.B(lantern(False))


def sign_post(isle, x, z, lines):
    y = int(isle.h[z, x])
    sign(isle.W, x, y + 1, z, lines, rot=8)


def beacon_pillar(W, x, y, z, h=30, mat="minecraft:quartz_pillar[axis=y]"):
    W.fill(x - 1, y, z - 1, x + 1, y, z + 1, "minecraft:smooth_quartz")
    W.fill(x, y + 1, z, x, y + h, z, mat)
    W.fill(x - 1, y + h, z - 1, x + 1, y + h, z + 1, "minecraft:chiseled_quartz_block")
    W.set(x, y + h + 1, z, "minecraft:sea_lantern")


# ---------------------------------------------------------------------- set pieces
# ---------------------------------------------------------------------- main isle build
def build_isle(god, out_dir, seed_base=2024):
    seed = seed_base + GODS.index(god) if god in GODS else seed_base + 20 + ["arrival", "commons", "harbor"].index(god)
    isle = isle_common(god, seed)
    T = isle.T
    P = PAL.get(god)
    log = lambda m: print("  [%s] %s" % (god, m), flush=True)
    # ---- 1. plan: temple, set pieces, district (all plots flattened before the terrain is committed)
    info = None
    if P:
        cx, zc = 480, 300
        TW, TD = 80, 160
        Lt = isle.flatten(cx - TW // 2 - 14, zc - TD // 2 - 14, cx + TW // 2 + 14, zc + TD // 2 + 46, level=None, blend=34)
        isle.reserve(cx - TW // 2 - 14, zc - TD // 2 - 14, cx + TW // 2 + 14, zc + TD // 2 + 46)
        builders = plan_god(isle, god)
    else:
        from .camp_special import plan_special
        builders = plan_special(isle, god)
    rows = {"commons": [], "harbor": [770, 806]}.get(god, [520, 560, 600, 640, 680, 720, 760, 800])
    plots, streets = plan_district(isle, rows, 130, 830, 480, 840, avoid=[(300, 280, 660, 470)] if P else [])
    isle.clamp_slopes()
    isle.commit_terrain()
    log("terrain %d land columns, %d plots" % (int(isle.land.sum()), len(plots)))
    # ---- 2. build (streets and houses first, so roads never overwrite a set piece)
    W = isle.W
    n = build_district(isle, plots, streets)
    log("%d houses" % n)
    if P:
        info = build_temple(isle, cx, zc, TW, TD, Lt, god, P)
        # the clear approach to the god must be completely empty
        assert clear_box(W, *info["front_clear"]), "%s: something stands in front of the statue" % god
        log("temple + %s statue (clear nave %s)" % (god, info["front_clear"]))
        isle.sites["temple door"] = (cx, info["fl"] + 1, info["door_z"] + 4)
        isle.sites["statue front"] = (cx, info["fl"] + 1, info["statue_z"] + 33)
        isle.sites["temple side aisle"] = (cx - 22, info["fl"] + 1, info["statue_z"] + 80)
        avenue(isle, 480, SZ - 80, zc + TD // 2 + 4)
    for b_ in builders:
        b_()
    for kind, kw in []:
        if kind == "tower":
            top = finish_tower(isle, kw["lvl"], kw["x0"], kw["z0"], kw["x1"], kw["z1"], kw["floors"], kw["fh"], kw["wall"], kw["floor"], kw["roof"], kw["stair"])
            cx_ = (kw["x0"] + kw["x1"]) // 2; cz_ = (kw["z0"] + kw["z1"]) // 2
            if kw.get("rods"):
                for dx in (-8, 0, 8):
                    for dz in (-8, 0, 8):
                        W.fill(cx_ + dx, top + 1, cz_ + dz, cx_ + dx, top + 3, cz_ + dz, "minecraft:quartz_pillar[axis=y]")
                        W.set(cx_ + dx, top + 4, cz_ + dz, "minecraft:lightning_rod[facing=up,powered=false,waterlogged=false]")
            sign(W, (kw["x0"] + kw["x1"]) // 2 + 2, kw["lvl"] + 1, kw["z1"] + 3, kw["lines"], rot=0)
            log("tower %s top y=%d" % (kw["name"], top))
        elif kind == "pergola":
            pass
    # trees away from buildings
    placed = isle.trees(260, list(T["trees"]) if "pine_x" not in T["trees"] else ["oak"], minr=60)
    log("%d trees" % placed)
    c_, r_ = LAYOUT[god]
    have = {(cc, rr) for (cc, rr) in LAYOUT.values()}
    dirs = [d for d, (dc, dr) in (("north", (0, -1)), ("south", (0, 1)), ("west", (-1, 0)), ("east", (1, 0))) if (c_ + dc, r_ + dr) in have]
    off = {"north": -14} if god == "arrival" else {}
    causeways(isle, dirs, off)
    # seeds: the centre of every causeway at the canvas edge
    for d_ in dirs:
        o_ = off.get(d_, 0)
        isle.sites["causeway " + d_] = {"north": (C0 + o_, G + 1, 2), "south": (C0 + o_, G + 1, SZ - 3), "west": (2, G + 1, C0 + o_), "east": (SX - 3, G + 1, C0 + o_)}[d_]
    return isle


def save(isle, out_dir, god):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "RIFTBREK_CAMP_%s.litematic" % god.upper())
    bits, total = isle.W.save(path, TITLE[god], "RIFTBREK Design", "960x960 isle: %s" % TITLE[god], region_name=TITLE[god])
    print("saved", path, "blocks", total, flush=True)
    json.dump(dict(sites=isle.sites, doors=isle.doors), open(path.replace(".litematic", ".sites.json"), "w"))
    return path


if __name__ == "__main__":
    god, out = sys.argv[1], sys.argv[2]
    isle = build_isle(god, out)
    save(isle, out, god)
