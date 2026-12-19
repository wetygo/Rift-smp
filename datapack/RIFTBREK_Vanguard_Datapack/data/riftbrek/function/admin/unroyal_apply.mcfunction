tag @s remove rb_royal
execute if entity @s[tag=rb_member,tag=!rb_revoked] run function riftbrek:admin/sync_rank
tellraw @s {"text":"RIFTBREK: Royal clearance removed.","color":"yellow"}
