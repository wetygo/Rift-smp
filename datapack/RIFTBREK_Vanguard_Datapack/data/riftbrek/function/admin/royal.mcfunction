# OP ONLY. /function riftbrek:admin/royal {mc:"PlayerName"}
$execute as $(mc) if entity @s[tag=rb_member,tag=!rb_revoked,scores={rb_cred=1..}] run function riftbrek:admin/royal_apply
