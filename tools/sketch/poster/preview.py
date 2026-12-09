# Check the drawing while editing model.py (images land next to this file,
# git-ignored):
#   python -I preview.py overlay <poster.jpg>    -> overlay.png: drawing in red over
#                                                   the faded reference poster (x3)
#   python -I preview.py small [px] [solid|tint] -> small_*.png: real size in both
#                                                   themes, plus a x2 zoom
# The reference poster is NOT in the repo (copyrighted: never commit or
# deploy it). Pass its path; model.py coordinates are in its pixels (322x489).
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from PIL import Image, ImageDraw
import geom as G

def draw(im, tf, ink, bg, lw, ink_letters=None, letter_fill=True):
    d = ImageDraw.Draw(im, 'RGBA')
    for ln in G.frame():
        d.line([tf(p) for p in ln], fill=ink, width=lw, joint='curve')
    for poly in G.letters():
        q = [tf(p) for p in poly]
        if letter_fill:
            d.polygon(q, fill=ink_letters or ink)
        d.line(q + [q[0]], fill=ink, width=max(1, lw // 2), joint='curve')
    for pts, fill, _ in G.figs():
        q = [tf(p) for p in pts]
        if fill:
            d.polygon(q, fill=bg)
        d.line(q, fill=ink, width=lw, joint='curve')

mode = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
if mode == 'overlay':
    sc = 3
    src = Image.open(sys.argv[2]).convert('RGB')
    im = src.resize((src.width*sc, src.height*sc))
    im = Image.blend(im, Image.new('RGB', im.size, (255, 255, 255)), 0.6)
    draw(im, lambda p: (p[0]*sc, p[1]*sc), (220, 30, 30, 255), (255, 255, 255, 0), 2, (220, 30, 30, 110))
    im.save(os.path.join(here, 'overlay.png'))
else:
    x0, y0, x1, y1 = G.VB
    width_px = int(sys.argv[2]) if len(sys.argv) > 2 else 112
    SS = 4
    s = width_px / (x1 - x0)
    W, H = int((x1-x0)*s*SS), int((y1-y0)*s*SS)
    tiles = []
    for bg, fg in [((24, 18, 16), (230, 194, 154)), ((245, 238, 227), (139, 74, 36))]:
        im = Image.new('RGB', (W, H), bg)
        tint = sys.argv[3] if len(sys.argv) > 3 else 'solid'
        lf = fg + (255,) if tint == 'solid' else tuple(int(fg[i]*0.45 + bg[i]*0.55) for i in range(3)) + (255,)
        draw(im, lambda p: ((p[0]-x0)*s*SS, (p[1]-y0)*s*SS), fg + (255,), bg + (255,), int(1.4*SS), lf)
        tiles.append(im.resize((W//SS, H//SS), Image.LANCZOS))
    w, h = tiles[0].size
    out = Image.new('RGB', (w*2 + 20 + w*4 + 20, h*2), (128, 128, 128))
    out.paste(tiles[0], (0, 0)); out.paste(tiles[1], (w + 10, 0))
    big = tiles[0].resize((w*2, h*2), Image.LANCZOS); out.paste(big, (w*2 + 20, 0))
    big2 = tiles[1].resize((w*2, h*2), Image.LANCZOS); out.paste(big2, (w*4 + 30, 0))
    out.save(os.path.join(here, f'small_{sys.argv[3] if len(sys.argv)>3 else "solid"}.png'))
