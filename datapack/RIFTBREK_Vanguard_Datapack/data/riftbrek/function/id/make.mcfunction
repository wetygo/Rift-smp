# OP ONLY.  /function riftbrek:id/make {mc:"PlayerName",discord:"discord_handle",rank:"leader"}   rank = visitor | member | leader | royal
# Gives YOU (the operator) the ID book. The RIFT ID is random and PERMANENTLY tied to the Minecraft name: running it again for the same name returns the same ID.
$execute unless data storage riftbrek:const ranks.$(rank) run return run tellraw @s {"text":"RIFT ID: rank must be visitor, member, leader or royal. Nothing was made.","color":"red"}
data modify storage riftbrek:tmp q set value {}
$data modify storage riftbrek:tmp q.mc set value "$(mc)"
$data modify storage riftbrek:tmp q.discord set value "$(discord)"
$data modify storage riftbrek:tmp q.rank set value "$(rank)"
$execute if data storage riftbrek:ids players."$(mc)".id run data modify storage riftbrek:tmp q.id set from storage riftbrek:ids players."$(mc)".id
$execute unless data storage riftbrek:ids players."$(mc)".id run function riftbrek:id/gen
function riftbrek:id/store with storage riftbrek:tmp q
function riftbrek:id/give with storage riftbrek:tmp q
