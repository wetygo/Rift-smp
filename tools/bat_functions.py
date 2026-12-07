"""Write privacy/lava_all_on and privacy/lava_all_off into the data pack from docs/lava_windows.json (every BAT lava privacy window).
usage: lava_functions.py <datapack dir>"""
import sys, os, json
pack = sys.argv[1]
wins = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "lava_windows.json")))
fdir = os.path.join(pack, "data", "riftbrek", "function", "privacy")
os.makedirs(fdir, exist_ok=True)
on = ["# BAT master override: every lava privacy window gets its lava curtain (absolute coordinates: HQ at world X/Z 8192)"]
off = ["# BAT master override: every lava privacy window is cleared again"]
for w in wins:
    xs = [c[0] for c in w["channel"]]; ys = [c[1] for c in w["channel"]]; zs = [c[2] for c in w["channel"]]
    box = "%d %d %d %d %d %d" % (min(xs), min(ys), min(zs), max(xs), max(ys), max(zs))
    on.append("fill %s minecraft:lava replace minecraft:air" % box)
    off.append("fill %s minecraft:air replace minecraft:lava" % box)
open(os.path.join(fdir, "lava_all_on.mcfunction"), "w").write("\n".join(on) + "\n")
open(os.path.join(fdir, "lava_all_off.mcfunction"), "w").write("\n".join(off) + "\n")
print("lava override functions for %d windows" % len(wins))

# ------------------------------------------------------------------ BAT mail posts: book title = destination code -> forwarded between post dispensers
posts = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "docs", "mail_posts.json")))
mdir = os.path.join(pack, "data", "riftbrek", "function", "mail")
os.makedirs(mdir, exist_ok=True)
for fn_ in os.listdir(mdir):
    if fn_.startswith("post_"):
        os.remove(os.path.join(mdir, fn_))
for src in posts:
    code = src["code"]; cx, cy, cz = src["cb"]; lc = code.lower()           # function ids must be lowercase; the book title (destination code) stays upper case
    open(os.path.join(mdir, "post_%s.mcfunction" % lc), "w").write(
        "# BAT mail post %s (command block under the dispenser): a written book whose title (or anvil name) is another post's code is forwarded there\n" % code +
        "".join("execute if items block ~ ~1 ~ container.%d minecraft:written_book run function riftbrek:mail/post_%s_slot_%d\n" % (s, lc, s) for s in range(9)))
    for s in range(9):
        lines = ["# post %s slot %d" % (code, s)]
        for dst in posts:
            if dst["code"] == code:
                continue
            dx, dy, dz = dst["disp"][0] - cx, dst["disp"][1] - cy, dst["disp"][2] - cz
            d = dst["code"]
            preds = []
            for v in (d, d.lower(), d.capitalize()):                    # the title may be typed in capitals, lower case or Capitalised
                preds += ['minecraft:written_book[minecraft:written_book_content~{title:"%s"}]' % v,
                          'minecraft:written_book[minecraft:custom_name="%s"]' % v,
                          'minecraft:written_book[minecraft:custom_name={text:"%s"}]' % v]
            for pred in preds:
                lines.append("execute if items block ~ ~1 ~ container.%d %s unless items block ~%d ~%d ~%d container.%d * run function riftbrek:mail/move {dx:%d,dy:%d,dz:%d,s:%d}"
                             % (s, pred, dx, dy, dz, s, dx, dy, dz, s))
        open(os.path.join(mdir, "post_%s_slot_%d.mcfunction" % (lc, s)), "w").write("\n".join(lines) + "\n")
# keep every post chunk loaded (a command block only runs in a loaded chunk)
lines = ["# OP ONLY: force-load the chunk of every BAT mail post so mail keeps moving when nobody is near (absolute coordinates, HQ at world X/Z 8192)"]
lines += ["forceload add %d %d" % (p["disp"][0], p["disp"][2]) for p in posts]
open(os.path.join(mdir, "forceload.mcfunction"), "w").write("\n".join(lines) + "\n")
print("mail posts:", len(posts))
