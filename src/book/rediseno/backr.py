"""REDISEÑO (prueba, sin publicar) · Páginas finales: gramática (144-150), wordlist (151-155) y audioscripts (156-167), sin fotos.
El contenido sale de ../back13.py, ../extras.py y ../extras2.py tal cual (los cuadros se capturan y se recolocan por unidad).
La pestaña del borde va a la altura de la unidad, igual que en las unidades: la gramática, las palabras y los audios de la
Unidad 7 se encuentran a la misma altura del canto que la Unidad 7."""
import re, html, os
import kit, r1kit, back13, extras, extras2
from r1kit import sechead, box, STEP
T = extras2.WL_TITLES

REC = []
def _rec(kind, title, body, icon=None, style=''): REC.append((kind, title, body)); return ''
back13.box = extras.box = extras2.box = _rec

def bpage(num, sec, name, label, h1, units, body, intro=''):
    side = 'even' if num % 2 == 0 else 'odd'
    a, b = units
    n = str(a) if a == b else f'{a}–{b}'
    et = (f'<div class="stp{" sm" if a != b else ""}" style="top:{(a - 1) * STEP:.2f}mm;height:{(b - a + 1) * STEP:.2f}mm"><b>{n}</b><span>{name}</span></div>') if a else ''
    intro = f'<div class="intro">{intro}</div>' if intro else ''
    return (f'<div class="page {side} p-{sec} p-back" id="p{num}"><div class="hd"><div class="lb">{label.split(" · ")[0].lower()}</div></div>{et}'
            f'<div class="bd">{sechead({"con": "con", "voc": "voc", "gra": "gra"}[sec], label, h1)}{intro}{body}</div>'
            f'<div class="ft"><div class="pn">{num}</div><div class="tx">Business English in Practice · {label.split(" · ")[0]}</div></div></div>')

def lines(n): return '<div class="lines">' + '<div></div>' * n + '</div>'

# ---------- grammar
SRC = {144: back13.p144, 145: back13.p145, 146: extras.p146, 147: extras2.p147, 148: extras2.p148, 149: extras2.p149, 150: extras2.p150}
LAY = {1: [[0, 2], [1, 3]], 4: 'full', 5: 'full', 3: [[0, 1], [2, 3]], 10: 'full', 12: [[0], [1], 'full']}   # position of the boxes of a unit
OWN = {145: 10, 147: 5, 148: 3, 149: 7, 150: 10}                                 # lines for the student's own examples
def gpage(num):
    REC.clear(); SRC[num](); us = {}; u = None
    for kind, title, body in REC:
        m = re.match(r'(\d+) · (.*) \(p\. (\d+)\)$', title)
        if m: u = int(m.group(1)); title = f'{m.group(2)}<em>p.&nbsp;{m.group(3)}</em>'
        us.setdefault(u, []).append(box(kind, title, body))
    out = ''
    for u, bs in us.items():
        lay = LAY.get(u, [[0], [1]])
        out += f'<div class="ub"><b>{u}</b><span>{html.escape(T[u])}</span></div>'
        if lay == 'full': out += ''.join(bs)
        else:
            out += '<div class="cols">' + ''.join('<div class="col">' + ''.join(bs[i] for i in c) + '</div>' for c in lay[:2]) + '</div>'
            out += ''.join(bs[2:]) if 'full' in lay else ''
    if OWN.get(num): out += f'<div class="own"><b>My own examples</b>{lines(OWN[num])}</div>'
    k = sorted(us); h = f'Unit {k[0]}' if len(k) == 1 else f'Units {k[0]} and {k[1]}'
    intro = 'A summary of the grammar in each unit, with extra examples. The page numbers show where you can find the lesson.' if num == 144 else ''
    return bpage(num, 'gra', 'Grammar', 'Grammar overview', h, (k[0], k[-1]), extras.nb(out), intro)

# ---------- wordlist: one unit per column, three units per page
W = {d['unit']: d['cards'] for d in extras2._words()}
def wpage(num):
    a = (num - 151) * 3 + 1; cols = ''
    for u in range(a, a + 3):
        cols += (f'<div class="col"><div class="wh"><b>{u}</b><span>{html.escape(T[u])}</span></div>'
                 + ''.join(f'<p><i></i><b>{html.escape(c["w"])}</b> – {html.escape(c["d"])}</p>' for c in W[u]) + '</div>')
    intro = ('25 key words and expressions from every unit. Tick ✓ the words you know. Practise them all with the vocabulary cards in the app: '
             'you hear each word, see an example and review it at the right time.') if num == 151 else ''
    return bpage(num, 'voc', 'Wordlist', 'Wordlist', f'Units {a}–{a + 2}', (a, a + 2), f'<div class="wl3">{extras.nb(cols)}</div>', intro)
def p155():
    c = next(c for c in W[2] if c['w'] == 'touch base')
    row = f'<tr class="exr"><td><span class="exm">EX</span> <b>{c["w"]}</b></td><td>{c["d"]}</td><td>{c["ex"]}</td></tr>'
    body = ('<table class="t wr myw"><colgroup><col style="width:28%"><col style="width:33%"><col style="width:39%"></colgroup><tr><th>Word or expression</th><th>Meaning</th><th>My example</th></tr>'
            + row + '<tr><td></td><td></td><td></td></tr>' * 14 + '</table>')
    return bpage(155, 'voc', '', 'Wordlist', 'My own words', (0, 0), body, 'Write the new words you want to remember, with an example from your own work.')

# ---------- audioscripts: one unit per page
HP = kit.ICONS['headph']
def track(t, page, same=None):
    ti = html.escape(t['title'].replace('Connected · Ep.', 'Connected · Episode'))
    b = f'<p class="sl"><i>The same recording as {same} – listen again.</i></p>' if same else re.sub(r'(<p class="sl">)(?!<b>)(.*?)</p>', lambda m: m.group(1) + re.sub(r'(\b\d) (?=[^·\s])', r'\1&nbsp;', m.group(2)) + '</p>', extras.script_html(t))
    return f'<div class="blk"><div class="ah"><span class="ach">{HP}{t["id"]}</span><span class="at">{ti}</span><span class="pg">p.&nbsp;{page}</span></div>{b}</div>'
def _booktracks():
    import json
    s = open(os.path.join(back13.ROOT, 'book.js'), encoding='utf-8').read()
    return [u['tracks'] for u in json.loads(s.split('const BOOK = ', 1)[1].strip().rstrip(';'))['units']]
def atracks(u):
    if u <= 3:
        import content13
        P = content13.PAGE_OF
        return [(t, P.get(t['id'], P.get(t['id'].rstrip('b')))) for t in back13.tracks()[u]]
    bt = _booktracks()[u - 1]
    if u <= 5: tp = extras.TPAGE
    else:
        _, first, c, R = next(x for x in extras2.UNITS if x[0] == u)
        tp = extras2.tpage_map(u, first)
        if R: tp[R['track']['id']] = R['p'] + 1
    return [(t, tp.get(t['id'], tp.get(t['id'].rstrip('b')))) for t in bt]
def apage(num):
    u = num - 155; seen = {}; out = ''
    for t, p in atracks(u):
        s = t['script'].strip(); out += track(t, p, seen.get(s)); seen.setdefault(s, t['id'])
    return bpage(num, 'con', 'Audio', f'Audioscripts · Unit {u}', html.escape(T[u]), (u, u), f'<div class="as2">{extras.nb(out)}</div>')

r1kit.CSS += """
.p-back .bd{padding-bottom:0}.p-back .intro{margin-bottom:3.4mm}
.stp.sm b{font-size:10.4px;letter-spacing:-.02em;top:2.2mm}
.p-back .bx .bh em{font:600 9.6px/1 Inter;font-style:normal;letter-spacing:0;text-transform:none;color:var(--acd);margin-left:2mm;white-space:nowrap}
.p-back.p-gra .bx{margin-bottom:4mm;font-size:12.4px;line-height:1.5}
.p-back.p-gra .bx table.t{font-size:12.2px}.p-back.p-gra .bx table.t td{background:transparent!important}
.p-back .f-note{margin:0}
.p-back.p-gra .bx.note{font-size:12.4px;margin-bottom:4mm}
.ub{display:flex;align-items:center;gap:3mm;margin:1.4mm 0 3mm}
.ub b,.wh b{flex:0 0 7.4mm;height:7.4mm;border-radius:1.5mm;background:var(--ac);color:var(--acf);font:800 14px/7.4mm Inter;text-align:center}
.ub span{font:600 18px/1.15 "Source Serif 4",serif;color:var(--ink)}
.ub::after{content:"";flex:1;height:1px;background:#c3cedc}
.p-gra .cols+.ub,.p-gra .bx+.ub{margin-top:3.4mm}
.own{margin-top:4mm}.p-gra .cols>.col>:last-child{margin-bottom:0!important}.p-gra .cols+.bx,.p-gra .cols+.fly{margin-top:4mm}
#p144 .bx{padding:3mm 4mm 2.6mm!important;margin-bottom:3mm}#p144 .bx table.t td{padding-top:1.7mm;padding-bottom:1.7mm}#p144 .cols+.ub{margin-top:6mm}#p144 .bh{margin-bottom:1.6mm!important}#p144 .ub{margin-bottom:2.4mm}
#p146 .bx{padding:3mm 4.4mm 2.6mm!important;margin-bottom:3mm}#p146 .bx table.t td{padding-top:1.4mm;padding-bottom:1.4mm}#p146 .fly{margin:0 0 3mm}#p146 .bx.note{margin:0}#p146 .fly+.ub{margin-top:6mm}
#p151 .wl3 p{line-height:1.26;margin-bottom:.95mm}.own>b{font:700 12.6px Inter;color:var(--ink)}.own .lines>div{height:8.4mm;border-bottom:1px solid #aeb8c6}
.wl3{display:grid;grid-template-columns:repeat(3,1fr);column-gap:7mm}.wl3 .col{min-width:0;position:relative}.wl3 .col+.col::before{content:"";position:absolute;left:-3.5mm;top:0;bottom:0;border-left:1px solid #dbe2ea}
#p151 .intro{font-size:11.2px;margin-bottom:2mm}#p151 .wh{height:12mm}#p151 .col:first-child .wh span{font-size:12.6px}
.wh{display:flex;align-items:center;gap:2.4mm;height:11mm;margin-bottom:2.6mm;border-bottom:1.4px solid var(--ac);padding-bottom:1.8mm}
.wh span{font:600 14.4px/1.14 "Source Serif 4",serif;color:var(--ink)}
.wl3 p{font-size:9.9px;line-height:1.3;margin:0 0 1.1mm;padding-left:4.2mm;position:relative}
.wl3 p i{position:absolute;left:0;top:.35mm;width:2.7mm;height:2.7mm;box-sizing:border-box;border:1px solid #8c99ab;border-radius:.6mm}
.wl3 p b{color:var(--ink)}
.p-back .myw tr{height:13.4mm}.myw td{height:13.4mm!important;box-sizing:border-box;padding-top:1.4mm!important;padding-bottom:1.4mm!important;vertical-align:middle!important}
.exm{font:800 8px Inter;letter-spacing:.12em;color:#7d8898;margin-right:1mm}
.as2{columns:2;column-gap:8mm;column-rule:1px solid #dbe2ea;margin-top:1mm}
.blk{margin-bottom:4.6mm}#p160 .blk{margin-bottom:3.2mm}#p160 .as2 .sl{line-height:1.37}
.ah{display:flex;align-items:center;gap:2mm;background:var(--acl);border-radius:1.4mm;padding:1.2mm 2mm 1.2mm 1.2mm;margin-bottom:1.8mm;break-inside:avoid;break-after:avoid}
.ah .ach{flex:none;display:inline-flex;align-items:center;gap:.8mm;padding:.3mm 1.6mm .3mm 1mm;border-radius:1.2mm;background:#ffe9b0;color:#8a5a00;font:800 10px/1.5 Inter}
.ah .ach svg{width:3.6mm;height:3.6mm;display:block}
.ah .at{flex:1;font:700 11.6px/1.3 Inter;color:var(--ink)}.ah .pg{flex:none;font:600 10px Inter;color:#5a6779}
.as2 .sl{font-size:11px;line-height:1.42;margin:0 0 1mm;break-inside:avoid}
.as2 .sl b{font:700 9.7px Inter;letter-spacing:.07em;color:#1e5cab;margin-right:.7mm}
.as2 .sc{font:700 10.6px Inter;color:var(--ink);margin:1.8mm 0 .8mm;break-after:avoid}
"""
PAGES = ([(n, (lambda n=n: gpage(n)), 'Grammar overview') for n in range(144, 151)] + [(n, (lambda n=n: wpage(n)), 'Wordlist') for n in range(151, 155)]
         + [(155, p155, 'Wordlist')] + [(n, (lambda n=n: apage(n)), 'Audioscripts') for n in range(156, 168)])
