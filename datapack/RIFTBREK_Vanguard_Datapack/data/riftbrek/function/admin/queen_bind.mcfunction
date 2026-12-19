$execute unless entity @a[name="$(mc)",tag=rb_member,tag=rb_birds,tag=!rb_revoked,scores={rb_cred=1..,rb_id=1..}] run return fail
$execute as @a[name="$(mc)",limit=1] run function riftbrek:admin/queen_bind_apply
