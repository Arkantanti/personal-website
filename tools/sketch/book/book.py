# The book under the goodreads note: "Solutions and Other Problems"
# (Allie Brosh) as a line drawing — cover, hand-lettered title, the balloon
# and the running creature — with goodreads' "Read" button under it.
# The goodreads wordmark itself is the note above it (GoodreadsMark.astro).
#
#   python -I tools/sketch/book/book.py [reference.png]     (from repo root)
#     -> src/components/sketches/BookCover.astro
#     -> tools/sketch/book/preview.png (+ overlay.png when a reference is
#        given; both git-ignored)
#
# Coordinates are in the reference screenshot's pixels (471x565, a goodreads
# book page). The reference is NOT in the repo (copyrighted cover): never
# commit it or put it in public/. The small blurb text on the cover's left
# is left out on purpose (unreadable at margin size).
import math, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))


def rnd(i, k):
    x = math.sin(i * 12.9898 + k * 78.233) * 43758.5453
    return x - math.floor(x)


def catmull(pts, n=6):
    if len(pts) < 3:
        return list(pts)
    P = [pts[0]] + list(pts) + [pts[-1]]
    out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        for k in range(n):
            t = k / n; t2 = t * t; t3 = t2 * t
            out.append(tuple(0.5 * ((2 * p1[j]) + (-p0[j] + p2[j]) * t + (2 * p0[j] - 5 * p1[j] + 4 * p2[j] - p3[j]) * t2 + (-p0[j] + 3 * p1[j] - 3 * p2[j] + p3[j]) * t3) for j in (0, 1)))
    out.append(pts[-1])
    return out


def circle(cx, cy, r, n=10, over=1.1):
    return [(cx + r * math.cos(2 * math.pi * over * k / n), cy + r * math.sin(2 * math.pi * over * k / n)) for k in range(n + 1)]


def rrect(x0, y0, x1, y1, r):
    """Rounded rectangle as a point loop (corners as short arcs)."""
    pts = []
    for (cx, cy, a0) in ((x1 - r, y0 + r, -90), (x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180)):
        for k in range(4):
            a = math.radians(a0 + 30 * k)
            pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts + [pts[0]]


# (kind, points)  kind: line | tint | fill(page) | dot(ink)
S = []
add = lambda kind, pts: S.append((kind, pts))

# ---------------------------------------------------------------- cover
add('cover', rrect(98, 80, 358, 471, 7))
add('rline', rrect(105, 96, 352, 212, 6))                    # title panel
# balloon (cut by the cover's left edge), its knot and string
add('tint', [(98.5, 186), (110, 181), (127, 185), (141, 198), (147, 220), (142, 238), (130, 247), (113, 249), (98.5, 244)])
add('line', [(134, 196), (139, 206), (141, 216)])            # shine
add('line', [(146, 246), (151, 252), (144, 252), (146, 246)])
add('line', [(150, 252), (163, 266), (176, 280), (188, 293), (199, 305)])
# the creature: ear, goggle-eyed head, long coat-body, arm to the balloon
# string, front leg + foot, coat buttons
add('tint', [(233, 235), (247, 240), (263, 252), (277, 266), (287, 280), (280, 284), (264, 272), (248, 256), (233, 235)])
add('tint', [(258, 296), (262, 285), (275, 279), (292, 275), (306, 272), (320, 279), (336, 288), (341, 299), (337, 310), (320, 313), (300, 310), (282, 307), (266, 304), (258, 296)])
add('line', [(263, 290), (271, 292), (278, 291)])            # smile
add('page', circle(303, 283, 10.5))
add('page', circle(329, 299, 11))
add('dot', circle(306, 284, 4.6))
add('dot', circle(331, 300, 5))
add('tint', [(277, 307), (281, 330), (276, 352), (268, 372), (281, 368), (297, 362), (304, 372), (304, 392), (300, 402),
             (311, 398), (322, 402), (319, 412), (305, 415), (296, 410), (292, 388), (290, 376), (276, 383), (258, 408),
             (236, 438), (212, 471), (162, 471), (176, 440), (190, 405), (199, 372), (206, 345), (210, 334), (198, 335),
             (186, 331), (182, 323), (190, 318), (200, 316), (214, 311), (240, 307), (262, 305), (277, 307)])
add('line', [(272, 330), (268, 350), (263, 368)])            # coat seam
for (bx, by) in ((254, 360), (248, 378), (243, 396)):
    add('line', circle(bx, by, 2.2, 7, 1.0))
add('line', [(194, 312), (199, 306), (205, 312), (199, 316), (194, 312)])  # the string's bow at the hand

# ---------------------------------------------------------------- read button
add('rline', rrect(108, 488, 348, 528, 20))
# pencil
add('line', [(178, 518), (181, 509), (196, 494), (202, 500), (187, 515), (178, 518)])
add('line', [(192, 498), (198, 504)])

TEXTS = [  # (text, x, y, size, length-or-None, class)
    ('SOLUTIONS', 228, 131, 46, 226, 'bk-title'),
    ('and other', 222, 154, 26, 158, 'bk-title'),
    ('PROBLEMS', 226, 202, 52, 230, 'bk-title'),
    ('Read', 238, 518, 30, None, 'bk-btn'),
]

X0, Y0, X1, Y1 = 92, 74, 364, 534
f = lambda v: f"{v:.1f}".rstrip('0').rstrip('.')


def smooth(pts):
    pts = [(x - X0, y - Y0) for x, y in pts]
    P = [pts[0]] + pts + [pts[-1]]
    d = f"M{f(pts[0][0])} {f(pts[0][1])}"
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        d += f"C{f(p1[0] + (p2[0] - p0[0]) / 6)} {f(p1[1] + (p2[1] - p0[1]) / 6)} {f(p2[0] - (p3[0] - p1[0]) / 6)} {f(p2[1] - (p3[1] - p1[1]) / 6)} {f(p2[0])} {f(p2[1])}"
    return d


def poly(pts):
    """Straight segments, for the rounded rectangles: Catmull would overshoot
    their corners, which sit right next to long straight runs."""
    return 'M' + 'L'.join(f"{f(x - X0)} {f(y - Y0)}" for x, y in pts)


def shape(k, p, i):
    return poly(wob(p, 11 + i, 0.5)) if k in ('cover', 'rline') else smooth(wob(p, 11 + i))


def wob(pts, seed, amt=0.9):
    return [(x + (rnd(seed, 2 * i) - 0.5) * amt, y + (rnd(seed, 2 * i + 1) - 0.5) * amt) for i, (x, y) in enumerate(pts)]


CLS = {'cover': 'bk-cover', 'rline': 'bk-line', 'line': 'bk-line', 'tint': 'bk-line bk-tint', 'page': 'bk-line bk-page', 'dot': 'bk-dot'}
paths = '\n'.join(f'  <path class="{CLS[k]}" d="{shape(k, p, i)}" />' for i, (k, p) in enumerate(S))
texts = '\n'.join(
    f'  <text class="{c}" x="{x - X0}" y="{y - Y0}" font-size="{s}" text-anchor="middle"'
    + (f' textLength="{L}" lengthAdjust="spacingAndGlyphs"' if L else '') + f'>{t}</text>'
    for t, x, y, s, L, c in TEXTS)

W, H = X1 - X0, Y1 - Y0
out = f'''---
// The book hanging under the goodreads note: "Solutions and Other Problems"
// (Allie Brosh), drawn as a line sketch — cover, hand-lettered title, the
// balloon and the running creature — with goodreads' "Read" button under it.
// GENERATED by tools/sketch/book/book.py: edit there and regenerate rather
// than hand-editing the paths.
---

<svg class="bk" viewBox="0 0 {W} {H}" role="img" aria-label="Line drawing of the book Solutions and Other Problems by Allie Brosh, marked as read">
{paths}
{texts}
</svg>

<style>
  .bk {{
    display: block;
    width: 100%;
    height: auto;
    overflow: visible;
  }}
  .bk path {{
    fill: none;
    stroke: var(--color-sketch);
    stroke-width: var(--sketch-stroke-thin);
    stroke-linecap: round;
    stroke-linejoin: round;
    vector-effect: non-scaling-stroke;
  }}
  .bk .bk-cover {{
    fill: var(--color-bg);
  }}
  .bk .bk-tint {{
    fill: color-mix(in srgb, var(--color-sketch) var(--note-icon-ink), var(--color-bg));
  }}
  .bk .bk-page {{
    fill: var(--color-bg);
  }}
  .bk .bk-dot {{
    fill: var(--color-sketch);
  }}
  /* Hand-lettered title (the cover's own lettering is handwritten) and the
     button label, in the sketch hand. */
  .bk text {{
    font-family: var(--font-hand);
    font-weight: var(--hand-weight);
    fill: var(--color-sketch);
  }}
</style>
'''
dest = os.path.join(ROOT, 'src', 'components', 'sketches', 'BookCover.astro')
open(dest, 'w', encoding='utf-8', newline='\n').write(out)

# ---------------------------------------------------------------- previews
try:
    from PIL import Image, ImageDraw
    def render(base, Sx, ink, tint, page):
        d = ImageDraw.Draw(base, 'RGBA')
        for i, (k, p) in enumerate(S):
            pp = wob(p, 11 + i, 0.5) if k in ('cover', 'rline') else catmull(wob(p, 11 + i))
            q = [((x - X0) * Sx, (y - Y0) * Sx) for x, y in pp]
            if k in ('cover', 'page'):
                d.polygon(q, fill=page)
            if k == 'tint':
                d.polygon(q, fill=tint)
            if k == 'dot':
                d.polygon(q, fill=ink)
            d.line(q, fill=ink, width=max(2, Sx), joint='curve')
        for t, x, y, s, L, c in TEXTS:
            d.text(((x - X0) * Sx - 20, (y - Y0) * Sx - 20), t, fill=ink)
    Sx = 2
    im = Image.new('RGB', (W * Sx, H * Sx), (24, 18, 16))
    render(im, Sx, (230, 194, 154), (92, 75, 60), (24, 18, 16))
    im.save(os.path.join(HERE, 'preview.png'))
    if len(sys.argv) > 1:
        ref = Image.open(sys.argv[1]).convert('RGB').crop((X0, Y0, X1, Y1)).resize((W * 2, H * 2))
        ref = Image.blend(ref, Image.new('RGB', ref.size, (255, 255, 255)), 0.55)
        render(ref, 2, (220, 30, 30, 255), (220, 30, 30, 40), (255, 255, 255, 0))
        ref.save(os.path.join(HERE, 'overlay.png'))
except ImportError:
    pass
print('wrote', dest, len(out), 'bytes; viewBox', W, H)
