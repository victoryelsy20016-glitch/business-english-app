"""Portada (p. 1) y foto de bienvenida: de foto/portada.jpg (limpia, sin difuminado) a todo lo que usa la app.
  python3 src/book/portada_app.py      despues, subir VERSION en sw.js
El difuminado se pone aqui, aparte: empieza por encima de las cabezas (INICIO) y llega al gris del titulo (FUERZA). Nada de azul."""
import os, sys, re, hashlib, subprocess
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, HERE); sys.path.insert(0, os.path.join(HERE, 'rediseno'))
import numpy as np
from PIL import Image
INICIO, FUERZA, GRIS = .30, .86, (48, 53, 60)
P = lambda *a: os.path.join(ROOT, 'pages', *a)
md5 = lambda *f: hashlib.md5(b''.join(open(x, 'rb').read() for x in f)).hexdigest()[:8]
im = np.asarray(Image.open(os.path.join(HERE, 'rediseno/foto/portada.jpg')).convert('RGB').resize((2560, 3200), Image.LANCZOS), np.float32)
H, W = im.shape[:2]; y = np.arange(H, dtype=np.float32)[:, None, None] / H
t = np.clip((INICIO - y) / INICIO, 0, 1); a = FUERZA * t**3 * (t * (6 * t - 15) + 10)
out = im * (1 - a) + np.array(GRIS, np.float32) * a + np.random.default_rng(1).normal(0, 1, (H, W, 1)) * (a > 0)
bg = Image.fromarray(out.clip(0, 255).astype(np.uint8))
bg.save(P('hd', 'welcome-bg-2560.webp'), 'WEBP', quality=88, method=6)
bg.resize((1281, 1601), Image.LANCZOS).save(P('welcome-bg.jpg'), 'JPEG', quality=87, optimize=True, progressive=True)
import kit, frontmatter
from integrar import slim_svg
from playwright.sync_api import sync_playwright
os.makedirs('/tmp/portada', exist_ok=True); T = '/tmp/portada/p001'
open(T + '.html', 'w').write(kit.doc(frontmatter.p1()))
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files']); g = b.new_page(viewport={'width': 794, 'height': 1123})
    g.goto('file://' + T + '.html'); g.wait_for_load_state('load'); g.evaluate('document.fonts.ready'); g.wait_for_timeout(500)
    g.pdf(path=T + '.pdf', width='210mm', height='297mm', print_background=True, prefer_css_page_size=True); b.close()
run = lambda *a: subprocess.run(a, check=True, stderr=subprocess.DEVNULL)
run('pdftoppm', '-r', '155', '-jpeg', '-jpegopt', 'quality=88', '-singlefile', T + '.pdf', P('p001'))
for w, h in ((1920, 2717), (2560, 3623)):
    run('pdftoppm', '-png', '-singlefile', '-scale-to-x', str(w), '-scale-to-y', str(h), T + '.pdf', f'{T}-{w}')
    Image.open(f'{T}-{w}.png').convert('RGB').save(P('hd', f'p001-{w}.webp'), 'WEBP', quality=84, method=4)
run('pdftocairo', '-svg', T + '.pdf', P('vec', 'p001.svg')); slim_svg(P('vec', 'p001.svg'))
c = Image.open(P('hd', 'p001-2560.webp')).convert('RGB')
c.resize((360, 510), Image.LANCZOS).save(P('cover-sm.jpg'), 'JPEG', quality=88, optimize=True); c.resize((720, 1019), Image.LANCZOS).save(P('hd', 'cover-sm.webp'), 'WEBP', quality=88, method=6)
f = os.path.join(ROOT, 'book.js'); s = open(f, encoding='utf-8').read()
def sub(pat, new, s, n=1):
    s, k = re.subn(pat, new, s); assert k >= n, pat; return s
s = sub(r'("img": "pages/p001\.jpg\?v=)\w+(",\s*"label": "Cover",\s*"hd": ")\w+(",\s*"vec": ")\w+', lambda m: m[1] + md5(P('p001.jpg')) + m[2] + md5(P('hd', 'p001-1920.webp'), P('hd', 'p001-2560.webp')) + m[3] + md5(P('vec', 'p001.svg')), s)
cs = md5(P('cover-sm.jpg')); s = sub(r'pages/cover-sm\.jpg\?v=\w+', 'pages/cover-sm.jpg?v=' + cs, s); s = sub(r'pages/hd/cover-sm\.webp\?v=\w+', 'pages/hd/cover-sm.webp?v=' + md5(P('hd', 'cover-sm.webp')), s)
open(f, 'w', encoding='utf-8').write(s)
f = os.path.join(ROOT, 'index.html'); s = open(f, encoding='utf-8').read()
s = sub(r'pages/cover-sm\.jpg\?v=\w+', 'pages/cover-sm.jpg?v=' + cs, s); s = sub(r'pages/welcome-bg\.jpg\?v=\w+', 'pages/welcome-bg.jpg?v=' + md5(P('welcome-bg.jpg')), s); s = sub(r'welcome-bg-2560\.webp\?v=\w+', 'welcome-bg-2560.webp?v=' + md5(P('hd', 'welcome-bg-2560.webp')), s)
open(f, 'w', encoding='utf-8').write(s); print('portada y bienvenida actualizadas')
