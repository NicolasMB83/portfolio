"""Images for the Colombia Tech Week & AI Summit case.

    python3 redesign/tools/ctw_images.py <folder>        (needs Pillow)

The folder holds copies of the owner's originals:
    jersey-close.jpg, back.png, agenda.png, tote.png   merch (a photo of the printed jersey and three mockups)
    op-1.png, ais-1.*          first page of each one-pager. The second pages are left out on purpose: prices and a contact
    job-1..3, wrapped-1..11    Colombia Tech Week social media
    ais-post-1..7, ais-basics-1..8, ais-revenue-1..6, ais-profiles-1..5   AI Summit carousels
    ais-mail-1..2, ais-deck-1..6   AI Summit mailings and presentation template
    card.png   the home page cover, rendered from proto-mockups/ctw-card.html
Writes WebP into a-v3/assets/img and the entries into parts/img-manifest.json.
If an image changes, change its name too (one-year cache)."""
import json, pathlib, sys
from PIL import Image, ImageOps

TOOLS = pathlib.Path(__file__).resolve().parent
IMG, MAN = TOOLS.parent / 'a-v3/assets/img', TOOLS / 'parts/img-manifest.json'


def save(im, name, widths, q=84):
    widths = [w for w in widths if w <= im.width] or [im.width]
    for w in widths: im.resize((w, round(im.height * w / im.width)), Image.LANCZOS).save(IMG / f'{name}-{w}.webp', quality=q, method=6)
    return {'name': name, 'w': widths[-1], 'h': round(im.height * widths[-1] / im.width), 'sizes': widths}


if __name__ == '__main__':
    if len(sys.argv) != 2: sys.exit(__doc__)
    src = pathlib.Path(sys.argv[1]); man = {k: v for k, v in json.loads(MAN.read_text()).items() if not k.startswith('local:ctw-')}
    for f in IMG.glob('ctw-*.webp'): f.unlink()   # only this case's own images, written again below

    def op(f): return ImageOps.exif_transpose(Image.open(next(src.glob(f + '.*')))).convert('RGB')
    out = [save(op('jersey-close'), 'ctw-jersey-close', [480, 960, 1400]), save(op('back'), 'ctw-jersey-back', [480, 960, 1400]),
           save(op('agenda'), 'ctw-agenda', [480, 960, 1400]), save(op('tote'), 'ctw-tote', [480, 960, 1600]),
           save(op('op-1'), 'ctw-one-pager-1', [480, 960, 1547]), save(op('ais-1'), 'ctw-ais-one-pager-1', [480, 595, 960, 1547], 90)]
    for name, n in (('job', 3), ('ais-post', 7), ('ais-basics', 8), ('ais-revenue', 6), ('ais-profiles', 5)):
        out += [save(op(f'{name}-{i}'), f'ctw-{name}-{i}', [480, 960]) for i in range(1, n + 1)]
    out += [save(op(f'wrapped-{i}'), f'ctw-wrapped-{i}', [400, 800] if i > 1 else [480, 960, 1440]) for i in range(1, 12)]
    out += [save(op(f'ais-mail-{i}'), f'ctw-ais-mail-{i}', [400, 600], 90) for i in (1, 2)]
    out += [save(op(f'ais-deck-{i}'), f'ctw-ais-deck-{i}', [480, 960, 1440]) for i in range(1, 7)]
    out += [save(op('card'), 'ctw-cover', [640, 960, 1600])]
    for e in out: man[f'local:{e["name"]}'] = e
    MAN.write_text(json.dumps(man, indent=1, ensure_ascii=False) + '\n')
    print(len(out), 'images')
