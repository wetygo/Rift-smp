function riftbrek:privacy/lava_all_off
scoreboard players set #GLOBAL rb_lock 0
tellraw @a {"text":"RIFTBREK LOCKDOWN LIFTED.","color":"green"}
