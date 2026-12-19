# The book is a printable copy of the active registry record.
execute unless entity @s[tag=!rb_revoked,scores={rb_cred=1..,rb_id=1..}] run return run tellraw @s {"text":"Book denied: active credentials required.","color":"red"}
data modify storage riftbrek:tmp q set value {}
execute store result storage riftbrek:tmp q.id int 1 run scoreboard players get @s rb_id
function riftbrek:book/fetch with storage riftbrek:tmp q
