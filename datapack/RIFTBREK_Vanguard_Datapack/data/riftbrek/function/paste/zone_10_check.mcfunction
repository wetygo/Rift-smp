# zone 10 paste check: 3 probes per chunk, compares the block at fixed positions with the schematic
# macro: x,z = schematic origin. Zone must be loaded (zone_N_on, wait ~10 s) before checking.
scoreboard players set #OK rb_p 0
scoreboard players set #TOT rb_p 0
data modify storage riftbrek:paste miss set value []
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"16,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~287 ~ ~264 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~288 ~ ~269 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~317 ~ ~267 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~327 ~ ~256 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~336 ~ ~269 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 253 $(z) if block ~367 ~ ~263 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 297 $(z) if block ~383 ~ ~271 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 295 $(z) if block ~384 ~ ~271 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 251 $(z) if block ~400 ~ ~267 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~431 ~ ~269 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~438 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~448 ~ ~268 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~264 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~264 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~479 ~ ~269 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~260 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~480 ~ ~264 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~264 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"31,16"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~264 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~287 ~ ~281 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~296 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~288 ~ ~285 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~312 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~319 ~ ~287 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"19,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~328 ~ ~281 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~344 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~336 ~ ~285 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~360 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 253 $(z) if block ~367 ~ ~281 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"22,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 295 $(z) if block ~383 ~ ~272 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~392 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 295 $(z) if block ~384 ~ ~272 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"24,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~408 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 251 $(z) if block ~400 ~ ~284 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~431 ~ ~285 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~440 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~436 ~ ~287 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~456 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~458 ~ ~284 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"28,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~280 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~479 ~ ~285 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~488 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~480 ~ ~281 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~280 minecraft:quartz_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~504 ~ ~280 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,17"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~260 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~287 ~ ~296 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 183 $(z) if block ~300 ~ ~303 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~308 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~317 ~ ~297 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"19,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~328 ~ ~297 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~336 ~ ~301 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~356 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 251 $(z) if block ~367 ~ ~288 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"22,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 251 $(z) if block ~380 ~ ~288 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 251 $(z) if block ~391 ~ ~288 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~404 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 251 $(z) if block ~400 ~ ~288 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~431 ~ ~301 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~437 ~ ~297 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~452 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~463 ~ ~303 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"28,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~296 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~296 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 183 $(z) if block ~472 ~ ~303 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~480 ~ ~297 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~296 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~500 ~ ~292 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,18"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"16,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~287 ~ ~312 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 207 $(z) if block ~296 ~ ~307 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~311 ~ ~319 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 224 $(z) if block ~335 ~ ~319 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 228 $(z) if block ~336 ~ ~319 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~365 ~ ~319 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~381 ~ ~319 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~397 ~ ~319 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 197 $(z) if block ~413 ~ ~319 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 228 $(z) if block ~431 ~ ~319 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 224 $(z) if block ~432 ~ ~319 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~463 ~ ~319 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~312 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~312 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 207 $(z) if block ~471 ~ ~307 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~308 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~480 ~ ~312 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~312 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~501 ~ ~315 minecraft:spruce_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,19"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~264 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~287 ~ ~328 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~296 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~288 ~ ~333 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~312 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~317 ~ ~332 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"19,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 224 $(z) if block ~335 ~ ~320 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~344 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 224 $(z) if block ~337 ~ ~320 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~360 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~355 ~ ~333 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"22,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~377 ~ ~327 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~392 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 183 $(z) if block ~387 ~ ~320 minecraft:purple_wall_banner run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"24,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~408 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~402 ~ ~330 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 224 $(z) if block ~431 ~ ~320 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~440 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 224 $(z) if block ~432 ~ ~320 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~456 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~449 ~ ~330 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"28,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~328 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~479 ~ ~333 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~488 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~480 ~ ~328 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~328 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~504 ~ ~328 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,20"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~260 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 188 $(z) if block ~287 ~ ~351 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 203 $(z) if block ~302 ~ ~351 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~308 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 201 $(z) if block ~304 ~ ~350 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"19,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~324 ~ ~349 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~350 ~ ~348 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~356 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~356 ~ ~349 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"22,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~369 ~ ~349 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~394 ~ ~348 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~404 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~402 ~ ~348 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~431 ~ ~351 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~433 ~ ~346 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~452 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 203 $(z) if block ~463 ~ ~351 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"28,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~344 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~344 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 203 $(z) if block ~471 ~ ~351 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~480 ~ ~351 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~344 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~500 ~ ~340 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 85 $(z) if block ~510 ~ ~343 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"31,21"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"16,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 188 $(z) if block ~287 ~ ~367 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 210 $(z) if block ~299 ~ ~355 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 201 $(z) if block ~304 ~ ~360 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~333 ~ ~367 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 207 $(z) if block ~348 ~ ~359 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 183 $(z) if block ~352 ~ ~363 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~379 ~ ~363 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~381 ~ ~367 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~397 ~ ~367 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 183 $(z) if block ~415 ~ ~363 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 207 $(z) if block ~419 ~ ~359 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 161 $(z) if block ~445 ~ ~367 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 203 $(z) if block ~463 ~ ~359 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~360 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~360 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 210 $(z) if block ~467 ~ ~355 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~356 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~480 ~ ~367 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~360 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"31,22"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~264 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~287 ~ ~368 minecraft:black_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~296 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~302 ~ ~370 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~312 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~314 ~ ~370 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"19,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~328 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~344 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~344 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~360 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~376 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~376 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"23,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~376 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~392 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~409 ~ ~368 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~424 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~440 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 160 $(z) if block ~440 ~ ~368 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~456 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~453 ~ ~370 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"28,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~478 ~ ~370 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~488 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 186 $(z) if block ~482 ~ ~370 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~376 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~504 ~ ~376 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,23"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"16,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"17,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~299 ~ ~384 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"18,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~305 ~ ~384 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"20,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"21,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 82 $(z) if block ~366 ~ ~394 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~392 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"23,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~392 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"24,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"25,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"27,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~462 ~ ~385 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~392 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~464 ~ ~384 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"30,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~392 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"31,24"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"16,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"17,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"18,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"19,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"20,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~408 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"21,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~408 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~365 ~ ~412 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~408 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 79 $(z) if block ~383 ~ ~408 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"23,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~408 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"24,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~408 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~404 ~ ~404 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~401 ~ ~412 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~408 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"27,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~453 ~ ~413 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~408 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"29,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~404 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"30,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~408 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"31,25"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~264 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"17,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~296 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"18,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~312 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~311 ~ ~422 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"19,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~424 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~334 ~ ~431 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~424 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~344 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"21,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~424 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~360 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~359 ~ ~422 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"22,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~424 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~383 ~ ~417 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~424 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~392 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~384 ~ ~418 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"24,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~424 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~408 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~407 ~ ~422 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~424 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~424 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~440 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~432 ~ ~431 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~456 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"29,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~488 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"30,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~424 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~504 ~ ~424 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,26"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~260 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"17,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"18,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~440 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~308 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~440 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"20,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~440 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~339 ~ ~435 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"21,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~440 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~356 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~440 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"23,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~440 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"24,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~440 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~404 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~440 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~427 ~ ~436 minecraft:redstone_lamp run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"26,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~440 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"27,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~440 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~452 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~440 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"29,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"30,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~440 minecraft:purple_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~500 ~ ~436 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,27"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~456 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) 252 $(z) if block ~271 ~ ~463 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~456 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 252 $(z) if block ~282 ~ ~463 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"18,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~315 ~ ~462 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~326 ~ ~455 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"21,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"22,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"23,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~397 ~ ~460 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~400 ~ ~459 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~456 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~440 ~ ~455 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~456 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) 83 $(z) if block ~451 ~ ~462 minecraft:cherry_log run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~456 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"29,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~452 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 252 $(z) if block ~495 ~ ~463 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~456 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 252 $(z) if block ~497 ~ ~463 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,28"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~472 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~264 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 257 $(z) if block ~261 ~ ~479 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"16,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~472 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 257 $(z) if block ~273 ~ ~478 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~296 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 266 $(z) if block ~290 ~ ~469 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~312 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~321 ~ ~479 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~344 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"21,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~360 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~372 ~ ~468 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 100 $(z) if block ~383 ~ ~478 minecraft:purple_stained_glass run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~388 ~ ~468 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~392 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 100 $(z) if block ~384 ~ ~479 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"24,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~408 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 80 $(z) if block ~401 ~ ~465 minecraft:deepslate_tiles run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"25,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~440 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~445 ~ ~479 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~472 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~456 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 266 $(z) if block ~477 ~ ~469 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~488 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 257 $(z) if block ~495 ~ ~477 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~472 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~504 ~ ~472 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 257 $(z) if block ~502 ~ ~477 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"31,29"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~488 minecraft:gray_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~260 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~266 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"16,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~488 minecraft:gray_concrete run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~282 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 256 $(z) if block ~288 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~308 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"19,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~320 ~ ~480 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"21,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~356 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"22,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~372 ~ ~491 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 105 $(z) if block ~383 ~ ~480 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~395 ~ ~491 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 100 $(z) if block ~384 ~ ~480 minecraft:sea_lantern run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"24,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~404 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"25,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~444 ~ ~480 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~488 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~452 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"28,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~488 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 256 $(z) if block ~479 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~489 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~488 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~500 ~ ~484 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~505 ~ ~495 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"31,30"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~264 ~ ~504 minecraft:smooth_stone run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~265 ~ ~511 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"16,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~280 ~ ~504 minecraft:smooth_stone run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~280 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~281 ~ ~511 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"17,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~296 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~292 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 256 $(z) if block ~288 ~ ~508 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"18,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~312 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"19,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~328 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~328 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~326 ~ ~503 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"20,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~344 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~340 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"21,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~360 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"22,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~376 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~376 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 77 $(z) if block ~383 ~ ~498 minecraft:crimson_sign run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"23,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~392 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"24,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~408 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"25,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~424 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~424 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"26,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~440 ~ ~504 minecraft:polished_blackstone_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~436 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 84 $(z) if block ~440 ~ ~503 minecraft:crying_obsidian run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"27,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~456 ~ ~504 minecraft:polished_blackstone run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 1 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 1 run data modify storage riftbrek:paste miss append value {c:"28,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~472 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~472 ~ ~504 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 256 $(z) if block ~479 ~ ~508 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"29,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~488 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) -44 $(z) if block ~484 ~ ~500 minecraft:deepslate_bricks run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~488 ~ ~511 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 3 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 3 run data modify storage riftbrek:paste miss append value {c:"30,31"}
scoreboard players set #c rb_p 0
$execute positioned $(x) 76 $(z) if block ~504 ~ ~504 minecraft:grass_block run scoreboard players add #c rb_p 1
$execute positioned $(x) 259 $(z) if block ~504 ~ ~511 minecraft:purple_concrete run scoreboard players add #c rb_p 1
scoreboard players add #TOT rb_p 1
execute if score #c rb_p matches 2 run scoreboard players add #OK rb_p 1
execute unless score #c rb_p matches 2 run data modify storage riftbrek:paste miss append value {c:"31,31"}
tellraw @s [{"text":"[PASTE zone 10] chunks OK: ","color":"light_purple"},{"score":{"name":"#OK","objective":"rb_p"},"color":"white"},{"text":" / "},{"score":{"name":"#TOT","objective":"rb_p"},"color":"white"}]
execute unless score #OK rb_p = #TOT rb_p run tellraw @s [{"text":"  MISSING chunk(cx,cz): ","color":"red"},{"nbt":"miss[].c","storage":"riftbrek:paste","separator":"  ","color":"gray"}]
execute if score #OK rb_p = #TOT rb_p run tellraw @s {"text":"  zone 10 COMPLETE","color":"green"}
execute if score #OK rb_p = #TOT rb_p run scoreboard players set #Z10 rb_p 1
