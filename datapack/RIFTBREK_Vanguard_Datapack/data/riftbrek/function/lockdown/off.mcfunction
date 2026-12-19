scoreboard players set #GLOBAL rb_lock 0
tellraw @a {"text":"RIFTBREK LOCKDOWN LIFTED. The curse fades.","color":"green"}
execute as @a[tag=rb_cursed] run effect clear @s minecraft:mining_fatigue
tag @a[tag=rb_cursed] remove rb_cursed
execute as @a at @s run playsound minecraft:block.beacon.deactivate master @s ~ ~ ~ 1 1
