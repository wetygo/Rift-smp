"""The 12 Olympian isles: what stands on each one besides the giant temple and the housing district.  plan_god() flattens plots and returns the builders."""
from .camp_lib import *
from .camp_pieces import *
from . import build_common as C


def library_interior(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    # shelf rows with 5 wide reading aisles between; a central 9 wide nave stays free
    cxm = (ix0 + ix1) // 2
    for z in range(iz0 + 6, iz1 - 4, 9):
        for x0_, x1_ in ((ix0 + 3, cxm - 8), (cxm + 8, ix1 - 3)):
            W.fill(x0_, y0 + 1, z, x1_, y0 + 6, z, "minecraft:bookshelf")
            W.fill(x0_, y0 + 1, z + 1, x1_, y0 + 1, z + 1, "minecraft:spruce_trapdoor[facing=south,half=bottom,open=false,powered=false,waterlogged=false]") if False else None
        W.set(cxm - 6, y0 + 1, z + 3, "minecraft:lectern[facing=north,has_book=false,powered=false]"); W.set(cxm + 6, y0 + 1, z + 3, "minecraft:lectern[facing=north,has_book=false,powered=false]")
    for x in range(ix0 + 5, ix1 - 4, 14):
        W.set(x, y0 + H - 1, (iz0 + iz1) // 2, lantern(True)) if False else None


def forge_interior(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 6):
        W.set(x, y0 + 1, iz0 + 2, "minecraft:blast_furnace[facing=south,lit=false]")
        W.set(x + 1, y0 + 1, iz0 + 2, "minecraft:anvil[facing=east]")
        W.set(x + 2, y0 + 1, iz0 + 2, "minecraft:grindstone[face=floor,facing=south]")
        W.set(x + 3, y0 + 1, iz0 + 2, "minecraft:smithing_table")
        W.set(x, y0 + 1, iz1 - 2, "minecraft:lava_cauldron")
        W.set(x + 2, y0 + 1, iz1 - 2, "minecraft:anvil[facing=east]")
    for x in range(ix0 + 4, ix1 - 3, 12):                       # chimney hearths along the back wall
        W.fill(x, y0 + 1, iz0, x + 2, y0 + 3, iz0, "minecraft:bricks")


def kitchen_interior(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    for x in range(ix0 + 3, ix1 - 3, 5):
        W.set(x, y0 + 1, iz0 + 1, "minecraft:smoker[facing=south,lit=false]"); W.set(x + 1, y0 + 1, iz0 + 1, "minecraft:furnace[facing=south,lit=false]")
        W.set(x + 2, y0 + 1, iz0 + 1, "minecraft:barrel[facing=up,open=false]")
    for z in range(iz0 + 6, iz1 - 3, 6):
        W.fill(ix0 + 8, y0 + 1, z, ix1 - 8, y0 + 1, z, "minecraft:oak_planks")
        W.fill(ix0 + 8, y0 + 2, z, ix1 - 8, y0 + 2, z, "minecraft:oak_pressure_plate") if False else None


def throne_hall_interior(isle, ix0, y0, iz0, ix1, iz1, H):
    W = isle.W
    cxm = (ix0 + ix1) // 2
    W.fill(cxm - 3, y0 + 1, iz0 + 6, cxm + 3, y0 + 1, iz0 + 12, "minecraft:purple_carpet")


def plan_god(isle, god):
    """returns list of builder callables to run after the terrain is committed.  Sites (isle coordinates, the land is a disc of radius ~340 around (480,480)):
    WEST x 205..360, EAST x 600..755, both z 305..445 (beside the temple), the district rows start at z 520."""
    T = isle.T
    B = []
    if god == "zeus":
        B.append(tower(isle, 690, 370, 28, G + 10, 11, 12, "minecraft:quartz_bricks", "minecraft:smooth_quartz", "minecraft:smooth_quartz", "quartz",
                       ["THUNDER SPIRE", "Zeus' lightning tower", "stairs to the top", ""], rods=True))
        B.append(arena(isle, 282, 375, 55, 45, 0, 8, G + 6, "minecraft:quartz_block", "minecraft:smooth_quartz"))
    elif god == "hera":
        y_ = plot(isle, 205, 310, 360, 430, blend=26)
        B.append(lambda: hall(isle, 205, 310, 360, 430, y_, 22, "minecraft:white_concrete", "minecraft:purple_concrete", "minecraft:smooth_quartz", "purpur", along="x",
                              interior=throne_hall_interior, ceiling_m="minecraft:smooth_quartz", door_w=10))
        B.append(hedge_garden(isle, 680, 375, 68, G + 5, ["poppy", "allium", "lilac", "peony", "azure_bluet"], hedge="azalea"))
    elif god == "poseidon":
        B.append(basin(isle, 215, 320, 350, 420, G + 3, 6, "minecraft:prismarine_bricks", "minecraft:dark_prismarine",
                       fountain=lambda W, x, y, z: (W.fill(x, y - 5, z, x, y + 30, z, "minecraft:prismarine_bricks"), W.fill(x - 4, y + 30, z, x + 4, y + 30, z, "minecraft:prismarine_bricks"),
                                                    [W.fill(x + dx, y + 30, z, x + dx, y + 36, z, "minecraft:prismarine_bricks") for dx in (-4, 0, 4)], W.set(x, y + 37, z, SEA_L))))
        B.append(tower(isle, 680, 370, 22, G + 3, 9, 12, "minecraft:prismarine_bricks", "minecraft:dark_prismarine", "minecraft:sea_lantern", "prismarine_brick",
                       ["LIGHTHOUSE", "Poseidon's isle", "", ""]))
    elif god == "demeter":
        for (fx, fz) in ((210, 312), (210, 380), (610, 312), (610, 380)):
            B.append(farm(isle, fx, fz, 100, 54))
        yb = plot(isle, 645, 450, 755, 505, blend=22)
        B.append(lambda: hall(isle, 645, 450, 755, 505, yb, 20, "minecraft:oak_planks", "minecraft:stripped_oak_log[axis=y]", "minecraft:oak_planks", "oak", along="x", door_w=8, roof_slab="minecraft:oak_slab[type=bottom,waterlogged=false]"))
    elif god == "athena":
        y_ = plot(isle, 205, 310, 360, 425, blend=26)
        B.append(lambda: hall(isle, 205, 310, 360, 425, y_, 26, "minecraft:stone_bricks", "minecraft:chiseled_stone_bricks", "minecraft:polished_andesite", "stone_brick", along="x", interior=library_interior, door_w=12, ceiling_m="minecraft:stone_bricks"))
        B.append(tower(isle, 690, 370, 24, G + 12, 10, 12, "minecraft:stone_bricks", "minecraft:polished_andesite", "minecraft:stone_bricks", "stone_brick", ["OWL TOWER", "Athena's academy", "", ""]))
    elif god == "apollo":
        B.append(arena(isle, 282, 375, 48, 48, 0, 8, G + 6, "minecraft:quartz_block", "minecraft:gold_block"))
        B.append(tower(isle, 690, 335, 24, G + 10, 9, 12, "minecraft:white_concrete", "minecraft:smooth_quartz", "minecraft:gold_block", "quartz", ["SUN TOWER", "Apollo's observatory", "", ""]))
        B.append(tholos(isle, 690, 440, 20, G + 8, 18, "minecraft:quartz_pillar[axis=y]", "minecraft:smooth_quartz", "minecraft:gold_block", "minecraft:gold_block"))
    elif god == "artemis":
        y_ = plot(isle, 205, 320, 360, 405, blend=24)
        B.append(lambda: hall(isle, 205, 320, 360, 405, y_, 22, "minecraft:spruce_planks", "minecraft:stripped_spruce_log[axis=y]", "minecraft:spruce_planks", "spruce", along="x", door_w=8, ceiling_m="minecraft:spruce_planks"))
        B.append(tower(isle, 690, 370, 22, G + 10, 9, 12, "minecraft:spruce_planks", "minecraft:spruce_planks", "minecraft:spruce_planks", "spruce", ["MOON TOWER", "Artemis' watch", "", ""]))
    elif god == "ares":
        B.append(arena(isle, 282, 375, 62, 40, 0, 5, G + 6, "minecraft:polished_blackstone_bricks", "minecraft:red_nether_bricks"))
        B.append(tower(isle, 690, 370, 30, G + 12, 8, 12, "minecraft:polished_blackstone_bricks", "minecraft:polished_blackstone", "minecraft:red_nether_bricks", "polished_blackstone_brick", ["WAR TOWER", "Ares' fortress", "", ""]))
    elif god == "aphrodite":
        B.append(hedge_garden(isle, 680, 375, 70, G + 5, ["poppy", "pink_tulip", "rose_bush", "peony", "lilac", "red_tulip"], hedge="cherry"))
        B.append(tholos(isle, 282, 375, 26, G + 5, 20, "minecraft:quartz_pillar[axis=y]", "minecraft:smooth_quartz", "minecraft:pink_concrete", "minecraft:pink_concrete"))
    elif god == "hephaestus":
        B.append(volcano(isle, 285, 385, 92, 60, crater_r=14))
        y_ = plot(isle, 600, 325, 758, 415, blend=24)
        B.append(lambda: hall(isle, 600, 325, 758, 415, y_, 22, "minecraft:deepslate_bricks", "minecraft:cut_copper", "minecraft:polished_deepslate", "deepslate_brick", along="x", interior=forge_interior, door_w=10, ceiling_m="minecraft:deepslate_bricks"))
    elif god == "hermes":
        B.append(stalls(isle, 604, 310, 5, 12, G + 4, ["light_blue", "yellow", "red", "lime"]))
        B.append(tower(isle, 270, 370, 22, G + 6, 10, 12, "minecraft:white_concrete", "minecraft:smooth_quartz", "minecraft:light_blue_concrete", "quartz", ["POST TOWER", "Hermes' relay", "", ""]))
    elif god == "hestia":
        B.append(tholos(isle, 282, 375, 32, G + 6, 24, "minecraft:quartz_pillar[axis=y]", "minecraft:bricks", "minecraft:red_terracotta", "minecraft:bricks", fire=True))
        y_ = plot(isle, 610, 335, 758, 420, blend=24)
        B.append(lambda: hall(isle, 610, 335, 758, 420, y_, 20, "minecraft:white_terracotta", "minecraft:stripped_oak_log[axis=y]", "minecraft:oak_planks", "brick", along="x", interior=kitchen_interior, door_w=8, ceiling_m="minecraft:oak_planks"))
    return B
