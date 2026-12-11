"""VEIL (V.E.I.L. - Vanguard Espionage, Intelligence, and Logistics): 256 x 384 x 256 canvas, footprint 192 x 192.
F1 surface pavilion (anonymous checkpoint + HIDDEN piston-door entrance) and B1..B14 underground at 9 blocks per level (stand y = 141 - 9k, B14 = 15).
usage: PYTHONPATH=tools python3 -m riftbrek.vg_veil <outdir>        (also writes <outdir>/door_open/ : same building with the hidden door retracted, for the walk audit)
All identities in this build are anonymous sample data; access is decided server side by the datapack (riftbrek:door/*, riftbrek:kit/*)."""
import os, sys
from .nbt import Byte, Short
from . import vg_common as V
from . import build_common as C
from .vg_common import Building, security_door

SOL = "minecraft:polished_blackstone_bricks"
TRIM = "minecraft:purple_concrete"
LAN = "minecraft:sea_lantern"
LOBBY = (35, 35, 43, 47)          # stairwell C lobby rectangle (x0, z0, x1, z1) kept free on every level
SC = {}                           # named coordinates for the tests / docs


def stand(k):
    return V.GY - 9 * k


def carve(W, x0, z0, x1, z1, y, h):
    W.fill(x0, y, z0, x1, y + h - 1, z1, 0)


def lights(W, x0, z0, x1, z1, ytop, step=6):
    for x in range(x0 + 2, x1, step):
        for z in range(z0 + 2, z1, step):
            if W.a[ytop, z, x] == 0 or True:
                W.set(x, ytop, z, LAN)


def room(W, x0, z0, x1, z1, y, h=6, door_x=None, door_z=None, step=6):
    carve(W, x0, z0, x1, z1, y, h)
    lights(W, x0, z0, x1, z1, y + h - 1, step)
    # purple floor band for orientation
    W.fill(x0, y - 1, z0, x1, y - 1, z0, TRIM); W.fill(x0, y - 1, z1, x1, y - 1, z1, TRIM)


def open_wall_z(W, x, z, y, w=3, h=3):
    W.fill(x, y, z, x + w - 1, y + h - 1, z, 0)


def wsign(W, x, y, z, lines, wall, color="purple"):
    C.sign(W, x, y, z, lines, wall=wall, color=color)


def hopper(W, x, y, z, facing, items=None, enabled=True):
    W.set(x, y, z, "minecraft:hopper[enabled=%s,facing=%s]" % ("true" if enabled else "false", facing))
    W.tile(x, y, z, {"id": "minecraft:hopper", "TransferCooldown": 0,
                     "Items": [{"Slot": Byte(i), "id": nm, "count": c} for i, (nm, c) in enumerate(items or [])]})


def dust(W, cells):
    """cells {(x,y,z): power}: connection shapes + the settled power values"""
    C.fix_dust(W, list(cells))
    for (x, y, z), p in cells.items():
        nm, pr = W.palette[W.a[y, z, x]]
        W.set(x, y, z, "minecraft:redstone_wire[east=%s,north=%s,power=%d,south=%s,west=%s]" % (pr["east"], pr["north"], p, pr["south"], pr["west"]))


def book(title, text):
    return {"id": "minecraft:written_book", "count": 1, "components": {"minecraft:written_book_content": {
        "title": {"raw": title}, "author": "Anonymous", "pages": [{"raw": text}]}}}


def lectern_book(W, x, y, z, facing, title, text):
    W.set(x, y, z, "minecraft:lectern[facing=%s,has_book=true,powered=false]" % facing)
    W.tile(x, y, z, {"id": "minecraft:lectern", "Book": book(title, text), "Page": 0})


# ------------------------------------------------------------------------------------------------------------ level skeleton
def skeleton(b, k):
    """solid level, free stairwell lobby, approach corridor, antechamber, GATE (veil-tier command door, plane z=41) and the inner hall H (z 42..47)"""
    W = b.W; y = stand(k)
    x0, z0, x1, z1 = LOBBY
    sub = W.a[y:y + 8, z0:z1 + 1, x0:x1 + 1].copy()
    W.fill(b.ix0, y, b.iz0, b.ix1, y + 7, b.iz1, SOL)
    W.a[y:y + 8, z0:z1 + 1, x0:x1 + 1] = sub
    carve(W, 44, 36, 49, 38, y, 4)
    room(W, 50, 36, 64, 40, y, 5, step=5)
    hx1 = 216 if k == 14 else 200
    room(W, 48, 42, hx1, 47, y, 5, step=6)
    # gate: command-controlled iron doors, tier veil, 6 wide.  Approach side = north (sign at z 39)
    security_door(W, "veil", 58, y, 41, 6, "north")
    # exit button on the inner side: powers the frame block next to the first door leaf -> opens without any permission
    W.set(57, y + 1, 42, "minecraft:stone_button[face=wall,facing=south,powered=false]")
    wsign(W, 56, y + 1, 42, ["EXIT BUTTON", "opens door 1", "no permission", "needed"], "south")
    wsign(W, 63, y + 2, 36, ["B%d" % k, NAMES[k], "", ""], "south")
    b.sites["B%d" % k] = (60, y, 38)
    b.sites["B%d hall" % k] = (60, y, 44)
    b.doors.append((60, y, 40))
    # stair lobby sign
    wsign(W, 36, y + 2, 36, ["B%d" % k, NAMES[k][:15], "stairs C", ""], "south")


NAMES = {1: "Identity check", 2: "Invisibility", 3: "Meeting chamber", 4: "Member quarters", 5: "Accommodation 2", 6: "Director office", 7: "Potion brewery",
         8: "Kit distribution", 9: "Auto storage", 10: "Archive", 11: "Credential recs", 12: "Rail terminal", 13: "Ice-boat terminal", 14: "Backup / exits"}


def door_to(W, x, y, w=3):
    """opening in the H south wall (z 48) from the inner hall into a room"""
    open_wall_z(W, x, 48, y, w, 3)


def lit_sign(W, x, y, z, lines, wall):
    wsign(W, x, y, z, lines, wall)


# ------------------------------------------------------------------------------------------------------------ F1: pavilion + hidden piston door
def hidden_door(b, y, open_state=False):
    """flush 1 x 2 sticky-piston door in the wall plane x=46 (vestibule wall), passage along x.  Closed = pistons extended (powered by a redstone torch), the hidden
    lever (outer, in a gap of the bookshelf row) or the plain inner lever powers block A, which switches the torch off -> pistons retract -> open.
    zd = 37 is the door row, pistons at z 39, heads z 38, torch (46,y,40) on block A (46,y,41), block C (46,y+1,40) carries the torch power to the upper piston."""
    W = b.W
    BS = "minecraft:bookshelf"
    zd = 37
    ext = not open_state
    W.fill(46, y, 35, 46, y + 11, 48, SOL)                                # wall plane
    W.fill(35, y, 48, 46, y + 11, 48, SOL)
    for dy in (0, 1):
        if ext:
            W.set(46, y + dy, zd, BS)                                     # door leaf (pushed into the doorway)
            W.set(46, y + dy, zd + 1, "minecraft:piston_head[facing=north,short=false,type=sticky]")
            W.set(46, y + dy, zd + 2, "minecraft:sticky_piston[extended=true,facing=north]")
        else:
            W.set(46, y + dy, zd, 0)
            W.set(46, y + dy, zd + 1, BS)
            W.set(46, y + dy, zd + 2, "minecraft:sticky_piston[extended=false,facing=north]")
    W.set(46, y, zd + 3, "minecraft:redstone_wall_torch[facing=north,lit=%s]" % ("true" if ext else "false"))
    W.set(46, y + 1, zd + 3, SOL)                                         # C
    W.set(46, y, zd + 4, SOL)                                             # A
    on = "true" if open_state else "false"
    W.set(47, y, zd + 4, "minecraft:lever[face=wall,facing=east,powered=%s]" % on)      # outer lever (camouflaged gap in the shelf row)
    W.set(45, y, zd + 4, "minecraft:lever[face=wall,facing=west,powered=%s]" % on)      # inner lever
    # pavilion side shelf row (hides the piston bodies), x = 47
    for z in range(35, 46):
        if z == zd:
            continue
        for dy in range(3):
            if z == zd + 4 and dy == 0:
                continue
            W.set(47, y + dy, z, BS)
    # inner cladding (secret side)
    for z in range(zd + 1, zd + 6):
        for dy in (0, 1):
            if z == zd + 4 and dy == 0:
                continue
            W.set(45, y + dy, z, BS)
    # alcove cells 47 / zd stay open: 3 high; passage cells x 44..45 at z=37 are air
    W.fill(44, y, zd, 45, y + 2, zd, 0)
    W.fill(47, y, zd, 47, y + 2, zd, 0)
    b.sites["hidden entrance"] = (48, y, zd)
    b.sites["hidden entrance alcove"] = (47, y, zd)
    b.sites["vestibule"] = (44, y, zd)
    SC["door_cells"] = [(46, y, zd), (46, y + 1, zd)]
    SC["lever_outer"] = (47, y, zd + 4); SC["lever_inner"] = (45, y, zd + 4)
    SC["pistons"] = [(46, y, zd + 2), (46, y + 1, zd + 2)]


def floor1(b, y, k):
    W = b.W
    open_state = getattr(b, "door_open", False)
    # vestibule lighting + stair top walls already by the framework; seal and light it
    for z in (40, 44):
        W.set(46, y + 6, z, LAN)
    for x in (38, 41):
        W.set(x, y + 9, 36, LAN)
    W.fill(36, y + 9, 36, 44, y + 9, 36, 0) if False else None
    for z in range(36, 47, 5):
        W.set(35, y + 6, z, LAN)
    hidden_door(b, y, open_state)
    # NW wing (restricted pavilion wing) : east wall x=110, south wall z=110 with the veil-tier command door
    W.fill(110, y, 35, 110, y + 11, 110, SOL)
    W.fill(35, y, 110, 110, y + 11, 110, SOL)
    security_door(W, "veil", 62, y, 110, 6, "south")
    wsign(W, 60, y + 2, 111, ["V.E.I.L. checkpoint", "anonymous identity", "book required", ""], "south")
    # wing furniture: reading room + desk with an anonymous sample book (decoy and information)
    for x in (60, 70, 80, 90, 100):
        for z in (60, 80, 100):
            W.fill(x, y, z, x, y + 9, z, "minecraft:purple_concrete")
            W.set(x, y + 10, z, LAN)
    lectern_book(W, 75, y, 102, "south", "Visitor notice (anonymous)", "V.E.I.L. pavilion. Identity books are anonymous. Doors check the server registry, never books.")
    W.fill(72, y, 104, 78, y, 104, "minecraft:black_concrete")
    for x in range(70, 81, 2):
        W.set(x, y, 106, "minecraft:quartz_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]")
    wsign(W, 75, y + 2, 111, ["ANONYMOUS", "CHECKPOINT", "show your book", "at the gate"], "north")
    # reading shelves along the east wing wall (bookshelf alcove style) with a sign
    for z in range(50, 100, 4):
        W.fill(109, y, z, 109, y + 2, z + 2, "minecraft:bookshelf")
    # wing lights
    for x in range(40, 110, 10):
        for z in range(40, 110, 10):
            if W.a[y + 11, z, x] == 0:
                W.set(x, y + 11, z, LAN)
    for x in range(40, 110, 10):
        for z in range(40, 110, 10):
            W.set(x, y + 10, z, 0) if W.a[y + 10, z, x] == LAN else None
    # public side: a few columns + benches + signs near the main entrance
    for x in (100, 156):
        for z in (150, 180):
            W.fill(x, y, z, x, y + 9, z, "minecraft:quartz_pillar[axis=y]")
    for x in range(110, 147, 6):
        W.set(x, y, 205, "minecraft:quartz_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]")
    wsign(W, 128, y + 1, 200, ["V.E.I.L. pavilion", "public hall", "restricted wing:", "north-west"], "south") if False else None
    C.sign(W, 120, y, 196, ["V.E.I.L. PAVILION", "public hall", "restricted wing NW", "anonymous checkpoint"], rot=0)
    # SE closet: emergency exit (one-way iron door, button inside only)
    W.fill(212, y, 214, 217, y + 4, 219, SOL)
    W.fill(213, y, 215, 216, y + 3, 218, 0)
    W.set(214, y + 3, 216, LAN)
    W.set(212, y, 216, 0); W.set(212, y + 1, 216, 0)
    V.door_block(W, 212, y, 216, "west", "iron")
    W.set(213, y + 1, 215, "minecraft:stone_button[face=wall,facing=east,powered=false]")
    wsign(W, 213, y + 1, 217, ["EMERGENCY EXIT", "ladder to B14", "door: button", "inside only"], "east")
    b.sites["F1"] = (128, y, 200)
    b.sites["F1 wing"] = (70, y, 90)
    b.sites["emergency closet"] = (214, y, 217)
    b.doors.append((128, y, 214)); b.doors.append((60, y, 108))


# ------------------------------------------------------------------------------------------------------------ levels
def l1(b, y, k):
    W = b.W; skeleton(b, k)
    # antechamber: six anonymous book lecterns (sample books)
    for i, x in enumerate(range(52, 63, 2)):
        W.set(x, y, 36, SOL)
        lectern_book(W, x, y + 1, 36, "south", "Anonymous ID (sample %d)" % (i + 1), "Operative code: RB-VL-0000. Identity: CLASSIFIED. This sample book is NOT access; doors check server tags and scores.")
    wsign(W, 57, y + 2, 40, ["IDENTITY CHECK", "present your book", "then step to the", "gate"], "north") if False else None
    # S1 verification hall: 6 booths
    room(W, 50, 49, 90, 90, y, 6); door_to(W, 68, y)
    for i in range(6):
        x = 54 + i * 6
        W.fill(x - 1, y, 56, x - 1, y + 2, 62, SOL)
        W.set(x + 1, y, 60, SOL)
        lectern_book(W, x + 1, y + 1, 60, "north", "Booth %d" % (i + 1), "Anonymous booth. No names are written here.")
        W.set(x, y, 61, "minecraft:quartz_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]")
        W.set(x + 1, y, 56, SOL)
    wsign(W, 70, y + 2, 49, ["VERIFICATION HALL", "booths 1-6", "", ""], "south")
    # S2 book issue desk: button -> command block -> existing datapack function
    room(W, 94, 49, 134, 80, y, 6); door_to(W, 112, y)
    W.fill(110, y, 60, 116, y, 60, "minecraft:black_concrete")
    W.set(113, y + 1, 60, SOL)
    W.set(113, y + 2, 60, "minecraft:stone_button[face=floor,facing=north,powered=false]")
    C.cmdblock(W, 113, y - 1, 60, "execute as @p[distance=..3] run function riftbrek:book/issue", kind="impulse")
    C.sign(W, 113, y, 63, ["ISSUE ANONYMOUS ID", "press the button", "registered players", "get a book"], rot=0)
    b.sites["B1 verification hall"] = (70, y, 52)
    b.sites["B1 book desk"] = (113, y, 62)


def l2(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 50, 49, 90, 90, y, 6); door_to(W, 68, y)
    for i in range(6):
        x = 54 + i * 6
        W.fill(x - 1, y, 60, x + 1, y, 62, "minecraft:purple_concrete")
        W.fill(x, y, 61, x, y, 61, "minecraft:amethyst_block")
        C.cmdblock(W, x, y - 1, 61, "execute as @a[distance=..2.5,tag=rb_veil,tag=!rb_revoked,scores={rb_cred=1..}] run effect give @s minecraft:invisibility 60 0 true")
        C.cmdblock(W, x + 1, y - 1, 61, 'execute as @a[distance=..3] if items entity @s armor.* * run title @s actionbar {"text":"Armor stays visible - leave it in a locker","color":"red"}')
        C.cmdblock(W, x - 1, y - 1, 61, 'execute as @a[distance=..3] if items entity @s weapon.mainhand * run title @s actionbar {"text":"Held items stay visible","color":"red"}')
        C.sign(W, x, y, 64, ["INVISIBILITY PAD", "pad %d" % (i + 1), "Veil credential", "checked server-side"], rot=0)
        SC.setdefault("invis_pads", []).append((x, y, 61))
    C.sign(W, 70, y, 52, ["NOTE: invisibility", "does NOT hide worn", "armor or held items", "use the lockers"], rot=0)
    wsign(W, 70, y + 2, 49, ["INVISIBILITY", "STATIONS", "", ""], "south")
    # S2 locker bay: 16 chests (armor / held items). no armor stands anywhere
    room(W, 94, 49, 134, 70, y, 6); door_to(W, 112, y)
    for i, x in enumerate(range(98, 131, 2)):
        V.chest(W, x, y, 51, "south")
        wsign(W, x, y + 1, 50, ["locker", "%d" % (i + 1), "", ""], "south") if False else None
    C.sign(W, 112, y, 54, ["LOCKER BAY", "armor + held items", "stay here", ""], rot=0)
    b.sites["B2 pads"] = (70, y, 66)
    b.sites["B2 lockers"] = (112, y, 56)


def l3(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 94, 49, 150, 105, y, 7, step=7); door_to(W, 120, y)
    cx, cz = 122, 78
    for dx in range(-6, 7):
        for dz in range(-6, 7):
            if dx * dx + dz * dz <= 20:
                W.set(cx + dx, y, cz + dz, "minecraft:black_concrete" if dx * dx + dz * dz > 6 else "minecraft:purple_concrete")
    W.set(cx, y + 1, cz, "minecraft:end_rod[facing=up]")
    for dx in range(-9, 10):
        for dz in range(-9, 10):
            d2 = dx * dx + dz * dz
            if 45 <= d2 <= 70 and (dx + dz) % 2 == 0:
                fx = "south" if dz < 0 else "north"
                if abs(dx) > abs(dz):
                    fx = "east" if dx < 0 else "west"
                W.set(cx + dx, y, cz + dz, "minecraft:quartz_stairs[facing=%s,half=bottom,shape=straight,waterlogged=false]" % fx)
    C.sign(W, cx, y, 99, ["ANONYMOUS", "MEETING CHAMBER", "no name tags", "invisible duty"], rot=0)
    # REDSTONE LIGHTING: floor lamp strips (lamps in the floor layer, dust on top powers them), lever on the wall, switch for the hall
    ly = y - 1
    cells = {}
    for zz in (56, 100):
        for x in range(100, 145):
            if (x - 100) % 12 == 11:      # repeater every 12th cell restores the signal (dust decays after 15)
                W.set(x, ly, zz, "minecraft:amethyst_block")
                W.set(x, y, zz, "minecraft:repeater[delay=1,facing=west,locked=false,powered=false]")
                continue
            W.set(x, ly, zz, "minecraft:redstone_lamp[lit=false]")
            cells[(x, y, zz)] = 0
    dust(W, cells)
    for zz in (56, 100):
        W.set(98, y, zz, SOL)
        W.set(99, y, zz, "minecraft:lever[face=wall,facing=east,powered=false]")
    SC["light_levers"] = [(99, y, 56), (99, y, 100)]
    SC["light_lamps"] = [(100, ly, 56), (122, ly, 56), (144, ly, 56), (122, ly, 100)]
    C.sign(W, 98, y, 58, ["HALL LIGHTING", "lever on the", "strip end", ""], rot=0)
    # robing room
    room(W, 154, 49, 190, 80, y, 6); door_to(W, 170, y)
    for x in range(158, 188, 3):
        V.chest(W, x, y, 51, "south")
    b.sites["B3 chamber"] = (122, y, 90)
    b.sites["B3 lever"] = (100, y, 58)


def cellblock(b, y, xa, n, za=50, nm="B4"):
    W = b.W
    xb = xa + 4 + 6 * n
    carve(W, xa, 48, xa + 2, za + 8, y, 4)
    carve(W, xa, za + 6, xb, za + 8, y, 4)
    for x in range(xa + 2, xb, 6):
        W.set(x, y + 3, za + 7, LAN)
    W.set(xa + 1, y + 3, 49, LAN)
    for i in range(n):
        xc = xa + 5 + 6 * i
        for row in (0, 1):
            z0 = za if row == 0 else za + 10
            carve(W, xc, z0, xc + 4, z0 + 4, y, 4)
            W.set(xc + 2, y + 3, z0 + 2, LAN)
            dz = za + 5 if row == 0 else za + 9
            W.fill(xc, y, dz, xc + 4, y + 3, dz, SOL)
            W.fill(xc + 2, y, dz, xc + 2, y + 1, dz, 0)
            if row == 0:
                V.door_block(W, xc + 2, y, dz, "south", "oak")
                V.bed(W, xc + 1, y, z0 + 3, "north", "purple")
                V.chest(W, xc + 4, y, z0 + 1, "west") if False else V.chest(W, xc + 4, y, z0 + 4, "west")
            else:
                V.door_block(W, xc + 2, y, dz, "north", "oak")
                V.bed(W, xc + 1, y, z0 + 1, "south", "black")
                V.chest(W, xc + 4, y, z0, "west")
            W.set(xc, y + 1, z0 + (0 if row == 1 else 4), "minecraft:lantern[hanging=false]") if False else None
    for i in range(0, n, 2):
        C.sign(W, xa + 5 + 6 * i, y, za + 7, ["%s quarters" % nm, "anonymous", "no names", ""], rot=0)
    b.sites["%s cells" % nm] = (xa + 1, y, za + 7)
    b.doors.append((xa + 7, y, za + 6)); b.doors.append((xa + 7, y, za + 8))
    b.sites["%s cell 1" % nm] = (xa + 7, y, za + 2)
    b.sites["%s cell 2" % nm] = (xa + 7, y, za + 12)
    return xb


def l4(b, y, k):
    skeleton(b, k)
    cellblock(b, y, 50, 6, 50, "B4")
    cellblock(b, y, 100, 6, 50, "B4")
    # keep the 12 + 12 sleeping cells; (S1+S2)


def l5(b, y, k):
    W = b.W; skeleton(b, k)
    cellblock(b, y, 50, 8, 50, "B5")
    cellblock(b, y, 50, 8, 80, "B5b") if False else None
    room(W, 120, 49, 160, 80, y, 6); door_to(W, 120, y)
    for x in range(124, 157, 6):
        V.bed(W, x, y, 60, "south", "purple"); V.bed(W, x + 2, y, 60, "south", "black")
    W.fill(124, y, 70, 156, y, 72, "minecraft:purple_carpet")
    C.sign(W, 140, y, 52, ["ADDITIONAL", "ACCOMMODATION", "dormitory", ""], rot=0)
    b.sites["B5 dorm"] = (140, y, 56)


def l6(b, y, k):
    W = b.W; skeleton(b, k)
    # leader-tier command door at the office entrance (wall plane z=48)
    W.fill(65, y, 48, 72, y + 3, 48, SOL)
    room(W, 56, 49, 110, 100, y, 7, step=7)
    security_door(W, "leader", 66, y, 48, 6, "north")
    W.fill(66, y + 4, 48, 71, y + 4, 48, SOL)
    # the facade of H wall at x 66..71 z=48 is the door plane; clear door passages inside
    # desk, shelves, private bed
    W.fill(78, y, 78, 90, y, 78, "minecraft:black_concrete"); W.fill(78, y + 1, 78, 90, y + 1, 78, "minecraft:dark_oak_slab[type=bottom]") if False else None
    V.chest(W, 80, y + 1, 78, "south"); V.chest(W, 82, y + 1, 78, "south")
    lectern_book(W, 86, y + 1, 78, "south", "Director's desk (sample)", "Anonymous director. Identity records are held server side by leaders only.")
    W.set(84, y, 82, "minecraft:quartz_stairs[facing=north,half=bottom,shape=straight,waterlogged=false]")
    for x in range(58, 108, 2):
        W.fill(x, y, 99, x, y + 3, 99, "minecraft:bookshelf")
    V.bed(W, 100, y, 54, "south", "purple")
    W.fill(60, y, 52, 70, y, 52, "minecraft:purple_carpet")
    C.sign(W, 80, y, 52, ["DIRECTOR'S", "PRIVATE OFFICE", "leader tier door", "(server side)"], rot=0)
    b.sites["B6 office"] = (80, y, 62)
    SC["b6_door"] = (66, y, 48)


def l7(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 94, 49, 150, 90, y, 7, step=7); door_to(W, 120, y)
    # counter with 8 brewing stands, hopper+chest ingredient feeds, side hoppers for bottles/fuel are left to the player (not built)
    bx = 100
    W.fill(bx - 1, y, 60, bx + 16, y, 60, SOL)
    for i in range(8):
        x = bx + 2 * i
        W.set(x, y + 1, 60, "minecraft:brewing_stand[has_bottle_0=false,has_bottle_1=false,has_bottle_2=false]")
        W.tile(x, y + 1, 60, {"id": "minecraft:brewing_stand", "Items": [], "BrewTime": Short(0), "Fuel": Byte(0)})
        hopper(W, x, y + 2, 60, "down")
        V.chest(W, x, y + 3, 60, "south")
    SC["brew_stand"] = (bx, y + 1, 60); SC["brew_hopper"] = (bx, y + 2, 60); SC["brew_chest"] = (bx, y + 3, 60)
    # sealed water: 4 cauldrons (water source) in a stone alcove, covered by trapdoors
    for i in range(4):
        x = 120 + 2 * i
        W.fill(x - 1, y, 80, x + 1, y + 1, 82, SOL)
        W.set(x, y + 1, 81, "minecraft:water_cauldron[level=3]")
        W.set(x, y + 1, 80, 0) if False else None
    for i in range(2):
        V.chest(W, 104 + 4 * i, y, 85, "north")
    C.sign(W, 112, y, 56, ["POTION BREWERY", "brewing stands: built", "hopper feed: see doc", "fuel chests empty"], rot=0)
    C.sign(W, 128, y, 84, ["WATER CAULDRONS", "sealed, level 3", "fill bottles here", ""], rot=0)
    b.sites["B7 brewery"] = (112, y, 58)


def l8(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 94, 49, 150, 85, y, 6); door_to(W, 120, y)
    for i in range(4):
        x = 100 + i * 12
        W.fill(x - 1, y, 60, x + 1, y, 62, "minecraft:purple_concrete")
        W.set(x, y, 61, "minecraft:gold_block")
        C.cmdblock(W, x, y - 1, 61, "function riftbrek:kit/pad_veil")
        C.sign(W, x, y, 64, ["KIT PAD %d" % (i + 1), "stand on gold", "credential checked", "10 min cooldown"], rot=0)
        SC.setdefault("kit_pads", []).append((x, y, 61))
    C.sign(W, 120, y, 52, ["AUTOMATIC KIT", "DISTRIBUTION", "datapack function", "kit/pad_veil"], rot=0)
    b.sites["B8 kit pads"] = (112, y, 66)


def sorter(b, y):
    """own standard hopper item filter (inspired by the generic 'comparator + torch locked filter hopper' technique, not a copy of any creator's design).
    per module (origin mx, oz): line hopper row y+2; filter hopper F (mx,y+1,oz) primed with 18 target items + 4 unstackable fillers (comparator reads 12 -> 13 when a 19th arrives);
    comparator (mx+1) in compare mode with side reference 13 -> block X (mx+2) -> wall torch inverter (mx+2, oz-1) -> dust -> points into F (locks it);
    surplus above 18 unlocks F, which pushes it down into the output chest.  Items matching no module run to the overflow chest at the line end."""
    W = b.W
    ox, oz = 100, 62
    mods = ["minecraft:oak_log", "minecraft:cobblestone", "minecraft:iron_ingot", "minecraft:redstone"]
    junk = ["minecraft:wooden_pickaxe", "minecraft:wooden_axe", "minecraft:wooden_shovel", "minecraft:wooden_hoe"]
    n = len(mods)
    # input
    W.set(ox - 1, y + 3, oz, "minecraft:air")
    V.chest(W, ox - 1, y + 3, oz, "south")
    hopper(W, ox - 1, y + 2, oz, "east")
    W.set(ox - 1, y + 2, oz - 1, SOL)
    W.set(ox - 1, y + 2, oz - 2, "minecraft:lever[face=wall,facing=north,powered=false]")
    W.set(ox - 1, y + 1, oz, SOL); W.set(ox - 1, y, oz, SOL)
    SC["sorter_input"] = (ox - 1, y + 3, oz); SC["sorter_shutdown"] = (ox - 1, y + 2, oz - 2)
    for m, item in enumerate(mods):
        mx = ox + 4 * m
        # F: filter hopper, never locked, faces an empty cell (no output); O below it pulls the surplus and is locked by the torch/dust circuit
        hopper(W, mx, y + 1, oz, "north", items=[(item, 18)] + [(j, 1) for j in junk])
        hopper(W, mx, y, oz, "south", enabled=False)
        W.set(mx, y, oz + 1, "minecraft:chest[facing=west,type=single,waterlogged=false]")
        W.set(mx + 1, y + 1, oz, "minecraft:comparator[facing=west,mode=compare,powered=false]")
        W.set(mx + 2, y + 1, oz, SOL)
        W.set(mx + 2, y + 1, oz - 1, "minecraft:redstone_wall_torch[facing=north,lit=true]")
        W.set(mx + 2, y, oz - 2, SOL); W.set(mx + 1, y, oz - 2, SOL)
        for dz in (1, 2, 3):
            W.set(mx + 1, y, oz + dz, SOL)
        W.set(mx + 1, y + 1, oz + 4, "minecraft:redstone_block")
        def wire(x_, y_, z_, p, **c):
            d = {"east": "none", "north": "none", "south": "none", "west": "none"}; d.update(c)
            W.set(x_, y_, z_, "minecraft:redstone_wire[east=%s,north=%s,power=%d,south=%s,west=%s]" % (d["east"], d["north"], p, d["south"], d["west"]))
        wire(mx + 2, y + 1, oz - 2, 15, east="side", west="side")
        wire(mx + 1, y + 1, oz - 2, 14, east="side", west="side")
        wire(mx, y, oz - 2, 13, east="up", south="side")
        wire(mx, y, oz - 1, 12, north="side", south="side")
        wire(mx + 1, y + 1, oz + 3, 15, north="side", south="side")
        wire(mx + 1, y + 1, oz + 2, 14, north="side", south="side")
        wire(mx + 1, y + 1, oz + 1, 13, north="side", south="side")
        for dx in range(4):
            hopper(W, mx + dx, y + 2, oz, "east")
        SC.setdefault("sorter_out", []).append((mx, y, oz + 1))
        SC.setdefault("sorter_filter", []).append((mx, y + 1, oz, item))
    ex = ox + 4 * n
    hopper(W, ex, y + 2, oz, "down")
    V.chest(W, ex, y + 1, oz, "south"); W.set(ex, y, oz, SOL)
    SC["sorter_overflow"] = (ex, y + 1, oz)
    for z in (oz - 1, oz - 2):
        pass


def l9(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 94, 49, 170, 100, y, 7, step=7); door_to(W, 120, y)
    sorter(b, y)
    # bulk storage wall (barrels) behind the sorter
    for x in range(98, 168, 2):
        for dy in range(3):
            W.set(x, y + dy, 96, "minecraft:barrel[facing=north,open=false]")
    C.sign(W, 118, y, 90, ["AUTOMATIC STORAGE", "4-item hopper sorter", "+ overflow chest", "lever = shutdown"], rot=0)
    C.sign(W, 98, y, 66, ["SORTER INPUT", "chest above hopper", "oak/cobble/iron/", "redstone"], rot=0)
    b.sites["B9 sorter aisle"] = (99, y, 66)
    b.sites["B9 storage"] = (120, y, 92)


def l10(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 50, 49, 130, 100, y, 6, step=7); door_to(W, 80, y)
    for x in range(54, 127, 6):
        W.fill(x, y, 54, x, y + 3, 94, "minecraft:bookshelf")
    for x in range(57, 127, 6):
        pass
    for x in range(54, 127, 6):
        W.set(x + 1, y + 3, 74, LAN)
    for x in range(51, 129, 6):
        V.chest(W, x + 3, y, 53, "south") if False else None
    C.sign(W, 70, y, 51, ["CLASSIFIED ARCHIVE", "shelf aisles", "anonymous records", ""], rot=0)
    lectern_book(W, 64, y, 51, "south", "Archive index (sample)", "Sample classified archive index. Anonymous. No real identities.")
    b.sites["B10 archive"] = (70, y, 52)


def l11(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 120, 49, 175, 90, y, 6);
    W.fill(119, y, 48, 126, y + 3, 48, SOL)
    security_door(W, "leader", 120, y, 48, 6, "north")
    W.fill(120, y + 4, 48, 125, y + 4, 48, SOL)
    for x in range(124, 172, 4):
        W.fill(x, y, 60, x, y + 2, 80, "minecraft:chiseled_bookshelf[facing=east,slot_0_occupied=false,slot_1_occupied=false,slot_2_occupied=false,slot_3_occupied=false,slot_4_occupied=false,slot_5_occupied=false]") if False else W.fill(x, y, 60, x, y + 2, 80, "minecraft:bookshelf")
    lectern_book(W, 140, y, 54, "south", "Credential records (sample)", "SAMPLE ONLY. No real identity data exists in this build. Real records live server side, readable by leaders.")
    C.sign(W, 128, y, 52, ["RESTRICTED", "CREDENTIAL RECORDS", "leader tier door", "anonymous samples"], rot=0)
    b.sites["B11 records"] = (130, y, 55)
    SC["b11_door"] = (120, y, 48)


def b12(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 100, 49, 150, 144, y, 7, step=7); door_to(W, 112, y, 5)
    # platform + rail lane x=124 (z 68..151) then 1:1 ascending ramp to the shared network y=101
    W.fill(116, y - 1, 66, 121, y - 1, 140, "minecraft:quartz_block")
    W.fill(127, y - 1, 66, 132, y - 1, 140, "minecraft:quartz_block")
    for z in range(68, 152):
        flat = (z - 68) % 3 == 0
        if flat and z > 68:
            W.set(124, y - 1, z, "minecraft:redstone_block"); W.set(124, y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]")
        elif z == 68:
            W.set(124, y, z, "minecraft:powered_rail[powered=false,shape=north_south,waterlogged=false]")
        else:
            W.set(124, y, z, "minecraft:rail[shape=north_south,waterlogged=false]")
    W.set(124, y, 67, "minecraft:polished_blackstone"); W.set(124, y + 1, 67, "minecraft:polished_blackstone")
    W.set(123, y, 68, SOL)
    W.set(122, y, 68, "minecraft:stone_button[face=wall,facing=west,powered=false]")
    C.sign(W, 120, y, 66, ["PRIVATE RAILWAY", "press button:", "cart leaves south", "ramp to y=101"], rot=0)
    SC["rail_station"] = (124, y, 68); SC["rail_button"] = (122, y, 68)
    # waiting benches + departures sign
    for z in range(80, 130, 10):
        W.set(118, y, z, "minecraft:quartz_stairs[facing=east,half=bottom,shape=straight,waterlogged=false]")
    b.sites["B12 terminal"] = (118, y, 70)
    b.sites["B12 platform"] = (129, y, 100)
    b.sites["ramp base"] = (128, y, 152)


def b13(b, y, k):
    W = b.W; skeleton(b, k)
    room(W, 100, 49, 150, 142, y, 7, step=7); door_to(W, 112, y, 5)
    for z in range(72, 143):
        for x in (131, 132, 133):
            W.set(x, y - 1, z, "minecraft:blue_ice")
    W.fill(131, y, 70, 133, y + 1, 70, SOL)
    W.fill(124, y - 1, 70, 128, y - 1, 140, "minecraft:quartz_block")
    for z in range(76, 130, 12):
        V.chest(W, 128, y, z, "east")
    C.sign(W, 128, y, 74, ["ICE-BOAT TERMINAL", "blue ice lane x132", "dead end: no boat", "lift to y=101 (gap)"], rot=0)
    # royal connection: royal-tier door in the H north wall, tunnel to the canvas north edge at this level
    W.fill(88, y, 41, 95, y + 3, 41, SOL)
    security_door(W, "royal", 89, y, 41, 6, "south")
    W.fill(89, y + 4, 41, 94, y + 4, 41, SOL)
    for z in range(0, 41):
        carve(W, 89, z, 94, z, y, 4)
        for x in range(88, 96):
            W.set(x, y + 4, z, SOL)
            W.set(x, y - 1, z, SOL)
        for yy in range(y - 1, y + 5):
            W.set(88, yy, z, SOL); W.set(95, yy, z, SOL)
        if z % 8 == 0:
            W.set(91, y + 3, z, LAN)
    C.sign(W, 91, y, 44, ["ROYAL CONNECTION", "royal tier door", "tunnel to north", "edge (lead links)"], rot=0)
    b.sites["B13 terminal"] = (126, y, 80)
    b.sites["B13 royal tunnel"] = (91, y, 20)
    b.sites["B13 stair start"] = (132, y, 143)


def b14(b, y, k):
    W = b.W; skeleton(b, k)
    # emergency corridor x 214..216 from H down to the ladder
    carve(W, 214, 48, 216, 217, y, 4)
    for z in range(52, 217, 6):
        W.set(215, y + 3, z, LAN)
    # backup facilities: generator room (redstone block bank), backup storage, emergency lighting
    room(W, 60, 49, 120, 100, y, 6); door_to(W, 80, y)
    for x in range(64, 116, 2):
        V.chest(W, x, y, 99, "north") if x % 4 == 0 else V.barrel(W, x, y, 99)
    C.sign(W, 90, y, 52, ["BACKUP FACILITIES", "backup storage +", "emergency lighting", "exit: east corridor"], rot=0)
    # emergency lighting: lamps always on (redstone block under them), no switch
    for x in range(64, 118, 8):
        W.set(x, y - 1, 60, "minecraft:redstone_block"); W.set(x, y, 60, "minecraft:redstone_lamp[lit=true]")
    C.sign(W, 215, y, 210, ["EMERGENCY EXIT", "ladder to surface", "no permission", "needed"], rot=0)
    b.sites["B14 backup"] = (90, y, 56)
    b.sites["B14 exit ladder base"] = (215, y, 217)


def lift(b):
    W = b.W; y = stand(12)
    # carve connector from hall to ramp (z 145..151) 5 wide
    carve(W, 122, 145, 126, 151, y, 5)
    for z in range(145, 152):
        if (z - 68) % 3 == 0:
            W.set(124, y - 1, z, "minecraft:redstone_block"); W.set(124, y, z, "minecraft:powered_rail[powered=true,shape=north_south,waterlogged=false]")
        else:
            W.set(124, y, z, "minecraft:rail[shape=north_south,waterlogged=false]")
    W.fill(121, y - 1, 145, 127, y - 1, 151, SOL) if False else None
    # ramp
    for i in range(68):
        yy = y + i; z = 152 + i
        carve(W, 122, z, 126, z, yy, 5)
        if i % 2 == 0:
            W.set(124, yy - 1, z, "minecraft:redstone_block")
            W.set(124, yy, z, "minecraft:powered_rail[powered=true,shape=ascending_south,waterlogged=false]")
        else:
            W.set(124, yy, z, "minecraft:rail[shape=ascending_south,waterlogged=false]")
        if i % 6 == 0:
            W.set(121, yy + 2, z, LAN); W.set(127, yy + 2, z, LAN)
    # pedestrian stairs: from B13 (y 24) at z=143 up to y=100 at z=219, joining the stub at y=101
    base = stand(13)
    for i in range(77):
        yy = base + i; z = 143 + i
        carve(W, 130, z, 134, z, yy, 5)
        for x in (131, 132, 133):
            W.set(x, yy, z, "minecraft:polished_blackstone_brick_stairs[facing=south,half=bottom,shape=straight,waterlogged=false]")
        if i % 6 == 0:
            W.set(129, yy + 2, z, LAN); W.set(135, yy + 2, z, LAN)
    carve(W, 127, 152, 129, 152, y, 4)                  # link rail tunnel <-> stairs at B12 level
    W.set(128, y + 3, 152, LAN)
    W.fill(121, y - 1, 152, 135, y - 1, 152, SOL) if False else None


def ladder(b):
    W = b.W; y = V.GY
    W.fill(215, 15, 218, 215, y + 2, 218, 0)
    for yy in range(15, y + 3):
        W.set(215, yy, 218, "minecraft:ladder[facing=north,waterlogged=false]")
        W.set(215, yy, 219, SOL)


LEVELS = {1: l1, 2: l2, 3: l3, 4: l4, 5: l5, 6: l6, 7: l7, 8: l8, 9: l9, 10: l10, 11: l11, 12: b12, 13: b13, 14: b14}


def build(out_dir, door_open=False):
    b = Building("veil")
    b.door_open = door_open
    b.terrain(); b.shell(); b.facade()
    b.floors({1: floor1}, LEVELS)
    # signs / stair-lobby: stair C stays untouched
    ladder(b)
    lift(b)
    b.transit_stubs()
    b.notes += ["door_open=%s" % door_open]
    b.sites["F1 pavilion"] = b.sites["F1"]
    path = b.save(out_dir)
    import json
    json.dump(SC, open(os.path.join(out_dir, "veil_coords.json"), "w"))
    return path


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "/tmp/vg_veil"
    build(out, False)
    if "--no-open" not in sys.argv:
        build(os.path.join(out, "door_open"), True)
