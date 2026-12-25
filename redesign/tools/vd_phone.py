"""Builds vd-in-hand-800/1200.webp (opening of Vende Digital): the phone photo with story 2 on its screen and edges that melt into the page's dark.
Run from redesign/: python3 tools/vd_phone.py <original photo, 1200x822 (Framer bjp5AYhhOTWgFNkdDKuQa7F03c.png)>"""
import sys
import numpy as np
from PIL import Image, ImageDraw
im = Image.open(sys.argv[1]).convert('RGB'); W, H = im.size; K = 3
Q = np.array([(436.03, 302.38), (647.98, 220.47), (822.98, 671.59), (615.65, 765.52)])   # the screen, measured
c = Q.mean(0); R = 27; pts = []
for i in range(4):   # the old screen goes black: rounded, a hair larger
    p, a, b = Q[i], Q[i - 1], Q[(i + 1) % 4]; u = (a - p) / np.linalg.norm(a - p); v = (b - p) / np.linalg.norm(b - p); p = p - (u + v) * 1.2
    pts += [tuple(((1 - t) ** 2 * (p + u * R) + 2 * t * (1 - t) * p + t * t * (p + v * R)) * K) for t in np.linspace(0, 1, 24)]
big = im.resize((W * K, H * K), Image.LANCZOS); m = Image.new('L', big.size); ImageDraw.Draw(m).polygon(pts, fill=255); big.paste((3, 4, 5), mask=m)
# the story, where the live version puts it (750 x 1617 points: status bar, 9:16 story, reply bar)
S = Image.new('RGBA', (750, 1617)); st = Image.open('a-v3/assets/img/vd-story-2-1080.webp').convert('RGB').resize((750, 1333), Image.LANCZOS); r = Image.new('L', st.size); ImageDraw.Draw(r).rounded_rectangle((0, 0, 749, 1332), 16, fill=255); S.paste(st, (0, 88), r)
A = []
for (x, y), (u, v) in zip(Q * K, [(0, 0), (750, 0), (750, 1617), (0, 1617)]): A += [[x, y, 1, 0, 0, 0, -u * x, -u * y, -u], [0, 0, 0, x, y, 1, -v * x, -v * y, -v]]
h = np.linalg.svd(np.array(A, float))[2][-1]; h /= h[8]; S = S.transform(big.size, Image.PERSPECTIVE, tuple(h[:8]), Image.BICUBIC); big.paste(S, (0, 0), S)
im = big.resize((W, H), Image.LANCZOS)
y, x = np.mgrid[:H, :W].astype(float); s = lambda d, n: np.clip(d / n, 0, 1); e = np.minimum.reduce([s(x, 90), s(W - 1 - x, 110), s(y, 90), s(H - 1 - y, 72)]); e = (e * e * (3 - 2 * e))[..., None]
out = Image.fromarray((np.asarray(im) * e + np.array([13, 18, 22]) * (1 - e)).round().astype('uint8'))
for w in (800, 1200): out.resize((w, round(H * w / W)), Image.LANCZOS).save(f'a-v3/assets/img/vd-in-hand-{w}.webp', quality=88)
