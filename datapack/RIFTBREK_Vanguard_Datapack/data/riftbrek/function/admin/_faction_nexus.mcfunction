tag @s add rb_nexus
tag @s add rb_member
scoreboard players set @s rb_role 8
scoreboard players set @s rb_clear 2
scoreboard players set @s rb_cred 1
team join rb_nexus @s
data modify storage riftbrek:tmp q.faction set value "The Nexus"
data modify storage riftbrek:tmp q.fcode set value "NX"
data modify storage riftbrek:tmp q.rank set value "Member"
