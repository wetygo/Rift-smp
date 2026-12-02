effect give @s minecraft:mining_fatigue 12 2 false
execute unless entity @s[tag=rb_cursed] run particle minecraft:elder_guardian ~ ~ ~ 0 0 0 0 1 force @s
execute unless entity @s[tag=rb_cursed] run playsound minecraft:entity.elder_guardian.curse master @s ~ ~ ~ 1 1
execute unless entity @s[tag=rb_cursed] run tellraw @s {"text":"The ELDER GUARDIAN curse: you cannot break blocks during the lockdown.","color":"dark_red"}
tag @s add rb_cursed
