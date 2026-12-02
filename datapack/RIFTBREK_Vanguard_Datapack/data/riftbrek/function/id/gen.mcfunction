# picks a random 6-digit RIFT ID that nobody has yet
execute store result score #RID rb_tmp run random value 100000..999999
execute store result storage riftbrek:tmp q.id int 1 run scoreboard players get #RID rb_tmp
function riftbrek:id/gen_check with storage riftbrek:tmp q
