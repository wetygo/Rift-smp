"""FLYING FLEET (data pack): the symmetric Airlander 10 as block_display models riding an invisible carrier that is moved along a closed path.
  * 8 patrol ships (brand livery: purple / light blue / black) on a ring of radius 250 round the HQ centre, KING BLIMP (2x size, purple + black) on a slow inner loop,
    all at Y 300 (above the 298 spire and above the docks).  Pure translation (the models do not turn), 96 straight segments per lap.
  * ~2,300 display entities per ship: start with the king and 1-2 patrol ships and watch TPS.   Absolute coordinates: HQ origin = world X/Z 8192.
Commands (OP):  /function riftbrek:admin/king_on  | king_off | fleet_on (2 ships) | fleet_all_on (8) | fleet_off | fleet_ship_<1..8>_on | fleet_ship_<1..8>_off | fleet_forceload
"""
import json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
CX, CZ, Y = 8575, 8575, 300
SEG = 96
RING = 250                       # patrol ring radius
KING_R = 60                      # king loop radius
SEG_TICKS = 40                   # ticks per segment, patrol  -> 3840 ticks / lap (about 3 min 12 s)
KING_TICKS = 120                 # king: 11520 ticks / lap (9 min 36 s)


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


def path(R, k, n):
    """(x, z) of the segment end points of ship k of n (phase offset) - and the segment index it starts in"""
    pts = [(CX + R * math.cos(2 * math.pi * i / SEG), CZ + R * math.sin(2 * math.pi * i / SEG)) for i in range(SEG + 1)]
    return pts, (k * SEG // n) % SEG


def add(P):
    boxes = json.load(open(os.path.join(HERE, "fleet_boxes.json")))
    P.fn("fleet/model_ship", ["# summons the patrol-ship model (tag rb_fl_new) at the executing position"] + _summons(boxes["ship"], 1))
    P.fn("fleet/model_king", ["# summons the KING BLIMP model, 2x size (tag rb_fl_new) at the executing position"] + _summons(boxes["king"], 2))
    ships = [dict(i=k + 1, R=RING, T=SEG_TICKS, n=8, k=k, model="ship", name="ship%d" % (k + 1)) for k in range(8)]
    ships.append(dict(i=9, R=KING_R, T=KING_TICKS, n=1, k=0, model="king", name="king"))
    P.fn("fleet/init", ["scoreboard objectives add rb_fl dummy"])
    tick_lines, on_all, off_all = [], [], []
    for sh in ships:
        nm, T = sh["name"], sh["T"]
        pts, s0 = path(sh["R"], sh["k"], sh["n"])
        x0, z0 = pts[s0]
        tag, part = "rb_" + nm, "rb_flpart_" + nm
        P.fn("fleet/spawn_" + nm, [
            f'summon minecraft:armor_stand {x0:.2f} {Y} {z0:.2f} {{Tags:["rb_fleet","{tag}"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}}',
            f"execute positioned {x0:.2f} {Y} {z0:.2f} run function riftbrek:fleet/model_{sh['model']}",
            f"execute as @e[type=minecraft:block_display,tag=rb_fl_new] run ride @s mount @e[type=minecraft:armor_stand,tag={tag},limit=1]",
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
                 "scoreboard players operation #S rb_fl /= #D rb_fl"]
        for i in range(SEG):
            dx, dz = (pts[i + 1][0] - pts[i][0]) / T, (pts[i + 1][1] - pts[i][1]) / T
            lines.append(f"execute if score #S rb_fl matches {i} as @e[type=minecraft:armor_stand,tag={tag}] at @s run tp @s ~{dx:.4f} ~ ~{dz:.4f}")
        lines.append(f"execute if score #T_{nm} rb_fl matches {SEG * T}.. run tp @e[type=minecraft:armor_stand,tag={tag}] {pts[0][0]:.2f} {Y} {pts[0][1]:.2f}")
        lines.append(f"execute if score #T_{nm} rb_fl matches {SEG * T}.. run scoreboard players set #T_{nm} rb_fl 0")
        P.fn("fleet/move_" + nm, lines)
        tick_lines.append(f"execute if score #A_{nm} rb_fl matches 1 run function riftbrek:fleet/move_{nm}")
        P.fn(f"admin/fleet_{'king' if nm == 'king' else 'ship_%d' % sh['i']}_on", [f"function riftbrek:fleet/spawn_{nm}"])
        P.fn(f"admin/fleet_{'king' if nm == 'king' else 'ship_%d' % sh['i']}_off", [f"function riftbrek:fleet/despawn_{nm}"])
        (off_all if True else None).append(f"function riftbrek:fleet/despawn_{nm}")
        if nm != "king":
            on_all.append(f"function riftbrek:fleet/spawn_{nm}")
    P.fn("fleet/tick", tick_lines)
    P.fn("admin/king_on", ["# OP ONLY. The KING BLIMP (2x, purple + black), ~2,100 display entities, inner loop at Y 300.", "function riftbrek:fleet/spawn_king"])
    P.fn("admin/king_off", ["function riftbrek:fleet/despawn_king"])
    P.fn("admin/fleet_on", ["# OP ONLY. A squadron of 2 patrol ships on opposite sides of the ring (~4,600 display entities). Add admin/king_on for the king."] +
         ["function riftbrek:fleet/spawn_ship1", "function riftbrek:fleet/spawn_ship5"])
    P.fn("admin/fleet_all_on", ["# OP ONLY. ALL 8 patrol ships (~18,000 display entities, about 7 TPS on a test server!). Prefer admin/fleet_on."] + on_all)
    P.fn("admin/fleet_off", off_all)
    # chunks along both paths stay loaded (a ship only moves while its carrier's chunk is loaded)
    chunks = set()
    for R in (RING, KING_R):
        for i in range(SEG * 2):
            a = 2 * math.pi * i / (SEG * 2)
            for dx in (-16, 0, 16):
                for dz in (-16, 0, 16):
                    chunks.add((int(math.floor((CX + R * math.cos(a) + dx) / 16)), int(math.floor((CZ + R * math.sin(a) + dz) / 16))))
    P.fn("admin/fleet_forceload", ["# OP ONLY. Keeps every chunk along the ship paths loaded (%d chunks) so the ships keep flying when nobody is near." % len(chunks)] +
         [f"forceload add {cx * 16} {cz * 16}" for cx, cz in sorted(chunks)])
    P.fn("admin/fleet_forceload_off", [f"forceload remove {cx * 16} {cz * 16}" for cx, cz in sorted(chunks)])
