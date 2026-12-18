"""Rebuild Units 4–5 and put them into the app without touching the rest of book.js / teacher.js.
book.js and teacher.js are the source for these units (later corrections were made there), so this script only
re-renders the pages, updates their image versions and hotspots, applies fix45 to the exercises and notes,
rebuilds the Teacher's Book PDFs from the notes in teacher.js and makes the sharp copies.
Run:  python3 src/book/integrate45.py 4        (or 5, or 4 5)"""
import sys, os, json, re, shutil, hashlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit, fix45, unit4, unit5, content4, content5, tb
from render import render, pdf
from pypdf import PdfWriter, PdfReader

SEL = [int(a) for a in sys.argv[1:]] or [4, 5]
MOD = {4: (unit4, content4, 'Meetings', range(42, 52), 47), 5: (unit5, content5, 'Phone & Video Calls', range(52, 62), 61)}
PAGES_DIR = os.path.join(ROOT, 'pages'); TMP = '/tmp/bep-build45'; os.makedirs(TMP, exist_ok=True)

# 1 · pages
pages = [(f'p{n:03d}', kit.doc(fn())) for u in SEL for n, fn, _ in MOD[u][0].PAGES]
spots = render(pages, TMP)
for name, _ in pages: shutil.copy(os.path.join(TMP, name + '.jpg'), os.path.join(PAGES_DIR, name + '.jpg'))
print('pages', len(pages))

# 2 · book.js: image versions, hotspots, exercises
def V(path): return f'{path}?v={hashlib.md5(open(os.path.join(ROOT, path), "rb").read()).hexdigest()[:8]}'
src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
head, js = src.split('const BOOK = ', 1)
BOOK = json.loads(js.strip().rstrip(';'))
for u in SEL:
    bu = BOOK['units'][u - 1]
    old = {int(re.search(r'pages/p(\d+)\.jpg', p['img']).group(1)): p for p in bu['pages']}
    new = []
    for n, _, lab in MOD[u][0].PAGES:
        e = dict(old.get(n, {})); [e.pop(k, None) for k in ('hotspots', 'hd', 'vec')]
        e['img'] = V(f'pages/p{n:03d}.jpg'); e.setdefault('label', f'p. {n} · {lab}')
        if spots.get(f'p{n:03d}'): e['hotspots'] = spots[f'p{n:03d}']
        new.append(e)
    bu['pages'] = new
    bu['exercises'] = fix45.fix_ex(bu['exercises'], u)
    missing = {h['ex'] for p in new for h in p.get('hotspots', []) if h.get('ex') and h['ex'] not in bu['exercises']}
    missing |= {h['lex'] for p in new for h in p.get('hotspots', []) if h.get('lex') and h['lex'] not in bu['exercises']}
    if missing: print('WARNING hotspots without exercise:', u, sorted(missing))
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')

# 3 · teacher.js
tsrc = open(os.path.join(ROOT, 'teacher.js'), encoding='utf-8').read()
thead, tjs = tsrc.split('const TEACH = ', 1)
TEACH = fix45.fix_teach(json.loads(tjs.strip().rstrip(';')))
open(os.path.join(ROOT, 'teacher.js'), 'w', encoding='utf-8').write(thead + 'const TEACH = ' + json.dumps(TEACH, ensure_ascii=False) + ';\n')

# 4 · Teacher's Book PDFs from the notes in teacher.js (the same notes the app shows)
OUT = os.path.join(ROOT, 'teacher')
for u in (4, 5):
    m, c, title, nums, t0 = MOD[u]
    c.PAGES = TEACH[str(u)]['pages']
    full = os.path.join(OUT, f'TB-{u}-notes.pdf')
    pdf(tb.tdoc(tb.build(u, title, c, {str(n): os.path.join(PAGES_DIR, f'p{n:03d}.jpg') for n in nums}, t0)), full)
    r = PdfReader(full)
    for name, rng in (('photocopiables', [11]), ('test', [12, 13])):
        w = PdfWriter(); [w.add_page(r.pages[i]) for i in rng]; w.write(os.path.join(OUT, f'TB-{u}-{name}.pdf'))
w = PdfWriter()
for u in (4, 5):
    for p in PdfReader(os.path.join(OUT, f'TB-{u}-notes.pdf')).pages: w.add_page(p)
w.write(os.path.join(OUT, 'TB-units4-5.pdf'))

# 5 · sharp copies
subprocess.run([sys.executable, os.path.join(HERE, 'hires.py'), *[str(n) for u in SEL for n, _, _ in MOD[u][0].PAGES]], check=True)
print('done')
