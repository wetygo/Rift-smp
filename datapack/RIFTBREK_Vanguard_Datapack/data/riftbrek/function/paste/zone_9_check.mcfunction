# zone 9 paste check: 3 probes per chunk, compares the block at fixed positions with the schematic
# macro: x,z = schematic origin. Zone must be loaded (zone_N_on, wait ~10 s) before checking.
scoreboard players set #OK rb_p 0
scoreboard players set #TOT rb_p 0
data modify storage riftbrek:paste miss set value []
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~264 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~269 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~264 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~264 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~40 ~ ~271 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~264 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~51 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~264 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~74 ~ ~266 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~264 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~94 ~ ~271 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~264 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~97 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~112 ~ ~266 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~140 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~159 ~ ~271 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~165 ~ ~269 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~179 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 131 $(z) if block ~197 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"12,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~215 ~ ~271 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~280 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~280 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~285 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~280 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 139 $(z) if block ~16 ~ ~272 minecraft:purple_wall_banner run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~280 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 134 $(z) if block ~40 ~ ~273 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~280 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~61 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~280 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~77 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~280 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~93 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~280 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~104 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~109 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"6,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~120 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~125 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~141 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~152 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~157 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~168 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~173 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~189 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~200 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 132 $(z) if block ~205 ~ ~273 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"12,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~216 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 134 $(z) if block ~214 ~ ~272 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"13,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 79 $(z) if block ~225 ~ ~283 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"14,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~248 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~296 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~301 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~296 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~296 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 109 $(z) if block ~41 ~ ~301 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~296 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~61 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~296 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~77 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~296 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~93 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~296 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~109 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~116 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~125 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~141 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~157 ~ ~300 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~164 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 109 $(z) if block ~167 ~ ~301 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~212 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~312 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~317 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~312 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~312 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~40 ~ ~317 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~312 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~60 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~312 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~78 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~312 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~108 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~156 ~ ~319 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~317 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 85 $(z) if block ~178 ~ ~308 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"13,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~328 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~333 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~328 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 139 $(z) if block ~16 ~ ~320 minecraft:purple_wall_banner run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~328 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~40 ~ ~329 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~328 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~60 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~328 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~78 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~328 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~104 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~108 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"6,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~120 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~152 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~156 ~ ~335 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~168 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~333 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~200 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 82 $(z) if block ~198 ~ ~334 minecraft:spruce_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"12,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~216 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~248 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~344 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~349 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~344 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~344 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~40 ~ ~349 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~344 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~48 ~ ~336 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~344 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~78 ~ ~351 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~344 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~351 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~96 ~ ~336 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~116 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~351 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~351 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~144 ~ ~336 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~164 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~349 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~191 ~ ~340 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~212 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~360 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~365 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~360 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~360 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~40 ~ ~365 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~360 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~60 ~ ~354 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~360 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~78 ~ ~367 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~360 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~367 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~96 ~ ~354 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~114 ~ ~352 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~367 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~144 ~ ~354 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~365 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~210 ~ ~354 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~376 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 258 $(z) if block ~12 ~ ~383 minecraft:purpur_slab run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~376 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 269 $(z) if block ~31 ~ ~383 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~376 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 269 $(z) if block ~47 ~ ~383 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~376 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 269 $(z) if block ~49 ~ ~383 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~376 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 258 $(z) if block ~66 ~ ~383 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~376 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~383 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~104 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~96 ~ ~369 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"6,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~120 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~383 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~383 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~152 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~156 ~ ~383 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~168 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~381 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~200 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~216 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~248 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~392 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~15 ~ ~391 minecraft:purpur_slab run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~392 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 281 $(z) if block ~20 ~ ~385 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~392 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 273 $(z) if block ~47 ~ ~399 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~392 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 281 $(z) if block ~56 ~ ~385 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~392 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 258 $(z) if block ~64 ~ ~388 minecraft:purpur_slab run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~392 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~399 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~96 ~ ~384 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~399 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~132 ~ ~394 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~144 ~ ~384 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"9,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~397 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"12,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"13,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"15,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~408 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~413 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~408 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 274 $(z) if block ~31 ~ ~415 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~408 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 274 $(z) if block ~47 ~ ~415 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~408 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 274 $(z) if block ~49 ~ ~415 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~408 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~66 ~ ~400 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~408 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~415 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~108 ~ ~415 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~415 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~415 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~156 ~ ~415 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 107 $(z) if block ~167 ~ ~413 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 79 $(z) if block ~177 ~ ~408 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 85 $(z) if block ~211 ~ ~412 minecraft:spruce_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~424 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~429 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~424 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 274 $(z) if block ~31 ~ ~428 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~424 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 274 $(z) if block ~32 ~ ~418 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~424 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 274 $(z) if block ~48 ~ ~426 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~424 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~78 ~ ~419 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~424 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~90 ~ ~419 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~104 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~108 ~ ~419 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"6,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~120 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~126 ~ ~419 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~138 ~ ~419 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~152 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 108 $(z) if block ~156 ~ ~419 minecraft:iron_bars run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~168 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 109 $(z) if block ~167 ~ ~427 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~200 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~216 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~248 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"15,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~440 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~440 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 260 $(z) if block ~15 ~ ~439 minecraft:birch_trapdoor run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~440 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 273 $(z) if block ~31 ~ ~434 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~440 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 273 $(z) if block ~43 ~ ~437 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~440 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 273 $(z) if block ~48 ~ ~434 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~440 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 256 $(z) if block ~75 ~ ~436 minecraft:beacon run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~440 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"5,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"6,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~116 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"8,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"9,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~164 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~212 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~247 ~ ~447 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"15,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~456 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~461 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~456 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 270 $(z) if block ~31 ~ ~448 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~456 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 271 $(z) if block ~43 ~ ~448 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~456 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 269 $(z) if block ~48 ~ ~448 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~456 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"4,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~456 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 85 $(z) if block ~91 ~ ~462 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"6,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"7,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"8,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"9,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"10,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"11,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~456 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
$execute positioned $(x) 89 $(z) if block ~212 ~ ~463 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~456 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 89 $(z) if block ~239 ~ ~452 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"14,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 89 $(z) if block ~241 ~ ~452 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"15,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~472 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~477 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~472 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 139 $(z) if block ~16 ~ ~464 minecraft:purple_wall_banner run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"1,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~472 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 115 $(z) if block ~41 ~ ~471 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~472 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 152 $(z) if block ~51 ~ ~479 minecraft:oxidized_cut_copper run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~472 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~77 ~ ~470 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~472 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~93 ~ ~470 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~104 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~109 ~ ~470 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"6,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~120 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~125 ~ ~470 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~141 ~ ~470 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~152 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~157 ~ ~470 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~168 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 152 $(z) if block ~173 ~ ~479 minecraft:oxidized_cut_copper run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 115 $(z) if block ~183 ~ ~471 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~200 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~472 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~216 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 89 $(z) if block ~221 ~ ~474 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"13,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~472 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 89 $(z) if block ~239 ~ ~474 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"14,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~248 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 266 $(z) if block ~254 ~ ~469 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"15,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~488 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~493 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~488 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~488 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~40 ~ ~495 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~488 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 152 $(z) if block ~55 ~ ~485 minecraft:oxidized_cut_copper run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~488 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~77 ~ ~480 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~488 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~92 ~ ~480 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~96 ~ ~495 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~116 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~123 ~ ~480 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"7,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~136 ~ ~480 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~158 ~ ~495 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~164 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 152 $(z) if block ~174 ~ ~485 minecraft:oxidized_cut_copper run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"10,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~183 ~ ~495 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"12,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~212 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 86 $(z) if block ~229 ~ ~492 minecraft:waxed_weathered_cut_copper run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"14,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 254 $(z) if block ~255 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"15,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~8 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~8 ~ ~504 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 176 $(z) if block ~3 ~ ~509 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"0,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~24 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~24 ~ ~504 minecraft:deepslate run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"1,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~40 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~40 ~ ~504 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~40 ~ ~511 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"2,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~56 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~56 ~ ~504 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~52 ~ ~496 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"3,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~72 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~72 ~ ~504 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~79 ~ ~507 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"4,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~88 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~88 ~ ~504 minecraft:deepslate run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~88 ~ ~507 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"5,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~104 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~102 ~ ~496 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"6,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~120 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~123 ~ ~507 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"7,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~136 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~136 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~136 ~ ~507 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"8,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~152 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~148 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~147 ~ ~496 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"9,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~168 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 112 $(z) if block ~169 ~ ~511 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"10,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~184 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~184 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 113 $(z) if block ~183 ~ ~511 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"11,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~200 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~196 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~195 ~ ~510 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"12,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~216 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 82 $(z) if block ~208 ~ ~508 minecraft:oak_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"13,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~232 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~232 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"14,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~248 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~244 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 255 $(z) if block ~255 ~ ~506 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"15,31"}
tellraw @s [{"text":"[PASTE zone 9] chunks OK: ","color":"light_purple"},{"score":{"name":"#OK","objective":"rb_p"},"color":"white"},{"text":" / "},{"score":{"name":"#TOT","objective":"rb_p"},"color":"white"}]
execute unless score #OK rb_p = #TOT rb_p run tellraw @s [{"text":"  MISSING chunk(cx,cz): ","color":"red"},{"nbt":"miss[].c","storage":"riftbrek:paste","separator":"  ","color":"gray"}]
execute if score #OK rb_p = #TOT rb_p run tellraw @s {"text":"  zone 9 COMPLETE","color":"green"}
execute if score #OK rb_p = #TOT rb_p run scoreboard players set #Z9 rb_p 1
