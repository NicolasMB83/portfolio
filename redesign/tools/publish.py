"""Writes the live site into a folder (a checkout of `main`).

    python3 redesign/tools/publish.py <folder>

The folder keeps what lives there and is still used or linked from elsewhere (KEEP); everything else is replaced.
It never commits or pushes. Only the assets the pages use are copied."""
import os, pathlib, re, shutil, subprocess, sys
HERE = pathlib.Path(__file__).resolve().parent
A3, REPO = HERE.parent / 'a-v3', HERE.parent.parent
KEEP = ['.git', 'ads', 'case-studies', 'ibb-sigo.lottie', 'assets/cv', 'assets/link-to-behance']   # banners, SIGO video, CV, and files other sites link to
dst = pathlib.Path(sys.argv[1]).resolve()
assert (dst / '.git').exists() and dst != REPO, 'give a checkout of main, not this repository'

for p in list(dst.iterdir()):
    if p.name in KEEP: continue
    if p.name == 'assets':
        for q in list(p.iterdir()):
            if f'assets/{q.name}' not in KEEP: shutil.rmtree(q) if q.is_dir() else q.unlink()
        continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
for p in dst.rglob('.DS_Store'):
    if '.git' not in p.parts: p.unlink()
# styles and scripts first: the build reads them for its version number
(dst / 'assets').mkdir(exist_ok=True)
for f in (*A3.glob('assets/*.css'), *A3.glob('assets/*.js')): shutil.copy2(f, dst / 'assets' / f.name)
subprocess.run([sys.executable, str(HERE / 'build.py')], env={**os.environ, 'PUBLISH_TO': str(dst)}, check=True, stdout=subprocess.DEVNULL)
# then whatever the pages, styles and scripts name
texts = [p.read_text() for p in (*dst.glob('*.html'), *dst.glob('*/index.html'), *dst.glob('es/*/index.html'), *dst.glob('assets/*.css'), *dst.glob('assets/*.js'))]
names = {pathlib.Path(n).name for t in texts for n in re.findall(r'[\w@./-]+\.(?:webp|png|jpg|svg|gif|ico|woff2|json|js|css|mp4|webm|avif)', t)}
n = 0
for f in A3.glob('assets/**/*'):
    if f.is_file() and f.suffix not in ('.css', '.js') and f.name in names or f.parent.name == 'vendor' and f.name in names:
        to = dst / f.relative_to(A3); to.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, to); n += 1
print(f'{n} assets, {sum(1 for _ in dst.rglob("*.html"))} pages, in {dst}')
