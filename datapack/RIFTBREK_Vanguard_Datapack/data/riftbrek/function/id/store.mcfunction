$data modify storage riftbrek:ids players."$(mc)" set value {id:$(id),mc:"$(mc)",discord:"$(discord)",rank:"$(rank)"}
$data modify storage riftbrek:ids by_id."$(id)" set value "$(mc)"
