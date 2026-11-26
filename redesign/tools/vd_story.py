"""Images for the Vende Digital story player (hand mockup, Instagram avatar, story circles).

    python3 redesign/tools/vd_story.py /path/to/minimal-iphone-x-hand-mockup.png

The hand comes from Craftwork's "Minimal iPhone X Hand Mockup" (Simple Mockups, asset 69547,
Craftwork Commercial License). The original file is licensed to the owner and is NOT kept in this
repo; only the processed WebP served by the site is. The avatar and the circles are cut from the
stories themselves. Writes WebP into a-v3/assets/img and the entries into parts/img-manifest.json.
If an image changes, change its name too (one-year cache).
"""
import json, pathlib, sys
from PIL import Image, ImageDraw, ImageFilter

TOOLS = pathlib.Path(__file__).resolve().parent
IMG = TOOLS.parent / 'a-v3' / 'assets' / 'img'
MAN = TOOLS / 'parts' / 'img-manifest.json'

# Hand: crop around the phone (the wrist runs off the bottom) and cut the flat studio backdrop.
# Screen inside this crop (used by site.css .story-hand .ig): left 21.05 %, top 6.205 %, width 49.77 %, height 60.83 %.
HAND_CROP = (1710, 400, 3430, 3333)


def save(im, name, widths):
    out = {}
    for w in widths:
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(IMG / f'{name}-{w}.webp', quality=86, method=6)
    return {'name': name, 'w': widths[-1], 'h': round(im.height * widths[-1] / im.width), 'sizes': widths}


def hand(src):
    im = Image.open(src).convert('RGB').crop(HAND_CROP)
    mask = im.convert('L')
    w, h = mask.size
    for seed in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1), (w // 2, 0)]:
        ImageDraw.floodfill(mask, seed, 0, thresh=3)
    alpha = mask.point(lambda v: 0 if v == 0 else 255).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1.4))
    im.putalpha(alpha)
    return save(im, 'vd-hand', [480, 960])


def avatar():
    st = Image.open(IMG / 'vd-story-1-1080.webp').convert('RGB')
    box = st.crop((396, 182, 523, 289))   # the MinTIC block at the top of the story
    sq = Image.new('RGB', (140, 140), box.getpixel((4, 4)))
    sq.paste(box, ((140 - box.width) // 2, (140 - box.height) // 2))
    return save(sq, 'vd-ig-avatar', [96])


def circles():
    out = []
    for k in (1, 2, 3):
        st = Image.open(IMG / f'vd-story-{k}-1080.webp').convert('RGB')
        out.append(save(st.crop((0, 840, 1080, 1920)), f'vd-story-circle-{k}', [144]))
    return out


if __name__ == '__main__':
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    man = json.loads(MAN.read_text())
    for entry in [hand(sys.argv[1]), avatar(), *circles()]:
        man[f'local:{entry["name"]}'] = entry
        print('wrote', entry)
    MAN.write_text(json.dumps(man, indent=1, ensure_ascii=False) + '\n')
