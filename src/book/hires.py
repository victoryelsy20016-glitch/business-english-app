"""Sharper pages for tablets and zoom: renders every page that has a source in two extra sizes,
1920 px and 2560 px wide (WebP), next to the normal 1281-px JPG the app already uses,
plus a vector copy (SVG, pages/vec/) that stays perfectly sharp at any zoom.
The app picks the version by itself (screen size, pixel density and zoom).
Run:  python3 src/book/hires.py            (all pages with a source)
      python3 src/book/hires.py 62 63      (only those page numbers)
Then commit pages/hd/ and book.js."""
import sys, os, json, re, hashlib, subprocess, tempfile, importlib
from concurrent.futures import ProcessPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit
from render import CHROME
from playwright.sync_api import sync_playwright
from PIL import Image, ImageChops, ImageStat
import base64, io

MODS = ['frontmatter', 'unit1', 'unit2', 'unit3', 'review1', 'back13', 'unit4', 'unit5', 'unit6', 'unit7', 'unit8', 'unit9', 'unit10', 'unit11', 'unit12', 'extras', 'extras2']
SIZES = [(1920, 2717), (2560, 3623)]                 # same proportions as 1281 x 1813
OUT = os.path.join(ROOT, 'pages', 'hd'); OUTV = os.path.join(ROOT, 'pages', 'vec'); TMP = tempfile.mkdtemp(prefix='bep-hd-')
os.makedirs(OUT, exist_ok=True); os.makedirs(OUTV, exist_ok=True)

def pages():
    out = {}
    for m in MODS:
        for n, fn, _ in importlib.import_module(m).PAGES: out[n] = fn
    return out

def slim_svg(path):
    """Photos inside the SVG: re-save big ones as JPEG (max 1800 px, quality 80) so the vector page stays light."""
    s = open(path).read()
    def rep(m):
        raw = base64.b64decode(m.group(2))
        if len(raw) < 150_000: return m.group(0)
        im = Image.open(io.BytesIO(raw))
        if im.mode in ('RGBA', 'LA', 'P') and im.convert('RGBA').getextrema()[3][0] < 255: return m.group(0)   # keep real transparency
        im = im.convert('RGB')
        if max(im.size) > 1800: im.thumbnail((1800, 1800), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=80, optimize=True, progressive=True)
        return m.group(0) if b.tell() >= len(raw) else 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    s2 = re.sub(r'data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)', rep, s)
    if s2 != s: open(path, 'w').write(s2)

def raster(job):
    n, pdf = job
    res = {}
    for w, h in SIZES:
        base = os.path.join(TMP, f'p{n:03d}-{w}')
        subprocess.run(['pdftoppm', '-png', '-singlefile', '-scale-to-x', str(w), '-scale-to-y', str(h), pdf, base], check=True, stderr=subprocess.DEVNULL)
        im = Image.open(base + '.png').convert('RGB')
        im.save(os.path.join(OUT, f'p{n:03d}-{w}.webp'), 'WEBP', quality=84, method=6)
        os.unlink(base + '.png')
    # vector copy: text and drawings stay sharp at any zoom (photos inside keep their own resolution)
    subprocess.run(['pdftocairo', '-svg', pdf, os.path.join(OUTV, f'p{n:03d}.svg')], check=True, stderr=subprocess.DEVNULL)
    slim_svg(os.path.join(OUTV, f'p{n:03d}.svg'))
    # check: the same source at the app's normal size must give exactly today's page (same text, same photos)
    old = os.path.join(ROOT, 'pages', f'p{n:03d}.jpg'); chk = os.path.join(TMP, f'p{n:03d}-chk')
    if os.path.exists(old):
        subprocess.run(['pdftoppm', '-r', '155', '-jpeg', '-jpegopt', 'quality=88', '-singlefile', pdf, chk], check=True, stderr=subprocess.DEVNULL)
        a, b = Image.open(old).convert('L'), Image.open(chk + '.jpg').convert('L')
        res['diff'] = round(ImageStat.Stat(ImageChops.difference(a, b)).mean[0], 2) if a.size == b.size else 99
    return n, res

if __name__ == '__main__':
    P = pages(); sel = [int(a) for a in sys.argv[1:]] or sorted(P)
    pdfs = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=CHROME, args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 794, 'height': 1123})
        for n in sel:
            f = os.path.join(TMP, f'p{n:03d}.html'); open(f, 'w').write(kit.doc(P[n]()))
            pg.goto('file://' + f); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready')
            pdf = f[:-5] + '.pdf'; pg.pdf(path=pdf, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
            pdfs.append((n, pdf))
        b.close()
    with ProcessPoolExecutor() as ex: results = dict(ex.map(raster, pdfs))
    bad = {n: r['diff'] for n, r in results.items() if r.get('diff', 0) > 0.05}
    print('pages', len(results), '· different from the current JPG:', bad or 'none')
    # book.js: "hd" = version of the sharp copies (the app only uses them when a page has it)
    src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
    head, js = src.split('const BOOK = ', 1); BOOK = json.loads(js.strip().rstrip(';'))
    done = set(int(f[1:4]) for f in os.listdir(OUT) if re.match(r'p\d{3}-2560\.webp$', f) and os.path.exists(os.path.join(OUT, f.replace('2560', '1920'))))
    for u in BOOK['units']:
        for p in u['pages']:
            m = re.search(r'pages/p(\d+)\.jpg', p['img']); n = int(m.group(1)) if m else 0
            if n in done:
                h = hashlib.md5(b''.join(open(os.path.join(OUT, f'p{n:03d}-{w}.webp'), 'rb').read() for w, _ in SIZES)).hexdigest()[:8]
                p['hd'] = h
            sv = os.path.join(OUTV, f'p{n:03d}.svg')
            if n in done and os.path.exists(sv): p['vec'] = hashlib.md5(open(sv, 'rb').read()).hexdigest()[:8]
    open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')
    print('book.js: pages with sharp copies', len(done))
