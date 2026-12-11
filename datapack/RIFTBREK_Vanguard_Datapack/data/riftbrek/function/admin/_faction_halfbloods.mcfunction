tag @s add rb_halfbloods
tag @s add rb_member
scoreboard players set @s rb_role 7
scoreboard players set @s rb_clear 2
scoreboard players set @s rb_cred 1
team join rb_halfbloods @s
data modify storage riftbrek:tmp q.faction set value "The Half-Bloods"
data modify storage riftbrek:tmp q.fcode set value "HB"
data modify storage riftbrek:tmp q.rank set value "Member"
