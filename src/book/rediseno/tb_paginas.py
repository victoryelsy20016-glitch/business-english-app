"""PDF del profesor: rehace las páginas de notas (las que llevan la miniatura de la página del alumno) con las páginas
actuales de pages/ y el texto actual de teacher.js. El resto de páginas de cada PDF (resumen, fotocopiables, test) no se toca.
Ejecutar después de integrar.py apply y textos_app.py:   python3 src/book/rediseno/tb_paginas.py [--dry] [páginas del alumno …]
(con números de página, p. ej. 51, rehace solo las notas de esas páginas; los fotocopiables y tests: ../build_tb_extras.py)
Comprueba que el texto de cada página rehecha es el mismo que el de la página que sustituye (salvo los cambios de textos_app.py)."""
import sys, os, json, re, glob
HERE = os.path.dirname(os.path.abspath(__file__)); BOOK_SRC = os.path.dirname(HERE); ROOT = os.path.dirname(os.path.dirname(BOOK_SRC))
sys.path.insert(0, BOOK_SRC)
import tb
from render import pdf
from pypdf import PdfWriter, PdfReader

OUT = os.path.join(ROOT, 'teacher'); PAGES = os.path.join(ROOT, 'pages'); DRY = '--dry' in sys.argv
ONLY = {int(a) for a in sys.argv[1:] if a.isdigit()}
TEACH = json.loads(open(os.path.join(ROOT, 'teacher.js'), encoding='utf-8').read().split('const TEACH = ', 1)[1].strip().rstrip(';'))
T0 = {8: 2, 18: 16, 28: 30, 38: 43, 42: 48, 52: 62, 62: 76, 72: 86, 76: 94, 86: 108, 96: 122, 106: 132, 110: 140, 120: 154, 130: 168, 140: 178}   # primera página del bloque → su número T
REVIEW = {38: 1}   # solo la Review 1 lleva su nombre en el pie; las otras llevan el de su unidad, como en los PDF que había
CHANGED = [('purple', 'green'), ('purple', 'brown'), ('red', 'orange'), ('screen', 'photo'), ('Can we move our call?', 'A change of plan')]

def norm(t): return re.sub(r'\s+', ' ', re.sub('[\ue000-\uf8ff]', 'a', t).replace('\xa0', ' ')).strip()   # en estos PDF la 'a' sale como un carácter privado
def same(a, b):
    """Mismo texto, sin contar espacios ni los cambios de textos_app.py."""
    def canon(t):
        t = t.replace(' ', '')
        for x, y in CHANGED: t = t.replace(x.replace(' ', ''), '#').replace(y.replace(' ', ''), '#')
        return t
    return canon(a) == canon(b)

new = {}   # sb page → one-page PDF
for u, T in TEACH.items():
    sbs = [sb for sb in sorted(T['pages'], key=int) if not ONLY or int(sb) in ONLY]; html_pages = []
    if not sbs: continue
    for sb in sbs:
        n = int(sb); start = max(k for k in T0 if k <= n); t = T0[start] + (n - start)
        h = tb.notes_page(int(u), sb, T['pages'][sb], os.path.join(PAGES, f'p{n:03d}.jpg'), f'T{t}', 'even' if t % 2 == 0 else 'odd')
        if start in REVIEW: h = h.replace(f"Teacher's Book · Unit {u}</div>", f"Teacher's Book · Review {REVIEW[start]}</div>")
        html_pages.append(h)
    f = f'/tmp/tbp-{u}.pdf'; pdf(tb.tdoc(html_pages), f)
    r = PdfReader(f); assert len(r.pages) == len(sbs), (u, len(r.pages), len(sbs), 'una página de notas se desborda')
    for sb, p in zip(sbs, r.pages): new[int(sb)] = p
print('páginas de notas rehechas:', len(new))

bad = 0
for f in sorted(glob.glob(os.path.join(OUT, 'TB-*.pdf'))):
    if 'photocop' in f or 'test' in f: continue
    old = PdfReader(f); pg = list(old.pages); done = 0
    for i, p in enumerate(pg):
        t = p.extract_text() or ''; m = re.search(r"Student's Book page (\d+)", norm(t))
        if not m or int(m.group(1)) not in new: continue
        a, b = norm(t), norm(new[int(m.group(1))].extract_text() or '')
        if not same(a, b):
            bad += 1; print('  DISTINTO', os.path.basename(f), 'pág.', i + 1, 'SB', m.group(1))
            wa, wb = a.split(), b.split(); d = [(x, y) for x, y in zip(wa, wb) if x != y][:6]; print('    ', len(wa), len(wb), d)
        pg[i] = new[int(m.group(1))]; done += 1
    print(os.path.basename(f), len(pg), 'páginas ·', done, 'rehechas')
    if not DRY and done:
        w = PdfWriter(); [w.add_page(p) for p in pg]; w.write(f + '.new'); os.replace(f + '.new', f)
print('diferencias de texto inesperadas:', bad)
