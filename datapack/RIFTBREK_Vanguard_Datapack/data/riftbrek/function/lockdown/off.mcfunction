scoreboard players set #GLOBAL rb_lock 0
tellraw @a {"text":"RIFTBREK LOCKDOWN LIFTED. The curse fades.","color":"green"}
execute as @a[tag=!rb_staff] run effect clear @s minecraft:mining_fatigue
execute as @a at @s run playsound minecraft:block.beacon.deactivate master @s ~ ~ ~ 1 1
