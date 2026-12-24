"""Teacher's Book: rebuilds the photocopiables page, the test and its answer key of every unit (the last three
Teacher's Book pages of each unit) and puts them into the PDFs in teacher/.

Source: content13tb.py (Units 1–3) and PHOTOCOPIABLES / TEST in content4.py … content12.py.
The notes pages are not touched (they come from teacher.js: rediseno/tb_paginas.py).

Run:  python3 src/book/build_tb_extras.py [--dry] [units …]      e.g.  build_tb_extras.py 4 5
Stops if a page is too full (the text would run past the footer)."""
import sys, os, re, glob, importlib, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import tb, content13tb
from pypdf import PdfWriter, PdfReader
from playwright.sync_api import sync_playwright

OUT = os.path.join(ROOT, 'teacher'); DRY = '--dry' in sys.argv
SEL = [int(a) for a in sys.argv[1:] if a.isdigit()] or list(range(1, 13))
TMP = os.environ.get('TB_TMP', '/tmp/tb-extras'); os.makedirs(TMP, exist_ok=True)

def norm(t): return re.sub(r'\s+', ' ', re.sub('[\ue000-\uf8ff]', 'a', t or '').replace('\xa0', ' ')).strip()   # in the old PDFs the 'a' is a private character
def kind(text):
    """Which of the three pages is this? ('pc' | 'test' | 'key', unit) or None."""
    t = norm(text).lower(); m = re.search(r"teacher's book · unit (\d+)", t)
    if not m: return None
    # (the small capitals of the kicker come out letter by letter, so the headings are no use here)
    k = 'pc' if 'may be photocopied' in t else 'test' if 'name:' in t and 'score:' in t else 'key' if 'g u i d e answer key' in t else None
    return (k, int(m.group(1))) if k else None

OVER = '''() => [...document.querySelectorAll('.page')].map(P => { const f = P.querySelector('.ft').getBoundingClientRect(); let m = 0;
  P.querySelectorAll('.bd *').forEach(e => { const r = e.getBoundingClientRect(); if (r.height && r.bottom > m) m = r.bottom; });
  return +((f.top - m) / P.getBoundingClientRect().height * 297).toFixed(1); })'''

new = {}   # (kind, unit) → PDF page
with sync_playwright() as p:
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome', args=['--allow-file-access-from-files'])
    pg = b.new_page()
    for u in SEL:
        c = content13tb.UNITS[u] if u in content13tb.UNITS else importlib.import_module(f'content{u}')
        old = PdfReader(os.path.join(OUT, f'TB-{u}-photocopiables.pdf')).pages[0].extract_text()
        assert kind(old) == ('pc', u), (u, 'TB-N-photocopiables.pdf is not the photocopiables page')
        t0 = int(re.search(r'\bT(\d+)\b', re.sub(r'Answers: page T\d+', '', norm(old))).group(1))   # its T number stays the same
        room = []
        for k, one in zip(('pc', 'test', 'key'), tb.extras(u, c, t0)):   # one PDF per page: printed together, a hairline of the next page shows at the bottom edge
            f = os.path.join(TMP, f'u{u}-{k}.html'); open(f, 'w', encoding='utf-8').write(tb.tdoc([one]))
            pg.goto('file://' + f); pg.wait_for_load_state('networkidle'); pg.evaluate('document.fonts.ready')
            free = pg.evaluate(OVER); assert len(free) == 1 and free[0] >= 1, (u, k, 'the page is too full; free mm above the footer:', free)
            out = f[:-5] + '.pdf'; pg.pdf(path=out, width='210mm', height='297mm', print_background=True, prefer_css_page_size=True)
            r = PdfReader(out); assert len(r.pages) == 1, (u, k, len(r.pages))
            assert kind(r.pages[0].extract_text()) == (k, u), (u, k); new[(k, u)] = r.pages[0]; room.append(free[0])
        print(f'Unit {u}: T{t0}–T{t0 + 2} · free space above the footer (mm): {room}')
    b.close()

def write(pages, path):
    w = PdfWriter(); [w.add_page(x) for x in pages]
    if not DRY: w.write(path + '.new'); os.replace(path + '.new', path)

for u in SEL:
    write([new[('pc', u)]], os.path.join(OUT, f'TB-{u}-photocopiables.pdf'))
    write([new[('test', u)], new[('key', u)]], os.path.join(OUT, f'TB-{u}-test.pdf'))
for f in sorted(glob.glob(os.path.join(OUT, 'TB-*.pdf'))):
    if 'photocop' in f or 'test' in f: continue
    pages = list(PdfReader(f).pages); done = []
    for i, x in enumerate(pages):
        k = kind(x.extract_text())
        if k in new: pages[i] = new[k]; done.append(k)
    if done: write(pages, f)
    print(os.path.basename(f), len(pages), 'pages ·', len(done), 'replaced')
    units = {u for _, u in done}
    assert all(sum(1 for d in done if d[1] == u) == 3 for u in units), (f, done)
print('dry run, nothing written' if DRY else 'done')
