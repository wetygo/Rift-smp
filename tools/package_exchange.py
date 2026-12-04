"""Build the Vanguard Exchange in a small staging canvas and export it as Anvil region files (a disposable staging copy for the live tests).
usage: package_exchange.py <outdir>      -> <outdir>/region/*.mca, <outdir>/exchange_info.json (world coordinates of every destination and machine)
Canvas origin = HQ-local (192, 432) = world (8384, 8624); the Exchange origin (ex 0, ez 0) = world X 8400, Z 8640, ground world Y 76."""
import sys, os, json
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import layout as L, build_exchange as E, nbt
from riftbrek.world import World
import export_world as ex

CAN_X0, CAN_Z0 = 8384, 8624
OX, OZ = 16, 16


def canvas():
    W = World(128, 384, 144)
    W.fill(0, 0, 0, 127, L.GROUND_TOP - 1, 143, "minecraft:stone")
    W.fill(0, L.GROUND_TOP, 0, 127, L.GROUND_TOP, 143, "minecraft:grass_block[snowy=false]")
    E.build(W, OX, OZ)
    return W


def export_canvas(W, outdir):
    os.makedirs(os.path.join(outdir, "region"), exist_ok=True)
    gpal = [(n, dict(p)) for n, p in W.palette]
    tbc = {}
    for t in W.tiles:
        t = dict(t); t["x"] += CAN_X0; t["y"] += ex.WORLD_Y0; t["z"] += CAN_Z0
        tbc.setdefault((t["x"] >> 4, t["z"] >> 4), []).append(t)
    regs = {}
    for cx in range(W.sx // 16):
        for cz in range(W.sz // 16):
            acx, acz = CAN_X0 // 16 + cx, CAN_Z0 // 16 + cz
            raw = nbt.dumps(ex.chunk_nbt(cx, cz, W.a, gpal, tbc, acx, acz))
            regs.setdefault((acx >> 5, acz >> 5), {})[(acx & 31, acz & 31)] = raw
    for (rx, rz), ch in regs.items():
        ex.write_region(os.path.join(outdir, "region", "r.%d.%d.mca" % (rx, rz)), ch)
    return sorted(regs)


def write_info(outdir):
    D, M = E.info()
    json.dump(dict(dest=D, machines=M, signs=[(8400 + x, 76 + y, 8640 + z, l) for (x, y, z, l) in E.SIGNS]), open(os.path.join(outdir, "exchange_info.json"), "w"), indent=1)


if __name__ == "__main__":
    out = sys.argv[1]
    W = canvas()
    print("regions", export_canvas(W, out), "tiles", len(W.tiles), "palette", len(W.palette))
    write_info(out)
