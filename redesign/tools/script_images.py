"""The covers of the two Illustrator scripts, from their Gumroad pages (icol.gumroad.com), as local WebP.
Usage: python3 tools/script_images.py <ultimate-grid cover> <facebook cover>. A changed image needs a new name (one-year cache)."""
import json, pathlib, sys
from PIL import Image
HERE = pathlib.Path(__file__).resolve().parent
IMG, MAN = HERE.parent / 'a-v3/assets/img', HERE / 'parts/img-manifest.json'
man = json.loads(MAN.read_text())
for src, name in zip(sys.argv[1:3], ('script-grid', 'script-facebook')):
    im = Image.open(src).convert('RGB'); W, H = im.size; sizes = [640, 960, W]
    for w in sizes:
        (im if w == W else im.resize((w, round(H * w / W)), Image.LANCZOS)).save(IMG / f'{name}-{w}.webp', quality=86, method=6)
    man[f'local:{name}'] = {'name': name, 'w': W, 'h': H, 'sizes': sizes}
MAN.write_text(json.dumps(man, ensure_ascii=False, indent=1))
