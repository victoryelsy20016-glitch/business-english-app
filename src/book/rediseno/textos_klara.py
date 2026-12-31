"""Texto de cada página del libro para Klara (api/_klara-pages.json): lo que el alumno ve impreso, en orden de lectura.
  python3 src/book/rediseno/textos_klara.py      repetir siempre que cambie el texto de una página"""
import sys, os, json, re, importlib
os.environ.setdefault('SIMPLE', '1'); os.environ.setdefault('PANO', 'terraza-azul'); os.environ.setdefault('READ', 'mapa')
HERE = os.path.dirname(os.path.abspath(__file__)); BOOK_SRC = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(BOOK_SRC))
sys.path.insert(0, BOOK_SRC); sys.path.insert(0, HERE)
import kit, r1kit
from integrar import MODS
from playwright.sync_api import sync_playwright
base = kit.CSS.replace('Montserrat', 'Inter'); out = {}
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files']); g = b.new_page(viewport={'width': 794, 'height': 1123})
    g.route('**/*', lambda r: r.abort() if r.request.resource_type in ('image', 'font') else r.continue_())
    for m in MODS:
        for num, fn, lab in importlib.import_module(m).PAGES:
            f = '/tmp/klara-t.html'; open(f, 'w').write(f'<!doctype html><meta charset="utf-8"><style>{base}</style>{r1kit.curly(fn())}<style>{r1kit.CSS}</style>')
            g.goto('file://' + f, wait_until='domcontentloaded')
            t = g.evaluate("""() => { document.querySelectorAll('.ft,style,script').forEach(e => e.remove());
              return document.querySelector('.page').innerText + '\\n' + [...document.querySelectorAll('svg text')].map(t => t.textContent.trim()).filter(Boolean).join(' · '); }""")
            t = t.replace('\u2060', ''); t = re.sub(r'[ \t\xa0]+', ' ', t); t = re.sub(r'\s*\n\s*', '\n', t); t = re.sub(r'_{3,}', '___', t); out[num] = t.strip()
    b.close()
json.dump(out, open(os.path.join(ROOT, 'api', '_klara-pages.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
print(len(out), 'páginas', sum(map(len, out.values())), 'letras')
