"""Images for the Deck Text Randomizer case (own product, so the files may live in the repo).

    python3 redesign/tools/dtr_images.py /path/to/exports "/path/to/Herramientas PPT/deck_randomizer/app_icon.png"

The exports are PNG screenshots of the owner's Figma file "Randomizer" (fileKey wwwx2yedyc0C1pPvNsmtC9),
taken through the Figma MCP. Node → file:
    1:2      s1-wire.png     first wireframe (blue)
    47:74    s2-bw.png       black and white, one mode at a time
    55:384   s3-lime.png     lime accent, mode grid, "BACCONIZE!"
    61:1841  s4-loaded.png   "LOADED" state, icon row, "SHUFFLE IT"
    92:2044  s5-final.png    yellow system, three toggle tiles, "LATINIZE"
    83:1145  store-cover.png Gumroad cover
    116:238, 116:259, 116:281  i1.png, i2.png, i3.png  icon studies
The shipped icon is app_icon.png from the app's source folder.
Writes WebP into a-v3/assets/img and the entries into parts/img-manifest.json.
If an image changes, change its name too (one-year cache).
"""
import json, pathlib, sys
from PIL import Image

TOOLS = pathlib.Path(__file__).resolve().parent
IMG = TOOLS.parent / 'a-v3' / 'assets' / 'img'
MAN = TOOLS / 'parts' / 'img-manifest.json'

JOBS = [('s1-wire', 'dtr-step-wire', [402]), ('s2-bw', 'dtr-step-bw', [402]), ('s3-lime', 'dtr-step-lime', [402]),
        ('s4-loaded', 'dtr-step-loaded', [402]), ('s5-final', 'dtr-step-final', [402]),
        ('store-cover', 'dtr-cover', [640, 1005]),
        ('i1', 'dtr-icon-study-1', [300, 600]), ('i2', 'dtr-icon-study-2', [300, 600]), ('i3', 'dtr-icon-study-3', [300, 600])]


def save(im, name, widths):
    for w in widths:
        h = round(im.height * w / im.width)
        im.resize((w, h), Image.LANCZOS).save(IMG / f'{name}-{w}.webp', quality=88, method=6)
    return {'name': name, 'w': widths[-1], 'h': round(im.height * widths[-1] / im.width), 'sizes': widths}


if __name__ == '__main__':
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1])
    man = json.loads(MAN.read_text())
    entries = [save(Image.open(src / f'{f}.png').convert('RGB'), n, ws) for f, n, ws in JOBS]
    entries.append(save(Image.open(sys.argv[2]).convert('RGBA'), 'dtr-app-icon', [300, 600]))
    for e in entries:
        man[f'local:{e["name"]}'] = e
        print('wrote', e)
    MAN.write_text(json.dumps(man, indent=1, ensure_ascii=False) + '\n')
