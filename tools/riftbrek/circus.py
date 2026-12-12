"""THE AMAZING DIGITAL CIRCUS - a fan-made themed fairground (big top, gate with pixel lettering, stage with glitch backdrop, ferris wheel, carousel, balloon poles).
Decorative / architectural only: there is NO redstone, NO mob or machine mechanics.  Original build; show characters are not reproduced.
usage: PYTHONPATH=tools python3 -m riftbrek.circus <outdir>
Canvas 256 x 384 x 256, world origin X 10240 Z 14336 (east of the Vanguard wall); local y = world y + 64, ground top local 140 (world 76); big-top centre at canvas (128, 128)."""
import os, sys, json, math
from .world import World
from .build_common import sign

OX, OZ, N, GY = 10240, 14336, 256, 140
CX = CZ = 128
RED, WHT = "minecraft:red_concrete", "minecraft:white_concrete"
BLU, YEL, PNK, MAG, BLK = "minecraft:blue_concrete", "minecraft:yellow_concrete", "minecraft:pink_concrete", "minecraft:magenta_concrete", "minecraft:black_concrete"
CYA, LIM, ORG, PUR = "minecraft:cyan_concrete", "minecraft:lime_concrete", "minecraft:orange_concrete", "minecraft:purple_concrete"
LAMP = "minecraft:sea_lantern"
GLOW = "minecraft:shroomlight"
FONT = {  # 5 x 5 pixel letters
 "A": ["01110", "10001", "11111", "10001", "10001"], "C": ["01111", "10000", "10000", "10000", "01111"], "D": ["11110", "10001", "10001", "10001", "11110"],
 "E": ["11111", "10000", "11110", "10000", "11111"], "G": ["01111", "10000", "10011", "10001", "01111"], "H": ["10001", "10001", "11111", "10001", "10001"],
 "I": ["11111", "00100", "00100", "00100", "11111"], "L": ["10000", "10000", "10000", "10000", "11111"], "M": ["10001", "11011", "10101", "10001", "10001"],
 "N": ["10001", "11001", "10101", "10011", "10001"], "R": ["11110", "10001", "11110", "10010", "10001"], "S": ["01111", "10000", "01110", "00001", "11110"],
 "T": ["11111", "00100", "00100", "00100", "00100"], "U": ["10001", "10001", "10001", "10001", "01111"], "Z": ["11111", "00010", "00100", "01000", "11111"],
 " ": ["000", "000", "000", "000", "000"]}


def text(W, x0, y0, z, s, b, scale=1, axis="x"):
    """pixel text on a vertical wall (axis x: reads left->right along +x, wall faces north/south); y0 = bottom row."""
    x = x0
    for ch in s:
        g = FONT[ch]
        for r, row in enumerate(g):
            for c, v in enumerate(row):
                if v == "1":
                    for sx in range(scale):
                        for sy in range(scale):
                            W.set(x + c * scale + sx, y0 + (4 - r) * scale + sy, z, b)
        x += (len(g[0]) + 1) * scale
    return x - x0


def textw(s, scale=1):
    return sum((len(FONT[c][0]) + 1) * scale for c in s) - scale


def build(out):
    W = build.W = World(N, 384, N)
    W.fill(0, 0, 0, N - 1, GY - 4, N - 1, "minecraft:dirt")
    W.fill(0, GY - 3, 0, N - 1, GY - 1, "minecraft:dirt") if False else None
    W.fill(0, GY - 3, 0, N - 1, GY - 1, N - 1, "minecraft:dirt")
    W.fill(0, GY, 0, N - 1, GY, N - 1, "minecraft:grass_block")
    # ---- paths + plaza: pink/cream checker, striped ring, paths N/S/E/W
    for x in range(N):
        for z in range(N):
            dx, dz = x - CX, z - CZ
            r = math.hypot(dx, dz)
            if r < 100:
                W.set(x, GY, z, WHT if (x // 3 + z // 3) % 2 == 0 else PNK)
            elif abs(dx) < 6 or abs(dz) < 6:
                W.set(x, GY, z, "minecraft:smooth_sandstone" if (x + z) % 2 else "minecraft:cut_sandstone")
            if 96 <= r < 100:
                W.set(x, GY, z, RED if int(math.atan2(dz, dx) / math.pi * 18) % 2 == 0 else WHT)
    # ---- BIG TOP: r 44 wall to y+14, cone roof to y+44, 20 red/white stripes
    R, WALLH, APEX = 44, 14, 46
    for x in range(CX - R - 1, CX + R + 2):
        for z in range(CZ - R - 1, CZ + R + 2):
            dx, dz = x - CX, z - CZ
            r = math.hypot(dx, dz)
            col = RED if int((math.atan2(dz, dx) + math.pi) / (2 * math.pi) * 20) % 2 == 0 else WHT
            if R - 1 <= r < R + 0.5:
                gate = abs(dx) < 7 and dz > 0 or abs(dz) < 7 and dz < 0   # south + north entrances
                for y in range(GY + 1, GY + WALLH + 1):
                    if gate and y < GY + 10 and not (abs(dx) >= 5 and y >= GY + 8):
                        continue
                    W.set(x, y, z, col)
            if r < R + 1:
                h = WALLH + int((1 - r / (R + 1)) * (APEX - WALLH))
                W.set(x, GY + h + 1, z, col)
                if r < 3:
                    pass
    # interior: lamps ring, tiered seating (stairs facing centre), stage, glitch backdrop
    for k in range(0, 360, 6):
        a = math.radians(k)
        for rr, y in ((41, 12), (30, 22), (18, 32)):
            W.set(int(CX + rr * math.cos(a)), GY + y, int(CZ + rr * math.sin(a)), LAMP) if False else None
    for tier, (r0, y) in enumerate(((36, 1), (33, 2), (30, 3), (27, 4))):
        for k in range(0, 3600):
            a = math.radians(k / 10)
            x, z = int(round(CX + r0 * math.cos(a))), int(round(CZ + r0 * math.sin(a)))
            if abs(x - CX) < 7 and (z - CZ) > 0 or abs(z - CZ) < 7 and (z - CZ) < 0:
                continue
            for yy in range(1, y + 1):
                W.set(x, GY + yy, z, "minecraft:dark_oak_planks" if yy < y else (BLU if tier % 2 == 0 else PUR))
            W.set(x, GY + y + 1, z, "minecraft:red_carpet") if tier % 2 else None
    # centre ring stage (r 14) with golden edge, spotlight lamps, glitch screens
    for x in range(CX - 15, CX + 16):
        for z in range(CZ - 15, CZ + 16):
            r = math.hypot(x - CX, z - CZ)
            if r < 14:
                W.set(x, GY + 1, z, YEL if r > 12 else (MAG if (x + z) % 2 == 0 else BLK))
            elif r < 15:
                W.set(x, GY + 1, z, "minecraft:gold_block")
    # glitch backdrop: staggered black/magenta/cyan pixel wall behind stage (north side inside tent)
    import random
    rnd = random.Random(64)
    for x in range(CX - 12, CX + 13):
        for y in range(GY + 2, GY + 16):
            W.set(x, y, CZ - 24, rnd.choice([BLK, BLK, MAG, CYA, BLK, "minecraft:light_blue_concrete"]))
    sign(W, CX, GY + 2, CZ - 22, ["THE AMAZING", "DIGITAL CIRCUS", "", ""], rot=8)
    # centre pole + flags
    W.fill(CX, GY + 1, CZ, CX, GY + APEX + 8, CZ, "minecraft:stripped_birch_log")
    for i in range(6):
        W.fill(CX + 1, GY + APEX + 8 - i, CZ, CX + 6 - i, GY + APEX + 8 - i, CZ, RED if i % 2 == 0 else YEL)
    for k in range(0, 360, 30):  # hanging lamps
        a = math.radians(k)
        for rr, y in ((20, 24), (30, 17)):
            x, z = int(CX + rr * math.cos(a)), int(CZ + rr * math.sin(a))
            W.fill(x, GY + y, z, x, GY + y + 6, z, "minecraft:iron_bars") if False else W.set(x, GY + y, z, LAMP)
    # ---- main GATE arch south of plaza with pixel lettering
    gz = CZ + 118
    W.fill(CX - 30, GY + 1, gz, CX - 25, GY + 24, gz + 1, RED); W.fill(CX + 25, GY + 1, gz, CX + 30, GY + 24, gz + 1, RED)
    W.fill(CX - 30, GY + 20, gz, CX + 30, GY + 24, gz + 1, WHT)
    for x in range(CX - 30, CX + 31, 2):
        W.set(x, GY + 25, gz, YEL); W.set(x, GY + 25, gz + 1, YEL) if x % 4 == 0 else None
    for y in range(GY + 1, GY + 20):
        for x in range(CX - 25, CX + 26):
            pass
    w = textw("DIGITAL CIRCUS", 2)
    text(W, CX - w // 2, GY + 26, gz, "DIGITAL CIRCUS", MAG, 2)
    w2 = textw("THE AMAZING", 1)
    text(W, CX - w2 // 2, GY + 38, gz, "THE AMAZING", CYA, 1) if False else text(W, CX - w2 // 2, GY + 37, gz, "THE AMAZING", CYA, 1)
    # lamps under lettering
    for x in range(CX - 30, CX + 31, 3):
        W.set(x, GY + 19, gz, LAMP)
    # ---- ticket booths + banner poles along the south path
    for sx in (-14, 14):
        bx = CX + sx - 3
        W.fill(bx, GY + 1, gz - 14, bx + 6, GY + 6, gz - 8, WHT)
        W.fill(bx + 1, GY + 2, gz - 13, bx + 5, GY + 5, gz - 9, 0)
        W.fill(bx, GY + 7, gz - 15, bx + 6, GY + 7, gz - 7, RED)
        W.fill(bx + 2, GY + 3, gz - 8, bx + 4, GY + 4, gz - 8, 0)
        W.set(bx + 3, GY + 5, gz - 8, "minecraft:glass_pane") if False else None
        sign(W, bx + 3, GY + 8, gz - 11, ["TICKETS", "", "", ""], rot=0)
    # ---- FERRIS WHEEL (west), radius 22, axis along z at x = 40
    wx, wy, wz = 36, GY + 26, CZ
    for k in range(0, 720):
        a = math.radians(k / 2)
        y = int(round(wy + 22 * math.sin(a))); z = int(round(wz + 22 * math.cos(a)))
        W.set(wx, y, z, WHT); W.set(wx + 1, y, z, WHT)
    for k in range(0, 360, 30):
        a = math.radians(k)
        for t in range(0, 23):
            y = int(round(wy + t * math.sin(a))); z = int(round(wz + t * math.cos(a)))
            W.set(wx, y, z, YEL if k % 60 == 0 else BLU)
        y = int(round(wy + 22 * math.sin(a))); z = int(round(wz + 22 * math.cos(a)))
        col = [RED, BLU, YEL, LIM, PNK, ORG][(k // 30) % 6]
        W.fill(wx - 1, y - 3, z - 1, wx + 2, y - 1, z + 1, col); W.fill(wx, y - 2, z, wx + 1, y - 2, z, 0)
        W.set(wx, y, z, LAMP)
    W.fill(wx - 1, GY + 1, wz - 20, wx + 2, wy, wz - 20, "minecraft:iron_bars") if False else None
    for sgn in (-1, 1):  # A-frame supports
        for t in range(0, wy - GY):
            W.set(wx, GY + 1 + t, wz + sgn * int(18 * (1 - t / (wy - GY))) , WHT); W.set(wx + 1, GY + 1 + t, wz + sgn * int(18 * (1 - t / (wy - GY))), WHT)
    W.fill(wx - 1, wy - 1, wz - 1, wx + 2, wy + 1, wz + 1, GLOW)
    # ---- CAROUSEL (east) radius 14
    cx2, cz2 = 208, CZ
    for x in range(cx2 - 15, cx2 + 16):
        for z in range(cz2 - 15, cz2 + 16):
            r = math.hypot(x - cx2, z - cz2)
            if r < 14:
                W.set(x, GY + 1, z, "minecraft:birch_planks" if (x + z) % 2 else "minecraft:spruce_planks")
            if r < 15 and r >= 14:
                W.set(x, GY + 1, z, "minecraft:gold_block")
            if r < 15:
                h = 7 + int((1 - r / 15) * 7)
                W.set(x, GY + h + 1, z, RED if int((math.atan2(z - cz2, x - cx2) + math.pi) / (2 * math.pi) * 12) % 2 == 0 else WHT)
    for k in range(0, 360, 45):
        a = math.radians(k)
        x, z = int(round(cx2 + 11 * math.cos(a))), int(round(cz2 + 11 * math.sin(a)))
        W.fill(x, GY + 2, z, x, GY + 8, z, "minecraft:gold_block" if False else "minecraft:stripped_birch_log")
        W.fill(x, GY + 2, z, x, GY + 3, z, [PNK, CYA, YEL, LIM][(k // 45) % 4])  # "horses" (blocks) on poles
        W.set(x, GY + 4, z, [PNK, CYA, YEL, LIM][(k // 45) % 4])
    W.fill(cx2, GY + 2, cz2, cx2, GY + 16, cz2, "minecraft:stripped_birch_log"); W.set(cx2, GY + 17, cz2, LAMP)
    # ---- balloon poles + candy-cane lamp posts around the ring path, string-light poles
    rnd2 = random.Random(7)
    cols = [RED, BLU, YEL, PNK, LIM, CYA, ORG, MAG]
    for k in range(0, 360, 15):
        a = math.radians(k)
        x, z = int(CX + 104 * math.cos(a)), int(CZ + 104 * math.sin(a))
        if abs(x - CX) < 8 or abs(z - CZ) < 8:
            continue
        if not (4 < x < N - 5 and 4 < z < N - 5):
            continue
        h = rnd2.randint(14, 20)
        W.fill(x, GY + 1, z, x, GY + h, z, "minecraft:stripped_birch_log")
        c = rnd2.choice(cols)
        W.fill(x - 1, GY + h + 1, z - 1, x + 1, GY + h + 3, z + 1, c); W.set(x, GY + h + 4, z, c)
        W.set(x, GY + h - 2, z + 1, LAMP)
    # ---- fortune/tent stalls (4 corners) striped awnings
    for sx, sz in ((40, 40), (216, 40), (40, 216), (216, 216)):
        for x in range(sx - 8, sx + 9):
            for z in range(sz - 8, sz + 9):
                r = max(abs(x - sx), abs(z - sz))
                col = [RED, YEL, BLU, PNK][((x - sx) // 3) % 4]
                if r == 8 and (x != sx or z < sz):
                    for y in range(GY + 1, GY + 7):
                        W.set(x, y, z, col if (x + z) % 2 else WHT)
                h = 6 + int((1 - r / 9) * 7)
                if r <= 8:
                    W.set(x, GY + h + 1, z, col)
        W.set(sx, GY + 14, sz, LAMP)
        sign(W, sx, GY + 1, sz + 5, ["GAMES", "& PRIZES", "", ""], rot=0)
    # sun-dried lights: floor glow under plaza
    for x in range(CX - 99, CX + 100, 9):
        for z in range(CZ - 99, CZ + 100, 9):
            if math.hypot(x - CX, z - CZ) < 98 and math.hypot(x - CX, z - CZ) > 50:
                W.set(x, GY, z, LAMP)
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "RIFTBREK_THE_AMAZING_DIGITAL_CIRCUS.litematic")
    bits, total = W.save(path, "The Amazing Digital Circus", "RIFTBREK Design", "fan-made decorative circus fairground (no mechanics)", region_name="The Amazing Digital Circus")
    json.dump(dict(origin=[OX, OZ], size=[N, 384, N], ground_top_local=GY, bigtop_center=[CX, CZ]), open(path.replace(".litematic", ".json"), "w"))
    print("saved", path, "blocks", total)
    return path


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else "/tmp/circus")
