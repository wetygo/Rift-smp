tag @s remove rb_specialist
tag @s remove rb_officer
$execute if data storage riftbrek:const ranks{$(rank):2} run tag @s add rb_specialist
$execute if data storage riftbrek:const ranks{$(rank):3} run tag @s add rb_officer
function riftbrek:admin/sync_rank
tellraw @s {"text":"RIFTBREK: base faction rank updated.","color":"aqua"}
