tag @s add rb_clear_v2
scoreboard players set @s rb_clear 1
execute if entity @s[tag=rb_specialist] run scoreboard players set @s rb_clear 2
execute if entity @s[tag=rb_officer] run scoreboard players set @s rb_clear 3
execute if entity @s[tag=rb_leader] run scoreboard players set @s rb_clear 4
execute if entity @s[tag=rb_royal] run scoreboard players set @s rb_clear 5
execute if score @s rb_clear matches 1 run function riftbrek:admin/_setrank {rank:"Member"}
execute if score @s rb_clear matches 2 run function riftbrek:admin/_setrank {rank:"Specialist"}
execute if score @s rb_clear matches 3 run function riftbrek:admin/_setrank {rank:"Officer"}
execute if score @s rb_clear matches 4 run function riftbrek:admin/_setrank {rank:"Leader"}
execute if score @s rb_clear matches 5 run function riftbrek:admin/_setrank {rank:"Royal"}
execute if entity @s[tag=rb_sovereign,tag=rb_royal] if score @s rb_id = #QUEEN rb_id run function riftbrek:admin/_setrank {rank:"Queen"}
