"""Renderiza las páginas rediseñadas de la U1 a JPG.  Uso: python3 build.py [carpeta] [8,9,...]   (DPI=200 para más resolución)"""
import sys, os, subprocess, tempfile, importlib
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
import kit, r1kit
from playwright.sync_api import sync_playwright
mod = importlib.import_module(os.environ.get('UNIT', 'unit1r'))   # UNIT=unit2r: Unidad 2
OUT = sys.argv[1] if len(sys.argv) > 1 else '/tmp/rediseno_out'
only = set(int(x) for x in sys.argv[2].split(',')) if len(sys.argv) > 2 else None
DPI = int(os.environ.get('DPI', '155'))
os.makedirs(OUT, exist_ok=True)
base = kit.CSS.replace('Montserrat', 'Inter')
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    pg = b.new_page(viewport={'width': 794, 'height': 1123})
    for num, fn, lab in mod.PAGES:
        if only and num not in only: continue
        body = fn().replace('Montserrat', 'Inter')
        h = f'<!doctype html><html><head><meta charset="utf-8"><style>{base}</style></head><body>{body}<style>{r1kit.CSS}</style></body></html>'
        t = f'/tmp/r1_p{num:03d}.html'; open(t, 'w').write(h)
        pg.goto('file://' + t); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready')
        # overflow check: anything in the body that runs past the footer line
        ov = pg.evaluate('''() => { const P = document.querySelector('.page').getBoundingClientRect(); const f = document.querySelector('.ft').getBoundingClientRect();
          let m = 0; document.querySelectorAll('.bd *, .lower *').forEach(e => { const r = e.getBoundingClientRect(); if (r.height && r.bottom > m) m = r.bottom; });
          return [((m - P.top) / P.height * 297).toFixed(1), ((f.top - P.top) / P.height * 297).toFixed(1)]; }''')
        pdf = t[:-5] + '.pdf'
        pg.pdf(path=pdf, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
        subprocess.run(['pdftoppm', '-r', str(DPI), '-jpeg', '-jpegopt', 'quality=90', '-singlefile', pdf, os.path.join(OUT, f'p{num:03d}')], check=True)
        print(num, 'content bottom', ov[0], 'mm · footer', ov[1], 'mm')
    b.close()
