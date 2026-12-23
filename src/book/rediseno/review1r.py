"""REDISEÑO (prueba, sin publicar) · Review 1 (pp. 38-41) con el aspecto de r1kit.py, sin fotos.
El contenido sale de ../review1.py y ../reviews.py tal cual: aqui solo se cambian los cuadros, la cabecera, la pestana y los colores."""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r1kit, reviews
from r1kit import sechead, box, _KICK, STEP

ICON = {0: 'tsk', 1: 'wri', 2: 'spk', 3: 'rea'}   # juego, destrezas, mediacion, cultura

CSS = """<style>
.page.p-rev{--ac:#14233b;--acd:#14233b;--acl:#e6edf6;--acm:#b9cbe2;--acf:#fff;--tab:#14233b}
.p-rev .bd{padding-bottom:0}
/* tablero */
.p-rev .board{background:#e8f0fa;border-radius:2mm;padding:4mm;gap:5.4mm 2mm;margin:4mm 0 6mm;position:relative}
.p-rev .sq{height:33mm;padding:7.4mm 2.2mm 2mm;border:1px solid #c3cedc;border-radius:2mm;font-size:11.8px;line-height:1.38;color:#16202e}
.p-rev .sq .no{left:2.2mm;right:auto;top:1.7mm;font:800 12px/1 Inter;color:#1e5cab}
.p-rev .sq.st{background:#14233b;border-color:#14233b;color:#fff;font-weight:700}
.p-rev .sq.am{background:#e0a019;border-color:#e0a019;color:#14233b;font-weight:600}
.p-rev .sq.te{background:#1f86c9;border-color:#1f86c9;color:#fff;font-weight:600}
.p-rev .sq.re{background:#b5332e;border-color:#b5332e;color:#fff;font-weight:600}
.p-rev .sq.st .no,.p-rev .sq.te .no,.p-rev .sq.re .no{color:#fff}.p-rev .sq.am .no{color:#14233b}
.p-rev .turn{position:absolute;width:0;height:0;border:2.1mm solid transparent;border-top:2.9mm solid #1e5cab;border-bottom:none}
.p-rev .board{grid-template-columns:repeat(7,minmax(0,1fr))}.p-rev .sq{padding-right:1.4mm;font-size:11.6px}
#p38 .q .meta{margin-left:1mm}.p-rev .cbx{text-indent:0}
.p-rev .fly.f-note{margin-top:0}
.p-rev .fly.f-str{margin-top:5mm}
.p-rev .abc>div>span:last-child:has(.cbx){padding-left:5.7mm;text-indent:-5.7mm}
#p39 .lines>div{height:6.5mm!important}#p39 .doc .db{padding-top:2.4mm;padding-bottom:2.4mm;line-height:1.5}#p39 .doc p.m{margin-bottom:1.8mm}
/* lectura: sin capitular, porque los parrafos llevan letra */
.p-rev .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}
.p-rev .text.art{margin-bottom:4mm}
.p-rev .bx{margin-bottom:4.4mm}.p-rev .f-str{margin-bottom:4.4mm}
</style>"""

def rpage(num, r, units, label, body):
    side = 'even' if num % 2 == 0 else 'odd'
    k = (num - {1: 38, 2: 72, 3: 106, 4: 140}[r])
    body = re.sub(r"<div class=\"ph[^>]*round.*?</div>\s*(?=<div class=\"cols\">)", '', body, count=1, flags=re.S) if k == 3 else body
    body = re.sub(r'<div class="kick">Review \d · (.*?)</div>', r'<div class="kick">Review ' + str(r) + r' · \1</div>', body, count=1)
    body = _KICK.sub(lambda m: sechead(ICON[k], m.group(1), m.group(2)), body, count=1)
    body = body.replace('<div class="text"', '<div class="text art"').replace('#1ea898', '#1f86c9').replace('background:#f4f6f9;border-radius:2mm', 'background:#fff;border:1px solid #c3cedc;border-radius:2mm')
    if k == 0:   # flechas de cambio de fila
        i = body.index('<div class="board">') + len('<div class="board">')
        body = body[:i] + '<span class="turn" style="right:13.5mm;top:38.2mm"></span><span class="turn" style="left:13.5mm;top:76.6mm"></span>' + body[i:]
    et = f'<div class="stp" style="top:{(r * 3 - 1) * STEP:.2f}mm;height:{STEP}mm"><b>R{r}</b><span>Review</span></div>'
    return (f'<div class="page {side} s-voc p-rev" id="p{num}"><div class="hd"><div class="lb">{label}</div></div>{et}<div class="bd">{body}</div>'
            f'<div class="ft"><div class="pn">{num}</div><div class="tx">Business English in Practice · Review {r} · Units {units}</div></div></div>')

reviews.box = box; reviews.rpage = rpage
import review1
review1.box = box; review1.rpage = rpage
r1kit.CSS += CSS.replace('<style>', '').replace('</style>', '')
PAGES = [(38, review1.pg(review1.p38), 'Review 1 · Game')] + review1.PAGES[1:]
