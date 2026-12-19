tag @s add rb_clear_v2
execute if entity @s[tag=rb_member,tag=!rb_revoked] run return run function riftbrek:admin/sync_rank
scoreboard players set @s rb_clear 0
