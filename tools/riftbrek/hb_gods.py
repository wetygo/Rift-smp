"""Facilities of the twelve Olympian isles (05_OLYMPIAN_ISLES.md) - what stands on each island besides the temple, the leader complex, the arrival platform and the maintenance access.
Slots (isle canvas 320 x 320, centre 160,160, dry land radius ~140; plots are checked to be on land):
    S  x  85..205  z 205..255      W  x  40..120  z 120..195      E  x 205..285  z 100..170
Every builder is a closure run after the terrain is committed.  Machines that are only models are labelled in docs/HALF_BLOODS.md (static checked, not runtime tested)."""
from .camp_lib import *
from .camp_pieces import *
from .camp_gods import library_interior, forge_interior, kitchen_interior
from . import build_common as C
import numpy as np

NOTE_INSTR = [("minecraft:stone", "basedrum"), ("minecraft:sand", "snare"), ("minecraft:glass", "hat"), ("minecraft:clay", "flute"), ("minecraft:gold_block", "bell"),
              ("minecraft:packed_ice", "chime"), ("minecraft:bone_block", "xylophone"), ("minecraft:iron_block", "iron_xylophone"), ("minecraft:soul_sand", "cow_bell"),
              ("minecraft:hay_block", "banjo"), ("minecraft:glowstone", "pling"), ("minecraft:white_wool", "guitar"), ("minecraft:oak_planks", "bass"), ("minecraft:emerald_block", "bit")]


# ------------------------------------------------------------------------------------------ interiors
def i_notes(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for r, z in enumerate(range(iz0 + 4, iz1 - 3, 3)):
        blk, ins = NOTE_INSTR[r % len(NOTE_INSTR)]
        W.fill(ix0 + 3, y0, z, ix1 - 3, y0, z, blk)
        for k, x in enumerate(range(ix0 + 3, ix1 - 2, 2)):
            W.set(x, y0 + 1, z, f"minecraft:note_block[instrument={ins},note={(k * 3 + r) % 25},powered=false]")     # air above every note block (it needs it to sound)
    W.set((ix0 + ix1) // 2, y0 + 1, iz0 + 1, "minecraft:jukebox[has_record=false]")


def i_carto(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 4):
        W.set(x, y0 + 1, iz0 + 1, "minecraft:cartography_table"); W.set(x + 1, y0 + 1, iz0 + 1, "minecraft:lectern[facing=south,has_book=false,powered=false]")
        W.set(x + 2, y0 + 1, iz0 + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]")
    W.fill((ix0 + ix1) // 2 - 6, y0 + 1, (iz0 + iz1) // 2 - 3, (ix0 + ix1) // 2 + 6, y0 + 1, (iz0 + iz1) // 2 + 3, "minecraft:spruce_planks")


def i_strategy(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    cx, cz = (ix0 + ix1) // 2, (iz0 + iz1) // 2
    pat = ["minecraft:green_terracotta", "minecraft:blue_terracotta", "minecraft:yellow_terracotta", "minecraft:brown_terracotta"]
    for dx in range(-9, 10):
        for dz in range(-5, 6):
            W.set(cx + dx, y0 + 1, cz + dz, pat[(abs(dx) // 3 + abs(dz) // 3) % 4])
    for (dx, dz) in ((-10, -6), (10, -6), (-10, 6), (10, 6)):
        W.set(cx + dx, y0 + 1, cz + dz, "minecraft:red_banner[rotation=0]")
    for x in range(cx - 8, cx + 9, 4):
        W.set(x, y0 + 1, cz - 7, st("oak", "south")); W.set(x, y0 + 1, cz + 7, st("oak", "north"))


def i_enchant(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for cx in range(ix0 + 5, ix1 - 4, 9):
        cz = (iz0 + iz1) // 2
        W.set(cx, y0 + 1, cz, "minecraft:enchanting_table")
        for dx in range(-2, 3):
            for dz in range(-2, 3):
                if max(abs(dx), abs(dz)) == 2 and not (abs(dx) == 2 and abs(dz) == 2):
                    W.set(cx + dx, y0 + 1, cz + dz, "minecraft:bookshelf"); W.set(cx + dx, y0 + 2, cz + dz, "minecraft:bookshelf")      # one air block between table and shelves


def i_equip(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 5):
        W.set(x, y0 + 1, iz0 + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(x + 1, y0 + 1, iz0 + 1, "minecraft:anvil[facing=east]")
        W.set(x + 2, y0 + 1, iz0 + 1, "minecraft:grindstone[face=floor,facing=south]"); W.set(x + 3, y0 + 1, iz0 + 1, "minecraft:smithing_table")
        W.set(x, y0 + 1, iz1 - 1, "minecraft:barrel[facing=up,open=false]"); W.set(x + 1, y0 + 1, iz1 - 1, "minecraft:barrel[facing=up,open=false]")


def i_beds(isle, ix0, y0, iz0, ix1, iz1, H, color="red"):
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 4):
        bed(W, x, y0 + 1, iz0 + 1, "south", color); bed(W, x, y0 + 1, iz1 - 2, "north", color)
        W.set(x + 1, y0 + 1, iz0 + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]") if False else None


def i_gallery(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    rng = isle.rng
    cols = ["red", "orange", "yellow", "lime", "cyan", "blue", "purple", "pink", "white", "black"]
    for x in range(ix0 + 6, ix1 - 6, 14):                     # framed wool mosaics on the north wall, benches facing them
        for dx in range(10):
            for dy in range(6):
                W.set(x + dx, y0 + 3 + dy, iz0 - 0, f"minecraft:{cols[int(rng.integers(len(cols)))]}_wool") if False else None
        pic = rng.integers(0, len(cols), size=(6, 10))
        for dx in range(10):
            for dy in range(6):
                W.set(x + dx, y0 + 3 + dy, iz0, f"minecraft:{cols[pic[dy, dx]]}_concrete")
        W.fill(x + 2, y0 + 1, iz0 + 6, x + 7, y0 + 1, iz0 + 6, st("quartz", "north"))


def i_trade(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 4, ix1 - 3, 6):
        W.fill(x, y0 + 1, iz0 + 4, x + 3, y0 + 1, iz0 + 4, "minecraft:barrel[facing=up,open=false]")
        W.set(x + 1, y0 + 2, iz0 + 4, "minecraft:lectern[facing=south,has_book=false,powered=false]")
        W.fill(x, y0 + 1, iz1 - 4, x + 3, y0 + 1, iz1 - 4, "minecraft:chest[facing=north,type=single,waterlogged=false]")


def i_theater(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    cx = (ix0 + ix1) // 2
    W.fill(ix0 + 2, y0 + 1, iz0 + 1, ix1 - 2, y0 + 3, iz0 + 8, "minecraft:oak_planks")             # stage 3 high at the north wall
    for k in range(min(8, (iz1 - iz0 - 14) // 2)):                                                # raked seating: every row one block higher (each step is 1 up)
        z = iz0 + 12 + k * 2
        W.fill(ix0 + 2, y0, z, ix1 - 2, y0 + k, z + 1, "minecraft:red_terracotta")
        for x in range(ix0 + 2, ix1 - 1):
            if abs(x - cx) > 2:
                W.set(x, y0 + k + 1, z, st("oak", "north"))
    for xx in (cx - 14, cx + 14):
        W.fill(xx, y0 + 1, iz0 + 2, xx, y0 + 12, iz0 + 2, "minecraft:red_wool")                  # curtains


def i_admin(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 4, ix1 - 3, 6):
        for z in range(iz0 + 4, iz1 - 3, 7):
            W.set(x, y0 + 1, z, "minecraft:lectern[facing=south,has_book=false,powered=false]"); W.set(x, y0 + 1, z + 2, st("oak", "north"))
    W.fill(ix0 + 1, y0 + 1, iz0 + 1, ix0 + 1, y0 + 4, iz1 - 1, "minecraft:bookshelf")


def i_greenhouse(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 2, ix1 - 1):
        ph = (x - ix0) % 7
        for z in range(iz0 + 2, iz1 - 1):
            if ph == 3:
                W.set(x, y0, z, "minecraft:water"); W.set(x, y0 - 1, z, "minecraft:stone_bricks")
            else:
                W.set(x, y0, z, "minecraft:farmland[moisture=7]")
                W.set(x, y0 + 1, z, ["minecraft:wheat[age=7]", "minecraft:carrots[age=7]", "minecraft:potatoes[age=7]"][((x - ix0) // 7 + (z - iz0) // 8) % 3])
    for z in (iz0 + 1, iz1 - 1):
        for x in range(ix0 + 2, ix1 - 1):
            if (x - ix0) % 7 == 3:
                W.set(x, y0, z, "minecraft:stone_bricks")


def i_seed_store(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 2, ix1 - 2, 3):
        W.fill(x, y0 + 1, iz0 + 1, x, y0 + 2, iz0 + 1, "minecraft:barrel[facing=up,open=false]"); W.fill(x, y0 + 1, iz1 - 1, x, y0 + 2, iz1 - 1, "minecraft:barrel[facing=up,open=false]")


def i_diplomacy(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    cx, cz = (ix0 + ix1) // 2, (iz0 + iz1) // 2
    W.fill(cx - 10, y0 + 1, cz - 2, cx + 10, y0 + 1, cz + 2, "minecraft:dark_oak_planks")
    for x in range(cx - 9, cx + 10, 3):
        W.set(x, y0 + 1, cz - 4, st("dark_oak", "south")); W.set(x, y0 + 1, cz + 4, st("dark_oak", "north"))
    for k in range(5):
        W.set(ix0 + 3 + k * 6, y0 + 4, iz0, f"minecraft:{['red', 'blue', 'yellow', 'green', 'purple'][k]}_banner[rotation=0]") if False else None


def i_trident(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 4, ix1 - 3, 8):
        W.fill(x, y0 + 1, iz0 + 3, x + 2, y0 + 1, iz0 + 5, "minecraft:dark_prismarine")
        W.fill(x + 1, y0 + 2, iz0 + 4, x + 1, y0 + 9, iz0 + 4, "minecraft:prismarine_bricks")
        W.fill(x, y0 + 8, iz0 + 4, x + 2, y0 + 8, iz0 + 4, "minecraft:prismarine_bricks"); W.fill(x, y0 + 9, iz0 + 4, x, y0 + 11, iz0 + 4, "minecraft:prismarine_bricks"); W.fill(x + 2, y0 + 9, iz0 + 4, x + 2, y0 + 11, iz0 + 4, "minecraft:prismarine_bricks")
        W.set(x + 1, y0 + 11, iz0 + 4, "minecraft:sea_lantern")


def i_redstone_shop(isle, ix0, y0, iz0, ix1, iz1, H):
    """redstone workshop model: dispenser / observer / piston rows on a bench - a display, NOT a tested machine"""
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 4):
        W.set(x, y0 + 1, (iz0 + iz1) // 2, "minecraft:crafter[crafting=false,orientation=north_up,triggered=false]")
        W.set(x + 1, y0 + 1, (iz0 + iz1) // 2, "minecraft:dispenser[facing=up,triggered=false]")
        W.set(x + 2, y0 + 1, (iz0 + iz1) // 2, "minecraft:observer[facing=up,powered=false]")


def i_exped(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 4):
        W.set(x, y0 + 1, iz0 + 1, "minecraft:chest[facing=south,type=single,waterlogged=false]"); W.set(x + 1, y0 + 1, iz0 + 1, "minecraft:barrel[facing=up,open=false]")
        W.set(x + 2, y0 + 1, iz0 + 1, "minecraft:cartography_table")


# ------------------------------------------------------------------------------------------ pieces
def sh(isle, x0, z0, x1, z1, H, wall_m, trim_m, floor_m, rk, interior, label=None, door_w=8, ceil=None, along="x"):
    y_ = plot(isle, x0, z0, x1, z1, blend=14)
    return lambda: hall(isle, x0, z0, x1, z1, y_, H, wall_m, trim_m, floor_m, rk, along=along, interior=interior, door_w=door_w, ceiling_m=ceil or wall_m)


def aquarium(isle, x0, z0, x1, z1):
    y_ = plot(isle, x0, z0, x1, z1, blend=14)

    def build():
        W = isle.W
        y0 = hall(isle, x0, z0, x1, z1, y_, 18, "minecraft:prismarine_bricks", "minecraft:dark_prismarine", "minecraft:smooth_quartz", "prismarine_brick", door_w=8, ceiling_m="minecraft:prismarine_bricks")
        tx0, tx1, tz0, tz1 = x0 + 8, x1 - 8, z0 + 7, z1 - 9
        W.fill(tx0 - 1, y0, tz0 - 1, tx1 + 1, y0 + 12, tz1 + 1, "minecraft:glass")           # tank shell (solid glass: the water cannot reach anything else)
        W.fill(tx0, y0 + 1, tz0, tx1, y0 + 11, tz1, "minecraft:water")
        W.fill(tx0, y0 + 1, tz0, tx1, y0 + 1, tz1, "minecraft:sand")
        for x in range(tx0 + 2, tx1 - 1, 5):
            W.fill(x, y0 + 2, (tz0 + tz1) // 2, x, y0 + 6, (tz0 + tz1) // 2, "minecraft:kelp_plant") if False else None
            W.set(x, y0 + 2, (tz0 + tz1) // 2, "minecraft:sea_pickle[pickles=3,waterlogged=true]")
            W.set(x + 1, y0 + 2, tz0 + 2, "minecraft:brain_coral_block")
        W.fill(tx0 - 1, y0 + 13, tz0 - 1, tx1 + 1, y0 + 13, tz1 + 1, "minecraft:sea_lantern") if False else None
        return y0
    return build


def pierhall_basin(isle, x0, z0, x1, z1, level):
    return basin(isle, x0, z0, x1, z1, level, 4, "minecraft:prismarine_bricks", "minecraft:dark_prismarine")


def archery(isle, x0, z0, x1, z1):
    y_ = plot(isle, x0, z0, x1, z1, blend=12)

    def build():
        W = isle.W
        W.fill(x0, y_, z0, x1, y_, z1, "minecraft:coarse_dirt")
        W.fill(x0, y_ + 1, z1, x1, y_ + 4, z1, "minecraft:hay_block")                         # backstop
        for x in range(x0 + 4, x1 - 3, 8):
            W.set(x, y_ + 2, z1 - 1, "minecraft:target"); W.set(x, y_ + 1, z0 + 2, "minecraft:oak_planks")
            W.set(x, y_ + 2, z0 + 2, "minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]")
        W.fill(x0, y_ + 1, z0 + 3, x1, y_ + 1, z0 + 3, "minecraft:oak_fence[east=true,north=false,south=false,waterlogged=false,west=true]") if False else None
        sign(W, (x0 + x1) // 2, y_ + 1, z0 + 5, ["ARCHERY RANGE", "shoot at the targets", "", ""], rot=0)
    return build


def vineyard(isle, x0, z0, x1, z1):
    y_ = plot(isle, x0, z0, x1, z1, blend=12)

    def build():
        W = isle.W
        for x in range(x0 + 2, x1 - 1, 5):
            for z in range(z0 + 2, z1 - 1):
                W.set(x, y_, z, "minecraft:podzol"); W.set(x + 1, y_, z, "minecraft:podzol")
                W.set(x, y_ + 1, z, "minecraft:oak_fence[east=false,north=false,south=false,waterlogged=false,west=false]")
                W.set(x, y_ + 2, z, "minecraft:oak_leaves[distance=1,persistent=true,waterlogged=false]")
    return build


def metro(isle, x0, z0, x1, z1):
    """transit interchange: a rail loop with a platform and a button-less dispenser station sign - powered by redstone blocks under every 3rd rail"""
    y_ = plot(isle, x0, z0, x1, z1, blend=12)

    def build():
        W = isle.W
        W.fill(x0, y_, z0, x1, y_, z1, "minecraft:stone_bricks")
        for x in range(x0 + 2, x1 - 1):
            for z in (z0 + 2, z1 - 2):
                W.set(x, y_ + 1, z, f"minecraft:powered_rail[powered=true,shape=east_west,waterlogged=false]" if x % 3 == 0 else "minecraft:rail[shape=east_west,waterlogged=false]")
                if x % 3 == 0:
                    W.set(x, y_, z, "minecraft:redstone_block")
        for z in range(z0 + 3, z1 - 2):
            for x in (x0 + 2, x1 - 2):
                W.set(x, y_ + 1, z, "minecraft:rail[shape=north_south,waterlogged=false]")
        W.set(x0 + 2, y_ + 1, z0 + 2, "minecraft:rail[shape=south_east,waterlogged=false]"); W.set(x1 - 2, y_ + 1, z0 + 2, "minecraft:rail[shape=south_west,waterlogged=false]")
        W.set(x0 + 2, y_ + 1, z1 - 2, "minecraft:rail[shape=north_east,waterlogged=false]"); W.set(x1 - 2, y_ + 1, z1 - 2, "minecraft:rail[shape=north_west,waterlogged=false]")
        sign(W, (x0 + x1) // 2, y_ + 1, (z0 + z1) // 2, ["CROSSROADS", "transit interchange", "board a minecart", ""], rot=0)
        W.fill((x0 + x1) // 2 - 4, y_ + 1, z0 + 4, (x0 + x1) // 2 + 4, y_ + 1, z0 + 4, "minecraft:quartz_slab[type=bottom,waterlogged=false]") if False else None
    return build


def plan_facilities(isle, god):
    B = []
    S = dict(x0=85, z0=205, x1=205, z1=252)
    if god == "zeus":
        B.append(sh(isle, 85, 205, 205, 252, 16, "minecraft:quartz_bricks", "minecraft:light_blue_concrete", "minecraft:smooth_quartz", "smooth_quartz", i_admin, door_w=8))      # council office
        B.append(tower(isle, 85, 160, 18, DECK_Y + 2, 8, 12, "minecraft:quartz_bricks", "minecraft:smooth_quartz", "minecraft:smooth_quartz", "quartz", ["LIGHTNING SPIRE", "Thunderpeak", "", ""], rods=True))
        B.append(hedge_garden(isle, 230, 130, 24, DECK_Y + 1, ["azure_bluet", "oxeye_daisy", "white_tulip", "lily_of_the_valley"], hedge="birch", blend=12))      # cloud garden
    elif god == "hera":
        B.append(sh(isle, 85, 205, 205, 252, 20, "minecraft:white_concrete", "minecraft:purple_concrete", "minecraft:smooth_quartz", "purpur", lambda *a: None, door_w=12))
        B.append(sh(isle, 50, 125, 118, 190, 14, "minecraft:quartz_bricks", "minecraft:purple_concrete", "minecraft:smooth_quartz", "purpur", i_diplomacy, door_w=8))
        B.append(hedge_garden(isle, 230, 130, 24, DECK_Y + 1, ["poppy", "allium", "lilac", "peony"], hedge="azalea", blend=12))
    elif god == "poseidon":
        B.append(aquarium(isle, 85, 205, 205, 252))
        B.append(sh(isle, 50, 125, 118, 190, 16, "minecraft:prismarine_bricks", "minecraft:dark_prismarine", "minecraft:dark_prismarine", "prismarine_brick", i_trident, door_w=8))
        B.append(basin(isle, 208, 108, 258, 120, DECK_Y + 1, 4, "minecraft:prismarine_bricks", "minecraft:dark_prismarine")); B.append(basin(isle, 208, 132, 258, 144, DECK_Y + 1, 4, "minecraft:prismarine_bricks", "minecraft:dark_prismarine"))
    elif god == "demeter":
        B.append(sh(isle, 85, 205, 205, 252, 16, "minecraft:oak_planks", "minecraft:stripped_oak_log[axis=y]", "minecraft:smooth_sandstone", "oak", i_greenhouse, door_w=8))
        B.append(farm(isle, 208, 106, 50, 40)); B.append(farm(isle, 52, 128, 62, 56))
        B.append(sh(isle, 228, 120, 260, 150, 10, "minecraft:oak_planks", "minecraft:stripped_oak_log[axis=y]", "minecraft:oak_planks", "oak", i_seed_store, door_w=4, along="z")) if False else None
    elif god == "athena":
        B.append(sh(isle, 85, 205, 205, 252, 22, "minecraft:stone_bricks", "minecraft:chiseled_stone_bricks", "minecraft:polished_andesite", "stone_brick", library_interior, door_w=10))
        B.append(sh(isle, 50, 125, 118, 190, 14, "minecraft:stone_bricks", "minecraft:chiseled_stone_bricks", "minecraft:polished_andesite", "stone_brick", i_carto, door_w=8))
        B.append(sh(isle, 205, 110, 262, 150, 16, "minecraft:stone_bricks", "minecraft:chiseled_stone_bricks", "minecraft:polished_andesite", "stone_brick", i_strategy, door_w=8))
    elif god == "apollo":
        B.append(sh(isle, 85, 205, 205, 252, 16, "minecraft:white_concrete", "minecraft:gold_block", "minecraft:smooth_quartz", "sandstone", i_notes, door_w=10))
        B.append(arena(isle, 95, 155, 26, 22, 0, 5, DECK_Y + 1, "minecraft:quartz_block", "minecraft:gold_block"))
        B.append(archery(isle, 205, 110, 262, 150))
    elif god == "artemis":
        B.append(sh(isle, 85, 205, 205, 252, 14, "minecraft:spruce_planks", "minecraft:stripped_spruce_log[axis=y]", "minecraft:spruce_planks", "spruce", lambda *a: i_beds(*a, "green"), door_w=8))
        B.append(hedge_garden(isle, 230, 130, 24, DECK_Y + 1, ["lily_of_the_valley", "white_tulip", "azure_bluet", "oxeye_daisy"], hedge="spruce", blend=12))
        B.append(lambda: isle.trees(46, ["spruce", "spruce", "dark_oak"], minr=45, hmax=20))
    elif god == "ares":
        B.append(arena(isle, 95, 155, 26, 22, 0, 5, DECK_Y + 1, "minecraft:polished_blackstone_bricks", "minecraft:red_nether_bricks"))
        B.append(sh(isle, 85, 205, 205, 252, 14, "minecraft:polished_blackstone_bricks", "minecraft:red_nether_bricks", "minecraft:polished_blackstone", "polished_blackstone_brick", i_equip, door_w=8))
        B.append(sh(isle, 205, 110, 262, 150, 12, "minecraft:polished_blackstone_bricks", "minecraft:red_nether_bricks", "minecraft:polished_blackstone", "polished_blackstone_brick", lambda *a: i_beds(*a, "red"), door_w=8))
    elif god == "hephaestus":
        B.append(sh(isle, 85, 205, 205, 252, 18, "minecraft:deepslate_bricks", "minecraft:cut_copper", "minecraft:polished_deepslate", "deepslate_brick", forge_interior, door_w=10))
        B.append(sh(isle, 50, 125, 118, 190, 14, "minecraft:deepslate_bricks", "minecraft:cut_copper", "minecraft:polished_deepslate", "deepslate_brick", i_redstone_shop, door_w=8))
    elif god == "aphrodite":
        B.append(sh(isle, 85, 205, 205, 252, 18, "minecraft:white_concrete", "minecraft:pink_concrete", "minecraft:smooth_quartz", "cherry", i_gallery, door_w=10))
        B.append(hedge_garden(isle, 230, 130, 24, DECK_Y + 1, ["poppy", "pink_tulip", "rose_bush", "peony"], hedge="cherry", blend=12))
        yp = plot(isle, 50, 125, 118, 190, blend=12)
        B.append(lambda: _pavilion(isle, 50, 125, 118, 190, yp))
    elif god == "hermes":
        B.append(sh(isle, 85, 205, 205, 252, 14, "minecraft:white_concrete", "minecraft:light_blue_concrete", "minecraft:smooth_quartz", "stone_brick", i_trade, door_w=10))
        B.append(sh(isle, 50, 125, 118, 190, 12, "minecraft:white_concrete", "minecraft:light_blue_concrete", "minecraft:smooth_quartz", "stone_brick", i_exped, door_w=8))
        B.append(metro(isle, 205, 110, 262, 150))
    elif god == "dionysus":
        B.append(sh(isle, 85, 205, 205, 252, 22, "minecraft:white_concrete", "minecraft:purple_concrete", "minecraft:smooth_quartz", "purpur", i_theater, door_w=10))
        B.append(sh(isle, 205, 110, 262, 150, 14, "minecraft:white_concrete", "minecraft:purple_concrete", "minecraft:smooth_quartz", "purpur", i_admin, door_w=8))
        B.append(vineyard(isle, 50, 125, 118, 190))
    return B


def _pavilion(isle, x0, z0, x1, z1, y_):
    W = isle.W
    from .camp_special import pavilion
    pavilion(isle, x0 + 4, z0 + 4, x1 - 4, z1 - 4, y_, 12, "minecraft:quartz_pillar[axis=y]", "minecraft:smooth_quartz")


DECK_Y = 244
