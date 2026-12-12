"""RIFTBREK VANGUARD capital - shared framework for the faction buildings (one worker per building).

SITE (world coordinates, north = -Z).  The capital is a 3 x 3 grid of 512 x 512 cells starting at X 7200 / Z 13824 (1,536 x 1,536, chunk aligned), inside the Pipeline South Annex:
        c0            c1            c2
  r0    HB gateway    BIRDS         UNSTABLES        (the Half-Bloods district itself is the existing build 1.3 km west, X 5296..6063 - see docs/HALF_BLOODS.md)
  r1    ARCHIVIST     CASTLE        ABSTRACTERS
  r2    WILDCARDS     NEXUS         VEIL
Main gate: south side of the site (x 7968, z 15360).  Every building has its OWN canvas (a litematic whose size is the footprint + 64 margin, multiple of 32), centred in its cell.
Local frame (same as every other build): local y = world y + 64, ground top block = local 140 (world 76), standing y of floor F1 = 141.
Above ground: floor Fk stands on y = 141 + FH (k-1), FH = 13 (slab at stand-1).  Underground: level Bk stands on y = 141 - BFH k (BFH = 10 unless the building says otherwise; slab at stand-1;
the underground roof slab at 140 is the ground).  Builds must stay inside local y 0..383.

Shared transit network (built by the lead between the canvases): rail + ice-boat lanes at local y 101 (= level B4 for BFH 10).  Every building must leave tunnel stubs at 101 that reach the
canvas edge at the midpoint of the sides that face a neighbour (see Building.transit_stubs).  A building whose native terminal is on another level builds a ramp / lift itself or documents the gap.

Typical use (see vg_birds_demo.py):
    b = Building("birds");  b.terrain(); b.shell(); b.facade()
    b.floors({1: fn, 2: fn, ...}, {1: fn, ...})          # fn(b, y, k) furnishes the floor whose standing y is `y`
    b.transit_stubs(level=4); b.save(outdir)
"""
import os, sys, json, math
import numpy as np
from .world import World
from . import build_common as C
from . import layout as L

SX0, SZ0, CELL = 7200, 13824, 512
GY = L.GROUND_TOP + 1          # 141
G = L.GROUND_TOP               # 140
FH = 13
TRANSIT_Y = 101
SPEC = {
    # key: (title, cell (c, r), footprint (w, d), above, below, below_floor_height)
    "castle":     ("Queen's Castle", (1, 1), (320, 320), 10, 16, 8),
    "birds":      ("The Biggest Birds", (1, 0), (224, 224), 11, 5, 10),
    "unstables":  ("The Unstables", (2, 0), (224, 224), 10, 5, 10),
    "abstracters": ("Abstracters", (2, 1), (256, 256), 10, 5, 10),
    "veil":       ("Veil", (2, 2), (192, 192), 1, 14, 9),
    "archivist":  ("The Archivist", (0, 1), (320, 256), 10, 5, 10),
    "wildcards":  ("Wildcards", (0, 2), (256, 256), 10, 5, 10),
    "nexus":      ("The Nexus", (1, 2), (256, 256), 10, 10, 10),
}
PURPLE, BLACK, WHITE = "minecraft:purple_concrete", "minecraft:black_concrete", "minecraft:white_concrete"
WALL, FLOORM, TRIM = "minecraft:polished_blackstone_bricks", "minecraft:deepslate_tiles", "minecraft:white_concrete"
PANE = "minecraft:purple_stained_glass"
LAMP = "minecraft:sea_lantern"


def cell_centre(key):
    c, r = SPEC[key][1]
    return SX0 + CELL // 2 + CELL * c, SZ0 + CELL // 2 + CELL * r


def canvas_size(key):
    w, d = SPEC[key][2]
    return -(-(w + 64) // 32) * 32, -(-(d + 64) // 32) * 32


def origin(key):
    """world (x, z) of the canvas north-west corner (multiple of 16)"""
    cx, cz = cell_centre(key)
    sx, sz = canvas_size(key)
    return cx - sx // 2, cz - sz // 2


class Building:
    def __init__(self, key, seed=1):
        self.key = key
        self.title, self.cell, (self.fw, self.fd), self.above, self.below, self.bfh = SPEC[key]
        self.sx, self.sz = canvas_size(key)
        self.W = World(self.sx, 384, self.sz)
        self.rng = np.random.default_rng(seed)
        self.cx, self.cz = self.sx // 2, self.sz // 2
        self.x0, self.x1 = self.cx - self.fw // 2, self.cx + self.fw // 2 - 1            # footprint (outer faces), canvas coordinates
        self.z0, self.z1 = self.cz - self.fd // 2, self.cz + self.fd // 2 - 1
        self.T = 3
        self.ix0, self.iz0, self.ix1, self.iz1 = self.x0 + self.T, self.z0 + self.T, self.x1 - self.T, self.z1 - self.T
        self.wells = {"A": (self.ix0 + 2, self.iz1 - 14), "B": (self.ix1 - 6, self.iz1 - 14), "C": (self.ix0 + 2, self.iz0 + 3)}
        self.sites, self.doors, self.notes = {}, [], []
        self.ox, self.oz = origin(key)
        self.log = lambda m: print("  [%s] %s" % (key, m), flush=True)

    # ---- heights
    def fy(self, k):
        return GY + FH * (k - 1)

    def by(self, k):
        return GY - self.bfh * k

    def well_rects(self):
        out = []
        for n, (x, z) in self.wells.items():
            if n == "C" and self.below == 0:
                continue
            out.append((x - 2, z - 2, x + 8, z + 14))
        return out

    def free(self, x, z, w=1, d=1):
        """True when the rectangle (canvas coords) misses every stairwell"""
        for (a, b, c, e) in self.well_rects():
            if x <= c and x + w - 1 >= a and z <= e and z + d - 1 >= b:
                return False
        return True

    # ---- construction
    def terrain(self):
        W = self.W
        W.fill(0, 40, 0, self.sx - 1, G - 4, self.sz - 1, "minecraft:deepslate")
        W.fill(0, G - 3, 0, self.sx - 1, G - 1, self.sz - 1, "minecraft:stone")
        W.fill(0, G, 0, self.sx - 1, G, self.sz - 1, "minecraft:grass_block[snowy=false]")
        # paved apron and entrance road (south side)
        W.fill(self.cx - 12, G, self.z1 + 1, self.cx + 12, G, self.sz - 1, "minecraft:stone_bricks")
        W.fill(self.x0 - 6, G, self.z1 + 1, self.x1 + 6, G, self.z1 + 8, "minecraft:polished_blackstone_bricks")

    def shell(self):
        W = self.W
        keep = C.BRK
        if self.below:
            ybase = GY - self.below * self.bfh
            W.fill(self.x0 - 2, min(ybase - 6, 40), self.z0 - 2, self.x1 + 2, ybase - 1, self.z1 + 2, "minecraft:deepslate")      # solid rock + floor under the lowest level
            W.fill(self.x0, ybase - 1, self.z0, self.x1, ybase - 1, self.z1, FLOORM)
            C.BRK = WALL
            try:
                C.shell(W, self.x0, self.z0, self.x1, self.z1, self.below, self.bfh, wall=WALL, floor_b=FLOORM, roof=FLOORM, thick=self.T, y0=GY - self.below * self.bfh)
                C.stairwell(W, self.wells["C"][0], self.wells["C"][1], GY - self.below * self.bfh, self.below + 1, self.bfh, material="polished_blackstone_brick")
            finally:
                C.BRK = keep
        C.BRK = WHITE
        try:
            self.top = C.shell(W, self.x0, self.z0, self.x1, self.z1, self.above, FH, wall=WHITE, floor_b="minecraft:smooth_quartz", roof=PURPLE, thick=self.T, y0=GY)
            if self.above > 1:
                for n in ("A", "B"):
                    C.stairwell(W, self.wells[n][0], self.wells[n][1], GY, self.above, FH, material="quartz")
        finally:
            C.BRK = keep
        self.log("shell: %d floors above (top y %d), %d below" % (self.above, self.top, self.below))

    def facade(self, entrance_w=14):
        W = self.W
        for f in range(self.above):
            yb = GY + f * FH
            for (a, b, c, d) in ((self.x0, self.z0, self.x1, self.z0), (self.x0, self.z1, self.x1, self.z1), (self.x0, self.z0, self.x0, self.z1), (self.x1, self.z0, self.x1, self.z1)):
                W.fill(a, yb + FH - 2, b, c, yb + FH - 2, d, PURPLE)
            for x in range(self.x0 + 8, self.x1 - 6, 8):
                for yy in range(yb + 4, yb + 9):
                    W.fill(x, yy, self.z0, x + 3, yy, self.z0 + self.T - 1, PANE); W.fill(x, yy, self.z1 - self.T + 1, x + 3, yy, self.z1, PANE)
            for z in range(self.z0 + 8, self.z1 - 6, 8):
                for yy in range(yb + 4, yb + 9):
                    W.fill(self.x0, yy, z, self.x0 + self.T - 1, yy, z + 3, PANE); W.fill(self.x1 - self.T + 1, yy, z, self.x1, yy, z + 3, PANE)
            for x in range(self.ix0 + 8, self.ix1 - 6, 12):
                for z in range(self.iz0 + 8, self.iz1 - 6, 12):
                    if self.free(x, z, 1, 1):
                        W.set(x, yb + FH - 2, z, LAMP)
        # entrance (south): entrance_w wide, 8 high
        for y in range(GY, GY + 8):
            W.fill(self.cx - entrance_w // 2, y, self.z1 - self.T + 1, self.cx + entrance_w // 2 - 1, y, self.z1, 0)
        C.sign(W, self.cx + entrance_w // 2 + 2, GY, self.z1 + 3, [self.title.upper(), "RIFTBREK Vanguard", "main entrance", ""], rot=0)
        self.sites["entrance"] = (self.cx, GY, self.z1 + 6)
        self.sites["causeway south"] = (self.cx, GY, self.sz - 3)          # walk-audit seed: the street end of the apron
        self.sites["inside entrance"] = (self.cx, GY, self.z1 - 6)

    def floors(self, above_fns=None, below_fns=None):
        for k, fn in (above_fns or {}).items():
            fn(self, self.fy(k), k)
            self.sites["F%d" % k] = self.sites.get("F%d" % k, (self.cx + 2, self.fy(k), self.iz0 + 12))
        for k, fn in (below_fns or {}).items():
            fn(self, self.by(k), k)
            self.sites["B%d" % k] = self.sites.get("B%d" % k, (self.cx + 2, self.by(k), self.iz0 + 12))

    def transit_stubs(self, level=None, y=TRANSIT_Y, sides=("north", "south", "east", "west"), rail_dx=-4, ice_dx=4):
        """tunnel stubs from the building (at stand y `y`, default the shared network level 101) to the canvas edge midpoints: a rail lane (powered rail every 3rd block) and a
        blue-ice lane for boats, each 3 wide, 5 high, walled and roofed with blackstone.  The wall of the shell is cut open where they pass."""
        W = self.W
        for side in sides:
            for lane, off in (("rail", rail_dx), ("ice", ice_dx)):
                if side in ("north", "south"):
                    z_from, z_to = (self.z0 + self.T, 0) if side == "north" else (self.z1 - self.T, self.sz - 1)
                    for z in range(min(z_from, z_to), max(z_from, z_to) + 1):
                        self._stub_cell(self.cx + off, y, z, lane, "north_south", z)
                else:
                    x_from, x_to = (self.x0 + self.T, 0) if side == "west" else (self.x1 - self.T, self.sx - 1)
                    for x in range(min(x_from, x_to), max(x_from, x_to) + 1):
                        self._stub_cell(x, y, self.cz + off, lane, "east_west", x)
        self.sites["transit stub south"] = (self.cx + rail_dx, y, self.sz - 4)

    def _stub_cell(self, x, y, z, lane, shape, i):
        W = self.W
        ax = shape == "north_south"
        for d in (-2, -1, 0, 1, 2):
            xx, zz = (x + d, z) if ax else (x, z + d)
            for yy in range(y, y + 5):
                W.set(xx, yy, zz, 0)
            W.set(xx, y - 1, zz, "minecraft:polished_blackstone_bricks"); W.set(xx, y + 5, zz, "minecraft:polished_blackstone_bricks")
        for d in (-3, 3):
            xx, zz = (x + d, z) if ax else (x, z + d)
            for yy in range(y - 1, y + 6):
                W.set(xx, yy, zz, "minecraft:polished_blackstone_bricks")
        if lane == "rail":
            W.set(x, y - 1, z, "minecraft:redstone_block" if i % 3 == 0 else "minecraft:stone_bricks")
            W.set(x, y, z, f"minecraft:powered_rail[powered=true,shape={shape},waterlogged=false]" if i % 3 == 0 else f"minecraft:rail[shape={shape},waterlogged=false]")
        else:
            for d in (-1, 0, 1):
                xx, zz = (x + d, z) if ax else (x, z + d)
                W.set(xx, y - 1, zz, "minecraft:blue_ice")
        if i % 12 == 0:
            W.set(x, y + 4, z, LAMP) if False else W.set(x, y + 5, z, LAMP)

    def save(self, out):
        os.makedirs(out, exist_ok=True)
        path = os.path.join(out, "RIFTBREK_VG_%s.litematic" % self.key.upper())
        bits, total = self.W.save(path, self.title, "RIFTBREK Design", "RIFTBREK Vanguard - %s" % self.title, region_name=self.title)
        json.dump(dict(sites=self.sites, doors=self.doors, origin=[self.ox, self.oz], size=[self.sx, 384, self.sz], notes=self.notes), open(path.replace(".litematic", ".sites.json"), "w"))
        print("saved", path, "blocks", total, "origin", (self.ox, self.oz), flush=True)
        return path


# ---------------------------------------------------------------------------------------------- room helpers (canvas coordinates, y = standing y of the floor)
def room(W, x, y, z, w, d, h, wall_m=WHITE, door="south", lamp=True, door_w=3):
    """walled room: interior w x d x h-? (air), 1 thick walls, ceiling, optional door opening (door_w wide, 3 high) on `door` side"""
    W.fill(x - 1, y, z - 1, x + w, y + h - 1, z - 1, wall_m); W.fill(x - 1, y, z + d, x + w, y + h - 1, z + d, wall_m)
    W.fill(x - 1, y, z - 1, x - 1, y + h - 1, z + d, wall_m); W.fill(x + w, y, z - 1, x + w, y + h - 1, z + d, wall_m)
    W.fill(x, y, z, x + w - 1, y + h - 1, z + d - 1, 0)
    W.fill(x - 1, y + h, z - 1, x + w, y + h, z + d, wall_m)
    if lamp:
        for lx in range(x + 3, x + w - 1, 8):
            for lz in range(z + 3, z + d - 1, 8):
                W.set(lx, y + h - 1, lz, LAMP)
    if door == "south":
        W.fill(x + w // 2 - door_w // 2, y, z + d, x + w // 2 + door_w // 2, y + 2, z + d, 0)
    elif door == "north":
        W.fill(x + w // 2 - door_w // 2, y, z - 1, x + w // 2 + door_w // 2, y + 2, z - 1, 0)
    elif door == "east":
        W.fill(x + w, y, z + d // 2 - door_w // 2, x + w, y + 2, z + d // 2 + door_w // 2, 0)
    elif door == "west":
        W.fill(x - 1, y, z + d // 2 - door_w // 2, x - 1, y + 2, z + d // 2 + door_w // 2, 0)


def bed(W, x, y, z, facing, color="white"):
    dx, dz = {"north": (0, -1), "south": (0, 1), "east": (1, 0), "west": (-1, 0)}[facing]
    W.set(x, y, z, f"minecraft:{color}_bed[facing={facing},occupied=false,part=foot]")
    W.set(x + dx, y, z + dz, f"minecraft:{color}_bed[facing={facing},occupied=false,part=head]")


def chest(W, x, y, z, facing="south"):
    W.set(x, y, z, f"minecraft:chest[facing={facing},type=single,waterlogged=false]")


def barrel(W, x, y, z):
    W.set(x, y, z, "minecraft:barrel[facing=up,open=false]")


def lectern(W, x, y, z, facing="south"):
    W.set(x, y, z, f"minecraft:lectern[facing={facing},has_book=false,powered=false]")


def stairs(kind, facing, half="bottom"):
    return f"minecraft:{kind}_stairs[facing={facing},half={half},shape=straight,waterlogged=false]"


def sign(W, x, y, z, lines, rot=0, color="purple"):
    C.sign(W, x, y, z, lines, rot=rot, color=color)


def door_block(W, x, y, z, facing, mat="iron"):
    """a real two-block door"""
    W.set(x, y, z, f"minecraft:{mat}_door[facing={facing},half=lower,hinge=left,open=false,powered=false]")
    W.set(x, y + 1, z, f"minecraft:{mat}_door[facing={facing},half=upper,hinge=left,open=false,powered=false]")


def security_door(W, tier, x, y, z, width=6, facing="south", mat="iron", frame="minecraft:polished_blackstone_bricks"):
    """COMMAND-CONTROLLED security door (owner spec: Castle and Veil).  A wall runs along X; `width` real iron doors stand side by side at y..y+1 (z = wall plane), a lintel row at y+2... no:
    the power slot row at y+2 sits directly above the upper door halves, and a repeating command block at y+3 runs the datapack function riftbrek:door/<tier>_w<width> every tick:
    it fills the slot with a redstone block (open: a block of redstone adjacent to an iron door powers it) when an authorised player (tag, credential, clearance - checked in the datapack) is within 6 blocks,
    otherwise iron bars (closed).  tier in public / member / leader / royal / birds / unstables / abstracters / veil / archivist / wildcards; width 6 or 12 (functions exist only for those).
    Needs the riftbrek mod / datapack.  Returns the cell above the command block's front for a sign."""
    assert width in (6, 12) and tier in ("public", "member", "leader", "royal", "birds", "unstables", "abstracters", "veil", "archivist", "wildcards")
    W.fill(x - 1, y, z, x + width, y + 3, z, frame)
    for i in range(width):
        door_block(W, x + i, y, z, facing, mat)
    W.fill(x, y + 2, z, x + width - 1, y + 2, z, "minecraft:iron_bars[east=false,north=false,south=false,waterlogged=false,west=false]")
    C.cmdblock(W, x, y + 3, z, "function riftbrek:door/%s_w%d" % (tier, width))
    sign(W, x + width // 2, y, z + (2 if facing == "south" else -2), ["SECURITY DOOR", tier.upper(), "credential checked", "server-side"], rot=0 if facing == "south" else 8)
