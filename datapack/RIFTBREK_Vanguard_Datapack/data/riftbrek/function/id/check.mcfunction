# rb_idrank is -1 for an invalid book or the holder's current clearance.
scoreboard players set @s rb_idrank -1
execute unless entity @s[tag=!rb_revoked,scores={rb_cred=1..,rb_id=1..}] run return fail
execute unless items entity @s weapon.mainhand minecraft:written_book run return fail
data modify storage riftbrek:tmp chk set value {}
data modify storage riftbrek:tmp chk set from entity @s SelectedItem.components."minecraft:custom_data".riftbrek_credential
execute if data storage riftbrek:tmp chk.id if data storage riftbrek:tmp chk.clear run return run function riftbrek:id/check_registry with storage riftbrek:tmp chk
data modify storage riftbrek:tmp chk set value {}
data modify storage riftbrek:tmp chk set from entity @s SelectedItem.components."minecraft:custom_data".rift
execute if data storage riftbrek:tmp chk.id run function riftbrek:id/check2 with storage riftbrek:tmp chk
execute unless score @s rb_idrank = @s rb_clear run scoreboard players set @s rb_idrank -1
