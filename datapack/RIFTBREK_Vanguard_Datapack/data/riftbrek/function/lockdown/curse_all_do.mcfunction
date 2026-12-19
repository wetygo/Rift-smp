# Apply mining fatigue inside the headquarters box based on active clearance.
$execute in minecraft:overworld positioned $(x) -64 $(z) as @a[dx=767,dy=383,dz=767] at @s unless entity @s[tag=!rb_revoked,scores={rb_clear=4..,rb_cred=1..}] run function riftbrek:lockdown/curse_one
