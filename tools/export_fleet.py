"""Standalone Airlander fleet schematics (Litematica): all 8 docks at their HQ positions, plus one single cargo dock and one single warship dock.
usage: export_fleet.py <outdir>"""
import sys, os, json, gzip
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import build_skyfleet as S
import annex

out = sys.argv[1]; os.makedirs(out, exist_ok=True)
info = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "skyfleet_info.json")))
grass = lambda x, z: "minecraft:grass_block[snowy=false]"


def docks(sites):
    regs = []
    for i, s in enumerate(sites):
        lv = S.Lv(s["deck_y"])
        T = S.build_tower(s["role"], s["name"], s["beam"], lv, grass, post=s["post"]["code"])
        Sh = S.build_ship(s["role"], s["name"], lv)
        regs.append(("%d tower %s" % (i + 1, s["name"]), T, (s["tx"] - 2, S.YLO + 64, s["tz"] - 3)))
        regs.append(("%d ship %s" % (i + 1, s["name"]), Sh, (s["tx"] + 9, lv.hy0 + 64, s["hz0"])))
    return regs


def write(path, regs, name, desc, shift=(0, 0, 0)):
    R = {}; total = 0
    for nm, W, (x, y, z) in regs:
        R[nm] = annex.pack_region(dict(arr=W.a, pal=W.palette, size=(W.sx, W.sy, W.sz), tiles=W.tiles, ents=[]), (x - shift[0], y - shift[1], z - shift[2]))
        total += int(np.count_nonzero(W.a))
    annex.write_litematic(path, R, name, "RIFTBREK Design (Airlander 10 by Krodo)", desc, total=total)
    print(os.path.basename(path), len(R), "regions", total, "blocks")


regs = docks(info["sites"])
write(os.path.join(out, "RIFTBREK_AIRLANDER_FLEET_all_8_docks.litematic"), regs, "RIFTBREK Airlander fleet (8 docks)",
      "4 cargo + 4 warship Airlander 10 docks with bubble elevators. Paste origin = world X 8192, Y -64, Z 8192 (HQ origin) to land on the real coordinates.")
for role, nm in (("cargo", "Cargo"), ("warship", "Warship")):
    s = [x for x in info["sites"] if x["role"] == role][0]
    r = docks([s])
    mn = (min(p[0] for _, _, p in r), min(p[1] for _, _, p in r), min(p[2] for _, _, p in r))
    write(os.path.join(out, "RIFTBREK_Airlander_%s_dock_single.litematic" % nm), r, "RIFTBREK Airlander %s dock" % nm,
          "One %s dock: tower with bubble elevator + gangway + ship. Paste with its corner on ground-level + 1 (the tower floor is the ground layer, so put the schematic's lowest layer ON the ground layer)." % role, shift=mn)
