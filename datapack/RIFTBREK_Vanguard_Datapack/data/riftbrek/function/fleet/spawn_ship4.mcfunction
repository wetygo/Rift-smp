summon minecraft:armor_stand 8398.22 300 8751.78 {Tags:["rb_fleet","rb_ship4"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}
execute positioned 8398.22 300 8751.78 run function riftbrek:fleet/model_ship
execute as @e[type=minecraft:block_display,tag=rb_fl_new] run ride @s mount @e[type=minecraft:armor_stand,tag=rb_ship4,limit=1]
tag @e[type=minecraft:block_display,tag=rb_fl_new] add rb_flpart_ship4
tag @e[type=minecraft:block_display,tag=rb_fl_new] remove rb_fl_new
scoreboard players set #T_ship4 rb_fl 1440
scoreboard players set #A_ship4 rb_fl 1
scoreboard players set #ON rb_fl 1
