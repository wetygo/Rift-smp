"""Renders the 128x128 in-game map pictures (one per city + HQ + kingdom overview) into mod/src/main/resources/riftbrek_maps/.
usage: make_game_maps.py <scratch f1 dir>   (reads the city litematics; HQ from dist/)"""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import validate
from make_maps import topimg
F1 = sys.argv[1]
OUT = os.path.join(os.path.dirname(__file__), "..", "mod", "src", "main", "resources", "riftbrek_maps")
os.makedirs(OUT, exist_ok=True)
# id, litematic, origin x, origin z, title
CITIES = [
 ("hq", os.path.join(os.path.dirname(__file__), "..", "dist", "RIFTBREK_Vanguard_Headquarters_MASTER.litematic"), 8192, 8192, "RIFTBREK HQ"),
 ("pandora", F1 + "/pand/RIFTBREK_PANDORA.litematic", 10240, 8192, "Pandora"),
 ("redstone", F1 + "/rcity/RIFTBREK_REDSTONE_CITY.litematic", 11264, 8192, "Redstone City"),
 ("ithaca", F1 + "/ith/RIFTBREK_ITHACA_CITY.litematic", 12288, 8192, "Ithaca City"),
 ("frostholm", F1 + "/th/RIFTBREK_FROSTHOLM.litematic", 8192, 9728, "Frostholm"),
 ("sandspire", F1 + "/th/RIFTBREK_SANDSPIRE.litematic", 9216, 9728, "Sandspire"),
 ("emberforge", F1 + "/th/RIFTBREK_EMBERFORGE.litematic", 10240, 9728, "Emberforge"),
 ("skyreach", F1 + "/th/RIFTBREK_SKYREACH.litematic", 6144, 6656, "Skyreach"),
 ("gearhold", F1 + "/th/RIFTBREK_GEARHOLD.litematic", 7168, 6656, "Gearhold"),
 ("mycelia", F1 + "/th/RIFTBREK_MYCELIA.litematic", 8192, 6656, "Mycelia"),
 ("endreach", F1 + "/th/RIFTBREK_ENDREACH.litematic", 9216, 6656, "Endreach"),
 ("jade", F1 + "/th/RIFTBREK_JADE.litematic", 10240, 6656, "Jade Dynasty"),
]
info = []
for cid, lit, ox, oz, title in CITIES:
    d, r, pal, a = validate.load_litematic(lit)
    img, hh = topimg(a, pal, H=300)
    h, w = img.shape[:2]
    # 768 blocks -> 96 px (8 blocks per pixel = vanilla map scale 3, 1024 blocks wide) centred in a 128 map
    im = Image.fromarray(img).resize((96, 96), Image.BOX)
    can = Image.new("RGB", (128, 128), (28, 18, 44))
    can.paste(im, (16, 16))
    dr = ImageDraw.Draw(can)
    dr.rectangle([15, 15, 112, 112], outline=(170, 110, 255))
    dr.text((18, 3), title.upper(), fill=(255, 255, 255))
    dr.text((18, 117), "%d,%d  N^" % (ox + 384, oz + 384), fill=(160, 230, 255))
    can.save(os.path.join(OUT, cid + ".png"))
    info.append(dict(id=cid, title=title, cx=ox + 384, cz=oz + 384, ox=ox, oz=oz))
    print(cid, img.shape)
# kingdom overview: X -2736..14079, Z -624..11519 -> 128x128 (schematic: wall + city squares)
X0, X1, Z0, Z1 = -2736, 14080, -624, 11520
can = Image.new("RGB", (128, 128), (20, 40, 28)); dr = ImageDraw.Draw(can)
def px(x, z): return (x - X0) * 127 / (X1 - X0), (z - Z0) * 127 / (Z1 - Z0)
dr.rectangle([*px(X0, Z0), *px(X1 - 1, Z1 - 1)], outline=(180, 180, 190), width=2)       # the Pipeline wall
dr.rectangle([*px(-1718, 394), *px(-1668, 490)], fill=(255, 210, 80))                       # your main base
dr.text((px(-1718, 394)[0] - 2, px(-1718, 394)[1] + 6), "BASE", fill=(255, 210, 80))
for cid, lit, ox, oz, title in CITIES:
    x0, y0 = px(ox, oz); x1, y1 = px(ox + 768, oz + 768)
    col = (170, 90, 255) if cid == "hq" else (90, 200, 255)
    dr.rectangle([x0, y0, max(x1, x0 + 2), max(y1, y0 + 2)], fill=col)
dr.text((50, 3), "KINGDOM", fill=(255, 255, 255))
can.save(os.path.join(OUT, "kingdom.png"))
info.append(dict(id="kingdom", title="Kingdom overview", cx=(X0 + X1) // 2, cz=(Z0 + Z1) // 2, ox=X0, oz=Z0))
json.dump(info, open(os.path.join(OUT, "maps.json"), "w"), indent=1)
