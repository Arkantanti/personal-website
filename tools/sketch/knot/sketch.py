# AI-safety sketch: figure (outlined, with volume) pulling a thread out of a
# tangle. Geometry in a 176x112 viewBox. Running it writes out.json and a
# preview.png next to this file (both git-ignored):
#   python -I sketch.py [seed]      (seed 4 = the one on the site)
# then gen.py turns it into the Astro component.
import math, json, sys
from PIL import Image, ImageDraw

def rnd(i,k):
    x=math.sin(i*12.9898+k*78.233)*43758.5453; return x-math.floor(x)

def catmull(pts, n=6):
    if len(pts)<3: return list(pts)
    P=[pts[0]]+list(pts)+[pts[-1]]; out=[]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        for k in range(n):
            t=k/n;t2=t*t;t3=t2*t
            out.append(tuple(0.5*((2*p1[j])+(-p0[j]+p2[j])*t+(2*p0[j]-5*p1[j]+4*p2[j]-p3[j])*t2+(-p0[j]+3*p1[j]-3*p2[j]+p3[j])*t3) for j in (0,1)))
    out.append(pts[-1]); return out

f=lambda v: f"{v:.1f}".rstrip('0').rstrip('.')
def smooth(pts):
    d=f"M{f(pts[0][0])} {f(pts[0][1])}"
    P=[pts[0]]+list(pts)+[pts[-1]]
    for i in range(1,len(P)-2):
        p0,p1,p2,p3=P[i-1],P[i],P[i+1],P[i+2]
        d+=f"C{f(p1[0]+(p2[0]-p0[0])/6)} {f(p1[1]+(p2[1]-p0[1])/6)} {f(p2[0]-(p3[0]-p1[0])/6)} {f(p2[1]-(p3[1]-p1[1])/6)} {f(p2[0])} {f(p2[1])}"
    return d

# ---------------- figure (lines; 'fill' shapes get a light ink tint)
FIG = [
 # head + hair
 ('head', [(25,8),(31,10),(33,16),(31,22),(25,25),(19,23),(16,17),(18,11),(24,8),(27,8.5)], 'tint'),
 ('hair', [(16.5,14),(18,9),(22,6),(27,5.5),(31,7),(33.5,11),(32,10),(29,8.5),(26,9.5),(22,8.8),(19,11.5),(17.5,15)], 'ink'),
 ('ear',  [(18.6,16),(17.2,17.6),(18.4,19.6)], None),
 ('eye',  [(29.2,15.2),(29.8,15.6)], None),
 ('nose', [(32.6,15.6),(34.6,18.2),(32.4,19)], None),
 ('mouth',[(29.4,21.4),(31.4,21)], None),
 # neck
 ('neck', [(23,25),(23.6,28.5)], None), ('neck2', [(28,24.4),(28.8,28)], None),
 # torso (jacket), leaning back: shoulders left of hips
 ('torso', [(17,30),(23,28),(30,28.5),(34,31),(36,40),(37.5,50),(37,58),(29,59.5),(22,58.5),(19,50),(16.5,40),(16,33),(17,30)], 'tint'),
 ('zip', [(30.5,29.5),(32,40),(33,50),(33.4,58.5)], None),
 ('pocket', [(22,48),(27,47.4)], None),
 ('hatch1', [(18,36),(20.5,33)], None), ('hatch2', [(18.4,40),(21.4,36.4)], None), ('hatch3', [(18.8,44.2),(22,40.6)], None), ('hatch4', [(19.4,48.4),(21.6,45.8)], None),
 # arms reaching right to the thread (two outlines each = volume)
 ('arm1a', [(29,30),(38,34),(47,38.5),(57,41.5)], None),
 ('arm1b', [(31.5,35.5),(40,39.5),(48,43),(56.5,46)], None),
 ('arm2a', [(33,38),(42,43),(50,47),(57.5,49)], None),
 ('arm2b', [(35,43.5),(43,47.5),(50.5,51),(57,53)], None),
 ('hand1', [(56.5,41),(60.5,40.6),(62.4,43),(61,46.2),(57,46.4)], 'tint'),
 ('hand2', [(57,48.6),(61,48.4),(62.6,51),(61,53.6),(57,53.2)], 'tint'),
 # legs: braced, feet ahead (to the right), pulling
 ('leg1a', [(30,59),(39,70),(45,82),(48,92)], None),
 ('leg1b', [(37,58.5),(45,68),(51,80),(54.5,91)], None),
 ('leg2a', [(21.5,58.5),(23,72),(22,84),(21,94)], None),
 ('leg2b', [(28.5,59.5),(29.4,72),(28.6,84),(28,94)], None),
 ('shoe1', [(47,92),(54.5,90.5),(60,92.5),(60.5,96),(52,97),(46.5,96.4),(47,92)], 'ink'),
 ('shoe2', [(20.5,94),(28,93.6),(33,95.4),(33,98.6),(25,99),(19.6,98.4),(20.5,94)], 'ink'),
 ('lhatch1', [(23,74),(25,70.6)], None), ('lhatch2', [(23.2,79),(25.4,75.4)], None), ('lhatch3', [(22.8,84),(25,80.4)], None),
 # ground
 ('ground', [(8,100),(30,99.6),(60,99.8),(76,99.4)], None),
]

# ---------------- thread + tangle
def tangle(seed=4):
    # taut: pulled straight from the hands, only a slight sag
    hx,hy=lean([(61.5,47.2)])[0]
    pts=[(hx,hy),(hx+14,hy+2.2),(hx+30,hy+4.4),(hx+44,hy+6.2),(116,55)]
    cx,cy,rx,ry=146,60,25,21
    x,y=pts[-1]; ang=-0.1; turn=0.0
    for i in range(400):
        # turn rate wanders: long arcs, tight curls, reversals
        turn += (rnd(seed,i)-0.5)*0.18
        turn = max(-0.42,min(0.42,turn))
        # steer back inside the ellipse
        dx,dy=(x-cx)/rx,(y-cy)/ry
        if dx*dx+dy*dy>0.6:
            to=math.atan2(cy-y,cx-x); diff=(to-ang+math.pi)%(2*math.pi)-math.pi
            ang+=diff*0.35
        ang+=turn
        step=1.6
        x+=math.cos(ang)*step; y+=math.sin(ang)*step
        if i%2==0: pts.append((x,y))
    # loose end out to the right/down
    pts += [(x+5,y+4),(x+11,y+3),(x+16,y+9),(x+22,y+10)]
    return pts

LEAN=math.radians(-9); OX,OY=40,99
def lean(p):
    return [(OX+(x-OX)*math.cos(LEAN)-(y-OY)*math.sin(LEAN), OY+(x-OX)*math.sin(LEAN)+(y-OY)*math.cos(LEAN)) for x,y in p]
FIG=[(n,(p if n=='ground' else lean(p)),fl) for n,p,fl in FIG]
import os
HERE = os.path.dirname(os.path.abspath(__file__))
T = tangle(int(sys.argv[1]) if len(sys.argv)>1 else 4)

def render(path=None, S=6, ink=(230,194,154), bg=(24,18,16)):
    W,H=220*S,110*S
    im=Image.new('RGB',(W,H),bg); d=ImageDraw.Draw(im)
    tint=tuple(int(ink[i]*0.3+bg[i]*0.7) for i in range(3))
    for name,p,fill in FIG:
        q=[(a*S,b*S) for a,b in (catmull(p) if len(p)>2 else p)]
        if fill=='tint': d.polygon(q,fill=tint)
        if fill=='ink': d.polygon(q,fill=ink)
        d.line(q,fill=ink,width=int(1.3*S/2),joint='curve')
    # thread: segment by segment, each over a bg halo -> over/under gaps
    C=catmull(T,4)
    seg=10
    for i in range(0,len(C)-1,seg):
        s=[(a*S,b*S) for a,b in C[i:i+seg+1]]
        d.line(s,fill=bg,width=int(4.2*S/2),joint='curve')
        d.line(s,fill=ink,width=int(1.3*S/2),joint='curve')
    d.text((135*S,100*S),'AI safety',fill=ink)
    im=im.resize((W//3,H//3),Image.LANCZOS); im.save(path or os.path.join(HERE, 'preview.png'))
render()
json.dump({'fig':[(n,smooth(p) if len(p)>2 else f"M{f(p[0][0])} {f(p[0][1])}L{f(p[1][0])} {f(p[1][1])}",fl) for n,p,fl in FIG],'thread':[ [list(map(lambda v: round(v,1),pt)) for pt in T] ]}, open(os.path.join(HERE,'out.json'),'w'))
print(len(T))
