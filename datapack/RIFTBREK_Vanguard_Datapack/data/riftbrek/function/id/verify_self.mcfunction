# /trigger rb_req set 6  - check the ID book in your hand
function riftbrek:id/check
execute if score @s rb_idrank matches 0.. run tellraw @s {"text":"ID CHECKER: book matches your active server credential.","color":"green"}
execute unless score @s rb_idrank matches 0.. run tellraw @s {"text":"ID CHECKER: hold a current ID book issued for your account.","color":"red"}
