$execute unless score @s rb_id matches $(id) run return fail
$execute unless score @s rb_clear matches $(clear) run return fail
scoreboard players operation @s rb_idrank = @s rb_clear
