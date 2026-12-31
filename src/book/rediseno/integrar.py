"""Pasa el rediseño a la app: renderiza las páginas de un módulo con el aspecto nuevo y deja, en una carpeta,
todo lo que la app necesita de cada página: JPG normal (1281 x 1813), copias nítidas (WebP 1920 y 2560),
copia vectorial (SVG) y la posición de los botones (hotspots).

  1) python3 integrar.py render <carpeta> <modulo> [paginas]     p. ej.  render /tmp/rd unit1r   ·   render /tmp/rd unit8r 88,89
     (--spots: solo mide los botones, sin imágenes)
  2) python3 integrar.py apply <carpeta>                         copia a pages/ y actualiza book.js

El aspecto es siempre el aprobado por Víctor: SIMPLE=1 PANO=terraza-azul READ=mapa.
La p. 1 (portada) no sale de aqui: se hace con src/book/portada_app.py."""
import sys, os, json, re, hashlib, subprocess, importlib, base64, io, shutil
os.environ.setdefault('SIMPLE', '1'); os.environ.setdefault('PANO', 'terraza-azul'); os.environ.setdefault('READ', 'mapa')
HERE = os.path.dirname(os.path.abspath(__file__)); BOOK_SRC = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(BOOK_SRC))
sys.path.insert(0, BOOK_SRC); sys.path.insert(0, HERE)
MODS = ['frontr', 'unit1r', 'unit2r', 'unit3r', 'review1r', 'unit4r', 'unit5r', 'unit6r', 'review2r', 'unit7r', 'unit8r', 'unit9r', 'review3r',
        'unit10r', 'unit11r', 'unit12r', 'review4r', 'backr']
SIZES = [(1920, 2717), (2560, 3623)]
SKIP = {1}                                   # la portada: portada_app.py

SPOTS_JS = '''() => {
  const P = document.querySelector('.page').getBoundingClientRect(); const out = [];
  document.querySelectorAll('[data-ex],[data-audio]').forEach(el => {
    const n = el.querySelector(':scope > .n') || el; const r = n.getBoundingClientRect();
    const x = (r.left + r.width/2 - P.left) / P.width * 100, y = (r.top + r.height/2 - P.top) / P.height * 100;
    const right = x > 50;
    if (el.dataset.audio) out.push({x: right ? 96.4 : 3.6, y: +y.toFixed(1), audio: el.dataset.audio, ...(el.dataset.lex ? {lex: el.dataset.lex} : {})});
    if (el.dataset.ex) out.push({x: right ? 96.4 : 3.6, y: +(y + (el.dataset.audio ? 4.6 : 0)).toFixed(1), ex: el.dataset.ex});
  }); return out; }'''
OVER_JS = '''() => { const P = document.querySelector('.page').getBoundingClientRect(); const f = document.querySelector('.ft'); if (!f) return null;
  const fr = f.getBoundingClientRect(); let m = 0;
  document.querySelectorAll('.bd *, .lower *').forEach(e => { const r = e.getBoundingClientRect(); if (r.height && r.bottom > m) m = r.bottom; });
  return [+((m - P.top) / P.height * 297).toFixed(1), +((fr.top - P.top) / P.height * 297).toFixed(1)]; }'''

def slim_svg(path):
    s = open(path).read()
    def rep(m):
        raw = base64.b64decode(m.group(2))
        if len(raw) < 150_000: return m.group(0)
        from PIL import Image
        im = Image.open(io.BytesIO(raw))
        if im.mode in ('RGBA', 'LA', 'P') and im.convert('RGBA').getextrema()[3][0] < 255: return m.group(0)
        im = im.convert('RGB')
        if max(im.size) > 1800: im.thumbnail((1800, 1800), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, 'JPEG', quality=80, optimize=True, progressive=True)
        return m.group(0) if b.tell() >= len(raw) else 'data:image/jpeg;base64,' + base64.b64encode(b.getvalue()).decode()
    s2 = re.sub(r'data:image/(jpeg|png);base64,([A-Za-z0-9+/=]+)', rep, s)
    if s2 != s: open(path, 'w').write(s2)

def render(out, modname, only=None, spots_only=False):
    import kit, r1kit
    from playwright.sync_api import sync_playwright
    from PIL import Image
    mod = importlib.import_module(modname)
    os.makedirs(out, exist_ok=True)
    base = kit.CSS.replace('Montserrat', 'Inter'); res = {}
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
        pg = b.new_page(viewport={'width': 794, 'height': 1123})
        for num, fn, lab in mod.PAGES:
            if num in SKIP or (only and num not in only): continue
            body = fn().replace('Montserrat', 'Inter')
            if lab.startswith('Review'):   # same gap before "Individual · n min" as in the units
                body = re.sub(r'(?<!</span>)<span class="meta">', '<span class="sp" style="word-spacing:1.2mm"> </span><span class="meta">', body)
            body = r1kit.curly(body)   # typographic apostrophes and quotes
            h = f'<!doctype html><html><head><meta charset="utf-8"><style>{base}</style></head><body>{body}<style>{r1kit.CSS}</style></body></html>'
            t = os.path.join(out, f'p{num:03d}.html'); open(t, 'w').write(h)
            pg.goto('file://' + t); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready')
            res[num] = {'spots': pg.evaluate(SPOTS_JS), 'over': pg.evaluate(OVER_JS), 'label': lab}
            if not spots_only:
                pdf = t[:-5] + '.pdf'
                pg.pdf(path=pdf, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
                stem = os.path.join(out, f'p{num:03d}')
                subprocess.run(['pdftoppm', '-r', '155', '-jpeg', '-jpegopt', 'quality=88', '-singlefile', pdf, stem], check=True, stderr=subprocess.DEVNULL)
                for w, hh in SIZES:
                    subprocess.run(['pdftoppm', '-png', '-singlefile', '-scale-to-x', str(w), '-scale-to-y', str(hh), pdf, f'{stem}-{w}'], check=True, stderr=subprocess.DEVNULL)
                    Image.open(f'{stem}-{w}.png').convert('RGB').save(f'{stem}-{w}.webp', 'WEBP', quality=84, method=4)
                    os.unlink(f'{stem}-{w}.png')
                subprocess.run(['pdftocairo', '-svg', pdf, stem + '.svg'], check=True, stderr=subprocess.DEVNULL)
                slim_svg(stem + '.svg'); os.unlink(pdf)
            os.unlink(t)
            o = res[num]['over']
            print(num, lab, '· botones', len(res[num]['spots']), ('· ¡SE SALE! ' + str(o)) if o and o[0] > o[1] + 0.3 else '', flush=True)
        b.close()
    f = os.path.join(out, f'{modname}.json')
    old = json.load(open(f)) if os.path.exists(f) else {}
    old.update({str(k): v for k, v in res.items()}); json.dump(old, open(f, 'w'), ensure_ascii=False, indent=1)

def apply(out):
    info = {}
    for m in MODS:
        f = os.path.join(out, f'{m}.json')
        if os.path.exists(f): info.update({int(k): v for k, v in json.load(open(f)).items()})
    src = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
    head, js = src.split('const BOOK = ', 1); BOOK = json.loads(js.strip().rstrip(';'))
    P = os.path.join(ROOT, 'pages'); done = 0
    for u in BOOK['units']:
        for p in u['pages']:
            n = int(re.search(r'pages/p(\d+)\.jpg', p['img']).group(1))
            if n not in info or not os.path.exists(os.path.join(out, f'p{n:03d}.jpg')): continue
            shutil.copy(os.path.join(out, f'p{n:03d}.jpg'), os.path.join(P, f'p{n:03d}.jpg'))
            for w, _ in SIZES: shutil.copy(os.path.join(out, f'p{n:03d}-{w}.webp'), os.path.join(P, 'hd', f'p{n:03d}-{w}.webp'))
            shutil.copy(os.path.join(out, f'p{n:03d}.svg'), os.path.join(P, 'vec', f'p{n:03d}.svg'))
            p['img'] = f'pages/p{n:03d}.jpg?v=' + hashlib.md5(open(os.path.join(P, f'p{n:03d}.jpg'), 'rb').read()).hexdigest()[:8]
            p['hotspots'] = info[n]['spots']
            p['hd'] = hashlib.md5(b''.join(open(os.path.join(P, 'hd', f'p{n:03d}-{w}.webp'), 'rb').read() for w, _ in SIZES)).hexdigest()[:8]
            p['vec'] = hashlib.md5(open(os.path.join(P, 'vec', f'p{n:03d}.svg'), 'rb').read()).hexdigest()[:8]
            done += 1
    open(os.path.join(ROOT, 'book.js'), 'w', encoding='utf-8').write(head + 'const BOOK = ' + json.dumps(BOOK, ensure_ascii=False, indent=1) + ';\n')
    print('páginas pasadas a la app:', done)

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if a[0] == 'render': render(a[1], a[2], set(int(x) for x in a[3].split(',')) if len(a) > 3 else None, '--spots' in sys.argv)
    elif a[0] == 'apply': apply(a[1])
