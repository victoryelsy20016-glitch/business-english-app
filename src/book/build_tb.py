import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tb, content4, content5
from render import pdf
from pypdf import PdfWriter, PdfReader
OUT = sys.argv[1]; IMGS = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
def imgs(nums): return {str(n): os.path.join(IMGS, f'p{n:03d}.jpg') for n in nums}
for u, title, c, nums, t0 in [(4, 'Meetings', content4, range(42, 52), 47), (5, 'Phone & Video Calls', content5, range(52, 62), 61)]:
    pages = tb.build(u, title, c, imgs(nums), t0)
    full = os.path.join(OUT, f'TB-{u}-notes.pdf')
    pdf(tb.tdoc(pages), full)
    r = PdfReader(full); n = len(r.pages); print(u, 'pages', n)
    for name, rng in (('photocopiables', [11]), ('test', [12, 13])):
        w = PdfWriter(); [w.add_page(r.pages[i]) for i in rng]; w.write(os.path.join(OUT, f'TB-{u}-{name}.pdf'))
w = PdfWriter()
for u in (4, 5):
    for p in PdfReader(os.path.join(OUT, f'TB-{u}-notes.pdf')).pages: w.add_page(p)
w.write(os.path.join(OUT, 'TB-units4-5.pdf'))
