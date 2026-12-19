execute if score #QUEEN rb_id matches 1.. unless score @s rb_id = #QUEEN rb_id run return run tellraw @s {"text":"A Queen account is already bound.","color":"red"}
scoreboard players operation #QUEEN rb_id = @s rb_id
tag @s add rb_sovereign
function riftbrek:admin/royal_apply
function riftbrek:book/issue
