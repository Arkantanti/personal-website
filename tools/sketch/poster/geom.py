# Turns model.py into drawable primitives (poster coords):
#   letters(): closed polygons (inked letter bands, slightly wobbly edges)
#   frame():   open pen strokes for the picture frame
#   figs():    (points, fill) pen strokes, back to front
import math
import model as M

def _subdiv(pts, ws, n):
    """Densify centerline; widths follow linearly along the original vertices."""
    if len(pts) == 2:
        (x0, y0), (x1, y1) = pts
        P = [(x0 + (x1-x0)*t/n, y0 + (y1-y0)*t/n) for t in range(n+1)]
        W = [ws[0] + (ws[1]-ws[0])*t/n for t in range(n+1)]
        return P, W
    P = M.catmull(pts, n)
    W = []
    for i in range(len(pts) - 1):
        for k in range(n):
            W.append(ws[i] + (ws[i+1]-ws[i]) * k / n)
    W.append(ws[-1])
    return P, W

def letters(jit=0.35):
    out = []
    for si, (pts, ws) in enumerate(M.LET):
        P, W = _subdiv(pts, ws, 6)
        L, R = [], []
        for i, (x, y) in enumerate(P):
            a = P[max(i-1, 0)]; b = P[min(i+1, len(P)-1)]
            dx, dy = b[0]-a[0], b[1]-a[1]
            d = math.hypot(dx, dy) or 1
            nx, ny = -dy/d, dx/d
            h = W[i] / 2
            jl = (M.rnd(si*7 + 1, i) - 0.5) * jit
            jr = (M.rnd(si*7 + 2, i) - 0.5) * jit
            L.append((x + nx*(h + jl), y + ny*(h + jl)))
            R.append((x - nx*(h + jr), y - ny*(h + jr)))
        out.append(L + R[::-1])
    return out

def _side(p, q, seed, over=3.0, bow=0.6):
    """A hand-ruled line p->q: overshoots both ends, bows a little, tremor."""
    (x0, y0), (x1, y1) = p, q
    d = math.hypot(x1-x0, y1-y0); ux, uy = (x1-x0)/d, (y1-y0)/d
    nx, ny = -uy, ux
    o0 = over * (0.4 + M.rnd(seed, 1)); o1 = over * (0.4 + M.rnd(seed, 2))
    a = (x0 - ux*o0, y0 - uy*o0); b = (x1 + ux*o1, y1 + uy*o1)
    pts = []
    n = max(3, int(d / 40))
    bw = (M.rnd(seed, 3) - 0.5) * 2 * bow
    for k in range(n + 1):
        t = k / n
        s = math.sin(t * math.pi) * bw + (M.rnd(seed, 10 + k) - 0.5) * 0.5 * (0 < k < n)
        pts.append((a[0] + (b[0]-a[0])*t + nx*s, a[1] + (b[1]-a[1])*t + ny*s))
    return pts

def _rect(r, seed, over=3.0):
    x0, y0, x1, y1 = r
    c = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    return [_side(c[i], c[(i+1) % 4], seed*10 + i, over) for i in range(4)]

def frame():
    x0, y0, x1, y1 = M.IN
    f = M.FW
    outer = (x0-f, y0-f, x1+f, y1+f)
    bevel = (x0-3, y0-3, x1+3, y1+3)
    lines = _rect(outer, 1, 4) + _rect(M.IN, 2, 2.5) + _rect(bevel, 3, 1.5)
    # mitres: outer corner -> bevel corner
    oc = [(outer[0], outer[1]), (outer[2], outer[1]), (outer[2], outer[3]), (outer[0], outer[3])]
    bc = [(bevel[0], bevel[1]), (bevel[2], bevel[1]), (bevel[2], bevel[3]), (bevel[0], bevel[3])]
    for i in range(4):
        lines.append([oc[i], bc[i]])
    return lines

def figs():
    return [(M.catmull(p) if len(p) > 2 else p, fill, name) for name, p, fill in M.FIG]

VB = (M.IN[0] - M.FW - 5, M.IN[1] - M.FW - 5, M.IN[2] + M.FW + 5, M.IN[3] + M.FW + 5)
