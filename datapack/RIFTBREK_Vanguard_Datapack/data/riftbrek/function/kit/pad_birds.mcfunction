# The shipped Castle armoury pad is marked with purple glazed terracotta.
execute if block ~ ~1 ~ minecraft:purple_glazed_terracotta[facing=north] run return run function riftbrek:kit/pad_queen
execute as @a[distance=..2.5,tag=rb_birds,tag=!rb_revoked,scores={rb_cred=1..}] run function riftbrek:kit/birds
