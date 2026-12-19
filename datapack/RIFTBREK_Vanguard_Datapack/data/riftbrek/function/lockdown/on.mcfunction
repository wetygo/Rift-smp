scoreboard players set #GLOBAL rb_lock 1
scoreboard players set #LT rb_lt 0
tellraw @a {"text":"RIFTBREK LOCKDOWN: the headquarters is sealed. Mining fatigue applies to players without staff clearance.","color":"dark_red","bold":true}
title @a title {"text":"LOCKDOWN","color":"dark_red","bold":true}
execute as @a at @s run playsound minecraft:block.bell.use master @s ~ ~ ~ 1 0.6
function riftbrek:lockdown/curse_all_do with storage riftbrek:cfg origin
