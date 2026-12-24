"""Teacher's Book PDFs for Units 1–3: rebuilds the overview and the notes pages (the first 11 pages of each unit)
from teacher.js, so the PDFs always say the same as the app. The photocopiable and the test pages are kept from the PDF
that is already there (their source is content13tb.py: build_tb_extras.py), and so are the cover and the Review 1 pages of TB-units1-3.pdf.
Run:  python3 src/book/build_tb13.py      (after integrate13.py)"""
import sys, os, json, re, html
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import tb
from render import pdf
from pypdf import PdfWriter, PdfReader

OUT = os.path.join(ROOT, 'teacher'); PAGES = os.path.join(ROOT, 'pages')
TEACH = json.loads(open(os.path.join(ROOT, 'teacher.js'), encoding='utf-8').read().split('const TEACH = ', 1)[1].strip().rstrip(';'))
UNITS = {1: ('Professional Introductions & Networking', 1, 2), 2: ('Workplace Communication', 15, 16), 3: ('Company & Roles', 29, 30)}   # title, first T page, first page in TB-units1-3.pdf
N = 11   # overview + ten notes pages

def overview(h):
    """The overview is stored as HTML in teacher.js: read it back into the fields tb.overview_page() needs."""
    g = re.search(r'<table class="t ovt">.*?<tbody>(.*?)</tbody>', h, re.S).group(1)
    p = re.search(r'<table class="t plan">.*?<tbody>(.*?)</tbody>', h, re.S).group(1)
    w = re.search(r'<div class="box ul"><div class="bh">(.*?)</div>(.*?)</div>\s*</div>\s*</div>\s*$', h, re.S)
    return {'lead': re.search(r'<p class="lead">(.*?)</p>', h, re.S).group(1),
            'glance': [(a, html.unescape(b)) for a, b in re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td></tr>', g, re.S)],
            'plan': re.findall(r'<tr><td>(.*?)</td><td>(.*?)</td><td>90 min</td></tr>', p, re.S),
            'short': re.search(r'<div class="box st"><div class="bh">.*?</div><p>(.*?)</p></div>', h, re.S).group(1),
            'before': re.findall(r'<li>(.*?)</li>', h, re.S), 'warmer': (w.group(1), w.group(2))}

for u, (title, t0, _) in UNITS.items():
    T = TEACH[str(u)]; ov = overview(T['overview'])
    assert len(ov['glance']) == 10 and len(ov['plan']) == 3 and ov['before'], (u, ov)
    pages = [tb.overview_page(u, title, ov, f'T{t0}')]
    for i, sb in enumerate(sorted(T['pages'], key=int)[:N - 1]):
        t = t0 + 1 + i
        pages.append(tb.notes_page(u, sb, T['pages'][sb], os.path.join(PAGES, f'p{int(sb):03d}.jpg'), f'T{t}', 'even' if t % 2 == 0 else 'odd'))
    new = os.path.join('/tmp', f'tb13-{u}.pdf'); pdf(tb.tdoc(pages), new)
    r = PdfReader(new); assert len(r.pages) == N, (u, len(r.pages), 'a notes page overflows')
    full = os.path.join(OUT, f'TB-{u}-notes.pdf'); old = PdfReader(full); assert len(old.pages) == 14
    w = PdfWriter(); [w.add_page(p) for p in r.pages]; [w.add_page(p) for p in old.pages[N:]]
    w.write(full + '.new'); os.replace(full + '.new', full); print(u, 'notes', N, '+', len(old.pages) - N)

book = os.path.join(OUT, 'TB-units1-3.pdf'); old = PdfReader(book); assert len(old.pages) == 47
pg = list(old.pages)
for u, (_, _, first) in UNITS.items():
    pg[first - 1:first - 1 + N] = PdfReader(os.path.join(OUT, f'TB-{u}-notes.pdf')).pages[:N]
w = PdfWriter(); [w.add_page(p) for p in pg]; w.write(book + '.new'); os.replace(book + '.new', book); print('TB-units1-3', len(pg))

# Review 1 (SB pp. 38–41 → T43–T46): notes rebuilt from teacher.js, like the units
R1P = [sb for sb in sorted(TEACH['3']['pages'], key=int) if 38 <= int(sb) <= 41]
rp = [tb.notes_page(3, sb, TEACH['3']['pages'][sb], os.path.join(PAGES, f'p{int(sb):03d}.jpg'), f'T{43 + i}', 'odd' if i % 2 == 0 else 'even')
          .replace("Teacher's Book · Unit 3</div>", "Teacher's Book · Review 1</div>") for i, sb in enumerate(R1P)]
new = '/tmp/tb13-r1.pdf'; pdf(tb.tdoc(rp), new)
r = PdfReader(new); assert len(r.pages) == 4, ('a Review 1 notes page overflows', len(r.pages))
w = PdfWriter(); [w.add_page(p) for p in r.pages]; w.write(os.path.join(OUT, 'TB-r1-notes.pdf'))
old = PdfReader(book); pg = list(old.pages); pg[43:47] = r.pages
w = PdfWriter(); [w.add_page(p) for p in pg]; w.write(book + '.new'); os.replace(book + '.new', book); print('Review 1 notes', len(r.pages))
