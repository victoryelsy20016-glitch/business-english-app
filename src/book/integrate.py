"""Build Units 4–5 and put everything into the app: page images, cards, book.js, teacher.js, Teacher's Book PDFs.
Run:  python3 src/book/integrate.py      (from the repo root)"""
import sys, os, json, re, shutil, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit, content4, content5, unit4, unit5, extras
from render import render, CHROME
from playwright.sync_api import sync_playwright

PAGES_DIR = os.path.join(ROOT, 'pages'); TMP = '/tmp/bep-build'
os.makedirs(TMP, exist_ok=True)

# 1 · Student's Book pages
pages = [(f'p{n:03d}', kit.doc(fn())) for m in (unit4, unit5, extras) for n, fn, _ in m.PAGES]
spots = render(pages, TMP)
for name, _ in pages: shutil.copy(os.path.join(TMP, name + '.jpg'), os.path.join(PAGES_DIR, name + '.jpg'))

# 2 · Unit cards for the home screen (from the hero photo when it exists)
def card(u, title, icon_svg):
    hero = next((os.path.join(kit.IMG, f'u{u}-hero.{e}') for e in ('jpg', 'png', 'webp', 'jpeg') if os.path.exists(os.path.join(kit.IMG, f'u{u}-hero.{e}'))), None)
    inner = (f'<img src="file://{hero}" style="width:640px;height:480px;object-fit:cover">' if hero else
             f'<div style="width:640px;height:480px;background:linear-gradient(135deg,#1f3a5c 0%,#13223a 55%,#13806f 100%);position:relative;overflow:hidden;font-family:Montserrat">'
             f'<div style="position:absolute;right:-30px;top:-60px;font:800 420px/1 Montserrat;color:rgba(232,160,56,.9)">{u}</div>'
             f'<div style="position:absolute;left:44px;bottom:56px;width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,#1ea898,#2a6fd6);display:flex;align-items:center;justify-content:center">{icon_svg}</div></div>')
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 640, 'height': 480})
        f = os.path.join(TMP, f'card{u}.html'); open(f, 'w').write(f'<html><body style="margin:0">{inner}</body></html>')
        pg.goto('file://' + f); pg.evaluate('document.fonts.ready')
        pg.screenshot(path=os.path.join(PAGES_DIR, f'card-u{u}.jpg'), type='jpeg', quality=85); b.close()

ICON = lambda d: f'<svg width="78" height="78" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'
card(4, 'Meetings', ICON('<rect x="8" y="10" width="8" height="4" rx="1"/><circle cx="12" cy="6" r="1.6"/><circle cx="12" cy="18" r="1.6"/><circle cx="4.5" cy="12" r="1.6"/><circle cx="19.5" cy="12" r="1.6"/>'))
card(5, 'Phone & Video Calls', ICON('<rect x="2.5" y="6" width="13" height="12" rx="2.5"/><path d="M15.5 10.5l6-3.5v10l-6-3.5"/>'))

# 3 · book.js
src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
head, js = src.split('const BOOK = ', 1)
BOOK = json.loads(js.strip().rstrip(';'))

import hashlib
def V(path):   # pages/p042.jpg -> pages/p042.jpg?v=<hash>: when a page changes, phones download the new one
    h = hashlib.md5(open(os.path.join(ROOT, path), 'rb').read()).hexdigest()[:8]
    return f'{path}?v={h}'

def unit_pages(mod):
    return [dict({'img': V(f'pages/p{n:03d}.jpg'), 'label': f'p. {n} · {lab}'}, **({'hotspots': spots[f'p{n:03d}']} if spots[f'p{n:03d}'] else {})) for n, _, lab in mod.PAGES]

for k, mod, c in ((3, unit4, content4), (4, unit5, content5)):
    u = BOOK['units'][k]
    u['pages'] = unit_pages(mod); u['tracks'] = c.TRACKS; u['exercises'] = c.EX; u['card'] = V(f'pages/card-u{k + 1}.jpg')
    # keep previously recorded audio paths
ex_unit = next(u for u in BOOK['units'] if u.get('kind') == 'extras')
ex_unit['pages'] = [p for p in ex_unit['pages'] if not re.search(r'p(146|159|160)\.jpg', p['img'])]
for n, lab in ((146, 'Grammar overview'), (159, 'Audioscripts'), (160, 'Audioscripts')):
    ex_unit['pages'].append({'img': V(f'pages/p{n:03d}.jpg'), 'label': f'p. {n} · {lab}'})
ex_unit['pages'].sort(key=lambda p: int(re.search(r'p(\d+)\.jpg', p['img']).group(1)))
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')

# 4 · Teacher's Book PDFs + teacher.js
subprocess.run([sys.executable, os.path.join(HERE, 'build_tb.py'), os.path.join(ROOT, 'teacher'), PAGES_DIR], check=True)
import tb
tsrc = open(os.path.join(ROOT, 'teacher.js'), encoding='utf-8').read()
thead, tjs = tsrc.split('const TEACH = ', 1)
TEACH = json.loads(tjs.strip().rstrip(';'))
for u, title, c in ((4, 'Meetings', content4), (5, 'Phone & Video Calls', content5)):
    TEACH[str(u)] = {'overview': tb.overview_html(u, title, c.OVERVIEW), 'pages': c.PAGES, 'resources': [
        {'title': "Teacher's Book · Units 4–5", 'sub': 'Complete book · 28 pages · PDF', 'file': 'teacher/TB-units4-5.pdf'},
        {'title': f"Unit {u} · teacher's notes", 'sub': '14 pages · PDF', 'file': f'teacher/TB-{u}-notes.pdf'},
        {'title': f'Unit {u} · photocopiables', 'sub': 'Cut-out cards and games · PDF', 'file': f'teacher/TB-{u}-photocopiables.pdf'},
        {'title': f'Unit {u} · test + answer key', 'sub': '40 points · 30 min · PDF', 'file': f'teacher/TB-{u}-test.pdf'}]}
open(os.path.join(ROOT, 'teacher.js'), 'w', encoding='utf-8').write(thead + 'const TEACH = ' + json.dumps(TEACH, ensure_ascii=False) + ';\n')

# 5 · photo list for the author
seen, lines = set(), ['# Fotos para las Unidades 4 y 5', '',
  'Genera cada foto con tu IA, guárdala en `src/book/img/` con el nombre indicado (por ejemplo `u4-hero.jpg`) y vuelve a ejecutar `python3 src/book/integrate.py`.', '']
for slot, desc, prompt in kit.PHOTOS:
    if slot in seen: continue
    seen.add(slot); lines += [f'## {slot}.jpg', f'*{desc}*', '', '```', prompt, '```', '']
open(os.path.join(HERE, 'photos.md'), 'w').write('\n'.join(lines))
print('done', {k: len(v) for k, v in spots.items()})

# sharp copies for tablets and zoom (pages/hd/, 1920 and 2560 px): the pages just built, the unit cards and covers
import subprocess
nums = [str(n) for m in (unit4, unit5, extras) for n, _, _ in m.PAGES]
subprocess.run([sys.executable, os.path.join(HERE, 'hires.py'), *nums], check=True)
subprocess.run([sys.executable, os.path.join(HERE, 'cards_hd.py')], check=True)
