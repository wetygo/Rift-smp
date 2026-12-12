"""FLYING FLEET (data pack): the symmetric Airlander 10 as block_display models riding an invisible carrier that is moved along a closed path.
  * 8 patrol ships (brand livery: purple / light blue / black) on a ring of radius 250 round the HQ centre, QUEEN BLIMP (2x size, purple + black) on a slow inner loop,
    all at Y 300 (above the 298 spire and above the docks).  The ships fly NOSE-FIRST and bank round the curves: the carrier follows 192 short straight segments per lap and every segment re-aims the whole model (entity yaw).
  * ~2,300 display entities per ship: start with the queen and 1-2 patrol ships and watch TPS.   Absolute coordinates: HQ origin = world X/Z 8192.
Commands (OP):  /function riftbrek:admin/queen_on  | queen_off | fleet_on (2 ships) | fleet_all_on (8) | fleet_off | fleet_ship_<1..8>_on | fleet_ship_<1..8>_off | fleet_forceload
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
CX, CZ, Y = 8575, 8575, 300
SEG = 192                        # straight segments per lap (a segment is 1-2 degrees of the circle, so the ships turn smoothly)
# (radius, direction +1 clockwise / -1 anticlockwise, ticks per segment) per ship: two rings flown in opposite directions, queen on the inside loop
RINGS = [(260, 1, 20), (340, -1, 26)]
QUEEN = (100, 1, 20)
def _summons(boxes, s):
    out = []
    for (nm, props, x, y, z, sx, sy, sz) in boxes:
        st = 'block_state:{Name:"%s"' % nm
        if props:
            st += ",Properties:{%s}" % ",".join('%s:"%s"' % (k, v) for k, v in sorted(props.items()))
        st += "}"
        out.append('summon minecraft:block_display ~ ~ ~ {Tags:["rb_fl_new"],view_range:8f,%s,'
                   'transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[%df,%df,%df],scale:[%df,%df,%df]}}'
                   % (st, x * s, y * s, z * s, sx * s, sy * s, sz * s))
    return out


def path(R, k, n, d):
    """(x, z) of the segment end points (direction d) and the segment the ship k of n starts in"""
    pts = [(CX + R * math.cos(d * 2 * math.pi * i / SEG), CZ + R * math.sin(d * 2 * math.pi * i / SEG)) for i in range(SEG + 1)]
    return pts, (k * SEG // n) % SEG


def yaw(dx, dz):
    """Minecraft yaw (0 = +z / south, 90 = west) of a heading; the model's bow is at +z"""
    return -math.degrees(math.atan2(dx, dz))


def add(P):
    boxes = json.load(open(os.path.join(HERE, "fleet_boxes.json")))
    P.fn("fleet/model_ship", ["# summons the patrol-ship model (tag rb_fl_new) at the executing position"] + _summons(boxes["ship"], 1))
    P.fn("fleet/model_queen", ["# summons the QUEEN BLIMP model, 2x size (tag rb_fl_new) at the executing position"] + _summons(boxes["queen"], 2))
    ships = []
    for k in range(8):                                                   # odd ships on the outer ring (anticlockwise), even on the inner ring (clockwise), 4 per ring
        R, d, T = RINGS[k % 2]
        ships.append(dict(i=k + 1, R=R, d=d, T=T, n=4, k=k // 2, model="ship", name="ship%d" % (k + 1)))
    ships.append(dict(i=9, R=QUEEN[0], d=QUEEN[1], T=QUEEN[2], n=1, k=0, model="queen", name="queen"))
    P.fn("fleet/init", ["scoreboard objectives add rb_fl dummy"])
    tick_lines, on_all, off_all = [], [], []
    for sh in ships:
        nm, T = sh["name"], sh["T"]
        pts, s0 = path(sh["R"], sh["k"], sh["n"], sh["d"])
        x0, z0 = pts[s0]
        tag, part = "rb_" + nm, "rb_flpart_" + nm
        P.fn("fleet/spawn_" + nm, [
            f'summon minecraft:armor_stand {x0:.2f} {Y} {z0:.2f} {{Tags:["rb_fleet","{tag}"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}}',
            f"execute positioned {x0:.2f} {Y} {z0:.2f} run function riftbrek:fleet/model_{sh['model']}",
            f"execute as @e[type=minecraft:block_display,tag=rb_fl_new] run ride @s mount @e[type=minecraft:armor_stand,tag={tag},limit=1]",
            f"execute as @e[type=minecraft:block_display,tag=rb_fl_new] run rotate @s {yaw(pts[s0 + 1][0] - pts[s0][0], pts[s0 + 1][1] - pts[s0][1]):.2f} 0",
            f"tag @e[type=minecraft:block_display,tag=rb_fl_new] add {part}",
            "tag @e[type=minecraft:block_display,tag=rb_fl_new] remove rb_fl_new",
            f"scoreboard players set #T_{nm} rb_fl {s0 * T}",
            f"scoreboard players set #A_{nm} rb_fl 1",
            "scoreboard players set #ON rb_fl 1"])
        P.fn("fleet/despawn_" + nm, [f"kill @e[type=minecraft:block_display,tag={part}]", f"kill @e[type=minecraft:armor_stand,tag={tag}]",
                                      f"scoreboard players set #A_{nm} rb_fl 0"])
        # movement: one straight segment of the polygon every T ticks, then snap to the exact vertex
        lines = [f"scoreboard players add #T_{nm} rb_fl 1",
                 f"scoreboard players operation #S rb_fl = #T_{nm} rb_fl",
                 f"scoreboard players set #D rb_fl {T}",
                 "scoreboard players operation #S rb_fl /= #D rb_fl",
                 f"scoreboard players operation #M rb_fl = #T_{nm} rb_fl", "scoreboard players operation #M rb_fl %= #D rb_fl"]
        for i in range(SEG):
            dx, dz = (pts[i + 1][0] - pts[i][0]) / T, (pts[i + 1][1] - pts[i][1]) / T
            lines.append(f"execute if score #S rb_fl matches {i} as @e[type=minecraft:armor_stand,tag={tag}] at @s run tp @s ~{dx:.4f} ~ ~{dz:.4f}")
            lines.append(f"execute if score #S rb_fl matches {i} if score #M rb_fl matches 0 as @e[type=minecraft:block_display,tag={part}] run rotate @s {yaw(dx, dz):.2f} 0")
        lines.append(f"execute if score #T_{nm} rb_fl matches {SEG * T}.. run tp @e[type=minecraft:armor_stand,tag={tag}] {pts[0][0]:.2f} {Y} {pts[0][1]:.2f}")
        lines.append(f"execute if score #T_{nm} rb_fl matches {SEG * T}.. run scoreboard players set #T_{nm} rb_fl 0")
        P.fn("fleet/move_" + nm, lines)
        tick_lines.append(f"execute if score #A_{nm} rb_fl matches 1 run function riftbrek:fleet/move_{nm}")
        P.fn(f"admin/fleet_{'queen' if nm == 'queen' else 'ship_%d' % sh['i']}_on", [f"function riftbrek:fleet/spawn_{nm}"])
        P.fn(f"admin/fleet_{'queen' if nm == 'queen' else 'ship_%d' % sh['i']}_off", [f"function riftbrek:fleet/despawn_{nm}"])
        (off_all if True else None).append(f"function riftbrek:fleet/despawn_{nm}")
        if nm != "queen":
            on_all.append(f"function riftbrek:fleet/spawn_{nm}")
    P.fn("fleet/tick", tick_lines)
    P.fn("admin/queen_on", ["# OP ONLY. The QUEEN BLIMP (2x, purple + black), ~2,100 display entities, inner loop at Y 300.", "function riftbrek:fleet/spawn_queen"])
    P.fn("admin/queen_off", ["function riftbrek:fleet/despawn_queen"])
    P.fn("admin/fleet_on", ["# OP ONLY. A squadron of 2 patrol ships on opposite sides of the ring (~4,600 display entities). Add admin/queen_on for the queen."] +
         ["function riftbrek:fleet/spawn_ship1", "function riftbrek:fleet/spawn_ship5"])
    P.fn("admin/fleet_all_on", ["# OP ONLY. EVERY blimp flying: 8 patrol ships + the QUEEN (~20,000 display entities, about 7 TPS on a test server!). Prefer admin/fleet_on + admin/queen_on."] +
         on_all + ["function riftbrek:fleet/spawn_queen"])
    P.fn("admin/fleet_off", off_all)
    # chunks along both paths stay loaded (a ship only moves while its carrier's chunk is loaded)
    chunks = set()
    for R in (RINGS[0][0], RINGS[1][0], QUEEN[0]):
        for i in range(SEG * 2):
            a = 2 * math.pi * i / (SEG * 2)
            for dx in (-16, 0, 16):
                for dz in (-16, 0, 16):
                    chunks.add((int(math.floor((CX + R * math.cos(a) + dx) / 16)), int(math.floor((CZ + R * math.sin(a) + dz) / 16))))
    P.fn("admin/fleet_forceload", ["# OP ONLY. Keeps every chunk along the ship paths loaded (%d chunks) so the ships keep flying when nobody is near." % len(chunks)] +
         [f"forceload add {cx * 16} {cz * 16}" for cx, cz in sorted(chunks)])
    P.fn("admin/fleet_forceload_off", [f"forceload remove {cx * 16} {cz * 16}" for cx, cz in sorted(chunks)])
