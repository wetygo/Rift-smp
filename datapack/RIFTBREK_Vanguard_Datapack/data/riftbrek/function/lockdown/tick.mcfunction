execute if score #GLOBAL rb_lock matches 1 run scoreboard players add #LT rb_lt 1
execute if score #GLOBAL rb_lock matches 1 if score #LT rb_lt matches 100.. run scoreboard players set #LT rb_lt 0
execute if score #GLOBAL rb_lock matches 1 if score #LT rb_lt matches 0 run function riftbrek:lockdown/curse_all_do with storage riftbrek:cfg origin
