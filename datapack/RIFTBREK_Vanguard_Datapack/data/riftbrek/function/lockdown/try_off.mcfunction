execute unless entity @s[tag=!rb_revoked,scores={rb_clear=4..,rb_cred=1..}] run return run tellraw @s {"text":"LOCKDOWN CONSOLE: active leadership or royal clearance required.","color":"red"}
function riftbrek:lockdown/off
