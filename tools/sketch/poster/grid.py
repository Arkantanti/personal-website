# Enlarge a region of the reference image with a labelled pixel grid, to read
# coordinates off it:  python -I grid.py <img> <out.png> x0 y0 x1 y1 scale
import sys
from PIL import Image, ImageDraw, ImageFilter
src, out, x0, y0, x1, y1, scale = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:8])
im = Image.open(src).convert('RGB')
print('size', im.size)
c = im.crop((x0, y0, x1, y1)).resize(((x1-x0)*scale, (y1-y0)*scale), Image.LANCZOS)
d = ImageDraw.Draw(c)
for x in range((x0//20+1)*20, x1, 20):
    X = (x-x0)*scale
    d.line([(X,0),(X,c.height)], fill=(0,255,255) if x%100 else (255,0,255), width=1)
    d.text((X+2,2), str(x), fill=(255,0,255))
for y in range((y0//20+1)*20, y1, 20):
    Y = (y-y0)*scale
    d.line([(0,Y),(c.width,Y)], fill=(0,255,255) if y%100 else (255,0,255), width=1)
    d.text((2,Y+2), str(y), fill=(255,0,255))
c.save(out)
