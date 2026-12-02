execute if score #GLOBAL rb_lock matches 1 run fill ~ ~-4 ~ ~5 ~-1 ~ minecraft:iron_bars replace minecraft:air
execute unless score #GLOBAL rb_lock matches 1 run fill ~ ~-4 ~ ~5 ~-1 ~ minecraft:air replace minecraft:iron_bars
