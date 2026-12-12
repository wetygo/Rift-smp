kill @e[type=minecraft:block_display,tag=rb_flpart_queen]
kill @e[type=minecraft:armor_stand,tag=rb_queen]
scoreboard players set #A_queen rb_fl 0
# legacy cleanup: ships spawned before the royal rebrand used the old tags
kill @e[type=minecraft:block_display,tag=rb_flpart_king]
kill @e[type=minecraft:armor_stand,tag=rb_king]
