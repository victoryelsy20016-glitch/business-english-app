"""Sharp unit cards and covers for tablets (2x): pages/hd/card-uN.webp, pages/hd/cover-sm.webp, pages/hd/tb-cover-sm.webp.
The app uses them on screens with 2x or more pixel density (srcset); phones and computers at 1x keep the normal JPG.
Run after integrate.py / integrate2.py:  python3 src/book/cards_hd.py"""
import sys, os, re, ast, json, hashlib
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit
from render import CHROME
from playwright.sync_api import sync_playwright
from PIL import Image

OUT = os.path.join(ROOT, 'pages', 'hd'); os.makedirs(OUT, exist_ok=True); TMP = '/tmp/bep-cards'; os.makedirs(TMP, exist_ok=True)
# the same icons the build scripts use (units without a hero photo)
src2 = open(os.path.join(HERE, 'integrate2.py'), encoding='utf-8').read()
ICONS = ast.literal_eval(re.search(r'ICONS = (\{.*?\})\n', src2, re.S).group(1))
for u, d in re.findall(r"card\((\d+), '[^']*', ICON\('(.*?)'\)\)", open(os.path.join(HERE, 'integrate.py'), encoding='utf-8').read()): ICONS[int(u)] = d

def card_html(u):
    hero = next((os.path.join(kit.IMG, f'u{u}-hero.{e}') for e in ('jpg', 'png', 'webp', 'jpeg') if os.path.exists(os.path.join(kit.IMG, f'u{u}-hero.{e}'))), None)
    icon = f'<svg width="78" height="78" viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[u]}</svg>'
    big = 420 if u < 10 else 330
    return (f'<img src="file://{hero}" style="width:640px;height:480px;object-fit:cover">' if hero else
            f'<div style="width:640px;height:480px;background:linear-gradient(135deg,#1f3a5c 0%,#13223a 55%,#13806f 100%);position:relative;overflow:hidden;font-family:Montserrat">'
            f'<div style="position:absolute;right:-30px;top:-60px;font:800 {big}px/1 Montserrat;color:rgba(232,160,56,.9)">{u}</div>'
            f'<div style="position:absolute;left:44px;bottom:56px;width:150px;height:150px;border-radius:50%;background:linear-gradient(135deg,#1ea898,#2a6fd6);display:flex;align-items:center;justify-content:center">{icon}</div></div>')

def h(path): return hashlib.md5(open(path, 'rb').read()).hexdigest()[:8]
made = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 640, 'height': 480}, device_scale_factor=2)
    for u in sorted(ICONS):
        f = os.path.join(TMP, f'card{u}.html'); open(f, 'w').write(f'<html><body style="margin:0">{card_html(u)}</body></html>')
        pg.goto('file://' + f); pg.evaluate('document.fonts.ready')
        png = os.path.join(TMP, f'card{u}.png'); pg.screenshot(path=png)
        out = os.path.join(OUT, f'card-u{u}.webp'); Image.open(png).convert('RGB').save(out, 'WEBP', quality=86, method=6)
        made[u] = f'pages/hd/card-u{u}.webp?v={h(out)}'
    b.close()
# covers: the small cover (360 px) in a 720-px version, from the full page
for big, name in (('p001.jpg', 'cover-sm'), ('tb-cover.jpg', 'tb-cover-sm')):
    im = Image.open(os.path.join(ROOT, 'pages', big)).convert('RGB'); im = im.resize((720, round(720 * im.height / im.width)), Image.LANCZOS)
    out = os.path.join(OUT, name + '.webp'); im.save(out, 'WEBP', quality=88, method=6)
    made[name] = f'pages/hd/{name}.webp?v={h(out)}'
src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
head, js = src.split('const BOOK = ', 1); BOOK = json.loads(js.strip().rstrip(';'))
for u, url in made.items():
    if isinstance(u, int): BOOK['units'][u - 1]['card2'] = url
BOOK['coverSmall2'] = made['cover-sm']; BOOK['tbCoverSmall2'] = made['tb-cover-sm']
open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')
print('cards and covers', len(made))
