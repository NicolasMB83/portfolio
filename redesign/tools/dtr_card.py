"""Card image for Deck Text Randomizer (home cards): a macro "film still" of the real app.
The camera is tilted and close to the mode bar (Bacon ipsum picked), with shallow focus, warm key light,
vignette and grain, the same language as the film frame on the case page. The randomized slide sits far
behind, out of focus.
    python3 redesign/tools/dtr_card.py <app capture .webp/.png> <randomized slide .webp/.png>
Sources: captures of the real app running the fictional test deck (proto-mockups/img/dtr/app-02-bacon.webp
and slide-after-1.webp). Writes dtr-still-{640,1005,1600,2010}.webp and the manifest entry.
If it changes, change its name (one-year cache).
"""
import sys, math, json, pathlib, numpy as np
from PIL import Image, ImageFilter, ImageChops
SRC, SLIDE = sys.argv[1], sys.argv[2]
TOOLS = pathlib.Path(__file__).resolve().parent
IMG = TOOLS.parent / 'a-v3' / 'assets' / 'img'
MAN = TOOLS / 'parts' / 'img-manifest.json'
W, H = 2010, 1132
def coeffs(dst, src):
    A, b = [], []
    for (x, y), (u, v) in zip(dst, src):
        A += [[x, y, 1, 0, 0, 0, -u*x, -u*y], [0, 0, 0, x, y, 1, -v*x, -v*y]]; b += [u, v]
    return np.linalg.solve(np.array(A, float), np.array(b, float)).tolist()
def place(img, dst):
    w, h = img.size
    return img.transform((W, H), Image.PERSPECTIVE, coeffs(dst, [(0,0),(w,0),(w,h),(0,h)]), Image.BICUBIC)
# background: warm radial
yy, xx = np.mgrid[0:H, 0:W]
r = np.hypot((xx-W*0.62)/W, (yy-H*0.42)/H)
t = np.clip(r/0.75, 0, 1)[..., None]
bg = (np.array([62,46,22])*(1-t) + np.array([12,11,10])*t)
canvas = Image.fromarray(bg.astype('uint8'))
# far layer: randomized slide, small, very soft
sl = Image.open(SLIDE).convert('RGBA')
far = place(sl, [(-120,90),(760,40),(800,560),(-90,600)])
far = far.filter(ImageFilter.GaussianBlur(22))
canvas.paste(Image.blend(Image.new('RGB',(W,H)), far.convert('RGB'), 0.55), (0,0), far.split()[3])
# hero: the app, macro, tilted
app = Image.open(SRC).convert('RGBA'); app = app.resize((app.width*2, app.height*2), Image.LANCZOS)
aw, ah = app.size
s = 1.15
ang = math.radians(-9); fy = 415*2  # mode row in source (2x)
cx, cy = W*0.60, H*0.50
def P(u, v, persp):
    x, y = (u-aw/2)*s, (v-fy)*s
    k = 1 + persp * (u/aw - 0.5)  # right side nearer
    x, y = x*k, y*k
    return (cx + x*math.cos(ang) - y*math.sin(ang), cy + x*math.sin(ang) + y*math.cos(ang))
dst = [P(0,0,.22), P(aw,0,.22), P(aw,ah,.22), P(0,ah,.22)]
hero = place(app, dst)
# shadow
sh = hero.split()[3].filter(ImageFilter.GaussianBlur(40))
canvas = Image.composite(Image.new('RGB',(W,H),(0,0,0)), canvas, sh.point(lambda a: a*0.6))
# depth of field: sharp along the focal line, softer away
def focal_dist():
    (x1,y1),(x2,y2) = P(0,fy,.22), P(aw,fy,.22)
    nx, ny = -(y2-y1), (x2-x1); n = math.hypot(nx, ny)
    return np.abs((xx-x1)*nx + (yy-y1)*ny)/n
d = focal_dist()
levels = [0, 3, 7, 13, 20]
blurs = [np.asarray(hero.filter(ImageFilter.GaussianBlur(b)) if b else hero, float) for b in levels]
amt = np.clip((d-70)/110, 0, len(levels)-1.001)
i0 = np.floor(amt).astype(int); f = (amt-i0)[..., None]
stack = np.stack(blurs)
out = np.take_along_axis(stack, i0[None,...,None].repeat(4,-1), 0)[0]*(1-f) + np.take_along_axis(stack, (i0+1)[None,...,None].repeat(4,-1), 0)[0]*f
heroD = Image.fromarray(out.astype('uint8'), 'RGBA')
canvas.paste(heroD.convert('RGB'), (0,0), heroD.split()[3])
c = np.asarray(canvas, float)
# warm key light from upper right + vignette
lr = np.hypot((xx-W*0.85)/W, (yy+H*0.1)/H)
c += (np.array([70,45,10]) * np.clip(1-lr/0.9, 0, 1)[...,None]**2)
vig = np.clip(1 - (np.hypot((xx-W/2)/(W*0.62), (yy-H/2)/(H*0.62)))**2*0.55, 0.25, 1)[...,None]
c *= vig
c += np.random.default_rng(7).normal(0, 7, (H, W, 1))
canvas = Image.fromarray(np.clip(c,0,255).astype('uint8'))
for w in (640, 1005, 1600, 2010):
    canvas.resize((w, round(H * w / W)), Image.LANCZOS).save(IMG / f'dtr-still-{w}.webp', quality=86 if w <= 1005 else 70, method=6)
man = json.loads(MAN.read_text())
man.pop('local:dtr-card', None)
man['local:dtr-still'] = {'name': 'dtr-still', 'w': 2010, 'h': H, 'sizes': [640, 1005, 1600, 2010]}
MAN.write_text(json.dumps(man, indent=1, ensure_ascii=False) + '\n')
print('wrote dtr-still')
