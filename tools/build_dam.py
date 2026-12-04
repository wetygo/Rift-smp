"""The Wildezz FULL DAM on its own perimeter pad (it does not fit inside the Mega Building): a purple-themed copy on a grass plateau.
usage: build_dam.py <Full Dam.litematic> <out master .litematic>      then  export_sparse.py <master> <outdir> 10304 9312
Pad (world): X 10304..10786, Z 9312..9669 (pad is rounded to whole chunks), ground top y 76 (stand 77); the dam sits at X 10336.., Z 9344.."""
import sys, os, gzip, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import layout as L, nbt
from riftbrek.world import World
import annex


def main(src, out):
    p = annex.prepare(src, theme=True, recolor_switches=True)
    w, h, d = p["size"]
    pw, pd = (w + 64 + 15) // 16 * 16, (d + 64 + 15) // 16 * 16
    W = World(pw, 384, pd)
    W.fill(0, 0, 0, pw - 1, L.GROUND_TOP - 6, pd - 1, "minecraft:deepslate")
    W.fill(0, L.GROUND_TOP - 5, 0, pw - 1, L.GROUND_TOP - 1, pd - 1, "minecraft:stone")
    W.fill(0, L.GROUND_TOP, 0, pw - 1, L.GROUND_TOP, pd - 1, "minecraft:grass_block[snowy=false]")
    # entrance: a lit stone-brick landing and a sign at the south-west corner
    W.fill(2, L.GROUND_TOP, pd - 8, 9, L.GROUND_TOP, pd - 3, "minecraft:polished_blackstone_bricks")
    W.set(2, L.GROUND_TOP, pd - 8, "minecraft:sea_lantern"); W.set(9, L.GROUND_TOP, pd - 8, "minecraft:sea_lantern")
    from riftbrek.build_common import sign
    sign(W, 5, L.GROUND_TOP + 1, pd - 5, ["FULL DAM", "Wildezz (hydro-power)", "switches: FLAG, FAN,", "DAM MASTER, E-STOP"], rot=8)
    regions = {}
    d_ = nbt.loads(gzip.open(src).read())
    regions["Dam pad"] = annex.pack_region(dict(arr=W.a, pal=W.palette, size=(pw, 384, pd), tiles=W.tiles, ents=[]), (0, 0, 0))
    dw, dd = (w + 15) // 16 * 16, (d + 15) // 16 * 16
    big = np.zeros((384, dd, dw), p["arr"].dtype)                         # export_sparse wants full-height strips
    pal = [(n, dict(q)) for n, q in p["pal"]]
    def pid(nm, pr=None):
        key = (nm, pr or {})
        for i_, (n_, q_) in enumerate(pal):
            if (n_, q_) == key:
                return i_
        pal.append(key); return len(pal) - 1
    big[:L.GROUND_TOP - 5] = pid("minecraft:deepslate"); big[L.GROUND_TOP - 5:L.GROUND_TOP] = pid("minecraft:stone"); big[L.GROUND_TOP] = pid("minecraft:grass_block", {"snowy": "false"})
    sub = p["arr"]
    big[L.GY:L.GY + h, :d, :w] = sub                       # (the dam's own air stays air above the ground layer)
    tiles = []
    for t in p["tiles"]:
        t = dict(t); t["y"] += L.GY; tiles.append(t)
    regions["Full Dam (Wildezz)"] = annex.pack_region(dict(arr=big, pal=pal, size=(dw, 384, dd), tiles=tiles, ents=p["ents"]), (32, 0, 32))
    total = int(np.count_nonzero(W.a)) + int(np.count_nonzero(p["arr"]))
    annex.write_litematic(out, regions, "RIFTBREK Full Dam pad", "Wildezz (Full Dam); pad by RIFTBREK", "Full Dam on a perimeter plateau", total=total)
    print("dam pad", (pw, pd), "dam size", p["size"], "warn", p["warn"], "tiles", len(p["tiles"]), "ents", len(p["ents"]))
    json.dump(dict(origin_world=[10304, 9312], pad=[pw, pd], dam_world=[10304 + 32, 9312 + 32], size=list(p["size"])), open(os.path.join(os.path.dirname(os.path.abspath(out)), "dam_info.json"), "w"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
