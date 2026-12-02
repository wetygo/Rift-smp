# runs AS a player: reads the book in their main hand. rb_idrank = 0 invalid, 1 visitor, 2 member, 4 leader, 5 royal
scoreboard players set @s rb_idrank 0
data modify storage riftbrek:tmp chk set value {}
data modify storage riftbrek:tmp chk set from entity @s SelectedItem.components."minecraft:custom_data".rift
execute if data storage riftbrek:tmp chk.id run function riftbrek:id/check2 with storage riftbrek:tmp chk
