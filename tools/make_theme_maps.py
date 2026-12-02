import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from PIL import Image, ImageDraw
import validate
from make_maps import topimg, label, grid
th, out = sys.argv[1:3]
SP = {"frostholm": (8192, 9728, "FROSTHOLM - snow and ice city - origin X 8192 Z 9728", [("ICE CASTLE (member gate)", 384, 384), ("FROZEN LAKE", 190, 384), ("IGLOO DOMES", 384, 190)]),
      "sandspire": (9216, 9728, "SANDSPIRE - desert city - origin X 9216 Z 9728", [("GREAT PYRAMID", 384, 384), ("OASIS", 384, 194), ("SULTAN'S PALACE", 384, 564), ("BAZAAR RING", 384, 304)]),
      "skyreach": (6144, 6656, "SKYREACH - sky city - origin X 6144 Z 6656", [("SKY TOWER (member gate)", 384, 384), ("FLOATING ISLANDS (y 150..260)", 200, 200)]),
      "gearhold": (7168, 6656, "GEARHOLD - steampunk city - origin X 7168 Z 6656", [("CLOCK TOWER", 384, 384), ("SMOKESTACK RING", 384, 294), ("GIANT GEARS", 250, 340), ("FORGE PLAZA (lava)", 384, 444)]),
      "mycelia": (8192, 6656, "MYCELIA - mushroom city - origin X 8192 Z 6656", [("MOTHER MUSHROOM (100 high)", 384, 384), ("MUSHROOM DOME HOUSES", 200, 560)]),
      "endreach": (9216, 6656, "ENDREACH - end city - origin X 9216 Z 6656", [("END CITADEL + dragon egg", 384, 384), ("OBSIDIAN PILLARS", 384, 234), ("CHORUS GARDENS", 200, 200)]),
      "jade": (10240, 6656, "JADE DYNASTY - pagoda city - origin X 10240 Z 6656", [("IMPERIAL PALACE", 384, 389), ("CANAL RING + 4 bridges", 384, 255), ("5-TIER PAGODA", 604, 264), ("TORII GATES", 560, 384)]),
      "emberforge": (10240, 9728, "EMBERFORGE - volcanic forge city - origin X 10240 Z 9728", [("FORGE CITADEL + lava moat", 384, 384), ("ANVIL STATUE", 384, 324), ("CHIMNEY TOWERS", 330, 330)])}
import sys as _s
only = _s.argv[3].split(",") if len(_s.argv) > 3 else None
for name, (ox, oz, title, pts) in SP.items():
    if only and name not in only:
        continue
    d, r, pal, a = validate.load_litematic(os.path.join(th, "RIFTBREK_%s.litematic" % name.upper()))
    img, hh = topimg(a, pal, H=300)
    sc = 2
    im = Image.fromarray(img).resize((768 * sc, 768 * sc), Image.NEAREST).convert("RGBA")
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); dd = ImageDraw.Draw(ov)
    grid(dd, 768, 768, 64, ox, oz, sc)
    for t, x, z in pts:
        label(dd, x * sc, z * sc, t, 16)
    for t, x, z in (("NORTH GATE", 384, 34), ("SOUTH GATE", 384, 734)):
        label(dd, x * sc, z * sc, t, 14, fill=(255, 230, 120))
    label(dd, 384 * sc, 26, title + "  (underground: station hub, ring minecart line, gated treasury)", 20)
    Image.alpha_composite(im, ov).convert("RGB").save(os.path.join(out, "MAP_%s.png" % name.upper()))
print("ok")
