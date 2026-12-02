# macro: x,z = schematic origin (admin/origin).  Run: /function riftbrek:admin/verify
tellraw @s {"text":"[RIFTBREK] paste check (PASS = expected block found):","color":"light_purple"}
$execute in minecraft:overworld positioned $(x) 76 $(z) if block ~100 ~ ~100 minecraft:grass_block run tellraw @s {"text":"PASS  ground (grass) at local 100,140,100","color":"green"}
$execute in minecraft:overworld positioned $(x) 76 $(z) unless block ~100 ~ ~100 minecraft:grass_block run tellraw @s {"text":"FAIL  ground (grass) at local 100,140,100 (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) 81 $(z) if block ~378 ~ ~760 minecraft:repeating_command_block run tellraw @s {"text":"PASS  lockdown portcullis controller (south gate)","color":"green"}
$execute in minecraft:overworld positioned $(x) 81 $(z) unless block ~378 ~ ~760 minecraft:repeating_command_block run tellraw @s {"text":"FAIL  lockdown portcullis controller (south gate) (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) 70 $(z) if block ~384 ~ ~331 minecraft:blue_ice run tellraw @s {"text":"PASS  ice boat highway blue ice (Distribution Centre ring)","color":"green"}
$execute in minecraft:overworld positioned $(x) 70 $(z) unless block ~384 ~ ~331 minecraft:blue_ice run tellraw @s {"text":"FAIL  ice boat highway blue ice (Distribution Centre ring) (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) 39 $(z) if block ~560 ~ ~472 minecraft:repeating_command_block run tellraw @s {"text":"PASS  sorter A controller (B5)","color":"green"}
$execute in minecraft:overworld positioned $(x) 39 $(z) unless block ~560 ~ ~472 minecraft:repeating_command_block run tellraw @s {"text":"FAIL  sorter A controller (B5) (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) 32 $(z) if block ~560 ~ ~520 minecraft:repeating_command_block run tellraw @s {"text":"PASS  sorter B controller (B6)","color":"green"}
$execute in minecraft:overworld positioned $(x) 32 $(z) unless block ~560 ~ ~520 minecraft:repeating_command_block run tellraw @s {"text":"FAIL  sorter B controller (B6) (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) -6 $(z) if block ~220 ~ ~300 minecraft:repeating_command_block run tellraw @s {"text":"PASS  synthesis unit (B11)","color":"green"}
$execute in minecraft:overworld positioned $(x) -6 $(z) unless block ~220 ~ ~300 minecraft:repeating_command_block run tellraw @s {"text":"FAIL  synthesis unit (B11) (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) 247 $(z) if block ~383 ~ ~271 minecraft:black_concrete run tellraw @s {"text":"PASS  great spire tip region (citadel)","color":"green"}
$execute in minecraft:overworld positioned $(x) 247 $(z) unless block ~383 ~ ~271 minecraft:black_concrete run tellraw @s {"text":"FAIL  great spire tip region (citadel) (chunk not loaded, wrong origin, or not pasted)","color":"red"}
$execute in minecraft:overworld positioned $(x) 87 $(z) if block ~766 ~ ~750 minecraft:polished_blackstone_bricks run tellraw @s {"text":"PASS  south-east corner tower wall","color":"green"}
$execute in minecraft:overworld positioned $(x) 87 $(z) unless block ~766 ~ ~750 minecraft:polished_blackstone_bricks run tellraw @s {"text":"FAIL  south-east corner tower wall (chunk not loaded, wrong origin, or not pasted)","color":"red"}
