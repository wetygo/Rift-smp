"""Add every imported build (Wildezz, Storage-Tech, Wave Bolt ...) as extra regions of the MASTER .litematic, east of the HQ wall,
on a grass plateau.  Usage: assemble.py <master.litematic> <src_dir_with_all_inputs> [--report out.json]"""
import sys, os, re, glob, json, gzip, time
import numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from riftbrek import nbt, layout as L
from riftbrek.nbt import Long
import annex

# (filename regex, label, original author(s), source community, purple?)
RULES = [
    (r"Basic_Furnace_Array", "Basic Furnace Array", "Wildezz", "Wildezz", True),
    (r"1728.Furnace.Array|2D.*Furnace", "2D 1728 Furnace Array", "Wildezz", "Wildezz", True),
    (r"Carrot.*Firework", "Carrot & Firework Crafters", "Wildezz", "Wildezz", True),
    (r"Stone.?Factory", "The Stone Factory", "Wildezz", "Wildezz", True),
    (r"Ghast.?Hydration", "Ghast Hydration Facility", "Wildezz", "Wildezz", True),
    (r"Wildez.*Main.?Storage|Wildezz.*Main.?Storage", "Wildez Main Storage", "Wildezz", "Wildezz", True),
    (r"Mob.?Switch.?Spire.*Overworld", "Mob Switch Spire (Overworld)", "Wildezz", "Wildezz", True),
    (r"Mob.?Switch.?Spire.*Nether", "Mob Switch Spire (Nether)", "Wildezz", "Wildezz", True),
    (r"Mob.?Switch.?Spire.*End", "Mob Switch Spire (End)", "Wildezz", "Wildezz", True),
    (r"72k.*v2|.*yanjiang.*|magma.?machine", "72k Magma/Gold Farm v2", "Wildezz", "Wildezz", True),
    (r"Sipover.*Tank", "Sipover Competition Tank N-S", "Wildezz", "Wildezz", True),
    (r"Gemini-TNT", "Gemini TNT Storage v1.4.1/v1.2.2", "hykn55", "Storage Tech", False),
    (r"Brewer.*Chunkloading", "Brewer Chunkloading + Storage", "Nyx_9841", "Storage Tech", False),
    (r"Chronostasis", "Chronostasis Station", "Nyx_9841", "Storage Tech", False),
    (r"CLM.*Small", "CLM Chunk Loader (Small)", "Wildezz", "Wildezz", True),
    (r"CLM.*Medium", "CLM Chunk Loader (Medium)", "Wildezz", "Wildezz", True),
    (r"CLM.*Large", "CLM Chunk Loader (Large)", "Wildezz", "Wildezz", True),
]
GAP = 10
X0, Z0, ROW_W = 800, 16, 1100


def find_sources(srcdir):
    items = []
    for f in sorted(glob.glob(os.path.join(srcdir, "**", "*.litematic"), recursive=True)):
        base = os.path.basename(f)
        if "__MACOSX" in f or base.startswith("._"):
            continue
        hit = None
        for rx, label, author, community, purple in RULES:
            if re.search(rx, base):
                hit = (label, author, community, purple); break
        if hit is None and "v1.0" in f.replace("\\", "/") and "Wave" not in base and ("Bolt" in f or "Hexit" in f or "Curver" in f or "Placer" in f or "Pusher" in f or "Puller" in f or "Splitter" in f or "Corner" in f or "Straight" in f or "Intersection" in f or "Diagonal" in f):
            hit = ("Wave Bolt - " + base.replace(".litematic", ""), "SandCaribou1890 / Pando_UwU / Kvil", "Wave Bolt (Storage Tech)", False)
        if hit:
            items.append((f,) + hit)
    return items


def main(master, srcdir, report=None):
    t0 = time.time()
    d = nbt.loads(gzip.open(master).read())
    hq_name, hq_region = next(iter(d["Regions"].items()))
    if isinstance(hq_region["BlockStates"], tuple):
        hq_region["BlockStates"] = hq_region["BlockStates"][2]
    if len(d["Regions"]) > 1:                       # re-run safe: keep only HQ
        d["Regions"] = {hq_name: hq_region}
    items = find_sources(srcdir)
    preps = []
    for (f, label, author, community, purple) in items:
        p = annex.prepare(f, theme=purple, recolor_switches=purple)
        from riftbrek import fixup as _fx
        _fx.fix(p["arr"], p["pal"], p["tiles"])
        p["label"], p["author"], p["community"], p["purple"], p["file"] = label, author, community, purple, os.path.basename(f)
        preps.append(p)
        print(f"  {label}: {p['size']} dv {p['dv']} tiles {p['tiles_in']}->{len(p['tiles'])} ents {len(p['ents'])} warn {p['warn']}", flush=True)
    # the straight Wave Bolt pieces are re-used to build the BOLT LINE through the whole building (see below)
    # shelf packing east of the wall
    order = sorted(preps, key=lambda p: -p["size"][2])
    x = z = 0; rowd = 0; placements = []; rows_done = 0
    for p in order:
        w, h, dd = p["size"]
        if x + w > ROW_W and x > 0:
            z += rowd + GAP; x = 0; rowd = 0; rows_done += 1
        placements.append((p, X0 + x, Z0 + z)); x += w + GAP; rowd = max(rowd, dd)
    ext_x = max(max(px + p["size"][0] for p, px, pz in placements) + 20, 1920)
    ext_z = max(max(pz + p["size"][2] for p, px, pz in placements) + 14, 768)
    regions = dict(d["Regions"])
    info = []
    total = int(d["Metadata"]["TotalBlocks"])
    # plateau under the annex quarter (grass over stone) so the builds do not float
    pw, pd = ext_x - 768, ext_z
    plate = np.full((L.GROUND_TOP + 1, pd, pw), 0, np.uint16)
    pal = [("minecraft:air", {}), ("minecraft:deepslate", {}), ("minecraft:stone", {}), ("minecraft:grass_block", {"snowy": "false"})]
    plate[:L.GROUND_TOP - 5] = 1; plate[L.GROUND_TOP - 5:L.GROUND_TOP] = 2; plate[L.GROUND_TOP] = 3
    # ice boat highway (U1) under the plateau / mega building: the east trunk (z 8576) runs through it
    from riftbrek.world import World as _W
    from riftbrek import build_highway as HW
    Wp = _W(pw, L.GROUND_TOP + 1, pd)
    Wp.a[:] = 0
    Wp.palette = [(n_, dict(p_)) for (n_, p_) in pal]; Wp.pidx = {n_ if ":" in n_ else "minecraft:" + n_: i for i, (n_, p_) in enumerate(pal)}
    Wp.pidx["minecraft:grass_block[snowy=false]"] = 3
    Wp.a[:] = plate
    print("  highway under the plateau:", HW.carve(Wp, 768 + 8192, 8192, signs=True), flush=True)
    plate_prep = dict(arr=Wp.a, pal=Wp.palette, tiles=Wp.tiles, ents=[], size=(pw, L.GROUND_TOP + 1, pd))
    regions["Annex Plateau"] = annex.pack_region(plate_prep, (768, 0, 0))
    total += int(np.count_nonzero(plate))
    # --- REDSTONE MEGA BUILDING: roof + walls over the whole plateau (before the builds, so they overwrite the light grid) --------------------------
    from riftbrek import build_mega as M
    shell_w = M.shell(pw, pd)
    from riftbrek import fixup as _fx2
    _fx2.fix(shell_w.a, shell_w.palette, shell_w.tiles)
    for t_ in shell_w.tiles:
        t_["y"] -= L.GY
    regions["Mega Shell"] = annex.pack_region(dict(arr=np.ascontiguousarray(shell_w.a[L.GY:]), pal=shell_w.palette, size=(pw, shell_w.sy - L.GY, pd), tiles=shell_w.tiles, ents=[]), (768, L.GY, 0))   # only ABOVE the ground: an air layer below it would erase the plateau floor
    total += int(np.count_nonzero(shell_w.a)); del shell_w
    for (p, px, pz) in placements:
        py = L.GY
        name = f"Annex - {p['label']} ({p['author']})"
        regions[name] = annex.pack_region(p, (px, py, pz))
        total += int(np.count_nonzero(p["arr"]))
        info.append(dict(name=p["label"], file=p["file"], author=p["author"], community=p["community"], purple=p["purple"],
                         x=px, y=py, z=pz, size=p["size"], dv=p["dv"], tiles=len(p["tiles"]), ents=len(p["ents"]), warn=p["warn"]))
    # --- the BOLT LINE: a working minecart line on a lit deck at local y 244 (world y 180), z 28..48, from the west ward over the whole HQ and through
    #     the Redstone Mega Building (this part: x 0..1887; the part west of the HQ is added to the ward by build_ward.py). See build_mega.bolt_rails.
    VY, LZA = L.GY + 148, 28
    from riftbrek import build_mega as M0
    deck = M0.World(1888, 4, 23)
    deck.fill(0, 0, 0, 1887, 0, 22, "minecraft:polished_blackstone_bricks")
    for xx in range(4, 1888, 8):
        deck.set(xx, 0, 0, "minecraft:sea_lantern"); deck.set(xx, 0, 22, "minecraft:sea_lantern")
    M0.bolt_rails(deck, 0, 1887, 0, 6, 17, station_west=False, loop_east=True)
    regions["Bolt Line Deck"] = annex.pack_region(dict(arr=deck.a, pal=deck.palette, size=(1888, 4, 23), tiles=deck.tiles, ents=[]), (0, VY - 1, LZA - 2))
    total += int(np.count_nonzero(deck.a))
    lanes = [dict(rail_z=[LZA + 4, LZA + 15], x0=0, x1=1887, y=VY)]
    print("  bolt line (HQ + mega part)", lanes, flush=True)
    # --- SKY FLEET: 8 Airlander-10 docks (4 cargo + 4 warship) with bubble-elevator mooring towers.  Two extra regions per dock, placed only into
    #     air above clear lawn pads that are auto-detected on the HQ blocks (nothing furnished is touched).
    import validate as _V
    from riftbrek import build_skyfleet as SF
    _pal, _arr = _V.decode_region(hq_region)
    _air = [i for i, (n_, p_) in enumerate(_pal) if n_ in ("minecraft:air", "minecraft:cave_air", "minecraft:void_air", "minecraft:light")]
    _top = SF.column_tops(_arr, _air)
    _gl = _arr[L.GROUND_TOP]
    _gnd = lambda xw, zw: (lambda e: SF._st(e[0], e[1]))(_pal[int(_gl[zw - 8192, xw - 8192])])
    sites, fleet = SF.regions(_top, L.GROUND_TOP, _gnd)
    for (nm_, W_, pos_) in fleet:
        regions[nm_] = annex.pack_region(dict(arr=W_.a, pal=W_.palette, size=(W_.sx, W_.sy, W_.sz), tiles=W_.tiles, ents=[]), pos_)
        total += int(np.count_nonzero(W_.a))
    busW, buspos, bus, feet = SF.bus_region(_arr, _pal, hq_region["TileEntities"], sites)
    # --- BAT lava privacy windows: only SAFE windows (nothing flammable within 3 blocks on the room side), wall material + air only
    from riftbrek import build_bat as BAT
    _names_all = np.array([n_ for n_, p_ in _pal])
    lava = []
    for (bn, bx, limit) in (("Archivist", (8232, 8407, 8322, 8465), 2), ("Veil", (8232, 8359, 8492, 8619), 2), ("Unstables", (8744, 8887, 8322, 8449), 2),
                            ("Royal Citadel", (8478, 8672, 8364, 8560), 6), ("Security control room", (8616, 8666, 8840, 8890), 2)):
        x0_, x1_, z0_, z1_ = bx[0] - 2, bx[1] + 2, bx[2] - 2, bx[3] + 2
        ytop = 150 if bn == "Royal Citadel" else 100
        sub_ = _arr[77 + 64:ytop + 64 + 1, z0_ - 8192:z1_ - 8192 + 1, x0_ - 8192:x1_ - 8192 + 1]
        wins_ = BAT.spread(BAT.find_windows(_names_all[sub_], (x0_, 77, z0_), ((bx[0] + bx[1]) // 2, (bx[2] + bx[3]) // 2)), limit)
        for k_, w_ in enumerate(wins_):
            cells = w_["channel"] + w_["inner"] + [w_["disp"], w_["btn"], w_["wall_block"]]
            bb = (min(c[0] for c in cells) - 2, max(c[0] for c in cells) + 2, min(c[1] for c in cells) - 2, max(c[1] for c in cells) + 2,
                  min(c[2] for c in cells) - 2, max(c[2] for c in cells) + 2)
            Wl_, pos_ = BAT.apply(_arr, _pal, hq_region["TileEntities"], bb, [w_])
            regions["BAT lava window - %s %d" % (bn, k_ + 1)] = annex.pack_region(dict(arr=Wl_.a, pal=Wl_.palette, size=(Wl_.sx, Wl_.sy, Wl_.sz), tiles=Wl_.tiles, ents=[]), pos_)
            total += int(np.count_nonzero(Wl_.a))
            lava.append(dict(building=bn, n=k_ + 1, disp=list(w_["disp"]), button=list(w_["btn"]), facing=w_["facing"], channel=[list(c) for c in w_["channel"]]))
        print("  lava windows %-22s %d" % (bn, len(wins_)), flush=True)
    json.dump(lava, open(os.path.join(os.path.dirname(os.path.abspath(master)), "..", "docs", "lava_windows.json"), "w"), indent=1)
    # --- BAT mail posts: 9 on the lawns by the wings / plaza (the 8 dock posts are part of the dock towers)
    posts = [s_["post"] for s_ in sites]
    for (code, label, bx) in (("ARCHIVIST", "The Archivist", (8232, 8407, 8322, 8465)), ("VEIL", "Veil", (8232, 8359, 8492, 8619)),
                              ("WILDCARDS", "Wildcards", (8232, 8375, 8662, 8789)), ("UNSTABLES", "The Unstables", (8744, 8887, 8322, 8449)),
                              ("ABSTRACTERS", "Abstracters", (8752, 8895, 8492, 8619)), ("CITADEL", "Royal Citadel", (8478, 8672, 8364, 8560)),
                              ("NEXUS", "Storage Nexus", (8732, 8923, 8642, 8801)), ("SECURITY", "Security", (8616, 8666, 8840, 8890)),
                              ("PLAZA", "Central Plaza", None)):
        px_, pz_ = BAT.kiosk_site(_top, L.GROUND_TOP, bx, (8575, 8600))
        Wp_, pos_, post_ = BAT.post_region(_arr, _pal, hq_region["TileEntities"], px_, pz_, code, label)
        regions["BAT mail post - " + label] = annex.pack_region(dict(arr=Wp_.a, pal=Wp_.palette, size=(Wp_.sx, Wp_.sy, Wp_.sz), tiles=Wp_.tiles, ents=[]), pos_)
        total += int(np.count_nonzero(Wp_.a)); posts.append(post_)
    json.dump(posts, open(os.path.join(os.path.dirname(os.path.abspath(master)), "..", "docs", "mail_posts.json"), "w"), indent=1)
    print("  mail posts:", [(p_["code"], p_["disp"][0], p_["disp"][2]) for p_ in posts], flush=True)
    del _arr, _names_all
    regions["Sky Fleet cargo bus (hopper line to Sorter A)"] = annex.pack_region(dict(arr=busW.a, pal=busW.palette, size=(busW.sx, busW.sy, busW.sz), tiles=busW.tiles, ents=[]), buspos)
    total += int(np.count_nonzero(busW.a))
    print("  cargo bus: %d hoppers, chute feet %s" % (len(bus), feet), flush=True)
    json.dump(dict(sites=sites, bus_hoppers=len(bus), chute_feet=feet, sink=list(SF.SINK)), open(os.path.join(os.path.dirname(os.path.abspath(master)), "..", "docs", "skyfleet_info.json"), "w"), indent=1)
    print("  sky fleet:", [(s_["name"], s_["tx"] + 8192, s_["tz"] + 8192) for s_ in sites], flush=True)
    # --- my own halls in free rectangles of the plateau ---------------------------------------------------------------------------------------------
    occ = np.zeros((pd, pw), dtype=bool)
    for (p, px, pz) in placements:
        w, h, dd = p["size"]
        occ[max(pz - 10, 0):pz + dd + 10, max(px - 768 - 10, 0):px - 768 + w + 10] = True
    occ[:16, :] = True; occ[-16:, :] = True; occ[:, -16:] = True
    occ[384 - 9:384 + 10, :] = True            # the ice boat highway (east trunk, z 8576) runs under this strip: no farm / hall region may overwrite its ground
    mega = dict(halls={}, tests=[])
    for (nm, hw, hd, fn) in M.HALLS:
        pos = M.free_rect(occ, hw, hd)
        assert pos, "no free rectangle for " + nm
        hx, hz = pos
        occ[hz - 4:hz + hd + 4, hx - 4:hx + hw + 4] = True
        W = M.World(hw, L.GY + 14, hd)
        M.ground(W); M.MEGA_TESTS.clear()
        fn(W, 2, 2)
        regions["Mega Hall - " + nm] = annex.pack_region(dict(arr=W.a, pal=W.palette, size=(hw, L.GY + 14, hd), tiles=W.tiles, ents=[]), (768 + hx, 0, hz))
        total += int(np.count_nonzero(W.a))
        mega["halls"][nm] = dict(x=768 + hx, z=hz, w=hw, d=hd)
        for t in M.MEGA_TESTS:
            mega["tests"].append(dict(hall=nm, off=[768 + hx, 0, hz], **t))
        print("  hall", nm, "at HQ-local", 768 + hx, hz, flush=True)
    # --- FARMS EVERYWHERE ELSE: strips of observer+piston melon / pumpkin units fill every free rectangle of the plateau -----------------------
    nfarm = 0; k = 0
    for zr in range(18, pd - 24, 8):
        free = ~occ[zr:zr + 8].any(axis=0)
        x = 0
        while x < pw:
            if not free[x]:
                x += 1; continue
            x2 = x
            while x2 < pw and free[x2]:
                x2 += 1
            run = x2 - x
            if run >= 28 and nfarm < 4000:
                n = (run - 4) // 6; w = n * 6 + 4
                stem = "melon_stem" if (zr // 8) % 2 == 0 else "pumpkin_stem"
                W = M.World(w, L.GY + 14, 8)
                M.ground(W)
                for u in range(n):
                    M.farm_unit(W, 4 + 6 * u, 2, stem, u)
                regions[f"Mega Farms {k}"] = annex.pack_region(dict(arr=W.a, pal=W.palette, size=(w, L.GY + 14, 8), tiles=W.tiles, ents=[]), (768 + x + 2, 0, zr))
                total += int(np.count_nonzero(W.a))
                occ[zr:zr + 8, x:x + w + 4] = True
                nfarm += n; k += 1
            x = x2
    mega["farm_units"] = nfarm; mega["farm_strips"] = k
    print("  farm strips", k, "units", nfarm, flush=True)
    mega["lanes"] = lanes
    json.dump(mega, open(os.path.join(os.path.dirname(os.path.abspath(master)), "..", "docs", "mega_info.json"), "w"), indent=1, default=list)
    annex.write_litematic(master, regions, "RIFTBREK Vanguard Headquarters - MASTER (+ annex quarter)",
                          "RIFTBREK Design; annex builds by Wildezz, Storage Tech community (hykn55, Nyx_9841, SandCaribou1890, Pando_UwU, Kvil)",
                          "768x384x768 HQ + east annex quarter with imported farms/storage/chunk-loading/Wave-Bolt builds on a grass plateau. Untested in-game.",
                          total=total)
    if report:
        json.dump(info, open(report, "w"), indent=1, default=str)
    print(f"assembled {len(placements)} annex builds, {len(regions)} regions, quarter {pw}x{pd}, {time.time()-t0:.0f}s")
    return info


if __name__ == "__main__":
    rep = None
    if "--report" in sys.argv:
        rep = sys.argv[sys.argv.index("--report") + 1]
    main(sys.argv[1], sys.argv[2], rep)
