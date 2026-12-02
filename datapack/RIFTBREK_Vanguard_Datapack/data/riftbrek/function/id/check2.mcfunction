# the registry decides, not the book: id and name must match, and the book must be held by that player
$execute unless data storage riftbrek:ids by_id."$(id)" run return 0
$execute unless data storage riftbrek:ids players."$(mc)"{id:$(id)} run return 0
$execute unless entity @s[name="$(mc)"] run return 0
$data modify storage riftbrek:tmp reg set from storage riftbrek:ids players."$(mc)"
function riftbrek:id/rank_score with storage riftbrek:tmp reg
