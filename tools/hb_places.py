"""Writes mod/src/main/resources/riftbrek_camp.json (teleport / info points of the Half-Bloods district) and riftbrek_maps/camp.png (128x128 overview map).
usage: hb_places.py <hb build dir>   (reads the *.sites.json written by the builders)"""
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from riftbrek import hb_lib as H
hb = sys.argv[1]
RES = os.path.join(os.path.dirname(__file__), "..", "mod", "src", "main", "resources")
places = []
d = json.load(open(os.path.join(hb, "RIFTBREK_HALF_BLOODS_DISTRICT.sites.json")))["sites"]
ox, oz = H.DIST["x"], H.DIST["z"]
def add(pid, title, x, y, z, kind):
    places.append(dict(id=pid, title=title, x=int(x), y=int(y) - 64, z=int(z), kind=kind))
add("camp", "Camp Half-Blood entrance (approach road)", ox + d["entrance"][0], d["entrance"][1], oz + d["entrance"][2], "district")
add("olympus", "Mount Olympus - F1 entrance hall", ox + d["entrance"][0], d["entrance"][1], oz + d["entrance"][2] + 4, "district")
add("hub", "Olympus transit hub (F9 terrace, 12 gates)", ox + d["F9 hub door"][0], d["F9 hub door"][1], oz + d["F9 hub door"][2] - 6, "district")
add("council", "Council of Olympus (F15)", ox + d["F15 council floor"][0], d["F15 council floor"][1], oz + d["F15 council floor"][2], "district")
add("hades", "Temple of Hades (B3)", ox + d["B3 hades"][0], d["B3 hades"][1], oz + d["B3 hades"][2], "district")
add("hestia", "Temple of Hestia and hearth (F8)", ox + d["F8 hearth"][0], d["F8 hearth"][1], oz + d["F8 hearth"][2], "district")
add("labyrinth", "Labyrinth (B1)", ox + d["B1 labyrinth start"][0], d["B1 labyrinth start"][1], oz + d["B1 labyrinth start"][2], "district")
add("ctf", "Capture the flag field", ox + d["CTF base red"][0], d["CTF base red"][1], oz + d["CTF base red"][2], "district")
add("elytra", "Elytra launch tower", ox + d["elytra tower"][0], d["elytra tower"][1], oz + d["elytra tower"][2], "district")
for g in H.ORDER:
    s = json.load(open(os.path.join(hb, "RIFTBREK_ISLE_%s.litematic" % g.upper() + "").replace(".litematic", "") + ".sites.json")) if False else json.load(open(os.path.join(hb, "RIFTBREK_ISLE_%s.sites.json" % g.upper())))["sites"]
    io, jo = H.isle_origin(g)
    p = s["arrival platform"]
    add("isle_" + g, "Isle of %s - %s (arrival platform)" % (g.title(), H.NAME[g]), io + p[0], p[1], jo + p[2], "isle")
    t = s["temple door"]
    add("temple_" + g, "Temple of %s (door)" % g.title(), io + t[0], t[1], jo + t[2], "temple")
json.dump(places, open(os.path.join(RES, "riftbrek_camp.json"), "w"), indent=1)
print(len(places), "places")
# overview map: ring of isles + district + approach (scale 4 = 16 blocks per pixel, centred on the district centre)
CXW, CZW = H.DIST["cx"], H.DIST["cz"]
S = 16.0
img = Image.new("RGB", (128, 128), (22, 14, 40)); dr = ImageDraw.Draw(img)
def px(x, z): return (64 + (x - CXW) / S, 64 + (z - CZW) / S)
dr.rectangle([*px(ox, oz), *px(ox + 768, oz + 768)], fill=(60, 110, 60), outline=(200, 200, 210))
dr.rectangle([*px(ox + 288, oz + 288), *px(ox + 480, oz + 480)], fill=(240, 240, 250), outline=(160, 100, 255))
for g in H.ORDER:
    io, jo = H.isle_origin(g)
    cx_, cz_ = io + 160, jo + 160
    gx, gz = H.hub_gate(g)
    dr.line([*px(gx, gz), *px(*H.landing(g))], fill=(200, 200, 255), width=1)
    dr.ellipse([*px(cx_ - 150, cz_ - 150), *px(cx_ + 150, cz_ + 150)], fill=(90, 190, 255), outline=(255, 255, 255))
    dr.text((px(cx_, cz_)[0] - 3, px(cx_, cz_)[1] - 5), g[:2].upper(), fill=(0, 0, 60))
dr.text((3, 3), "CAMP HALF-BLOOD", fill=(255, 255, 255))
dr.text((3, 118), "N^  1px=16 blocks", fill=(160, 230, 255))
img.save(os.path.join(RES, "riftbrek_maps", "camp.png"))
m = json.load(open(os.path.join(RES, "riftbrek_maps", "maps.json")))
m = [e for e in m if e["id"] != "camp"]
m.append(dict(id="camp", title="Camp Half-Blood (district + 12 isles)", cx=CXW, cz=CZW, ox=ox, oz=oz, scale=4))
json.dump(m, open(os.path.join(RES, "riftbrek_maps", "maps.json"), "w"), indent=1)
