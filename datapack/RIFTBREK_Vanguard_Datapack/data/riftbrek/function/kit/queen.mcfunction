execute unless function riftbrek:registry/is_queen run return run tellraw @s {"text":"Queen's kit denied: active sovereign credential required.","color":"red"}
execute store result score #now rb_tmp run time query gametime
scoreboard players operation #diff rb_tmp = #now rb_tmp
scoreboard players operation #diff rb_tmp -= @s rb_qkit
execute if score @s rb_qkit matches 1.. if score #diff rb_tmp matches 0..11999 run return fail
scoreboard players operation @s rb_qkit = #now rb_tmp
give @s minecraft:netherite_helmet[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:protection":4,"minecraft:respiration":3,"minecraft:aqua_affinity":1,"minecraft:thorns":3},minecraft:trim={material:"minecraft:amethyst",pattern:"minecraft:flow"}] 1
give @s minecraft:netherite_chestplate[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:protection":4,"minecraft:thorns":3},minecraft:trim={material:"minecraft:amethyst",pattern:"minecraft:flow"}] 1
give @s minecraft:netherite_leggings[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:protection":4,"minecraft:swift_sneak":3,"minecraft:thorns":3},minecraft:trim={material:"minecraft:amethyst",pattern:"minecraft:flow"}] 1
give @s minecraft:netherite_boots[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:protection":4,"minecraft:feather_falling":4,"minecraft:depth_strider":3,"minecraft:soul_speed":3,"minecraft:thorns":3},minecraft:trim={material:"minecraft:amethyst",pattern:"minecraft:flow"}] 1
give @s minecraft:netherite_chestplate[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:protection":4,"minecraft:thorns":3},minecraft:trim={material:"minecraft:amethyst",pattern:"minecraft:eye"}] 1
give @s minecraft:mace[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:breach":4,"minecraft:wind_burst":3,"minecraft:fire_aspect":2}] 1
give @s minecraft:mace[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:density":5,"minecraft:wind_burst":3,"minecraft:fire_aspect":2}] 1
give @s minecraft:trident[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:impaling":5,"minecraft:loyalty":3,"minecraft:channeling":1}] 1
give @s minecraft:trident[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:impaling":5,"minecraft:riptide":3}] 1
give @s minecraft:netherite_pickaxe[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:efficiency":5,"minecraft:fortune":3}] 1
give @s minecraft:netherite_pickaxe[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:efficiency":5,"minecraft:silk_touch":1}] 1
give @s minecraft:netherite_axe[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:efficiency":5,"minecraft:fortune":3,"minecraft:sharpness":5}] 1
give @s minecraft:netherite_axe[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:efficiency":5,"minecraft:silk_touch":1,"minecraft:sharpness":5}] 1
give @s minecraft:netherite_shovel[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:efficiency":5,"minecraft:fortune":3}] 1
give @s minecraft:netherite_shovel[minecraft:enchantments={"minecraft:unbreaking":3,"minecraft:mending":1,"minecraft:efficiency":5,"minecraft:silk_touch":1}] 1
function riftbrek:kit/_done
