# Output is private. Veil records require a delegated player or the server console.
data modify storage riftbrek:tmp rec set value {}
$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"
execute unless data storage riftbrek:tmp rec.id run return fail
execute if data storage riftbrek:tmp rec{key:"veil"} if entity @s unless function riftbrek:registry/can_read_veil run return run tellraw @s {"text":"DENIED: Veil registry delegation required.","color":"red"}
function riftbrek:registry/show_full with storage riftbrek:tmp rec
