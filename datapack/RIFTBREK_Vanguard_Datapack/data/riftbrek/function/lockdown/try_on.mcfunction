function riftbrek:id/check
execute unless score @s rb_idrank matches 4.. run return run tellraw @s {"text":"LOCKDOWN CONSOLE: hold a LEADER or ROYAL RIFT ID book in your main hand.","color":"red"}
tag @s add rb_staff
function riftbrek:lockdown/on
