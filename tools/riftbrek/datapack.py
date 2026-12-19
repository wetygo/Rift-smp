"""Generates the RIFTBREK Vanguard data pack (Minecraft Java 1.21.11, data pack format 94.1)."""
import json, os, shutil, zipfile
from . import layout as L

NS = "riftbrek"
ENCH_ARMOR = '{"minecraft:protection":4,"minecraft:unbreaking":3,"minecraft:mending":1}'
ENCH_SWORD = '{"minecraft:sharpness":5,"minecraft:unbreaking":3,"minecraft:mending":1}'
ENCH_ARMOR_C = '{"minecraft:protection":4,"minecraft:unbreaking":3}'
ENCH_SWORD_C = '{"minecraft:sharpness":5,"minecraft:unbreaking":3}'


class Pack:
    def __init__(self, root):
        self.root = root
        self.files = {}

    def fn(self, path, lines):
        if isinstance(lines, str):
            lines = lines.strip("\n").split("\n")
        body = "\n".join(lines) + "\n"
        self.files[f"data/{NS}/function/{path}.mcfunction"] = body

    def raw(self, path, text):
        self.files[path] = text

    def write(self):
        if os.path.isdir(self.root):
            shutil.rmtree(self.root)
        for p, t in self.files.items():
            full = os.path.join(self.root, p)
            os.makedirs(os.path.dirname(full), exist_ok=True)
            with open(full, "w", newline="\n") as f:
                f.write(t)


def tellraw(sel, text, color):
    return 'tellraw %s {"text":"%s","color":"%s"}' % (sel, text, color)


def msg_system(P, QUICK):
    fac = L.FACTIONS
    gate = ["tag @s remove rb_msg_ok",
            "execute if entity @s[tag=rb_member,tag=!rb_revoked,scores={rb_cred=1..}] unless score @s rb_msgcd matches 1.. run tag @s add rb_msg_ok",
            "execute if entity @s[tag=!rb_msg_ok] run tellraw @s {\"text\":\"Message blocked: active members only, and wait a moment between messages.\",\"color\":\"red\"}"]
    # ---- quick radio calls (faction channel)
    for i, text in enumerate(QUICK):
        P.fn(f"msg/quick_{i}", [f'data modify storage riftbrek:msg raw set value "{text}"', "function riftbrek:msg/to_faction"])
    # ---- text taken from the player's held Book & Quill (first page)
    grab = ["# reads page 1 of the Book & Quill in the main hand (pages may be {raw:..} or plain strings)",
            "data remove storage riftbrek:msg raw",
            'data modify storage riftbrek:msg raw set from entity @s SelectedItem.components."minecraft:writable_book_content".pages[0]',
            "execute if data storage riftbrek:msg raw.raw run data modify storage riftbrek:msg raw set from storage riftbrek:msg raw.raw",
            "execute unless data storage riftbrek:msg raw run tellraw @s {\"text\":\"Hold a Book & Quill with your message on page 1 first.\",\"color\":\"yellow\"}"]
    for nm, tgt in (("faction", "to_faction"), ("all", "to_all"), ("leaders", "to_leaders"), ("announce", "announce")):
        P.fn(f"msg/book_{nm}", grab + [f"execute if data storage riftbrek:msg raw run function riftbrek:msg/{tgt}"])
    # ---- channels
    P.fn("msg/to_faction", gate + ["execute if entity @s[tag=rb_msg_ok] run function riftbrek:msg/do_faction"])
    P.fn("msg/to_all", gate + ["execute if entity @s[tag=rb_msg_ok] run function riftbrek:msg/do_all"])
    P.fn("msg/to_leaders", gate + ["execute if entity @s[tag=rb_msg_ok,tag=!rb_leader,tag=!rb_royal] run tellraw @s {\"text\":\"Leaders channel: leaders and royals only.\",\"color\":\"red\"}",
                                   "execute if entity @s[tag=rb_msg_ok,tag=rb_leader] run function riftbrek:msg/do_leaders",
                                   "execute if entity @s[tag=rb_msg_ok,tag=rb_royal,tag=!rb_leader] run function riftbrek:msg/do_leaders"])
    body = '{"nbt":"raw","storage":"riftbrek:msg"}'
    df, da = [], []
    for f, (name, code, role, color, banner) in fac.items():
        if f == "veil":
            df.append(f'execute if entity @s[tag=rb_veil] run tellraw @a[tag=rb_veil,tag=!rb_revoked] [{{"text":"[Veil] ","color":"dark_purple"}},{{"text":"operative "}},{{"score":{{"name":"@s","objective":"rb_id"}}}},{{"text":": "}},{body}]')
            da.append(f'execute if entity @s[tag=rb_veil] run tellraw @a[tag=rb_member,tag=!rb_revoked] [{{"text":"[ALL] ","color":"gold"}},{{"text":"Veil operative ","color":"dark_purple"}},{{"score":{{"name":"@s","objective":"rb_id"}}}},{{"text":": "}},{body}]')
        else:
            df.append(f'execute if entity @s[tag=rb_{f}] run tellraw @a[tag=rb_{f},tag=!rb_revoked] [{{"text":"[{name}] ","color":"{color}"}},{{"selector":"@s"}},{{"text":": "}},{body}]')
            da.append(f'execute if entity @s[tag=rb_{f}] run tellraw @a[tag=rb_member,tag=!rb_revoked] [{{"text":"[ALL] ","color":"gold"}},{{"text":"{name} ","color":"{color}"}},{{"selector":"@s"}},{{"text":": "}},{body}]')
    df += ["scoreboard players set @s rb_msgcd 40", "function riftbrek:msg/_hist_faction"]
    da += ["scoreboard players set @s rb_msgcd 40", "function riftbrek:msg/_hist_faction"]
    P.fn("msg/do_faction", df)
    P.fn("msg/do_all", da)
    P.fn("msg/do_leaders", [
        f'execute unless entity @s[tag=rb_veil] run tellraw @a[tag=rb_leader,tag=!rb_revoked] [{{"text":"[Leaders] ","color":"red"}},{{"selector":"@s"}},{{"text":": "}},{body}]',
        f'execute unless entity @s[tag=rb_veil] run tellraw @a[tag=rb_royal,tag=!rb_leader,tag=!rb_revoked] [{{"text":"[Leaders] ","color":"red"}},{{"selector":"@s"}},{{"text":": "}},{body}]',
        f'execute if entity @s[tag=rb_veil] run tellraw @a[tag=rb_leader,tag=!rb_revoked] [{{"text":"[Leaders] ","color":"red"}},{{"text":"Veil operative "}},{{"score":{{"name":"@s","objective":"rb_id"}}}},{{"text":": "}},{body}]',
        f'execute if entity @s[tag=rb_veil] run tellraw @a[tag=rb_royal,tag=!rb_leader,tag=!rb_revoked] [{{"text":"[Leaders] ","color":"red"}},{{"text":"Veil operative "}},{{"score":{{"name":"@s","objective":"rb_id"}}}},{{"text":": "}},{body}]',
        "scoreboard players set @s rb_msgcd 40", "function riftbrek:msg/_hist_faction"])
    # ---- history (anonymous for Veil: only the channel, never a name)
    hist = ["data modify storage riftbrek:msg h set value {}", "data modify storage riftbrek:msg h.text set from storage riftbrek:msg raw"]
    for f, (name, code, role, color, banner) in fac.items():
        hist.append(f'execute if entity @s[tag=rb_{f}] run data modify storage riftbrek:msg h.from set value "{name}"')
    hist += ["data modify storage riftbrek:msg history append from storage riftbrek:msg h",
             "execute store result score #n rb_msg run data get storage riftbrek:msg history",
             "execute if score #n rb_msg matches 21.. run data remove storage riftbrek:msg history[0]"]
    P.fn("msg/_hist_faction", hist)
    P.fn("msg/history", ['tellraw @s {"text":"=== last messages (sender faction only) ===","color":"light_purple"}',
                         "data modify storage riftbrek:msg iter set from storage riftbrek:msg history", "function riftbrek:msg/_hist_iter"])
    P.fn("msg/_hist_iter", [
        'execute if data storage riftbrek:msg iter[0] run tellraw @s [{"text":"[","color":"gray"},{"nbt":"iter[0].from","storage":"riftbrek:msg"},{"text":"] "},{"nbt":"iter[0].text","storage":"riftbrek:msg","color":"white"}]',
        "data remove storage riftbrek:msg iter[0]", "execute if data storage riftbrek:msg iter[0] run function riftbrek:msg/_hist_iter"])
    # ---- announcements: leaders/royal only; update bulletin boards, title + sound for everyone
    ann = ["tag @s remove rb_ann_ok",
           "execute if entity @s[tag=!rb_revoked,scores={rb_cred=1..,rb_clear=4..}] unless score @s rb_msgcd matches 1.. run tag @s add rb_ann_ok",
           'execute if entity @s[tag=!rb_ann_ok] run tellraw @s {"text":"Announcements: leaders and royals only (and wait a moment).","color":"red"}',
           "execute if entity @s[tag=rb_ann_ok] run function riftbrek:msg/do_announce"]
    P.fn("msg/announce", ann)
    P.fn("msg/do_announce", [
        "data modify storage riftbrek:msg last set value {}", "data modify storage riftbrek:msg last.text set from storage riftbrek:msg raw",
        'data modify storage riftbrek:msg last.from set value "Vanguard command"'] + [
        f'execute if entity @s[tag=rb_{f},tag=!rb_veil] run data modify storage riftbrek:msg last.from set value "{fac[f][0]} leadership"' for f in fac if f != "veil"] + [
        'execute if entity @s[tag=rb_royal] run data modify storage riftbrek:msg last.from set value "The Crown"',
        "scoreboard players add #VER rb_msg 1", "scoreboard players set #NEW rb_msg 2",
        'data modify storage riftbrek:msg lines set value [{"text":"BULLETIN"},{"text":""},{"text":"read in chat"},{"text":"or /trigger 45"}]',
        "data modify storage riftbrek:msg lines[1].text set from storage riftbrek:msg last.from",
        'tellraw @a [{"text":"[ANNOUNCEMENT] ","color":"gold","bold":true},{"nbt":"last.from","storage":"riftbrek:msg","color":"light_purple"},{"text":": "},{"nbt":"last.text","storage":"riftbrek:msg","color":"white"}]',
        'title @a actionbar [{"text":"ANNOUNCEMENT: ","color":"gold"},{"nbt":"last.text","storage":"riftbrek:msg","color":"white"}]',
        "execute as @a at @s run playsound minecraft:block.note_block.bell master @s ~ ~ ~ 1 1",
        "scoreboard players set @s rb_msgcd 100",
        "data modify storage riftbrek:msg h set value {}", "data modify storage riftbrek:msg h.text set from storage riftbrek:msg raw",
        'data modify storage riftbrek:msg h.from set from storage riftbrek:msg last.from',
        "data modify storage riftbrek:msg history append from storage riftbrek:msg h"])
    P.fn("msg/read_last", [
        'execute unless score #VER rb_msg matches 1.. run tellraw @s {"text":"No announcements yet.","color":"gray"}',
        'execute if score #VER rb_msg matches 1.. run tellraw @s [{"text":"[Last announcement] ","color":"gold"},{"nbt":"last.from","storage":"riftbrek:msg","color":"light_purple"},{"text":": "},{"nbt":"last.text","storage":"riftbrek:msg","color":"white"}]',
        "scoreboard players operation @s rb_seen = #VER rb_msg"])
    # ---- bulletin board (command block under a standing sign); runs AT the command block, sign is directly above
    P.fn("msg/board", [
        "# bulletin board: refreshes the sign above (2 ticks after every announcement) and shows the text in chat to anyone who walks up",
        "execute if score #NEW rb_msg matches 1.. run data modify block ~ ~1 ~ front_text.messages set from storage riftbrek:msg lines",
        "execute if score #VER rb_msg matches 1.. as @a[distance=..6] unless score @s rb_seen = #VER rb_msg run function riftbrek:msg/read_last"])
    P.fn("admin/board_refresh", ["# OP ONLY: force every loaded bulletin board to redraw its sign", "scoreboard players set #NEW rb_msg 2"])


def build(root):
    P = Pack(root)
    fac = L.FACTIONS

    # ------------------------------------------------------------------ pack metadata & tags
    P.raw("pack.mcmeta", json.dumps({"pack": {
        "description": "RIFTBREK Vanguard - registry, credentials, Veil, kits, access doors, storage, industry (MC 1.21.11)",
        "min_format": [94, 1], "max_format": [94, 1]}}, indent=2) + "\n")
    P.raw("data/minecraft/tags/function/load.json", json.dumps({"values": [f"{NS}:load"]}) + "\n")
    P.raw("data/minecraft/tags/function/tick.json", json.dumps({"values": [f"{NS}:tick"]}) + "\n")

    # ------------------------------------------------------------------ load / tick
    objs = ["rb_clear", "rb_cred", "rb_role", "rb_id", "rb_visitor", "rb_kit", "rb_lastkit", "rb_qkit", "rb_issued",
            "rb_denied", "rb_incident", "rb_lock", "rb_tmp", "rb_const", "rb_msgcd", "rb_cbs", "rb_p", "rb_msg", "rb_seen", "rb_idrank", "rb_lt", "rb_fl"]
    load = ["# Runs on every /reload and world start. NOTHING here may reset persistent player data."]
    load += [f"scoreboard objectives add {o} dummy" for o in objs]
    load.append("scoreboard objectives add rb_req trigger")
    load += [
        "execute unless score #GLOBAL rb_lock = #GLOBAL rb_lock run scoreboard players set #GLOBAL rb_lock 0",
        "execute unless score #NEXT rb_id = #NEXT rb_id run scoreboard players set #NEXT rb_id 1000",
        "scoreboard players set #20 rb_const 20",
        "scoreboard players set #200 rb_const 200",
        "execute unless score #VER rb_msg = #VER rb_msg run scoreboard players set #VER rb_msg 0",
        "scoreboard players set #NEW rb_msg 2",
        "execute unless data storage riftbrek:msg history run data modify storage riftbrek:msg history set value []",
        "execute unless data storage riftbrek:msg lines run data modify storage riftbrek:msg lines set value [{\"text\":\"BULLETIN\"},{\"text\":\"no messages\"},{\"text\":\"\"},{\"text\":\"\"}]",
        "scoreboard players set #100 rb_const 100",
        "scoreboard players set #2 rb_const 2",
        "scoreboard players set #600 rb_const 600",
        "execute unless data storage riftbrek:registry roster run data modify storage riftbrek:registry roster set value []",
        "data modify storage riftbrek:const factions set value {" + ",".join(f"{k}:1b" for k in fac) + "}",
        "execute unless data storage riftbrek:registry players run data modify storage riftbrek:registry players set value {}",
        "execute unless data storage riftbrek:log entries run data modify storage riftbrek:log entries set value []",
        "data modify storage riftbrek:const ranks set value {visitor:0,member:1,specialist:2,officer:3,leader:4,royal:5}",
        "execute unless data storage riftbrek:ids players run data modify storage riftbrek:ids players set value {}",
        "execute unless data storage riftbrek:ids by_id run data modify storage riftbrek:ids by_id set value {}",
        "function riftbrek:setup/teams",
        "function riftbrek:setup/gamerules",
        'tellraw @a {"text":"[RIFTBREK] Vanguard datapack loaded.","color":"light_purple"}',
    ]
    P.fn("load", load)

    teams = []
    for f, (name, code, role, color, banner) in fac.items():
        teams.append(f"team add rb_{f}")
        teams.append(f"team modify rb_{f} color {color}")
    P.fn("setup/teams", teams + ["function riftbrek:setup/team_veil"])
    P.fn("setup/team_veil", ["team modify rb_veil nametagVisibility never", "team modify rb_veil seeFriendlyInvisibles false"])
    # Isolated: game-rule names changed in 1.21.11 (snake_case). A failure here cannot break load.
    P.fn("setup/gamerules", [
        "# Silences command-block feedback to ops. 1.21.11 renamed game rules to namespaced snake_case.",
        "# If /reload reports an error for THIS file only, run the rule by hand: /gamerule command_block_output false",
        "gamerule minecraft:command_block_output false",
    ])

    tick = [
        "execute if score #NEW rb_msg matches 1.. run scoreboard players remove #NEW rb_msg 1",
        "execute if score #INT rb_msg matches 1.. run scoreboard players remove #INT rb_msg 1",
        "execute as @a[tag=!rb_clear_v2,scores={rb_id=1..}] run function riftbrek:admin/migrate_clearance",
        "scoreboard players enable @a rb_req",
        "execute as @a[scores={rb_req=1..}] run function riftbrek:req/dispatch",
        "# Veil operatives are kept invisible everywhere (zone/visible overrides this for non-Veil only).",
        "execute as @a[tag=rb_veil,tag=!rb_revoked,scores={rb_cred=1..}] run effect give @s minecraft:invisibility 4 0 true",
        "# a suspended / credential-less Veil member is NOT anonymous any more",
        "execute as @a[tag=rb_veil,scores={rb_cred=..0}] run effect clear @s minecraft:invisibility",
        "# Visitor passes count down in ONLINE ticks.",
        "execute as @a[tag=rb_guest,scores={rb_visitor=1..}] run scoreboard players remove @s rb_visitor 1",
        "execute as @a[tag=rb_guest,scores={rb_visitor=..0}] run function riftbrek:visitor/expire",
        "execute as @a[scores={rb_msgcd=1..}] run scoreboard players remove @s rb_msgcd 1",
        "execute as @a[scores={rb_cbs=1..}] run scoreboard players remove @s rb_cbs 1",
        "function riftbrek:lockdown/tick",
        "execute if score #ON rb_fl matches 1 run function riftbrek:fleet/tick",
    ]
    P.fn("tick", tick)

    # ------------------------------------------------------------------ trigger dispatch (player facing)
    disp = [
        "# Player-facing commands: /trigger rb_req set <n>.  Every action re-validates server side.",
        "execute if score @s rb_req matches 1 run function riftbrek:book/issue",
        "execute if score @s rb_req matches 2 run function riftbrek:kit/request",
        "execute if score @s rb_req matches 3 run function riftbrek:registry/public",
        "execute if score @s rb_req matches 4 run function riftbrek:registry/leader_private",
        "execute if score @s rb_req matches 5 run function riftbrek:registry/self",
        "execute if score @s rb_req matches 6 run function riftbrek:id/verify_self",
        "execute if score @s rb_req matches 7 run function riftbrek:kit/queen",
        "execute if score @s rb_req matches 9 run function riftbrek:req/help",
    ]
    creators = ["flame", "wemmbu", "theobald", "parrot", "manepear", "spoke"]
    for i, c in enumerate(creators):
        disp.append(f"execute if score @s rb_req matches {11 + i} run function riftbrek:kit/creator_{c}")
    QUICK = ["Need backup at my location!", "All clear.", "Intruder spotted!", "Meet at the Central Plaza.", "Need supplies.", "Heading out.", "Medic needed.", "Lockdown requested."]
    for i in range(len(QUICK)):
        disp.append(f"execute if score @s rb_req matches {30 + i} run function riftbrek:msg/quick_{i}")
    disp += ["execute if score @s rb_req matches 40 run function riftbrek:msg/book_faction",
             "execute if score @s rb_req matches 41 run function riftbrek:msg/book_all",
             "execute if score @s rb_req matches 42 run function riftbrek:msg/book_leaders",
             "execute if score @s rb_req matches 43 run function riftbrek:msg/book_announce",
             "execute if score @s rb_req matches 44 run function riftbrek:msg/history",
             "execute if score @s rb_req matches 45 run function riftbrek:msg/read_last"]
    disp += ["scoreboard players set @s rb_req 0", "scoreboard players enable @s rb_req"]
    P.fn("req/dispatch", disp)
    msg_system(P, QUICK)
    P.fn("req/help", [
        tellraw("@s", "RIFTBREK commands: /trigger rb_req set N  |  1 ID book | 2 faction kit | 3 public roster | 4 Veil registry | 5 my status | 6 check book | 7 Queen's kit | 11-16 creator kits | 9 help", "light_purple")])

    # ------------------------------------------------------------------ admin: faction helpers
    P.fn("admin/_clear_roles", [f"tag @s remove rb_{f}" for f in fac] + [
        "tag @s remove rb_leader", "tag @s remove rb_royal", "tag @s remove rb_guest", "tag @s remove rb_revoked",
        "tag @s remove rb_specialist", "tag @s remove rb_officer", "tag @s remove rb_veil_reader"] +
        [f"tag @s remove rb_leader_{f}" for f in fac] + [f"team leave @s"])
    P.fn("admin/_newid", [
        "scoreboard players operation @s rb_id = #NEXT rb_id",
        "scoreboard players add #NEXT rb_id 1"])
    for f, (name, code, role, color, banner) in fac.items():
        P.fn(f"admin/_faction_{f}", [
            f"tag @s add rb_{f}", "tag @s add rb_member",
            f"scoreboard players set @s rb_role {role}",
            f"scoreboard players set @s rb_clear {L.CLR_MEMBER}",
            "scoreboard players set @s rb_cred 1",
            f"team join rb_{f} @s",
            f'data modify storage riftbrek:tmp q.faction set value "{name}"',
            f'data modify storage riftbrek:tmp q.fcode set value "{code}"',
            'data modify storage riftbrek:tmp q.rank set value "Member"',
        ])

    # register: operator entry point (macro)
    P.fn("admin/register", [
        "# OP ONLY.  /function riftbrek:admin/register {mc:\"PlayerName\",discord:\"discord_handle\",faction:\"birds\"}",
        "# faction = birds | unstables | abstracters | veil | archivist | wildcards | halfbloods | nexus.  Player must be ONLINE.",
        '$execute unless data storage riftbrek:const factions.$(faction) run return run tellraw @s {"text":"RIFTBREK: unknown faction \'$(faction)\' - use birds, unstables, abstracters, veil, archivist, wildcards, halfbloods or nexus. Nothing was changed.","color":"red"}',
        '$execute unless entity @a[name=$(mc)] run return run tellraw @s {"text":"RIFTBREK: $(mc) must be online to register.","color":"red"}',
        '$execute as $(mc) run function riftbrek:admin/register_apply {mc:"$(mc)",discord:"$(discord)",faction:"$(faction)"}',
    ])
    P.fn("admin/register_apply", [
        "# executes AS the player being registered (macro args come from admin/register)",
        '$execute unless data storage riftbrek:const factions.$(faction) run return run tellraw @s {"text":"RIFTBREK: unknown faction - nothing changed.","color":"red"}',
        "execute if score @s rb_id matches 1.. run tag @s add rb_rereg",
        "function riftbrek:admin/_clear_roles",
        "execute unless score @s rb_id matches 1.. run function riftbrek:admin/_newid",
        "data modify storage riftbrek:tmp q set value {}",
        "execute store result storage riftbrek:tmp q.id int 1 run scoreboard players get @s rb_id",
        '$data modify storage riftbrek:tmp q.mc set value "$(mc)"',
        '$data modify storage riftbrek:tmp q.discord set value "$(discord)"',
        '$data modify storage riftbrek:tmp q.key set value "$(faction)"',
        '$function riftbrek:admin/_faction_$(faction)',
        'data modify storage riftbrek:tmp q.status set value "active"',
        "function riftbrek:admin/_write with storage riftbrek:tmp q",
        "data modify storage riftbrek:tmp n set value {}",
        "execute store result storage riftbrek:tmp n.id int 1 run scoreboard players get @s rb_id",
        "execute if entity @s[tag=!rb_rereg] run data modify storage riftbrek:registry roster append from storage riftbrek:tmp n",
        "tag @s remove rb_rereg",
        "function riftbrek:log/entry_register",
        tellraw("@s", "RIFTBREK: you are registered. Credential active. Use /trigger rb_req set 1 for your ID book.", "aqua"),
    ])
    P.fn("admin/_write", [
        '$data modify storage riftbrek:registry players."$(id)" set value {id:$(id),mc:"$(mc)",discord:"$(discord)",key:"$(key)",faction:"$(faction)",fcode:"$(fcode)",rank:"$(rank)",status:"$(status)"}'])

    # helper: run a macro on a named player & fetch their id into storage
    P.fn("admin/_setrank", [
        "# executes as player; macro arg: rank",
        "data modify storage riftbrek:tmp r set value {}",
        "execute store result storage riftbrek:tmp r.id int 1 run scoreboard players get @s rb_id",
        '$data modify storage riftbrek:tmp r.rank set value "$(rank)"',
        "function riftbrek:admin/_setrank2 with storage riftbrek:tmp r"])
    P.fn("admin/_setrank2", ['$data modify storage riftbrek:registry players."$(id)".rank set value "$(rank)"'])
    P.fn("admin/_setstatus", [
        "data modify storage riftbrek:tmp r set value {}",
        "execute store result storage riftbrek:tmp r.id int 1 run scoreboard players get @s rb_id",
        '$data modify storage riftbrek:tmp r.status set value "$(status)"',
        "function riftbrek:admin/_setstatus2 with storage riftbrek:tmp r"])
    P.fn("admin/_setstatus2", ['$data modify storage riftbrek:registry players."$(id)".status set value "$(status)"'])

    # leader / royal / revoke / restore / visitor
    leader_lines = [
        "# OP ONLY. /function riftbrek:admin/leader {mc:\"PlayerName\"}   (player must already be registered)",
        '$execute unless entity @a[name=$(mc),tag=rb_member,tag=!rb_revoked] run tellraw @s {"text":"RIFTBREK: $(mc) is not an active registered member - register first.","color":"red"}',
        '$execute as $(mc) if entity @s[tag=rb_member,tag=!rb_revoked] run function riftbrek:admin/leader_apply',
    ]
    P.fn("admin/leader", leader_lines)
    la = ["tag @s add rb_leader"]
    for f in fac:
        la.append(f"execute if entity @s[tag=rb_{f}] run tag @s add rb_leader_{f}")
    la += ["function riftbrek:admin/sync_rank",
           "function riftbrek:log/entry_leader",
           tellraw("@s", "RIFTBREK: leadership role active. Request your Leader ID book with /trigger rb_req set 1.", "gold")]
    P.fn("admin/leader_apply", la)
    P.fn("admin/unleader", [
        "# OP ONLY. /function riftbrek:admin/unleader {mc:\"PlayerName\"}",
        '$execute as $(mc) run function riftbrek:admin/unleader_apply'])
    P.fn("admin/unleader_apply", ["tag @s remove rb_leader"] + [f"tag @s remove rb_leader_{f}" for f in fac] + [
        "tag @s remove rb_veil_reader",
        "execute if entity @s[tag=rb_member,tag=!rb_revoked] run function riftbrek:admin/sync_rank",
        tellraw("@s", "RIFTBREK: leadership role removed.", "yellow")])
    P.fn("admin/royal", [
        "# OP ONLY. /function riftbrek:admin/royal {mc:\"PlayerName\"}",
        '$execute as $(mc) if entity @s[tag=rb_member,tag=!rb_revoked,scores={rb_cred=1..}] run function riftbrek:admin/royal_apply'])
    P.fn("admin/royal_apply", [
        "tag @s add rb_royal",
        "function riftbrek:admin/sync_rank",
        "function riftbrek:log/entry_royal",
        tellraw("@s", "RIFTBREK: Royal clearance assigned.", "gold")])
    P.fn("admin/unroyal", [
        "# OP ONLY. /function riftbrek:admin/unroyal {mc:\"PlayerName\"}",
        '$execute as $(mc) run function riftbrek:admin/unroyal_apply'])
    P.fn("admin/unroyal_apply", [
        "tag @s remove rb_royal",
        "execute if entity @s[tag=rb_member,tag=!rb_revoked] run function riftbrek:admin/sync_rank",
        tellraw("@s", "RIFTBREK: Royal clearance removed.", "yellow")])
    P.fn("admin/sync_rank", [
        "tag @s add rb_clear_v2",
        f"scoreboard players set @s rb_clear {L.CLR_MEMBER}",
        f"execute if entity @s[tag=rb_specialist] run scoreboard players set @s rb_clear {L.CLR_SPECIALIST}",
        f"execute if entity @s[tag=rb_officer] run scoreboard players set @s rb_clear {L.CLR_OFFICER}",
        f"execute if entity @s[tag=rb_leader] run scoreboard players set @s rb_clear {L.CLR_LEADER}",
        f"execute if entity @s[tag=rb_royal] run scoreboard players set @s rb_clear {L.CLR_ROYAL}",
        'execute if score @s rb_clear matches 1 run function riftbrek:admin/_setrank {rank:"Member"}',
        'execute if score @s rb_clear matches 2 run function riftbrek:admin/_setrank {rank:"Specialist"}',
        'execute if score @s rb_clear matches 3 run function riftbrek:admin/_setrank {rank:"Officer"}',
        'execute if score @s rb_clear matches 4 run function riftbrek:admin/_setrank {rank:"Leader"}',
        'execute if score @s rb_clear matches 5 run function riftbrek:admin/_setrank {rank:"Royal"}',
        'execute if entity @s[tag=rb_sovereign,tag=rb_royal] if score @s rb_id = #QUEEN rb_id run function riftbrek:admin/_setrank {rank:"Queen"}',
    ])
    P.fn("admin/migrate_clearance", [
        "tag @s add rb_clear_v2",
        "execute if entity @s[tag=rb_member,tag=!rb_revoked] run return run function riftbrek:admin/sync_rank",
        f"scoreboard players set @s rb_clear {L.CLR_VISITOR}",
    ])
    for rank in ("member", "specialist", "officer"):
        P.fn(f"admin/rank_{rank}", [
            f'$execute as $(mc) if entity @s[tag=rb_member,tag=!rb_revoked,scores={{rb_cred=1..}}] run function riftbrek:admin/set_base_rank {{rank:"{rank}"}}',
        ])
    P.fn("admin/set_base_rank", [
        "tag @s remove rb_specialist",
        "tag @s remove rb_officer",
        '$execute if data storage riftbrek:const ranks{$(rank):2} run tag @s add rb_specialist',
        '$execute if data storage riftbrek:const ranks{$(rank):3} run tag @s add rb_officer',
        "function riftbrek:admin/sync_rank",
        tellraw("@s", "RIFTBREK: base faction rank updated.", "aqua"),
    ])
    P.fn("admin/queen_bind", [
        '$execute unless entity @a[name="$(mc)",tag=rb_member,tag=rb_birds,tag=!rb_revoked,scores={rb_cred=1..,rb_id=1..}] run return fail',
        '$execute as @a[name="$(mc)",limit=1] run function riftbrek:admin/queen_bind_apply',
    ])
    P.fn("admin/queen_bind_apply", [
        'execute if score #QUEEN rb_id matches 1.. unless score @s rb_id = #QUEEN rb_id run return run tellraw @s {"text":"A Queen account is already bound.","color":"red"}',
        "scoreboard players operation #QUEEN rb_id = @s rb_id",
        "tag @s add rb_sovereign",
        "function riftbrek:admin/royal_apply",
        "function riftbrek:book/issue",
    ])
    P.fn("admin/veil_reader_grant", [
        '$execute as $(mc) if entity @s[tag=rb_leader,tag=!rb_revoked,scores={rb_cred=1..,rb_clear=4..}] run tag @s add rb_veil_reader',
    ])
    P.fn("admin/veil_reader_revoke", ['$tag $(mc) remove rb_veil_reader'])
    P.fn("admin/revoke", [
        "# OP ONLY. Revokes EVERYTHING: tags, clearance, credential. /function riftbrek:admin/revoke {mc:\"PlayerName\"}",
        '$execute as $(mc) run function riftbrek:admin/revoke_apply'])
    P.fn("admin/revoke_apply", [f"tag @s remove rb_{f}" for f in fac] + [f"tag @s remove rb_leader_{f}" for f in fac] + [
        "tag @s remove rb_member", "tag @s remove rb_leader", "tag @s remove rb_guest", "tag @s remove rb_royal",
        "tag @s remove rb_specialist", "tag @s remove rb_officer", "tag @s remove rb_veil_reader",
        "tag @s add rb_revoked",
        "scoreboard players set @s rb_clear 0", "scoreboard players set @s rb_cred 0",
        "scoreboard players set @s rb_role 0", "scoreboard players set @s rb_visitor 0",
        "team leave @s", "effect clear @s minecraft:invisibility",
        'function riftbrek:admin/_setstatus {status:"revoked"}',
        "function riftbrek:log/entry_revoke",
        tellraw("@s", "RIFTBREK: credentials revoked. Doors, kits and registry access are disabled server-side.", "red")])
    P.fn("admin/revoke_credential", [
        "# OP ONLY. Suspends the credential only (tags kept). /function riftbrek:admin/revoke_credential {mc:\"PlayerName\"}",
        '$execute as $(mc) run function riftbrek:admin/suspend_apply'])
    P.fn("admin/suspend_apply", [
        "scoreboard players set @s rb_cred 0",
        'function riftbrek:admin/_setstatus {status:"suspended"}',
        tellraw("@s", "RIFTBREK: credential suspended.", "red")])
    P.fn("admin/restore", [
        "# OP ONLY. Restores a suspended credential for an un-revoked member. /function riftbrek:admin/restore {mc:\"PlayerName\"}",
        '$execute as $(mc) run function riftbrek:admin/restore_apply'])
    P.fn("admin/restore_apply", [
        "execute if entity @s[tag=rb_member,tag=!rb_revoked] run scoreboard players set @s rb_cred 1",
        "execute if entity @s[tag=rb_member,tag=!rb_revoked] run function riftbrek:admin/_setstatus {status:\"active\"}",
        "execute unless entity @s[tag=rb_member,tag=!rb_revoked] run " + tellraw("@s", "Cannot restore: player is revoked or not registered. Use admin/register again.", "red"),
        "execute if entity @s[tag=rb_member,tag=!rb_revoked] run " + tellraw("@s", "RIFTBREK: credential restored.", "green")])
    P.fn("admin/visitor", [
        "# OP ONLY. 10-minute visitor pass (12000 ONLINE ticks). /function riftbrek:admin/visitor {mc:\"PlayerName\"}",
        '$execute as $(mc) run function riftbrek:admin/visitor_apply {mc:"$(mc)"}'])
    P.fn("admin/visitor_apply", [
        "execute if entity @s[tag=rb_member] run " + tellraw("@s", "Already a member - visitor pass not needed.", "yellow"),
        '$execute unless entity @s[tag=rb_member] run function riftbrek:admin/visitor_grant {mc:"$(mc)"}'])
    P.fn("admin/visitor_grant", [
        "tag @s remove rb_revoked", "tag @s add rb_guest",
        "execute unless score @s rb_id matches 1.. run function riftbrek:admin/_newid",
        "scoreboard players set @s rb_visitor 12000", f"scoreboard players set @s rb_clear {L.CLR_VISITOR}",
        "scoreboard players set @s rb_cred 1",
        "data modify storage riftbrek:tmp q set value {}",
        "execute store result storage riftbrek:tmp q.id int 1 run scoreboard players get @s rb_id",
        '$data modify storage riftbrek:tmp q.mc set value "$(mc)"',
        'data modify storage riftbrek:tmp q.discord set value "n/a"',
        'data modify storage riftbrek:tmp q.key set value "visitor"',
        'data modify storage riftbrek:tmp q.faction set value "Visitor"',
        'data modify storage riftbrek:tmp q.fcode set value "VS"',
        'data modify storage riftbrek:tmp q.rank set value "Visitor"',
        'data modify storage riftbrek:tmp q.status set value "active"',
        "function riftbrek:admin/_write with storage riftbrek:tmp q",
        tellraw("@s", "RIFTBREK: visitor pass active for ~10 minutes of online time.", "aqua")])
    P.fn("visitor/expire", [
        "tag @s remove rb_guest", "scoreboard players set @s rb_clear 0", "scoreboard players set @s rb_cred 0",
        'function riftbrek:admin/_setstatus {status:"expired"}',
        tellraw("@s", "RIFTBREK: visitor access expired.", "yellow")])
    P.fn("admin/lockdown_on", [
        "# OP ONLY. Closes every door except Royal-tier doors.",
        "scoreboard players set #GLOBAL rb_lock 1",
        'tellraw @a {"text":"RIFTBREK LOCKDOWN: secure facilities closed by staff.","color":"red"}',
        'title @a title {"text":"LOCKDOWN","color":"red","bold":true}',
        "execute as @a at @s run playsound minecraft:block.bell.use master @s ~ ~ ~ 1 0.6",
        "function riftbrek:privacy/lava_all_on"])
    P.fn("privacy/lava_all_on", ["# filled in by tools/lava_functions.py once the world is built (every BAT lava privacy window: lava into the channel)"])
    P.fn("privacy/lava_all_off", ["# filled in by tools/lava_functions.py once the world is built (every BAT lava privacy window: channel back to air)"])
    P.fn("admin/lockdown_off", [
        "function riftbrek:privacy/lava_all_off",
        "scoreboard players set #GLOBAL rb_lock 0",
        'tellraw @a {"text":"RIFTBREK LOCKDOWN LIFTED.","color":"green"}'])
    P.fn("admin/incident", [
        "# OP ONLY. /function riftbrek:admin/incident {mc:\"PlayerName\"}",
        '$execute as $(mc) run scoreboard players add @s rb_incident 1',
        '$tellraw @s {"text":"Incident counter incremented for $(mc). Document in the Archivist log.","color":"yellow"}'])
    P.fn("admin/whois", [
        "# Output is private. Veil records require a delegated player or the server console.",
        "data modify storage riftbrek:tmp rec set value {}",
        '$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"',
        "execute unless data storage riftbrek:tmp rec.id run return fail",
        'execute if data storage riftbrek:tmp rec{key:"veil"} if entity @s unless function riftbrek:registry/can_read_veil run return run ' + tellraw("@s", "DENIED: Veil registry delegation required.", "red"),
        "function riftbrek:registry/show_full with storage riftbrek:tmp rec"])
    P.fn("admin/recover", [
        "# OP ONLY - admin recovery: re-creates objectives/teams/storage WITHOUT touching any player data.",
        "function riftbrek:load",
        tellraw("@s", "RIFTBREK recovery complete (no player data was reset).", "green")])
    P.fn("admin/reset_cooldown", [
        "# OP ONLY - run AS the player: execute as Name run function riftbrek:admin/reset_cooldown",
        "scoreboard players set @s rb_kit 0", "scoreboard players set @s rb_lastkit 0"])
    P.fn("admin/gate_test", [
        "# run AS a player to see which tiers they would pass",
        f"execute if entity @s[tag=!rb_revoked,scores={{rb_cred=1..,rb_clear={L.CLR_VISITOR}..}}] run " + tellraw("@s", "public tier: PASS", "green"),
        f"execute if entity @s[tag=!rb_revoked,scores={{rb_cred=1..,rb_clear={L.CLR_MEMBER}..}}] run " + tellraw("@s", "member tier: PASS", "green"),
        "execute if entity @s[tag=!rb_revoked,scores={rb_cred=1..,rb_clear=4..}] run " + tellraw("@s", "leader tier: PASS", "green"),
        "execute if entity @s[tag=rb_royal,tag=!rb_revoked,scores={rb_cred=1..,rb_clear=5..}] run " + tellraw("@s", "royal tier: PASS", "gold"),
        "execute if score #GLOBAL rb_lock matches 1 run " + tellraw("@s", "LOCKDOWN ACTIVE: only royal doors open", "red")])

    # ------------------------------------------------------------------ logs (Veil-safe)
    for ev, txt in [("register", "registered"), ("leader", "promoted to Leader"), ("royal", "granted Royal"), ("revoke", "revoked")]:
        P.fn(f"log/entry_{ev}", [
            "data modify storage riftbrek:tmp l set value {}",
            "execute store result storage riftbrek:tmp l.id int 1 run scoreboard players get @s rb_id",
            "execute store result storage riftbrek:tmp l.time int 1 run time query gametime",
            f'data modify storage riftbrek:tmp l.event set value "{txt}"',
            # Veil entries are logged by credential id ONLY - no username is ever written.
            "execute if entity @s[tag=rb_veil] run data modify storage riftbrek:tmp l.veil set value 1b",
            "data modify storage riftbrek:log entries append from storage riftbrek:tmp l"])
    P.fn("log/entry_kit", [
        "data modify storage riftbrek:tmp l set value {}",
        "execute store result storage riftbrek:tmp l.id int 1 run scoreboard players get @s rb_id",
        "execute store result storage riftbrek:tmp l.time int 1 run time query gametime",
        'data modify storage riftbrek:tmp l.event set value "kit issued"',
        "data modify storage riftbrek:log entries append from storage riftbrek:tmp l"])

    # ------------------------------------------------------------------ registry
    P.fn("registry/self", [
        "data modify storage riftbrek:tmp q set value {}",
        "execute store result storage riftbrek:tmp q.id int 1 run scoreboard players get @s rb_id",
        "execute unless score @s rb_id matches 1.. run " + tellraw("@s", "You are not registered.", "red"),
        "execute if score @s rb_id matches 1.. run function riftbrek:registry/self_fetch with storage riftbrek:tmp q"])
    P.fn("registry/self_fetch", [
        '$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"',
        "function riftbrek:registry/show_self with storage riftbrek:tmp rec"])
    P.fn("registry/show_self", [
        '$tellraw @s [{"text":"Vanguard registry | ","color":"aqua"},{"text":"$(faction) | $(rank) | status: $(status) | credential RB-$(fcode)-$(id)","color":"white"}]'])
    P.fn("registry/show_full", [
        '$tellraw @s {"text":"[ADMIN] RB-$(fcode)-$(id) | MC: $(mc) | Discord: $(discord) | $(faction) | $(rank) | $(status)","color":"gold"}'])
    P.fn("registry/show", [
        '$tellraw @s {"text":"RB-$(fcode)-$(id) | MC: $(mc) | Discord: $(discord) | $(faction) | $(rank) | $(status)","color":"light_purple"}'])
    P.fn("registry/show_veil", [
        '$tellraw @s {"text":"CLASSIFIED RB-VL-$(id) | MC: $(mc) | Discord: $(discord) | $(rank) | $(status)","color":"dark_purple"}'])
    P.fn("registry/fetch_show", [
        '$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"',
        "# Veil is NEVER shown in the public roster, whatever list the id came from",
        'execute unless data storage riftbrek:tmp rec{key:"veil"} run function riftbrek:registry/show with storage riftbrek:tmp rec'])
    P.fn("registry/fetch_show_veil", [
        '$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"',
        'execute if data storage riftbrek:tmp rec{key:"veil"} run function riftbrek:registry/show_veil with storage riftbrek:tmp rec'])
    P.fn("registry/public", [
        "# Public roster: every NON-Veil member with Minecraft + Discord usernames. Veil is never listed.",
        'tellraw @s {"text":"=== RIFTBREK Vanguard roster ===","color":"light_purple"}',
        "data modify storage riftbrek:tmp iter set from storage riftbrek:registry roster",
        "function riftbrek:registry/iter",
        'tellraw @s {"text":"Veil: CLASSIFIED. Names, Discord handles and UUIDs are omitted.","color":"dark_purple"}'])
    P.fn("registry/iter", [
        "execute if data storage riftbrek:tmp iter[0] run function riftbrek:registry/fetch_show with storage riftbrek:tmp iter[0]",
        "data remove storage riftbrek:tmp iter[0]",
        "execute if data storage riftbrek:tmp iter[0] run function riftbrek:registry/iter"])
    P.fn("registry/leader_private", [
        "execute unless function riftbrek:registry/can_read_veil run return run " + tellraw("@s", "DENIED: Veil registry delegation required.", "red"),
        "function riftbrek:registry/veil_list"])
    P.fn("registry/can_read_veil", [
        "execute if function riftbrek:registry/is_queen run return 1",
        "execute if entity @s[tag=rb_leader,tag=rb_veil_reader,tag=!rb_revoked,scores={rb_cred=1..,rb_clear=4..}] run return 1",
        "return 0",
    ])
    P.fn("registry/is_queen", [
        "execute if entity @s[tag=rb_sovereign,tag=rb_royal,tag=rb_birds,tag=!rb_revoked,scores={rb_cred=1..,rb_clear=5,rb_id=1..}] if score @s rb_id = #QUEEN rb_id run return 1",
        "return 0",
    ])
    P.fn("registry/veil_list", [
        'tellraw @s {"text":"=== VEIL LEDGER (restricted) ===","color":"dark_purple"}',
        "data modify storage riftbrek:tmp iter set from storage riftbrek:registry roster",
        "function riftbrek:registry/iter_veil"])
    P.fn("registry/iter_veil", [
        "execute if data storage riftbrek:tmp iter[0] run function riftbrek:registry/fetch_show_veil with storage riftbrek:tmp iter[0]",
        "data remove storage riftbrek:tmp iter[0]",
        "execute if data storage riftbrek:tmp iter[0] run function riftbrek:registry/iter_veil"])

    # ------------------------------------------------------------------ identity books (data from registry, never trusted)
    P.fn("book/issue", [
        "# The book is a printable copy of the active registry record.",
        "execute unless entity @s[tag=!rb_revoked,scores={rb_cred=1..,rb_id=1..}] run return run " + tellraw("@s", "Book denied: active credentials required.", "red"),
        "data modify storage riftbrek:tmp q set value {}",
        "execute store result storage riftbrek:tmp q.id int 1 run scoreboard players get @s rb_id",
        "function riftbrek:book/fetch with storage riftbrek:tmp q"])
    P.fn("book/fetch", [
        "data modify storage riftbrek:tmp rec set value {}",
        '$data modify storage riftbrek:tmp rec set from storage riftbrek:registry players."$(id)"',
        'execute unless data storage riftbrek:tmp rec{status:"active"} run return fail',
        "execute store result storage riftbrek:tmp rec.clear int 1 run scoreboard players get @s rb_clear",
        "scoreboard players add @s rb_issued 1",
        "execute if function riftbrek:registry/is_queen run return run function riftbrek:book/give_queen with storage riftbrek:tmp rec",
        "execute if entity @s[tag=rb_veil] run return run function riftbrek:book/give_veil with storage riftbrek:tmp rec",
        "execute if entity @s[tag=rb_guest] run return run function riftbrek:book/give_visitor with storage riftbrek:tmp rec",
        "execute if entity @s[tag=rb_member] run function riftbrek:book/give_member with storage riftbrek:tmp rec"])
    hdr = "RIFTBREK VANGUARD\\n"
    note = "\\n\\nAccess is verified by the server registry."
    book_id = ',minecraft:custom_data={riftbrek_credential:{id:$(id),clear:$(clear)}}'
    P.fn("book/give_queen", [
        '$give @s minecraft:written_book[minecraft:written_book_content={title:"Queen\'s Identity Book",author:"RIFTBREK Security",pages:['
        '"RIFTBREK VANGUARD\\n\\nQueen wetygo.wav\\n\\nSupreme Sovereign\\nRuler of the RIFT SMP\\nLeader of The Biggest Birds\\nOwner of Queen\'s Castle",'
        '"ROYAL CREDENTIAL\\n\\nMinecraft: $(mc)\\nDiscord: $(discord)\\nRank: Queen\\nClearance: CL-$(clear)\\nZone: E (Royal)\\nID: RB-$(fcode)-$(id)\\nIssuer: RIFTBREK Security\\nStatus: Active",'
        '"ROYAL REGISTER\\n\\nKing: Vacant\\n\\nThis credential records the Queen\'s in-game office. The server verifies access."'
        ']}'+ book_id + ']',
    ])
    P.fn("book/give_member", [
        '$give @s minecraft:written_book[minecraft:written_book_content={title:"Vanguard $(rank) ID",author:"RIFTBREK",pages:["' + hdr +
        'Minecraft: $(mc)\\nDiscord: $(discord)\\nFaction: $(faction)\\nRank: $(rank)\\nClearance: CL-$(clear)\\nCredential: RB-$(fcode)-$(id)","Issuer: RIFTBREK\\nStatus: Active' + note + '"]}' + book_id + ']'])
    P.fn("book/give_veil", [
        '$give @s minecraft:written_book[minecraft:written_book_content={title:"Veil Anonymous ID",author:"RIFTBREK",pages:["' + hdr +
        'VEIL OPERATIVE\\nIdentity: CLASSIFIED\\nRank: $(rank)\\nClearance: CL-$(clear)\\nOperative code: RB-VL-$(id)\\nStatus: Active","Authorized leaders verify privately.' + note + '"]}' + book_id + ']'])
    P.fn("book/give_visitor", [
        '$give @s minecraft:written_book[minecraft:written_book_content={title:"Visitor Access ID",author:"RIFTBREK",pages:["' + hdr +
        'VISITOR\\nMinecraft: $(mc)\\nClearance: CL-$(clear)\\nPass: RB-VS-$(id)\\nIssuer: RIFTBREK\\nStatus: Active","Temporary access expires automatically.' + note + '"]}' + book_id + ']'])

    # ------------------------------------------------------------------ kits
    def armor(e):
        return [f"give @s minecraft:netherite_{p}[minecraft:enchantments={e}] 1" for p in ("helmet", "chestplate", "leggings", "boots")]

    def sword(e):
        return f"give @s minecraft:netherite_sword[minecraft:enchantments={e}] 1"

    base_extra = {
        "birds": ["give @s minecraft:elytra 1", "give @s minecraft:trident 1", "give @s minecraft:mace 1", "give @s minecraft:netherite_pickaxe 1", "give @s minecraft:ender_pearl 16"],
        "unstables": ["give @s minecraft:crossbow 1", "give @s minecraft:wind_charge 16", "give @s minecraft:ender_pearl 16", "give @s minecraft:cobweb 1"],
        "abstracters": ["give @s minecraft:bow 1", "give @s minecraft:arrow 64", "give @s minecraft:mace 1", "give @s minecraft:ender_pearl 16"],
        "veil": ["give @s minecraft:spyglass 1", "give @s minecraft:ender_pearl 16", 'give @s minecraft:potion[minecraft:potion_contents={potion:"minecraft:long_invisibility"}] 1'],
        "archivist": ["give @s minecraft:shulker_box 1", "give @s minecraft:ender_chest 1", "give @s minecraft:book 1", "give @s minecraft:netherite_pickaxe 1"],
        "wildcards": ["give @s minecraft:elytra 1", "give @s minecraft:firework_rocket 16", "give @s minecraft:netherite_pickaxe 1", "give @s minecraft:crafting_table 1"],
        "halfbloods": ["give @s minecraft:elytra 1", "give @s minecraft:firework_rocket 16", "give @s minecraft:bow 1", "give @s minecraft:arrow 64", "give @s minecraft:golden_apple 4"],
        "nexus": ["give @s minecraft:elytra 1", "give @s minecraft:firework_rocket 16", "give @s minecraft:spyglass 1", "give @s minecraft:filled_map 1" if False else "give @s minecraft:compass 1", "give @s minecraft:ender_pearl 16"],
    }
    P.fn("kit/_cooldown_check", [
        "# sets tag rb_kit_ok on @s when a kit may be issued (cooldown 12000 ticks = 10 min; Royal bypasses)",
        "tag @s remove rb_kit_ok",
        "execute store result score #now rb_tmp run time query gametime",
        "scoreboard players operation #diff rb_tmp = #now rb_tmp",
        "scoreboard players operation #diff rb_tmp -= @s rb_lastkit",
        "execute unless score @s rb_kit matches 1.. run tag @s add rb_kit_ok",
        "execute if score @s rb_kit matches 1.. if score #diff rb_tmp matches 12000.. run tag @s add rb_kit_ok",
        "execute if entity @s[tag=rb_royal] run tag @s add rb_kit_ok",
        "execute if entity @s[tag=!rb_kit_ok] unless score @s rb_msgcd matches 1.. run " + tellraw("@s", "Kit on cooldown (10 min between kits).", "yellow"),
        "execute if entity @s[tag=!rb_kit_ok] run scoreboard players set @s rb_msgcd 100"])
    P.fn("kit/_done", [
        "scoreboard players add @s rb_kit 1",
        "scoreboard players operation @s rb_lastkit = #now rb_tmp",
        "function riftbrek:log/entry_kit",
        tellraw("@s", "Kit issued and logged in the Archivist ledger.", "green")])
    royal_kit = [
        "execute unless function riftbrek:registry/is_queen run return run " +
        tellraw("@s", "Queen's kit denied: active sovereign credential required.", "red"),
        "execute store result score #now rb_tmp run time query gametime",
        "scoreboard players operation #diff rb_tmp = #now rb_tmp",
        "scoreboard players operation #diff rb_tmp -= @s rb_qkit",
        "execute if score @s rb_qkit matches 1.. if score #diff rb_tmp matches 0..11999 run return fail",
        "scoreboard players operation @s rb_qkit = #now rb_tmp",
    ]
    durability = {"unbreaking": 3, "mending": 1}
    def royal_item(item, enchants, trim=None):
        components = ["minecraft:enchantments=" + json.dumps(
            {f"minecraft:{key}": level for key, level in (durability | enchants).items()}, separators=(",", ":")
        )]
        if trim:
            components.append(f'minecraft:trim={{material:"minecraft:amethyst",pattern:"minecraft:{trim}"}}')
        return f"give @s minecraft:{item}[{','.join(components)}] 1"

    royal_kit += [
        royal_item("netherite_helmet", {"protection": 4, "respiration": 3, "aqua_affinity": 1, "thorns": 3}, "flow"),
        royal_item("netherite_chestplate", {"protection": 4, "thorns": 3}, "flow"),
        royal_item("netherite_leggings", {"protection": 4, "swift_sneak": 3, "thorns": 3}, "flow"),
        royal_item("netherite_boots", {"protection": 4, "feather_falling": 4, "depth_strider": 3, "soul_speed": 3, "thorns": 3}, "flow"),
        royal_item("netherite_chestplate", {"protection": 4, "thorns": 3}, "eye"),
        royal_item("mace", {"breach": 4, "wind_burst": 3, "fire_aspect": 2}),
        royal_item("mace", {"density": 5, "wind_burst": 3, "fire_aspect": 2}),
        royal_item("trident", {"impaling": 5, "loyalty": 3, "channeling": 1}),
        royal_item("trident", {"impaling": 5, "riptide": 3}),
    ]
    for tool in ("pickaxe", "axe", "shovel"):
        for enchant, level in (("fortune", 3), ("silk_touch", 1)):
            enchants = {"efficiency": 5, enchant: level}
            if tool == "axe":
                enchants["sharpness"] = 5
            royal_kit.append(royal_item(f"netherite_{tool}", enchants))
    royal_kit.append("function riftbrek:kit/_done")
    P.fn("kit/queen", royal_kit)
    P.fn("kit/pad_queen", [
        "execute as @a[distance=..2.5,tag=rb_sovereign,tag=!rb_revoked,scores={rb_cred=1..,rb_clear=5}] run function riftbrek:kit/queen",
    ])
    for f, (name, code, role, color, banner) in fac.items():
        lines = ["clear @s minecraft:shield 0",
                 f'give @s minecraft:shield[minecraft:base_color="{banner}"] 1'] + armor(ENCH_ARMOR) + [sword(ENCH_SWORD),
                 "give @s minecraft:cooked_beef 32", "give @s minecraft:golden_apple 8"] + base_extra[f] + ["function riftbrek:kit/_done"]
        P.fn(f"kit/internal_{f}", lines)
        P.fn(f"kit/{f}", [
            f"execute unless entity @s[tag=rb_{f},tag=!rb_revoked,scores={{rb_cred=1..}}] run " + tellraw("@s", "Kit denied: faction or credential invalid.", "red"),
            f"execute if entity @s[tag=rb_{f},tag=!rb_revoked,scores={{rb_cred=1..}}] run function riftbrek:kit/_cooldown_check",
            f"execute if entity @s[tag=rb_{f},tag=!rb_revoked,tag=rb_kit_ok,scores={{rb_cred=1..}}] run function riftbrek:kit/internal_{f}",
        ])
        # physical kit pad (command block under a pad): only authorised faction members trigger it
        pad = []
        if f == "birds":
            pad += [
                "# The shipped Castle armoury pad is marked with purple glazed terracotta.",
                "execute if block ~ ~1 ~ minecraft:purple_glazed_terracotta[facing=north] run return run function riftbrek:kit/pad_queen",
            ]
        pad.append(f"execute as @a[distance=..2.5,tag=rb_{f},tag=!rb_revoked,scores={{rb_cred=1..}}] run function riftbrek:kit/{f}")
        P.fn(f"kit/pad_{f}", pad)
    req = ["# trigger 2: issue the kit of the caller's own faction"]
    for f in fac:
        req.append(f"execute if entity @s[tag=rb_{f}] run function riftbrek:kit/{f}")
    req.append("execute unless entity @s[tag=rb_member] run " + tellraw("@s", "Kit denied: members only.", "red"))
    P.fn("kit/request", req)

    cr = {
        "flame":    ("FlameFrags", ["give @s minecraft:bow 1", 'give @s minecraft:potion[minecraft:potion_contents={potion:"minecraft:fire_resistance"}] 1', "give @s minecraft:golden_apple 8"]),
        "wemmbu":   ("Wemmbu", ["give @s minecraft:crossbow 1", "give @s minecraft:wind_charge 16", "give @s minecraft:golden_apple 8"]),
        "theobald": ("TheobaldTheBird", ["give @s minecraft:elytra 1", "give @s minecraft:firework_rocket 16", "give @s minecraft:golden_apple 8"]),
        "parrot":   ("ParrotX2", ["give @s minecraft:elytra 1", "give @s minecraft:ender_pearl 8", "give @s minecraft:golden_apple 8"]),
        "manepear": ("ManePear", ["give @s minecraft:bow 1", "give @s minecraft:mace 1", "give @s minecraft:golden_apple 8"]),
        "spoke":    ("SpokeIsHere", ["give @s minecraft:crossbow 1", "give @s minecraft:redstone 16", "give @s minecraft:ender_pearl 8", "give @s minecraft:golden_apple 8"]),
    }
    for c, (nm, extra) in cr.items():
        P.fn(f"kit/internal_creator_{c}", ["give @s minecraft:shield 1"] + armor(ENCH_ARMOR_C) + [sword(ENCH_SWORD_C)] + extra + [
            "function riftbrek:kit/_done",
            tellraw("@s", f"Issued custom {nm}-inspired kit (design choice, not verified canon).", "green")])
        P.fn(f"kit/creator_{c}", [
            "execute unless entity @s[tag=rb_member,tag=!rb_revoked,scores={rb_cred=1..}] run " + tellraw("@s", "Creator kit denied: active membership required.", "red"),
            "execute if entity @s[tag=rb_member,tag=!rb_revoked,scores={rb_cred=1..}] run function riftbrek:kit/_cooldown_check",
            f"execute if entity @s[tag=rb_member,tag=!rb_revoked,tag=rb_kit_ok,scores={{rb_cred=1..}}] run function riftbrek:kit/internal_creator_{c}"])
        P.fn(f"kit/pad_creator_{c}", [
            f"execute as @a[distance=..2.5,tag=rb_member,tag=!rb_revoked,scores={{rb_cred=1..}}] run function riftbrek:kit/creator_{c}"])

    # ------------------------------------------------------------------ access doors (run by command blocks in the schematic)
    for tier, (sels, royal_pass, exempt) in L.DOOR_TIERS.items():
        allsel = list(sels) + ([L.ROYAL_SEL] if royal_pass else [])
        for w in L.DOOR_WIDTHS:
            if w == 1:
                pos_in, pos_out = "", ""
                setb = lambda b: f"setblock ~ ~-1 ~ minecraft:{b}"
                rad = 3
            else:
                shift = w // 2
                pos_in, pos_out = f"positioned ~{shift} ~ ~ ", f" positioned ~-{shift} ~ ~"
                setb = lambda b, w=w: f"fill ~ ~-1 ~ ~{w - 1} ~-1 ~ minecraft:{b}"
                rad = w // 2 + 3
            lines = [f"# door tier '{tier}' width {w}: runs AT the command block; the power slot is the cell directly BELOW it (door lintel). Open = redstone_block, closed = iron_bars"]
            if tier in ("leader", "royal", "veil"):
                lines.append(
                    f"execute {pos_in}run function riftbrek:zone/visible" if pos_in
                    else "function riftbrek:zone/visible"
                )
            for s in allsel:
                is_royal = (s == L.ROYAL_SEL)
                lockc = "" if (is_royal or exempt) else " unless score #GLOBAL rb_lock matches 1"
                lines.append(f"execute {pos_in}if entity @a[distance=..{rad},{s}]{lockc}{pos_out} run {setb('redstone_block')}")
            unl = " ".join(f"unless entity @a[distance=..{rad},{s}]" for s in allsel)
            lines.append(f"execute {pos_in}{unl}{pos_out} run {setb('iron_bars')}")
            if not exempt:
                # lockdown closes everything for non-royal: close unless a royal is present
                lines.append(f"execute {pos_in}if score #GLOBAL rb_lock matches 1 unless entity @a[distance=..{rad},{L.ROYAL_SEL}]{pos_out} run {setb('iron_bars')}")
            P.fn(f"door/{tier}" + ("" if w == 1 else f"_w{w}"), lines)

    # ------------------------------------------------------------------ zones (run by command blocks)
    P.fn("zone/visible", [
        "execute as @a[distance=..8,tag=!rb_veil] run effect clear @s minecraft:invisibility"])
    P.fn("zone/visible_wide", [
        "execute as @a[distance=..16,tag=!rb_veil] run effect clear @s minecraft:invisibility"])
    P.fn("zone/chunkban", [
        "# SAFE SIMULATED 'chunk ban square' - no chunk is touched. Unauthorised players are slowed, warned, then ejected.",
        "# square is 48x48; the command block sits at its centre, 1 block below the paving",
        "execute positioned ~-24 ~-1 ~-24 as @a[dx=47,dy=16,dz=47,tag=!rb_member,tag=!rb_guest] positioned ~24 ~1 ~24 run function riftbrek:zone/cbs_hit"])
    P.fn("zone/cbs_hit", [
        "scoreboard players add @s rb_cbs 2",
        "effect give @s minecraft:slowness 2 3 true",
        "effect give @s minecraft:darkness 2 0 true",
        "execute unless score @s rb_msgcd matches 1.. run " + tellraw("@s", "CHUNK BAN SQUARE: unauthorised. Leave now or you will be ejected.", "red"),
        "scoreboard players set @s rb_msgcd 100",
        "execute if score @s rb_cbs matches 120.. run function riftbrek:zone/cbs_eject"])
    P.fn("zone/cbs_eject", [
        "# executor position is the command block: push the offender 28 blocks south (outside the wall)",
        "tp @s ~ ~ ~28",
        "scoreboard players set @s rb_cbs 0",
        tellraw("@s", "You were ejected from the Chunk Ban Square (simulation).", "red")])
    P.fn("zone/lockdown_siren", [
        "# optional alarm: place a command block beside a note block / lamp array",
        "execute if score #GLOBAL rb_lock matches 1 run setblock ~ ~1 ~ minecraft:redstone_block",
        "execute unless score #GLOBAL rb_lock matches 1 run setblock ~ ~1 ~ minecraft:air"])

    return P


def build_with_layout(root, extra_fn):
    P = build(root)
    extra_fn(P)
    return P


def package(root, zip_path):
    os.makedirs(os.path.dirname(zip_path), exist_ok=True)
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for dp, dn, fns in os.walk(root):
            dn.sort()
            for fn in sorted(fns):
                full = os.path.join(dp, fn)
                z.write(full, os.path.relpath(full, root))
