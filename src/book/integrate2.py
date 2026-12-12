"""Build Units 6–12 (+ Reviews 2–4) and put everything into the app: page images, unit cards, book.js, teacher.js,
Teacher's Book PDFs and the back-of-book pages.
Run:  python3 src/book/integrate2.py            (all units)
      python3 src/book/integrate2.py 6 7        (only some units; the back-of-book pages are rebuilt every time)"""
import sys, os, json, re, shutil, hashlib, importlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit, tb, extras2
from render import render, pdf, CHROME
from playwright.sync_api import sync_playwright
from pypdf import PdfWriter, PdfReader

TITLES = {6: 'Business Travel & Events', 7: 'Customer Service', 8: 'Products & Services', 9: 'Marketing & Sales',
          10: 'Negotiating', 11: 'Presentations', 12: 'Leadership & Career Development'}
T0 = {6: 75, 7: 93, 8: 107, 9: 121, 10: 139, 11: 153, 12: 167}     # first Teacher's Book page (T75 …), after Units 4–5
SEL = [int(a) for a in sys.argv[1:]] or list(TITLES)
PAGES_DIR = os.path.join(ROOT, 'pages'); TMP = '/tmp/bep-build2'; os.makedirs(TMP, exist_ok=True)
U = {u: (importlib.import_module(f'unit{u}'), importlib.import_module(f'content{u}')) for u in TITLES}

# 1 · Student's Book pages (+ back of the book)
pages = [(f'p{n:03d}', kit.doc(fn())) for u in SEL for n, fn, _ in U[u][0].PAGES] + [(f'p{n:03d}', kit.doc(fn())) for n, fn, _ in extras2.PAGES]
spots = render(pages, TMP)
HOT_Y = {'u6a4b': 70.6}     # buttons moved by hand: the 4b button on p. 64 covered the end of the instruction
for lst in spots.values():
    for h in lst:
        if h.get('ex') in HOT_Y: h['y'] = HOT_Y[h['ex']]
for name, _ in pages: shutil.copy(os.path.join(TMP, name + '.jpg'), os.path.join(PAGES_DIR, name + '.jpg'))
print('pages', len(pages))

# 2 · unit cards (hero photo when it exists, otherwise the number and an icon)
ICONS = {6: '<path d="M10.5 3.5 12 3l1.5.5v6l7 4v2l-7-2v4l2 1.5v1.5L12 19l-3.5 1.5V19l2-1.5v-4l-7 2v-2l7-4z"/>',
         7: '<path d="M4 14v-3a8 8 0 0 1 16 0v3"/><rect x="2.5" y="13" width="4" height="6" rx="1.5"/><rect x="17.5" y="13" width="4" height="6" rx="1.5"/><path d="M19.5 19c0 1.5-2 2.5-5 2.5"/>',
         8: '<path d="M12 2 3 7v10l9 5 9-5V7z"/><path d="M3 7l9 5 9-5M12 12v10"/>',
         9: '<path d="M3 10v4h3l7 4V6L6 10z"/><path d="M16.5 9a4 4 0 0 1 0 6M19 6.5a7.5 7.5 0 0 1 0 11"/>',
         10: '<path d="M2 12l4-4 4 2 3-2 4 1 5 3-3 3-3-1-3 3c-1 1-2.5 1-3.5 0L7 15l-2 0z"/>',
         11: '<path d="M3 21h18M6 17v-5M11 17V8M16 17v-7M4 9l5-4 5 3 6-5"/>',
         12: '<circle cx="12" cy="12" r="9"/><path d="M15.5 8.5 13.5 13.5 8.5 15.5 10.5 10.5z"/>'}
def card(u):
    hero = next((os.path.join(kit.IMG, f'u{u}-hero.{e}') for e in ('jpg', 'png', 'webp', 'jpeg') if os.path.exists(os.path.join(kit.IMG, f'u{u}-hero.{e}'))), None)
    icon = f'<svg width="78" height="78" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[u]}</svg>'
    inner = (f'<img src="file://{hero}" style="width:640px;height:480px;object-fit:cover">' if hero else
             f'<div style="width:640px;height:480px;background:linear-gradient(135deg,#1f3a5c 0%,#13223a 55%,#13806f 100%);position:relative;overflow:hidden;font-family:Montserrat">'
             f'<div style="position:absolute;right:-30px;top:-60px;font:800 {420 if u < 10 else 330}px/1 Montserrat;color:rgba(232,160,56,.9)">{u}</div>'
             f'<div style="position:absolute;left:44px;bottom:56px;width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,#1ea898,#2a6fd6);display:flex;align-items:center;justify-content:center">{icon}</div></div>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 640, 'height': 480})
        f = os.path.join(TMP, f'card{u}.html'); open(f, 'w').write(f'<html><body style="margin:0">{inner}</body></html>')
        pg.goto('file://' + f); pg.evaluate('document.fonts.ready')
        pg.screenshot(path=os.path.join(PAGES_DIR, f'card-u{u}.jpg'), type='jpeg', quality=85); b.close()
for u in SEL: card(u)

# 3 · book.js
def V(path):
    h = hashlib.md5(open(os.path.join(ROOT, path), 'rb').read()).hexdigest()[:8]
    return f'{path}?v={h}'
src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
head, js = src.split('const BOOK = ', 1)
BOOK = json.loads(js.strip().rstrip(';'))
for u in SEL:
    mod, c = U[u]
    bu = BOOK['units'][u - 1]
    old = {t['id']: t.get('src', '') for t in bu.get('tracks', [])}
    for t in c.TRACKS:
        if old.get(t['id']): t['src'] = old[t['id']]          # keep recorded audio
    bu['pages'] = [dict({'img': V(f'pages/p{n:03d}.jpg'), 'label': f'p. {n} · {lab}'}, **({'hotspots': spots[f'p{n:03d}']} if spots.get(f'p{n:03d}') else {})) for n, _, lab in mod.PAGES]
    bu['tracks'] = c.TRACKS; bu['exercises'] = c.EX; bu['card'] = V(f'pages/card-u{u}.jpg')
ex_unit = next(x for x in BOOK['units'] if x.get('kind') == 'extras')
new = {n: lab for n, _, lab in extras2.PAGES}
ex_unit['pages'] = [p for p in ex_unit['pages'] if int(re.search(r'p(\d+)\.jpg', p['img']).group(1)) not in new]
ex_unit['pages'] += [{'img': V(f'pages/p{n:03d}.jpg'), 'label': f'p. {n} · {lab}'} for n, lab in new.items()]
ex_unit['pages'].sort(key=lambda p: int(re.search(r'p(\d+)\.jpg', p['img']).group(1)))
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')

# 4 · Teacher's Book PDFs + teacher.js
TDIR = os.path.join(ROOT, 'teacher')
def build_tb(u):
    mod, c = U[u]
    imgs = {str(n): os.path.join(PAGES_DIR, f'p{n:03d}.jpg') for n, _, _ in mod.PAGES}
    pages = tb.build(u, TITLES[u], c, imgs, T0[u])
    full = os.path.join(TDIR, f'TB-{u}-notes.pdf'); pdf(tb.tdoc(pages), full)
    r = PdfReader(full); n = len(r.pages); k = 1 + len(c.PAGES)          # overview + notes, then photocopiables, then test (2)
    for name, rng in (('photocopiables', [k]), ('test', [k + 1, k + 2])):
        w = PdfWriter(); [w.add_page(r.pages[i]) for i in rng]; w.write(os.path.join(TDIR, f'TB-{u}-{name}.pdf'))
    return n
counts = {u: build_tb(u) for u in SEL}
for name, us in (('6-9', (6, 7, 8, 9)), ('10-12', (10, 11, 12))):
    if all(os.path.exists(os.path.join(TDIR, f'TB-{u}-notes.pdf')) for u in us):
        w = PdfWriter()
        for u in us:
            for p in PdfReader(os.path.join(TDIR, f'TB-{u}-notes.pdf')).pages: w.add_page(p)
        w.write(os.path.join(TDIR, f'TB-units{name}.pdf'))
tsrc = open(os.path.join(ROOT, 'teacher.js'), encoding='utf-8').read()
thead, tjs = tsrc.split('const TEACH = ', 1)
TEACH = json.loads(tjs.strip().rstrip(';'))
for u in SEL:
    c = U[u][1]; block = '6-9' if u <= 9 else '10-12'
    tot = sum(len(PdfReader(os.path.join(TDIR, f'TB-{x}-notes.pdf')).pages) for x in ((6, 7, 8, 9) if u <= 9 else (10, 11, 12)) if os.path.exists(os.path.join(TDIR, f'TB-{x}-notes.pdf')))
    TEACH[str(u)] = {'overview': tb.overview_html(u, TITLES[u], c.OVERVIEW), 'pages': c.PAGES, 'resources': [
        {'title': f"Teacher's Book · Units {block.replace('-', '–')}", 'sub': f'Complete book · {tot} pages · PDF', 'file': f'teacher/TB-units{block}.pdf'},
        {'title': f"Unit {u} · teacher's notes", 'sub': f'{counts[u] - 3} pages · PDF', 'file': f'teacher/TB-{u}-notes.pdf'},
        {'title': f'Unit {u} · photocopiables', 'sub': 'Cut-out cards and games · PDF', 'file': f'teacher/TB-{u}-photocopiables.pdf'},
        {'title': f'Unit {u} · test + answer key', 'sub': '40 points · 30 min · PDF', 'file': f'teacher/TB-{u}-test.pdf'}]}
open(os.path.join(ROOT, 'teacher.js'), 'w', encoding='utf-8').write(thead + 'const TEACH = ' + json.dumps(TEACH, ensure_ascii=False) + ';\n')

# 5 · photo list for the author (all units 6–12, in one block per unit)
seen, lines = set(), ['# Fotos para las Unidades 6–12', '', 'Genera cada foto con tu IA, guárdala en `src/book/img/` con el nombre indicado (por ejemplo `u6-hero.jpg`) y vuelve a ejecutar `python3 src/book/integrate2.py`.', '']
for slot, desc, prompt in kit.PHOTOS:
    if slot in seen or not re.match(r'(u(6|7|8|9|10|11|12)-|r[234]-)', slot): continue
    seen.add(slot); lines += [f'## {slot}.jpg', f'*{desc}*', '', '```', prompt, '```', '']
open(os.path.join(HERE, 'photos-6-12.md'), 'w').write('\n'.join(lines))
print('done', counts)

# 6 · sharp copies for tablets and zoom (pages/hd/, 1920 and 2560 px): the pages just built, the unit cards and covers
import subprocess
nums = [str(n) for u in SEL for n, _, _ in U[u][0].PAGES] + [str(n) for n, _, _ in extras2.PAGES]
subprocess.run([sys.executable, os.path.join(HERE, 'hires.py'), *nums], check=True)
subprocess.run([sys.executable, os.path.join(HERE, 'cards_hd.py')], check=True)
