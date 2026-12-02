# repeating command block ABOVE a gate opening (12 wide, 4 high): iron bars drop in while locked down
execute if score #GLOBAL rb_lock matches 1 run fill ~ ~-4 ~ ~11 ~-1 ~ minecraft:iron_bars replace minecraft:air
execute unless score #GLOBAL rb_lock matches 1 run fill ~ ~-4 ~ ~11 ~-1 ~ minecraft:air replace minecraft:iron_bars
