"""Staging helper: write a list of (World, (x, y, z) HQ-local region position) as Anvil region files on a flat stone/grass base, for live tests.
World y = local y - 64; HQ-local x/z + 8192 = world x/z."""
import sys, os
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from riftbrek import nbt
import export_world as ex

HQ = 8192


def stage(items, outdir, base=True, extra=None):
    gpal = [("minecraft:air", {}), ("minecraft:stone", {}), ("minecraft:grass_block", {"snowy": "false"})]
    gidx = {"minecraft:air|": 0, "minecraft:stone|": 1, "minecraft:grass_block|snowy=false": 2}
    chunks = {}
    tiles = {}

    def chunk(cx, cz):
        if (cx, cz) not in chunks:
            a = np.zeros((384, 16, 16), np.uint16)
            if base:
                a[:64 + 76] = 1; a[64 + 76] = 2          # stone up to world 75, grass at 76
            chunks[(cx, cz)] = a
        return chunks[(cx, cz)]

    for (W, pos) in items:
        remap = np.zeros(len(W.palette), np.uint16)
        for i, (n, p) in enumerate(W.palette):
            k = n + "|" + ",".join("%s=%s" % kv for kv in sorted(p.items()))
            if k not in gidx:
                gidx[k] = len(gpal); gpal.append((n, dict(p)))
            remap[i] = gidx[k]
        px, py, pz = pos[0] + HQ, pos[1], pos[2] + HQ
        arr = remap[W.a]
        for cz in range(pz >> 4, (pz + W.sz - 1 >> 4) + 1):
            for cx in range(px >> 4, (px + W.sx - 1 >> 4) + 1):
                a = chunk(cx, cz)
                x0, x1 = max(px, cx * 16), min(px + W.sx, cx * 16 + 16)
                z0, z1 = max(pz, cz * 16), min(pz + W.sz, cz * 16 + 16)
                a[py:py + W.sy, z0 - cz * 16:z1 - cz * 16, x0 - cx * 16:x1 - cx * 16] = arr[:, z0 - pz:z1 - pz, x0 - px:x1 - px]
        for t in W.tiles:
            t = dict(t); t["x"] += px; t["y"] += py - 64; t["z"] += pz
            tiles.setdefault((t["x"] >> 4, t["z"] >> 4), []).append(t)
    regs = {}
    for (cx, cz), a in chunks.items():
        raw = nbt.dumps(ex.chunk_nbt(0, 0, a, gpal, tiles, cx, cz))
        regs.setdefault((cx >> 5, cz >> 5), {})[(cx & 31, cz & 31)] = raw
    os.makedirs(os.path.join(outdir, "region"), exist_ok=True)
    for (rx, rz), ch in regs.items():
        ex.write_region(os.path.join(outdir, "region", "r.%d.%d.mca" % (rx, rz)), ch)
    return sorted(regs)
