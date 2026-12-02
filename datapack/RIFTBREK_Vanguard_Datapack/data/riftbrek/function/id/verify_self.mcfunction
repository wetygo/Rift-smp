# /trigger rb_req set 6  - check the ID book in your hand
function riftbrek:id/check
execute if score @s rb_idrank matches 4.. run tag @s add rb_staff
execute unless score @s rb_idrank matches 4.. run tag @s remove rb_staff
execute if score @s rb_idrank matches 1.. run tellraw @s {"text":"ID CHECKER: valid RIFT ID book accepted.","color":"green"}
execute unless score @s rb_idrank matches 1.. run tellraw @s {"text":"ID CHECKER: no valid RIFT ID book in your main hand.","color":"red"}
execute if score @s rb_idrank matches 4.. run tellraw @s {"text":"Staff rank (leader / royal): exempt from the lockdown curse.","color":"aqua"}
