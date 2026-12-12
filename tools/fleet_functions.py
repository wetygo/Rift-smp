"""FLYING DOCKED FLEET (data pack): the 8 dock ships and the QUEEN BLIMP are display-entity models on an invisible carrier that shuttles BACK AND FORTH in a straight line
(no orbiting): dock -> out along its own bow axis -> turn round (the model is swapped for its 180-degree twin) -> back to the dock -> wait -> repeat.
Run after the world is built (reads docs/skyfleet_info.json):   fleet_functions.py <datapack dir>
Commands (OP):  /function riftbrek:admin/fleet_on  | fleet_off | queen_on | queen_off | fleet_ship_<1..8>_on / _off | fleet_forceload"""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
pack = sys.argv[1]
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs")
info = json.load(open(os.path.join(D, "skyfleet_info.json")))
boxes = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "riftbrek", "fleet_boxes.json")))
fdir = os.path.join(pack, "data", "riftbrek", "function")
for sub in ("fleet", "admin"):
    os.makedirs(os.path.join(fdir, sub), exist_ok=True)
for fn in os.listdir(os.path.join(fdir, "fleet")):
    os.remove(os.path.join(fdir, "fleet", fn))
for fn in os.listdir(os.path.join(fdir, "admin")):
    if fn.startswith(("fleet_", "queen_")):
        os.remove(os.path.join(fdir, "admin", fn))


def W(path, lines):
    open(os.path.join(fdir, path + ".mcfunction"), "w").write("\n".join(lines) + "\n")


def summons(bx, s):
    out = []
    for (nm, props, x, y, z, sx, sy, sz) in bx:
        st = 'block_state:{Name:"%s"' % nm
        if props:
            st += ",Properties:{%s}" % ",".join('%s:"%s"' % (k, v) for k, v in sorted(props.items()))
        st += "}"
        out.append('summon minecraft:block_display ~ ~ ~ {Tags:["rb_fl_new"],view_range:8f,%s,'
                   'transformation:{left_rotation:[0f,0f,0f,1f],right_rotation:[0f,0f,0f,1f],translation:[%df,%df,%df],scale:[%df,%df,%df]}}'
                   % (st, x * s, y * s, z * s, sx * s, sy * s, sz * s))
    return out


for key, bx, sc in (("ship", boxes["ship"], 1), ("queen", boxes["queen"], 2)):
    W("fleet/model_" + key, ["# summons the model (tag rb_fl_new) at the executing position; its bow is +z (yaw 0)"] + summons(bx, sc))

SPEED = 0.4                                  # blocks per tick (8 blocks / s)
ships = []
for i, s in enumerate(info["sites"]):
    x, y, z = s["dock_pos"]
    ships.append(dict(nm="ship%d" % (i + 1), i=i + 1, model="ship", x=x, y=y, z=z, dir=s["lane_dir"], L=s["lane_len"], dock_wait=400, far_wait=40))
ships.append(dict(nm="queen", i=9, model="queen", x=8575.5, y=300, z=8345.5, dir=1, L=460, dock_wait=300, far_wait=100))
on_all, off_all, tick = [], [], []
for sh in ships:
    nm, mdl, d, L = sh["nm"], sh["model"], sh["dir"], sh["L"]
    tag, part = "rb_" + nm, "rb_flpart_" + nm
    yaw_out = 0 if d == 1 else 180                                           # the model's bow is +z: heading -z means yaw 180
    N = int(L / SPEED)
    carrier = f"@e[type=minecraft:armor_stand,tag={tag},limit=1]"
    parts = f"@e[type=minecraft:block_display,tag={part}]"
    W("fleet/spawn_" + nm, [
        f'kill @e[type=minecraft:armor_stand,tag={tag}]', f"kill {parts}",
        f'summon minecraft:armor_stand {sh["x"]:.2f} {sh["y"]} {sh["z"]:.2f} {{Tags:["rb_fleet","{tag}"],Marker:1b,Invisible:1b,NoGravity:1b,Invulnerable:1b,Silent:1b}}',
        f"execute at {carrier} run function riftbrek:fleet/model_{mdl}",
        f"execute as @e[type=minecraft:block_display,tag=rb_fl_new] run ride @s mount {carrier}",
        f"execute as @e[type=minecraft:block_display,tag=rb_fl_new] run rotate @s {yaw_out} 0",
        f"tag @e[type=minecraft:block_display,tag=rb_fl_new] add {part}", "tag @e[type=minecraft:block_display,tag=rb_fl_new] remove rb_fl_new",
        f"scoreboard players set #P_{nm} rb_fl 0", f"scoreboard players set #T_{nm} rb_fl 100", f"scoreboard players set #A_{nm} rb_fl 1", "scoreboard players set #ON rb_fl 1"])
    legacy = ["# legacy cleanup: ships spawned before the royal rebrand used the old tags", "kill @e[type=minecraft:block_display,tag=rb_flpart_" + "ki" + "ng]", "kill @e[type=minecraft:armor_stand,tag=rb_" + "ki" + "ng]"] if nm == "queen" else []
    W("fleet/despawn_" + nm, [f"kill {parts}", f"kill @e[type=minecraft:armor_stand,tag={tag}]", f"scoreboard players set #A_{nm} rb_fl 0"] + legacy)
    dz = d * SPEED
    TURN = 100                                                                 # ticks to swing round 180 degrees (a slow, stately turn) at either end
    lines = [f"scoreboard players add #T_{nm} rb_fl 1"]
    # phase 0: at the dock - first swing back to face outbound (yaw_out+180 -> yaw_out+360), then wait, then go
    for t in range(0, TURN, 5):
        lines.append(f"execute if score #P_{nm} rb_fl matches 0 if score #T_{nm} rb_fl matches {t} as {parts} run rotate @s {yaw_out + 180 + 180 * t / TURN:.1f} 0")
    lines.append(f"execute if score #P_{nm} rb_fl matches 0 if score #T_{nm} rb_fl matches {sh['dock_wait']}.. run scoreboard players set #X_{nm} rb_fl 1")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #P_{nm} rb_fl 1")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #T_{nm} rb_fl 0")
    lines.append(f"scoreboard players set #X_{nm} rb_fl 0")
    lines.append(f"execute if score #P_{nm} rb_fl matches 1 run execute as {carrier} at @s run tp @s ~ ~ ~{dz:.3f}")
    lines.append(f"execute if score #P_{nm} rb_fl matches 1 if score #T_{nm} rb_fl matches {N}.. run scoreboard players set #X_{nm} rb_fl 1")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #P_{nm} rb_fl 2")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #T_{nm} rb_fl 0")
    lines.append(f"scoreboard players set #X_{nm} rb_fl 0")
    for t in range(0, TURN, 5):                                                # phase 2: swing round at the far end (yaw_out -> yaw_out+180)
        lines.append(f"execute if score #P_{nm} rb_fl matches 2 if score #T_{nm} rb_fl matches {t} as {parts} run rotate @s {yaw_out + 180 * t / TURN:.1f} 0")
    lines.append(f"execute if score #P_{nm} rb_fl matches 2 if score #T_{nm} rb_fl matches {TURN + sh['far_wait']}.. run scoreboard players set #X_{nm} rb_fl 1")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #P_{nm} rb_fl 3")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #T_{nm} rb_fl 0")
    lines.append(f"scoreboard players set #X_{nm} rb_fl 0")
    lines.append(f"execute if score #P_{nm} rb_fl matches 3 run execute as {carrier} at @s run tp @s ~ ~ ~{-dz:.3f}")
    lines.append(f"execute if score #P_{nm} rb_fl matches 3 if score #T_{nm} rb_fl matches {N}.. run scoreboard players set #X_{nm} rb_fl 1")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run tp {carrier} {sh['x']:.2f} {sh['y']} {sh['z']:.2f}")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #P_{nm} rb_fl 0")
    lines.append(f"execute if score #X_{nm} rb_fl matches 1 run scoreboard players set #T_{nm} rb_fl 0")
    lines.append(f"scoreboard players set #X_{nm} rb_fl 0")
    W("fleet/move_" + nm, lines)
    tick.append(f"execute if score #A_{nm} rb_fl matches 1 run function riftbrek:fleet/move_{nm}")
    name = "queen" if nm == "queen" else "ship_%d" % sh["i"]
    W(f"admin/fleet_{name}_on" if nm != "queen" else "admin/queen_on", [f"function riftbrek:fleet/spawn_{nm}"])
    W(f"admin/fleet_{name}_off" if nm != "queen" else "admin/queen_off", [f"function riftbrek:fleet/despawn_{nm}"])
    if nm != "queen":
        on_all.append(f"function riftbrek:fleet/spawn_{nm}")
    off_all.append(f"function riftbrek:fleet/despawn_{nm}")
W("fleet/tick", tick)
W("admin/fleet_all_on", ["# alias of fleet_on", "function riftbrek:admin/fleet_on"])
W("admin/fleet_on", ["# OP ONLY. The 8 dock ships start flying: each parks at its dock, waits, shuttles out along its own axis, turns round, comes back. ~18,000 display entities: watch TPS."] + on_all)
W("admin/fleet_off", off_all)
# keep the lanes loaded
chunks = set()
for sh in ships:
    for k in range(0, sh["L"] + 1, 8):
        for dx in (-48, -16, 16, 48):
            chunks.add((int(math.floor((sh["x"] + dx) / 16)), int(math.floor((sh["z"] + sh["dir"] * k) / 16))))
W("admin/fleet_forceload", ["# OP ONLY. Keeps the chunks along every ship lane loaded (%d chunks) so the ships keep flying with nobody near." % len(chunks)] + [f"forceload add {cx * 16} {cz * 16}" for cx, cz in sorted(chunks)])
W("admin/fleet_forceload_off", [f"forceload remove {cx * 16} {cz * 16}" for cx, cz in sorted(chunks)])
print("fleet functions:", len(ships), "ships,", len(chunks), "lane chunks")
