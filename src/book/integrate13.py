"""Build the first pages, Units 1–3, Review 1 and their back-of-book pages (pp. 1–41, 144–145, 156–158) from HTML
and put them into the app: page images, book.js (pages, hotspots, tracks, exercises), teacher.js and the sharp copies.
Run:  python3 src/book/integrate13.py                 (everything)
      python3 src/book/integrate13.py frontmatter back13   (only some modules: frontmatter unit1 unit2 unit3 review1 back13)"""
import sys, os, json, re, shutil, hashlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit, content13
import frontmatter, unit1, unit2, unit3, review1, back13
from render import render

PAGES_DIR = os.path.join(ROOT, 'pages'); TMP = '/tmp/bep-build13'; os.makedirs(TMP, exist_ok=True)
ALL = [frontmatter, unit1, unit2, unit3, review1, back13]
MODS = [m for m in ALL if not sys.argv[1:] or m.__name__ in sys.argv[1:]]

# 1 · book.js data first (the audioscript pages read the corrected tracks from it)
def V(path):
    return f'{path}?v={hashlib.md5(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]}'
src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
head, js = src.split('const BOOK = ', 1)
BOOK = json.loads(js.strip().rstrip(';'))
for u in (1, 2, 3):
    bu = BOOK['units'][u - 1]
    bu['tracks'] = [content13.fix_track(t) for t in bu['tracks']]
    bu['exercises'] = content13.fix_ex(bu['exercises'])
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')

# 2 · render the pages
pages = [(f'p{n:03d}', kit.doc(fn())) for m in MODS for n, fn, _ in m.PAGES]
spots = render(pages, TMP)
for name, _ in pages: shutil.copy(os.path.join(TMP, name + '.jpg'), os.path.join(PAGES_DIR, name + '.jpg'))
print('pages', len(pages))

# 3 · book.js pages (image version, labels, hotspots)
def num(p): return int(re.search(r'pages/p(\d+)\.jpg', p['img']).group(1))
def entry(n, lab, old=None):
    e = dict(old or {}); e.pop('hd', None); e.pop('vec', None); e.pop('hotspots', None)
    e['img'] = V(f'pages/p{n:03d}.jpg'); e['label'] = lab
    if spots.get(f'p{n:03d}'): e['hotspots'] = spots[f'p{n:03d}']
    return e
for u, mods in ((1, [unit1]), (2, [unit2]), (3, [unit3, review1])):
    if not any(m in MODS for m in mods): continue
    BOOK['units'][u - 1]['pages'] = [entry(n, f'p. {n} · {lab}') for m in mods for n, _, lab in m.PAGES]
for bu in BOOK['units']:
    if bu.get('kind') in ('intro', 'extras'):
        new = {n for m in (frontmatter, back13) if m in MODS for n, _, _ in m.PAGES}
        bu['pages'] = [entry(num(p), p['label'], p) if num(p) in new else p for p in bu['pages']]
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')

# 4 · teacher.js: Connected before Writing, corrected answers
tsrc = open(os.path.join(ROOT, 'teacher.js'), encoding='utf-8').read()
thead, tjs = tsrc.split('const TEACH = ', 1)
TEACH = content13.fix_teach(json.loads(tjs.strip().rstrip(';')))
open(os.path.join(ROOT, 'teacher.js'), 'w', encoding='utf-8').write(thead + 'const TEACH = ' + json.dumps(TEACH, ensure_ascii=False) + ';\n')

# 5 · sharp copies (WebP 1920/2560 + vector SVG) for every rebuilt page
nums = [str(n) for m in MODS for n, _, _ in m.PAGES]
subprocess.run([sys.executable, os.path.join(HERE, 'hires.py'), *nums], check=True)
print('done')
