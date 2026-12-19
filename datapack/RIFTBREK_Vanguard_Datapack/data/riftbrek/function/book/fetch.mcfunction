data modify storage riftbrek:tmp rec set value {}
$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"
execute unless data storage riftbrek:tmp rec{status:"active"} run return fail
execute store result storage riftbrek:tmp rec.clear int 1 run scoreboard players get @s rb_clear
scoreboard players add @s rb_issued 1
execute if function riftbrek:registry/is_queen run return run function riftbrek:book/give_queen with storage riftbrek:tmp rec
execute if entity @s[tag=rb_veil] run return run function riftbrek:book/give_veil with storage riftbrek:tmp rec
execute if entity @s[tag=rb_guest] run return run function riftbrek:book/give_visitor with storage riftbrek:tmp rec
execute if entity @s[tag=rb_member] run function riftbrek:book/give_member with storage riftbrek:tmp rec
