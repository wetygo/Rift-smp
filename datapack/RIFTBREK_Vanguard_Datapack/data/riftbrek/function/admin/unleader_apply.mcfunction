tag @s remove rb_leader
tag @s remove rb_leader_birds
tag @s remove rb_leader_unstables
tag @s remove rb_leader_abstracters
tag @s remove rb_leader_veil
tag @s remove rb_leader_archivist
tag @s remove rb_leader_wildcards
tag @s remove rb_leader_halfbloods
tag @s remove rb_leader_nexus
tag @s remove rb_veil_reader
execute if entity @s[tag=rb_member,tag=!rb_revoked] run function riftbrek:admin/sync_rank
tellraw @s {"text":"RIFTBREK: leadership role removed.","color":"yellow"}
