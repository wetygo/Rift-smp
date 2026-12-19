execute if function riftbrek:registry/is_queen run return 1
execute if entity @s[tag=rb_leader,tag=rb_veil_reader,tag=!rb_revoked,scores={rb_cred=1..,rb_clear=4..}] run return 1
return 0
