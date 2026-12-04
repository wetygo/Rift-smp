"""Blender (Cycles) renders of the sky docks from the real exported blocks.  usage: render_skyfleet_blender.py <regiondir> <outdir> <name> x0 x1 y0 y1 z0 z1 camx camy camz lookx looky lookz [samples] [width]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_exchange_blender as R
reg, outdir, name = sys.argv[1:4]
v = [float(t) for t in sys.argv[4:18]]
samples = int(sys.argv[18]) if len(sys.argv) > 18 else 48
width = int(sys.argv[19]) if len(sys.argv) > 19 else 1800
R.BOX = tuple(int(t) for t in v[:6])
R.EX0 = R.EZ0 = 0
sys.argv = [sys.argv[0], reg]
a, pal = R.load()
os.makedirs(outdir, exist_ok=True)
R.render(a, pal, os.path.join(outdir, name + ".png"), R.cut_none, tuple(v[6:9]), tuple(v[9:12]), samples, width, lens=28, sun=(55, 38))
