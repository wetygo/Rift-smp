kill @e[type=minecraft:armor_stand,tag=rb_ship3]
kill @e[type=minecraft:block_display,tag=rb_flpart_ship3]
summon minecraft:armor_stand 8230.50 250 8280.50 {Tags:["rb_fleet","rb_ship3"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}
execute at @e[type=minecraft:armor_stand,tag=rb_ship3,limit=1] run function riftbrek:fleet/model_ship
execute as @e[type=minecraft:block_display,tag=rb_fl_new] run ride @s mount @e[type=minecraft:armor_stand,tag=rb_ship3,limit=1]
execute as @e[type=minecraft:block_display,tag=rb_fl_new] run rotate @s 0 0
tag @e[type=minecraft:block_display,tag=rb_fl_new] add rb_flpart_ship3
tag @e[type=minecraft:block_display,tag=rb_fl_new] remove rb_fl_new
scoreboard players set #P_ship3 rb_fl 0
scoreboard players set #T_ship3 rb_fl 100
scoreboard players set #A_ship3 rb_fl 1
scoreboard players set #ON rb_fl 1
