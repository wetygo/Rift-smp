scoreboard players add #T_ship1 rb_fl 1
scoreboard players operation #S rb_fl = #T_ship1 rb_fl
scoreboard players set #D rb_fl 20
scoreboard players operation #S rb_fl /= #D rb_fl
scoreboard players operation #M rb_fl = #T_ship1 rb_fl
scoreboard players operation #M rb_fl %= #D rb_fl
execute if score #S rb_fl matches 0 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0070 ~ ~0.4253
execute if score #S rb_fl matches 0 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 0.94 0
execute if score #S rb_fl matches 1 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0209 ~ ~0.4249
execute if score #S rb_fl matches 1 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 2.81 0
execute if score #S rb_fl matches 2 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0348 ~ ~0.4240
execute if score #S rb_fl matches 2 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 4.69 0
execute if score #S rb_fl matches 3 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0486 ~ ~0.4226
execute if score #S rb_fl matches 3 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 6.56 0
execute if score #S rb_fl matches 4 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0624 ~ ~0.4208
execute if score #S rb_fl matches 4 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 8.44 0
execute if score #S rb_fl matches 5 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0762 ~ ~0.4185
execute if score #S rb_fl matches 5 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 10.31 0
execute if score #S rb_fl matches 6 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0898 ~ ~0.4158
execute if score #S rb_fl matches 6 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 12.19 0
execute if score #S rb_fl matches 7 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1034 ~ ~0.4127
execute if score #S rb_fl matches 7 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 14.06 0
execute if score #S rb_fl matches 8 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1168 ~ ~0.4091
execute if score #S rb_fl matches 8 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 15.94 0
execute if score #S rb_fl matches 9 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1301 ~ ~0.4050
execute if score #S rb_fl matches 9 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 17.81 0
execute if score #S rb_fl matches 10 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1433 ~ ~0.4005
execute if score #S rb_fl matches 10 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 19.69 0
execute if score #S rb_fl matches 11 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1563 ~ ~0.3956
execute if score #S rb_fl matches 11 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 21.56 0
execute if score #S rb_fl matches 12 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1692 ~ ~0.3903
execute if score #S rb_fl matches 12 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 23.44 0
execute if score #S rb_fl matches 13 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1819 ~ ~0.3846
execute if score #S rb_fl matches 13 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 25.31 0
execute if score #S rb_fl matches 14 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1944 ~ ~0.3784
execute if score #S rb_fl matches 14 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 27.19 0
execute if score #S rb_fl matches 15 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2066 ~ ~0.3718
execute if score #S rb_fl matches 15 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 29.06 0
execute if score #S rb_fl matches 16 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2187 ~ ~0.3649
execute if score #S rb_fl matches 16 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 30.94 0
execute if score #S rb_fl matches 17 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2305 ~ ~0.3575
execute if score #S rb_fl matches 17 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 32.81 0
execute if score #S rb_fl matches 18 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2421 ~ ~0.3498
execute if score #S rb_fl matches 18 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 34.69 0
execute if score #S rb_fl matches 19 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2534 ~ ~0.3417
execute if score #S rb_fl matches 19 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 36.56 0
execute if score #S rb_fl matches 20 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2645 ~ ~0.3332
execute if score #S rb_fl matches 20 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 38.44 0
execute if score #S rb_fl matches 21 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2752 ~ ~0.3244
execute if score #S rb_fl matches 21 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 40.31 0
execute if score #S rb_fl matches 22 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2857 ~ ~0.3152
execute if score #S rb_fl matches 22 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 42.19 0
execute if score #S rb_fl matches 23 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2958 ~ ~0.3057
execute if score #S rb_fl matches 23 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 44.06 0
execute if score #S rb_fl matches 24 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3057 ~ ~0.2958
execute if score #S rb_fl matches 24 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 45.94 0
execute if score #S rb_fl matches 25 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3152 ~ ~0.2857
execute if score #S rb_fl matches 25 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 47.81 0
execute if score #S rb_fl matches 26 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3244 ~ ~0.2752
execute if score #S rb_fl matches 26 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 49.69 0
execute if score #S rb_fl matches 27 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3332 ~ ~0.2645
execute if score #S rb_fl matches 27 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 51.56 0
execute if score #S rb_fl matches 28 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3417 ~ ~0.2534
execute if score #S rb_fl matches 28 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 53.44 0
execute if score #S rb_fl matches 29 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3498 ~ ~0.2421
execute if score #S rb_fl matches 29 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 55.31 0
execute if score #S rb_fl matches 30 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3575 ~ ~0.2305
execute if score #S rb_fl matches 30 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 57.19 0
execute if score #S rb_fl matches 31 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3649 ~ ~0.2187
execute if score #S rb_fl matches 31 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 59.06 0
execute if score #S rb_fl matches 32 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3718 ~ ~0.2066
execute if score #S rb_fl matches 32 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 60.94 0
execute if score #S rb_fl matches 33 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3784 ~ ~0.1944
execute if score #S rb_fl matches 33 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 62.81 0
execute if score #S rb_fl matches 34 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3846 ~ ~0.1819
execute if score #S rb_fl matches 34 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 64.69 0
execute if score #S rb_fl matches 35 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3903 ~ ~0.1692
execute if score #S rb_fl matches 35 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 66.56 0
execute if score #S rb_fl matches 36 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3956 ~ ~0.1563
execute if score #S rb_fl matches 36 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 68.44 0
execute if score #S rb_fl matches 37 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4005 ~ ~0.1433
execute if score #S rb_fl matches 37 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 70.31 0
execute if score #S rb_fl matches 38 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4050 ~ ~0.1301
execute if score #S rb_fl matches 38 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 72.19 0
execute if score #S rb_fl matches 39 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4091 ~ ~0.1168
execute if score #S rb_fl matches 39 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 74.06 0
execute if score #S rb_fl matches 40 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4127 ~ ~0.1034
execute if score #S rb_fl matches 40 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 75.94 0
execute if score #S rb_fl matches 41 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4158 ~ ~0.0898
execute if score #S rb_fl matches 41 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 77.81 0
execute if score #S rb_fl matches 42 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4185 ~ ~0.0762
execute if score #S rb_fl matches 42 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 79.69 0
execute if score #S rb_fl matches 43 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4208 ~ ~0.0624
execute if score #S rb_fl matches 43 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 81.56 0
execute if score #S rb_fl matches 44 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4226 ~ ~0.0486
execute if score #S rb_fl matches 44 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 83.44 0
execute if score #S rb_fl matches 45 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4240 ~ ~0.0348
execute if score #S rb_fl matches 45 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 85.31 0
execute if score #S rb_fl matches 46 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4249 ~ ~0.0209
execute if score #S rb_fl matches 46 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 87.19 0
execute if score #S rb_fl matches 47 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4253 ~ ~0.0070
execute if score #S rb_fl matches 47 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 89.06 0
execute if score #S rb_fl matches 48 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4253 ~ ~-0.0070
execute if score #S rb_fl matches 48 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 90.94 0
execute if score #S rb_fl matches 49 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4249 ~ ~-0.0209
execute if score #S rb_fl matches 49 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 92.81 0
execute if score #S rb_fl matches 50 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4240 ~ ~-0.0348
execute if score #S rb_fl matches 50 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 94.69 0
execute if score #S rb_fl matches 51 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4226 ~ ~-0.0486
execute if score #S rb_fl matches 51 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 96.56 0
execute if score #S rb_fl matches 52 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4208 ~ ~-0.0624
execute if score #S rb_fl matches 52 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 98.44 0
execute if score #S rb_fl matches 53 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4185 ~ ~-0.0762
execute if score #S rb_fl matches 53 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 100.31 0
execute if score #S rb_fl matches 54 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4158 ~ ~-0.0898
execute if score #S rb_fl matches 54 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 102.19 0
execute if score #S rb_fl matches 55 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4127 ~ ~-0.1034
execute if score #S rb_fl matches 55 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 104.06 0
execute if score #S rb_fl matches 56 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4091 ~ ~-0.1168
execute if score #S rb_fl matches 56 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 105.94 0
execute if score #S rb_fl matches 57 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4050 ~ ~-0.1301
execute if score #S rb_fl matches 57 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 107.81 0
execute if score #S rb_fl matches 58 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.4005 ~ ~-0.1433
execute if score #S rb_fl matches 58 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 109.69 0
execute if score #S rb_fl matches 59 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3956 ~ ~-0.1563
execute if score #S rb_fl matches 59 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 111.56 0
execute if score #S rb_fl matches 60 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3903 ~ ~-0.1692
execute if score #S rb_fl matches 60 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 113.44 0
execute if score #S rb_fl matches 61 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3846 ~ ~-0.1819
execute if score #S rb_fl matches 61 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 115.31 0
execute if score #S rb_fl matches 62 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3784 ~ ~-0.1944
execute if score #S rb_fl matches 62 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 117.19 0
execute if score #S rb_fl matches 63 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3718 ~ ~-0.2066
execute if score #S rb_fl matches 63 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 119.06 0
execute if score #S rb_fl matches 64 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3649 ~ ~-0.2187
execute if score #S rb_fl matches 64 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 120.94 0
execute if score #S rb_fl matches 65 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3575 ~ ~-0.2305
execute if score #S rb_fl matches 65 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 122.81 0
execute if score #S rb_fl matches 66 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3498 ~ ~-0.2421
execute if score #S rb_fl matches 66 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 124.69 0
execute if score #S rb_fl matches 67 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3417 ~ ~-0.2534
execute if score #S rb_fl matches 67 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 126.56 0
execute if score #S rb_fl matches 68 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3332 ~ ~-0.2645
execute if score #S rb_fl matches 68 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 128.44 0
execute if score #S rb_fl matches 69 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3244 ~ ~-0.2752
execute if score #S rb_fl matches 69 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 130.31 0
execute if score #S rb_fl matches 70 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3152 ~ ~-0.2857
execute if score #S rb_fl matches 70 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 132.19 0
execute if score #S rb_fl matches 71 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.3057 ~ ~-0.2958
execute if score #S rb_fl matches 71 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 134.06 0
execute if score #S rb_fl matches 72 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2958 ~ ~-0.3057
execute if score #S rb_fl matches 72 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 135.94 0
execute if score #S rb_fl matches 73 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2857 ~ ~-0.3152
execute if score #S rb_fl matches 73 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 137.81 0
execute if score #S rb_fl matches 74 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2752 ~ ~-0.3244
execute if score #S rb_fl matches 74 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 139.69 0
execute if score #S rb_fl matches 75 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2645 ~ ~-0.3332
execute if score #S rb_fl matches 75 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 141.56 0
execute if score #S rb_fl matches 76 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2534 ~ ~-0.3417
execute if score #S rb_fl matches 76 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 143.44 0
execute if score #S rb_fl matches 77 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2421 ~ ~-0.3498
execute if score #S rb_fl matches 77 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 145.31 0
execute if score #S rb_fl matches 78 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2305 ~ ~-0.3575
execute if score #S rb_fl matches 78 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 147.19 0
execute if score #S rb_fl matches 79 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2187 ~ ~-0.3649
execute if score #S rb_fl matches 79 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 149.06 0
execute if score #S rb_fl matches 80 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.2066 ~ ~-0.3718
execute if score #S rb_fl matches 80 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 150.94 0
execute if score #S rb_fl matches 81 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1944 ~ ~-0.3784
execute if score #S rb_fl matches 81 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 152.81 0
execute if score #S rb_fl matches 82 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1819 ~ ~-0.3846
execute if score #S rb_fl matches 82 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 154.69 0
execute if score #S rb_fl matches 83 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1692 ~ ~-0.3903
execute if score #S rb_fl matches 83 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 156.56 0
execute if score #S rb_fl matches 84 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1563 ~ ~-0.3956
execute if score #S rb_fl matches 84 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 158.44 0
execute if score #S rb_fl matches 85 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1433 ~ ~-0.4005
execute if score #S rb_fl matches 85 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 160.31 0
execute if score #S rb_fl matches 86 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1301 ~ ~-0.4050
execute if score #S rb_fl matches 86 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 162.19 0
execute if score #S rb_fl matches 87 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1168 ~ ~-0.4091
execute if score #S rb_fl matches 87 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 164.06 0
execute if score #S rb_fl matches 88 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.1034 ~ ~-0.4127
execute if score #S rb_fl matches 88 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 165.94 0
execute if score #S rb_fl matches 89 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0898 ~ ~-0.4158
execute if score #S rb_fl matches 89 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 167.81 0
execute if score #S rb_fl matches 90 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0762 ~ ~-0.4185
execute if score #S rb_fl matches 90 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 169.69 0
execute if score #S rb_fl matches 91 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0624 ~ ~-0.4208
execute if score #S rb_fl matches 91 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 171.56 0
execute if score #S rb_fl matches 92 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0486 ~ ~-0.4226
execute if score #S rb_fl matches 92 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 173.44 0
execute if score #S rb_fl matches 93 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0348 ~ ~-0.4240
execute if score #S rb_fl matches 93 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 175.31 0
execute if score #S rb_fl matches 94 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0209 ~ ~-0.4249
execute if score #S rb_fl matches 94 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 177.19 0
execute if score #S rb_fl matches 95 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~-0.0070 ~ ~-0.4253
execute if score #S rb_fl matches 95 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s 179.06 0
execute if score #S rb_fl matches 96 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0070 ~ ~-0.4253
execute if score #S rb_fl matches 96 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -179.06 0
execute if score #S rb_fl matches 97 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0209 ~ ~-0.4249
execute if score #S rb_fl matches 97 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -177.19 0
execute if score #S rb_fl matches 98 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0348 ~ ~-0.4240
execute if score #S rb_fl matches 98 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -175.31 0
execute if score #S rb_fl matches 99 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0486 ~ ~-0.4226
execute if score #S rb_fl matches 99 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -173.44 0
execute if score #S rb_fl matches 100 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0624 ~ ~-0.4208
execute if score #S rb_fl matches 100 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -171.56 0
execute if score #S rb_fl matches 101 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0762 ~ ~-0.4185
execute if score #S rb_fl matches 101 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -169.69 0
execute if score #S rb_fl matches 102 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0898 ~ ~-0.4158
execute if score #S rb_fl matches 102 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -167.81 0
execute if score #S rb_fl matches 103 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1034 ~ ~-0.4127
execute if score #S rb_fl matches 103 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -165.94 0
execute if score #S rb_fl matches 104 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1168 ~ ~-0.4091
execute if score #S rb_fl matches 104 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -164.06 0
execute if score #S rb_fl matches 105 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1301 ~ ~-0.4050
execute if score #S rb_fl matches 105 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -162.19 0
execute if score #S rb_fl matches 106 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1433 ~ ~-0.4005
execute if score #S rb_fl matches 106 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -160.31 0
execute if score #S rb_fl matches 107 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1563 ~ ~-0.3956
execute if score #S rb_fl matches 107 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -158.44 0
execute if score #S rb_fl matches 108 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1692 ~ ~-0.3903
execute if score #S rb_fl matches 108 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -156.56 0
execute if score #S rb_fl matches 109 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1819 ~ ~-0.3846
execute if score #S rb_fl matches 109 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -154.69 0
execute if score #S rb_fl matches 110 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1944 ~ ~-0.3784
execute if score #S rb_fl matches 110 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -152.81 0
execute if score #S rb_fl matches 111 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2066 ~ ~-0.3718
execute if score #S rb_fl matches 111 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -150.94 0
execute if score #S rb_fl matches 112 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2187 ~ ~-0.3649
execute if score #S rb_fl matches 112 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -149.06 0
execute if score #S rb_fl matches 113 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2305 ~ ~-0.3575
execute if score #S rb_fl matches 113 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -147.19 0
execute if score #S rb_fl matches 114 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2421 ~ ~-0.3498
execute if score #S rb_fl matches 114 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -145.31 0
execute if score #S rb_fl matches 115 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2534 ~ ~-0.3417
execute if score #S rb_fl matches 115 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -143.44 0
execute if score #S rb_fl matches 116 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2645 ~ ~-0.3332
execute if score #S rb_fl matches 116 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -141.56 0
execute if score #S rb_fl matches 117 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2752 ~ ~-0.3244
execute if score #S rb_fl matches 117 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -139.69 0
execute if score #S rb_fl matches 118 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2857 ~ ~-0.3152
execute if score #S rb_fl matches 118 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -137.81 0
execute if score #S rb_fl matches 119 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2958 ~ ~-0.3057
execute if score #S rb_fl matches 119 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -135.94 0
execute if score #S rb_fl matches 120 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3057 ~ ~-0.2958
execute if score #S rb_fl matches 120 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -134.06 0
execute if score #S rb_fl matches 121 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3152 ~ ~-0.2857
execute if score #S rb_fl matches 121 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -132.19 0
execute if score #S rb_fl matches 122 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3244 ~ ~-0.2752
execute if score #S rb_fl matches 122 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -130.31 0
execute if score #S rb_fl matches 123 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3332 ~ ~-0.2645
execute if score #S rb_fl matches 123 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -128.44 0
execute if score #S rb_fl matches 124 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3417 ~ ~-0.2534
execute if score #S rb_fl matches 124 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -126.56 0
execute if score #S rb_fl matches 125 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3498 ~ ~-0.2421
execute if score #S rb_fl matches 125 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -124.69 0
execute if score #S rb_fl matches 126 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3575 ~ ~-0.2305
execute if score #S rb_fl matches 126 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -122.81 0
execute if score #S rb_fl matches 127 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3649 ~ ~-0.2187
execute if score #S rb_fl matches 127 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -120.94 0
execute if score #S rb_fl matches 128 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3718 ~ ~-0.2066
execute if score #S rb_fl matches 128 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -119.06 0
execute if score #S rb_fl matches 129 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3784 ~ ~-0.1944
execute if score #S rb_fl matches 129 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -117.19 0
execute if score #S rb_fl matches 130 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3846 ~ ~-0.1819
execute if score #S rb_fl matches 130 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -115.31 0
execute if score #S rb_fl matches 131 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3903 ~ ~-0.1692
execute if score #S rb_fl matches 131 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -113.44 0
execute if score #S rb_fl matches 132 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3956 ~ ~-0.1563
execute if score #S rb_fl matches 132 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -111.56 0
execute if score #S rb_fl matches 133 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4005 ~ ~-0.1433
execute if score #S rb_fl matches 133 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -109.69 0
execute if score #S rb_fl matches 134 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4050 ~ ~-0.1301
execute if score #S rb_fl matches 134 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -107.81 0
execute if score #S rb_fl matches 135 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4091 ~ ~-0.1168
execute if score #S rb_fl matches 135 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -105.94 0
execute if score #S rb_fl matches 136 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4127 ~ ~-0.1034
execute if score #S rb_fl matches 136 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -104.06 0
execute if score #S rb_fl matches 137 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4158 ~ ~-0.0898
execute if score #S rb_fl matches 137 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -102.19 0
execute if score #S rb_fl matches 138 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4185 ~ ~-0.0762
execute if score #S rb_fl matches 138 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -100.31 0
execute if score #S rb_fl matches 139 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4208 ~ ~-0.0624
execute if score #S rb_fl matches 139 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -98.44 0
execute if score #S rb_fl matches 140 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4226 ~ ~-0.0486
execute if score #S rb_fl matches 140 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -96.56 0
execute if score #S rb_fl matches 141 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4240 ~ ~-0.0348
execute if score #S rb_fl matches 141 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -94.69 0
execute if score #S rb_fl matches 142 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4249 ~ ~-0.0209
execute if score #S rb_fl matches 142 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -92.81 0
execute if score #S rb_fl matches 143 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4253 ~ ~-0.0070
execute if score #S rb_fl matches 143 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -90.94 0
execute if score #S rb_fl matches 144 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4253 ~ ~0.0070
execute if score #S rb_fl matches 144 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -89.06 0
execute if score #S rb_fl matches 145 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4249 ~ ~0.0209
execute if score #S rb_fl matches 145 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -87.19 0
execute if score #S rb_fl matches 146 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4240 ~ ~0.0348
execute if score #S rb_fl matches 146 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -85.31 0
execute if score #S rb_fl matches 147 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4226 ~ ~0.0486
execute if score #S rb_fl matches 147 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -83.44 0
execute if score #S rb_fl matches 148 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4208 ~ ~0.0624
execute if score #S rb_fl matches 148 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -81.56 0
execute if score #S rb_fl matches 149 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4185 ~ ~0.0762
execute if score #S rb_fl matches 149 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -79.69 0
execute if score #S rb_fl matches 150 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4158 ~ ~0.0898
execute if score #S rb_fl matches 150 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -77.81 0
execute if score #S rb_fl matches 151 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4127 ~ ~0.1034
execute if score #S rb_fl matches 151 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -75.94 0
execute if score #S rb_fl matches 152 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4091 ~ ~0.1168
execute if score #S rb_fl matches 152 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -74.06 0
execute if score #S rb_fl matches 153 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4050 ~ ~0.1301
execute if score #S rb_fl matches 153 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -72.19 0
execute if score #S rb_fl matches 154 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.4005 ~ ~0.1433
execute if score #S rb_fl matches 154 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -70.31 0
execute if score #S rb_fl matches 155 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3956 ~ ~0.1563
execute if score #S rb_fl matches 155 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -68.44 0
execute if score #S rb_fl matches 156 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3903 ~ ~0.1692
execute if score #S rb_fl matches 156 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -66.56 0
execute if score #S rb_fl matches 157 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3846 ~ ~0.1819
execute if score #S rb_fl matches 157 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -64.69 0
execute if score #S rb_fl matches 158 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3784 ~ ~0.1944
execute if score #S rb_fl matches 158 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -62.81 0
execute if score #S rb_fl matches 159 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3718 ~ ~0.2066
execute if score #S rb_fl matches 159 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -60.94 0
execute if score #S rb_fl matches 160 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3649 ~ ~0.2187
execute if score #S rb_fl matches 160 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -59.06 0
execute if score #S rb_fl matches 161 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3575 ~ ~0.2305
execute if score #S rb_fl matches 161 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -57.19 0
execute if score #S rb_fl matches 162 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3498 ~ ~0.2421
execute if score #S rb_fl matches 162 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -55.31 0
execute if score #S rb_fl matches 163 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3417 ~ ~0.2534
execute if score #S rb_fl matches 163 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -53.44 0
execute if score #S rb_fl matches 164 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3332 ~ ~0.2645
execute if score #S rb_fl matches 164 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -51.56 0
execute if score #S rb_fl matches 165 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3244 ~ ~0.2752
execute if score #S rb_fl matches 165 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -49.69 0
execute if score #S rb_fl matches 166 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3152 ~ ~0.2857
execute if score #S rb_fl matches 166 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -47.81 0
execute if score #S rb_fl matches 167 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.3057 ~ ~0.2958
execute if score #S rb_fl matches 167 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -45.94 0
execute if score #S rb_fl matches 168 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2958 ~ ~0.3057
execute if score #S rb_fl matches 168 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -44.06 0
execute if score #S rb_fl matches 169 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2857 ~ ~0.3152
execute if score #S rb_fl matches 169 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -42.19 0
execute if score #S rb_fl matches 170 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2752 ~ ~0.3244
execute if score #S rb_fl matches 170 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -40.31 0
execute if score #S rb_fl matches 171 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2645 ~ ~0.3332
execute if score #S rb_fl matches 171 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -38.44 0
execute if score #S rb_fl matches 172 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2534 ~ ~0.3417
execute if score #S rb_fl matches 172 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -36.56 0
execute if score #S rb_fl matches 173 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2421 ~ ~0.3498
execute if score #S rb_fl matches 173 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -34.69 0
execute if score #S rb_fl matches 174 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2305 ~ ~0.3575
execute if score #S rb_fl matches 174 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -32.81 0
execute if score #S rb_fl matches 175 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2187 ~ ~0.3649
execute if score #S rb_fl matches 175 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -30.94 0
execute if score #S rb_fl matches 176 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.2066 ~ ~0.3718
execute if score #S rb_fl matches 176 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -29.06 0
execute if score #S rb_fl matches 177 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1944 ~ ~0.3784
execute if score #S rb_fl matches 177 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -27.19 0
execute if score #S rb_fl matches 178 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1819 ~ ~0.3846
execute if score #S rb_fl matches 178 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -25.31 0
execute if score #S rb_fl matches 179 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1692 ~ ~0.3903
execute if score #S rb_fl matches 179 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -23.44 0
execute if score #S rb_fl matches 180 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1563 ~ ~0.3956
execute if score #S rb_fl matches 180 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -21.56 0
execute if score #S rb_fl matches 181 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1433 ~ ~0.4005
execute if score #S rb_fl matches 181 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -19.69 0
execute if score #S rb_fl matches 182 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1301 ~ ~0.4050
execute if score #S rb_fl matches 182 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -17.81 0
execute if score #S rb_fl matches 183 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1168 ~ ~0.4091
execute if score #S rb_fl matches 183 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -15.94 0
execute if score #S rb_fl matches 184 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.1034 ~ ~0.4127
execute if score #S rb_fl matches 184 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -14.06 0
execute if score #S rb_fl matches 185 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0898 ~ ~0.4158
execute if score #S rb_fl matches 185 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -12.19 0
execute if score #S rb_fl matches 186 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0762 ~ ~0.4185
execute if score #S rb_fl matches 186 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -10.31 0
execute if score #S rb_fl matches 187 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0624 ~ ~0.4208
execute if score #S rb_fl matches 187 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -8.44 0
execute if score #S rb_fl matches 188 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0486 ~ ~0.4226
execute if score #S rb_fl matches 188 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -6.56 0
execute if score #S rb_fl matches 189 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0348 ~ ~0.4240
execute if score #S rb_fl matches 189 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -4.69 0
execute if score #S rb_fl matches 190 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0209 ~ ~0.4249
execute if score #S rb_fl matches 190 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -2.81 0
execute if score #S rb_fl matches 191 as @e[type=minecraft:armor_stand,tag=rb_ship1] at @s run tp @s ~0.0070 ~ ~0.4253
execute if score #S rb_fl matches 191 if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag=rb_flpart_ship1] run rotate @s -0.94 0
execute if score #T_ship1 rb_fl matches 3840.. run tp @e[type=minecraft:armor_stand,tag=rb_ship1] 8835.00 300 8575.00
execute if score #T_ship1 rb_fl matches 3840.. run scoreboard players set #T_ship1 rb_fl 0
