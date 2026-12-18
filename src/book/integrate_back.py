"""Rebuild only the front and back pages of the book (front matter, grammar overview, wordlist, audioscripts)
and put them into the app: page images, book.js entries of the 'intro' and 'extras' sections, sharp copies.
It does not touch the units, the exercises or the Teacher's Book.
Run:  python3 src/book/integrate_back.py                 (all front and back pages)
      python3 src/book/integrate_back.py 144 151 167     (only some pages)
      python3 src/book/integrate_back.py --dry /tmp/x    (render to a folder, change nothing)"""
import sys, os, json, re, shutil, hashlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit, frontmatter, back13, extras, extras2
from render import render

args = sys.argv[1:]
dry = args[args.index('--dry') + 1] if '--dry' in args else None
sel = {int(a) for a in args if a.isdigit()}
ALL = [(n, fn, lab) for m in (frontmatter, back13, extras, extras2) for n, fn, lab in m.PAGES]
todo = [(n, fn, lab) for n, fn, lab in ALL if not sel or n in sel]
out = dry or '/tmp/bep-back'; os.makedirs(out, exist_ok=True)
pages = [(f'p{n:03d}', kit.doc(fn())) for n, fn, _ in todo]
spots = render(pages, out)
print('pages', len(pages))
if dry: sys.exit()

for name, _ in pages: shutil.copy(os.path.join(out, name + '.jpg'), os.path.join(ROOT, 'pages', name + '.jpg'))
def V(path): return f'{path}?v={hashlib.md5(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]}'
src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
head, js = src.split('const BOOK = ', 1)
BOOK = json.loads(js.strip().rstrip(';'))
labs = {n: lab for n, _, lab in todo}
def num(p): return int(re.search(r'pages/p(\d+)\.jpg', p['img']).group(1))
for bu in BOOK['units']:
    if bu.get('kind') not in ('intro', 'extras'): continue
    have = {num(p) for p in bu['pages']}
    new = []
    for p in bu['pages']:
        n = num(p)
        if n in labs:
            e = {k: v for k, v in p.items() if k not in ('hd', 'vec', 'hotspots')}
            e['img'] = V(f'pages/p{n:03d}.jpg')
            if spots.get(f'p{n:03d}'): e['hotspots'] = spots[f'p{n:03d}']
            p = e
        new.append(p)
    if bu.get('kind') == 'extras':   # pages that are new to the book (e.g. a longer wordlist)
        for n, lab in labs.items():
            if n >= 144 and n not in have: new.append({'img': V(f'pages/p{n:03d}.jpg'), 'label': f'p. {n} · {lab}'})
        new.sort(key=num)
    bu['pages'] = new
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')
subprocess.run([sys.executable, os.path.join(HERE, 'hires.py'), *[str(n) for n, _, _ in todo]], check=True)
print('done')
