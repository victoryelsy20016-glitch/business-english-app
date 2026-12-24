"""REDISEÑO (prueba, sin publicar; pp. 110-119) · copia de unit10.py con el aspecto de r1kit.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
from tfkit import lrows
import r1kit, ukit
from r1kit import box, RUnit
ukit.box = box   # the shared vocabulary template also uses the new boxes
r1kit.SECOF.update({110: 'open', 111: 'open', 112: 'voc', 113: 'gra', 114: 'rea', 115: 'spk', 116: 'con', 117: 'wri', 118: 'tsk', 119: 'nut'})


UN = RUnit(10, 'Negotiating', 110)

import re
# same page rules as Units 2-5: audio chip inline (every number on one left edge), equal answer rows, writing tables in the "wr" style
LOCAL_CSS = """<style>
.ex.au{margin-left:0}
.ex .q .ach{display:inline-flex;align-items:center;gap:.8mm;vertical-align:.2mm;margin-right:1.8mm;padding:.1mm 1.6mm .1mm 1mm;border-radius:1.2mm;background:#fdf1dc;color:#c0812a;font:800 9.4px/1.5 Montserrat}
.ex .q .ach svg{width:3.6mm;height:3.6mm;display:inline-block;margin:0}
.meta{margin-left:0}.sp{word-spacing:1.2mm}
.rk{display:inline-block;width:9mm;height:6mm;border:1px solid #6b7686;border-radius:1mm;vertical-align:middle;margin-right:1.6mm;background:#fff}.rk.s{width:7mm}
.abc{display:grid;gap:.8mm 5mm;margin-top:2mm;font-size:12.9px;line-height:1.4}
.abc>div{display:flex;gap:1.4mm}.abc .ol{flex:0 0 5mm;text-align:right}
.arow{display:flex;align-items:flex-start;gap:.8mm;margin-bottom:2.4mm}
.arow.u3{min-height:14.6mm}.arow.u{min-height:11.6mm;align-items:center;margin-bottom:0}.arow .no{flex:0 0 5.6mm;text-align:right}.arow .tx{flex:1;padding-right:3mm}
.lbox{flex:0 0 7mm;height:6mm;border:1.2px solid #6b7686;border-radius:1mm;background:#fff;display:inline-flex;align-items:center;justify-content:center;font:700 12px Montserrat;color:#16202e}
.lbox.x{background:#e4f3ef}
.tf{flex:0 0 auto;display:flex;gap:1.4mm;align-items:center;font:700 10px Montserrat;color:#5d6b7e;padding-top:.5mm}
.tf i{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;background:#fff;border-radius:.6mm}
.errs .x::before{content:"✗ ";display:inline-block;text-decoration:none}
.errs .ok::before{content:"✓ ";display:inline-block}
.model small{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal;margin-right:1.8mm}
.ckey{display:grid;grid-template-columns:repeat(3,1fr);gap:1.8mm 2mm;margin-top:2.6mm;font-size:11.4px}
.ckey div{display:grid;grid-template-columns:7mm 4mm auto;column-gap:1.8mm;align-items:center;justify-content:start}.ckey .rk{margin:0}.ckey .sw{display:inline-block;width:4mm;height:4mm;border-radius:.8mm;border:1px solid rgba(0,0,0,.08)}
.pg{display:flex;gap:2mm;margin-bottom:1.6mm}.pg b{flex:0 0 17mm}
.otile{min-height:12.4mm;display:flex;gap:2mm;align-items:center;border:1.2px solid #dde3ea;border-radius:1.6mm;padding:1.6mm 2.2mm;line-height:1.35}
.ord{display:grid;gap:2mm 5mm;margin-top:2.4mm;font-size:12.6px}.ord>div{display:flex;gap:2mm;align-items:center;min-height:9mm}
table.t.wr.free td:first-child,table.t.wr.free tr:nth-child(even) td:first-child{background:#fff;font-weight:400}
table.t.wr td.exc{background:#e4f3ef!important;font-weight:600}
.blank.f{text-align:center;font-weight:700;color:#16202e;height:auto;line-height:1.2;vertical-align:baseline}
.wbox s{text-decoration:line-through;text-decoration-thickness:.35mm;color:#8a96a6}
table.t:not(.wr) td+td,table.t:not(.wr) th+th{border-left:1px solid #d5dde6}
table.t:not(.wr) th+th{border-left-color:rgba(255,255,255,.55)}
.dlg{margin-top:2.2mm;display:grid;grid-template-columns:9mm 1fr;column-gap:1.6mm;row-gap:.9mm;line-height:1.55;font-size:12.6px}
.dlg b{text-align:left}
.ex.hassub>:not(.q):not(.n):not(.sub):not(style){margin-left:5.4mm;width:calc(100% - 5.4mm)}
.circ{font-weight:700;display:inline-block;border:1.4px solid #16202e;border-radius:50%;padding:0 1.4mm;line-height:1.25}
.cbx{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;border-radius:.6mm;background:#fff;vertical-align:-.6mm;margin-right:2.2mm;text-align:center;font:800 9.4px/3.4mm Inter;color:#16202e}
.tf i.on{background:#e4f3ef;position:relative}.tf i.on::after{content:"✓";position:absolute;left:.3mm;top:-1.2mm;font:800 10px Inter;color:#16202e}
.exl{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal}
</style>"""

def fx(h):
    """Typography: an ellipsis or a middle dot never starts a line."""
    return h.replace(' …', '&nbsp;…').replace(' ·', '&nbsp;·')

_ex = ex
def ex(*a, **k):
    h = _ex(*a, **k)
    m = re.search(r'<div class="hp">(.*?)</div>', h)
    if m:   # audio chip goes inline, so every number sits on the same left edge
        h = h.replace(m.group(0), '', 1).replace('<div class="q">', '<div class="q"><span class="ach">' + m.group(1) + '</span>', 1)
    return h.replace('<span class="meta">', '<span class="sp">&nbsp;</span><span class="meta">')

def gl(t, mm=20):
    a, b = t.rsplit(' ', 1)
    return f'{a}&nbsp;<span style="white-space:nowrap">{b}&nbsp;{bl(mm)}</span>'
def fb(t, mm=24): return f'<span class="blank f" style="width:{mm}mm">{t}</span>'
def bl(mm): return f'<span class="blank" style="width:{mm}mm"></span>'
def gn(n, mm=24): return f'<span style="white-space:nowrap">({n})&nbsp;{bl(mm)}</span>'
def abc(items, cols=1, labels=None):
    lab = labels or [f'{chr(97 + i)})' for i in range(len(items))]
    return f'<div class="abc" style="grid-template-columns:repeat({cols},1fr)">' + ''.join(f'<div><span class="ol">{l}</span><span>{t}</span></div>' for l, t in zip(lab, items)) + '</div>'
EX = '<span class="exl">EX</span>'
EXL = EX
def model(t): return f'<div class="model"><small>EX</small>{t}</div>'
def pg(fn):
    return lambda: LOCAL_CSS + nogap(fx(fn()))



from tfkit import CSS as TFCSS
def lrows_ex(first, items):
    """True / false rows with a worked example first (EX, T or F ticked); the rest numbered from 1."""
    t, ok = first
    tf_ex = '<span class="tf"><i class="on"></i>T <i></i>F</span>' if ok else '<span class="tf"><i></i>T <i class="on"></i>F</span>'
    rows = f'<div class="trow"><span class="tx"><span class="exl" style="padding-top:.6mm">EX</span><span>{t}</span></span>{tf_ex}</div>'
    rows += ''.join(f'<div class="trow"><span class="tx"><span>{i + 1}.</span><span>{x}</span></span><span class="tf"><i></i>T <i></i>F</span></div>' for i, x in enumerate(items))
    return TFCSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + rows + '</div>'
def nums(n): return [EX] + [f'{i}.' for i in range(1, n)]
def gp(n, mm=22): return f'<span style="white-space:nowrap">{bl(mm)}&nbsp;({n})</span>'
def gx(t, mm=22): return f'<span style="white-space:nowrap">{EX}&nbsp;{fb(t, mm)}</span>'



def mrows(rows, defs):
    """Matching with a worked example: words (EX + 1..n) with an answer box, definitions a)–h) below."""
    r = ''
    for i, (w, l) in enumerate(rows):
        no = EX if i == 0 else f'{i}.'
        r += f'<div class="mrow"><span class="no">{no}</span><span class="vb">{w}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span></div>'
    d = ''.join(f'<div><span class="ol">{chr(97 + i)})</span><span>{t}</span></div>' for i, t in enumerate(defs))
    return ('<style>.mrow{display:flex;align-items:center;gap:1.4mm;min-height:5.8mm;font-size:12.2px;white-space:nowrap}.mrow .no{flex:0 0 5mm;text-align:right}.mrow .vb{flex:0 0 30mm}'
            '.mdef{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(4,auto);gap:.6mm 3mm;margin-top:2.4mm;font-size:11.4px;line-height:1.35}.mdef>div{display:flex;gap:1.2mm}.mdef .ol{flex:0 0 4mm;text-align:right}</style>'
            f'<div style="margin-top:2mm">{r}</div><div class="mdef">{d}</div>')

def dlgs(lines, w='11mm', fs='12.2px'):
    return f'<div class="dlg" style="grid-template-columns:{w} 1fr;font-size:{fs};line-height:1.45;row-gap:.5mm">' + ''.join(f'<b>{s}</b><span>{t}</span>' for s, t in lines) + '</div>'

def abrows_ex(first, items):
    """a / b rows with a worked example first (EX, a or b ticked); the rest numbered from 1."""
    t, a_ok = first
    ab = lambda on: '<span class="tf"><i class="on"></i>a <i></i>b</span>' if on == 'a' else '<span class="tf"><i></i>a <i class="on"></i>b</span>'
    rows = f'<div class="trow"><span class="tx"><span class="exl" style="padding-top:.6mm">EX</span><span>{t}</span></span>{ab(a_ok)}</div>'
    rows += ''.join(f'<div class="trow"><span class="tx"><span>{i + 1}.</span><span>{x}</span></span><span class="tf"><i></i>a <i></i>b</span></div>' for i, x in enumerate(items))
    return TFCSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + rows + '</div>'



def ops(L):
    return [re.sub(r'\(([^()]* / [^()]*)\)', lambda m: '(' + m.group(1).replace(' / ', '&nbsp;/&nbsp;') + ')', t) for t in L]

def heads(h):
    return '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(
        f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{a if i == 0 else ""}</span><span>{t}</span></div>' for i, (t, a) in enumerate(h)) + '</div>'

def arrow_rows(rows, mm=60):
    """Sentence, then → and the answer on its own line (EX filled in, in bold)."""
    out = ''
    for i, (t, a) in enumerate(rows):
        ans = f'<b>{a}</b>' if i == 0 else (a if a else bl(mm))
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{ans}</span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'

def mcq(rows, one=()):
    """a / b / c: EX answer in bold; rows in `one` keep their options on one line."""
    out = ''
    for i, (q, op, k) in enumerate(rows):
        o = [f'{chr(97 + j)})&nbsp;' + (f'<b>{x}</b>' if (i == 0 and j == k) else x) for j, x in enumerate(op)]
        o = '&ensp;'.join(f'<span style="white-space:nowrap">{x}</span>' for x in o) if i in one else '<br>'.join(o)
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{q}<br><span style="display:block;margin:.2mm 0 .4mm 1mm;font-size:11.8px;line-height:1.35">{o}</span></span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'

def lrow(i, ans, t, w='5mm'):
    """Answer box first (EX filled in), then the text; the rest numbered from 1."""
    return f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 {w};text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{ans if i == 0 else ""}</span><span>{t}</span></div>'

def ch(n, a, b, k=None):
    """Choice (a / b) in a dialogue line: EX underlined in bold, the rest numbered."""
    if n == 0:
        a, b = [f'<b><u>{x}</u></b>' if j == k else x for j, x in enumerate((a, b))]
        lab = EX
    else:
        lab = f'<span class="exl" style="letter-spacing:0">{n}</span>'
    return f'<span style="white-space:nowrap">{lab}&nbsp;({a}&nbsp;/&nbsp;{b})</span>'

FOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foto')
def hero(name, y=0, h=138):
    return f'<div class="hero" style="height:{h}mm!important"><img src="file://{FOTO}/{name}.jpg" style="top:{y}mm"><i></i></div>'
OC = """<style>.crd{position:absolute;box-sizing:border-box;border:1px solid #c3cedc;border-radius:2mm;background:#fff}.crd .gh{background:#eef3fa;border-bottom:1px solid #d5dde7;border-radius:1.8mm 1.8mm 0 0;padding:1.9mm 4.4mm;font:700 11.4px Inter;color:#14233b}
.wk5{left:15mm;top:146mm;width:180mm}.wk5 .gh span{font-weight:400;color:#5d6b7e;float:right;font-size:11px}.wk5 .gg{display:grid;grid-template-columns:repeat(5,1fr)}.wk5 .gg>div{padding:2.2mm 2mm 2.6mm 3mm;font-size:11.4px;line-height:1.42;min-height:27mm}.wk5 .gg>div+div{border-left:1px solid #d5dde7}.wk5 .dd{font:800 11.6px Inter;color:#1e5cab;margin-bottom:.8mm}.wk5 .gg i{font-style:normal;color:#5d6b7e}.wk5 .gg p{margin:0 0 1.2mm}
.pers{top:146mm;width:40mm;height:46mm}.pers .im{height:36mm;border-radius:1.8mm 1.8mm 0 0;overflow:hidden}.pers .im img{width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block}.pers .nm{font:600 11px/1.35 Inter;text-align:center;color:#14233b;padding-top:1mm}
.crd .tg,.tgx{position:absolute;left:-2mm;top:-2.4mm;width:6.6mm;height:6.6mm;border-radius:1.4mm;background:#14233b;color:#fff;font:700 12.4px/6.6mm Inter;text-align:center;z-index:3}
.vcall{left:56mm;top:146mm;width:55mm;height:46mm;background:#14233b;border-color:#14233b}.vcall .w{background:#b5332e;color:#fff;font:600 9.4px Inter;padding:1.5mm 2mm 1.4mm 6mm;border-radius:1.8mm 1.8mm 0 0;white-space:nowrap}.vcall .t{display:grid;grid-template-columns:1fr 1fr;gap:1.2mm;padding:1.4mm 1.6mm}.vcall .t>div{height:17.6mm;background:#2a3d58;border-radius:1.2mm;position:relative;color:#fff;font-size:9px}.vcall .t>div.r{grid-column:span 2;height:8.6mm;display:flex;align-items:center;gap:2mm;padding:0 2mm}
.vcall .av{width:9.6mm;height:9.6mm;border-radius:50%;font:800 12px/9.6mm Inter;text-align:center;position:absolute;left:50%;top:1.8mm;margin-left:-4.8mm}.vcall .r .av{position:static;margin:0;width:6mm;height:6mm;font:800 9px/6mm Inter}.vcall .t span{position:absolute;left:0;right:0;bottom:1mm;text-align:center}.vcall .bt{display:flex;justify-content:center;gap:2mm}.vcall .bt i{width:4.6mm;height:4.6mm;border-radius:50%;background:#3b506e}.vcall .bt i:last-child{width:8mm;border-radius:2.3mm;background:#b5332e}.itin{left:15mm;top:145mm;width:180mm}.itin .gh span{font-weight:400;color:#5d6b7e;float:right;font-size:11px}.itin .gg{display:grid;grid-template-columns:1.12fr 1.12fr .8fr 1.16fr}.itin .gg>div{padding:2.2mm 2.4mm 2.4mm 3.4mm;font-size:11.8px;line-height:1.45}.itin .gg>div+div{border-left:1px solid #d5dde7}.itin .dd{font:800 11.8px Inter;color:#1e5cab;margin-bottom:.8mm}
.gift{left:153mm;top:146mm;width:42mm;height:46mm}.gift .gh{padding:1.7mm 2mm 1.6mm 5.6mm;font-size:10.6px;white-space:nowrap}.gift .gb{padding:1.8mm 2.4mm;font-size:10.4px;line-height:1.36}.gift .gb div{padding-left:3.4mm;text-indent:-3.4mm;margin-bottom:.7mm}.gift .gb p{color:#5d6b7e;margin:1.2mm 0 0}.mailc{left:15mm;top:146mm;width:180mm}.mailc .gh span{font-weight:400;color:#5d6b7e;float:right;font-size:11px}.mailc .gb{padding:2.4mm 4.4mm 2.8mm;font-size:12.4px;line-height:1.5}.mailc .gb b.s{display:block;font-size:12.8px;margin-bottom:.8mm}
.invc{left:59mm;top:146mm;width:55mm;height:46mm}.invc .gh{padding:1.7mm 2mm 1.6mm 5.6mm;font-size:10.2px;white-space:nowrap;letter-spacing:-.01em}.invc .gb{padding:2.4mm 3mm;font-size:11.4px;line-height:1.5}.invc .gb div{display:flex;justify-content:space-between;padding:.9mm 0}.invc .dup{color:#b5332e}.invc .tot{border-top:1px solid #d5dde7;font-weight:700;margin-top:.8mm}.invc p{color:#5d6b7e;margin:1.4mm 0 0;font-size:10.6px}
.prod{left:15mm;top:146mm;width:180mm}.prod .gh span{font-weight:400;color:#5d6b7e;float:right;font-size:11px}.prod .gg{display:grid;grid-template-columns:1.1fr 1.25fr .75fr 1.05fr .95fr}.prod .gg>div{padding:2.4mm 2.4mm 2.8mm 3.4mm;font-size:12px;line-height:1.45}.prod .gg>div+div{border-left:1px solid #d5dde7}.prod .dd{font:800 11.8px Inter;color:#1e5cab;margin-bottom:.8mm}</style>"""

def connected(num, ep, title, intro, left, right, nxt):
    body = f"""<div class="kick">Connected · Episode {ep}</div><h1>{title}</h1><div class="intro">{intro}</div>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}{box('tip', 'Next in Connected', nxt)}</div></div>"""
    return UN.P(num, f'Connected · Episode {ep}', body)

def task(num, h1, scen, steps, left, right):
    st = ''.join(f'<div>{i + 1}. {a}<small>{b}</small></div>' for i, (a, b) in enumerate(steps))
    body = f"""<div class="kick amber">Real-world task</div><h1>{h1}</h1>
<div class="scen">{scen}</div><div class="steps">{st}</div>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>"""
    return UN.P(num, 'real-world task', body)

def p110():
    acts = [ex(1, 'Look at the photo. Who do you think is buying and who is selling? Who looks more confident?', 'p', 3, sub='a'),
        ex(1, "Read Verdeo's negotiation plan. Then answer the questions.", 'i', 3, sub='b', hs='u10a1b', body=abc(["What is Verdeo's first offer? <b>1,500 won per bar.</b>", 'How much does one bar cost Verdeo?', 'Who is Verdeo negotiating with?', "What do you think Verdeo's bottom line is?", 'What do you think GoMart will ask for?'], 1, nums(5))),
        ex(1, 'When did you last negotiate something? Did you get a good deal?', 'p', 4, sub='c')]
    cells = [('Our first offer', '1,500 won<br>per bar'), ('Our cost', 'about 1,250 won<br>per bar'), ('Our bottom line', '?'), ('Our alternative', '?'), ('They will want', '?'), ('We can offer', '?')]
    body = f"""{OC}<style>.opk2,.opt2{{margin-left:9mm}}.opv{{margin-left:9mm}}.plan .gg{{grid-template-columns:1.05fr 1.15fr 1.05fr 1.05fr 1fr .9fr!important}}.plan .gg>div{{padding-right:1mm!important}}</style>{hero('u10-mesa', -16)}
<div class="opu">UNIT</div><div class="opn">10</div><div class="opv"></div>
<div class="opk2">Negotiating</div>
<div class="opt2">Let's make a deal</div>
<div class="crd prod plan"><div class="gh">Negotiation plan · GoMart<span>Verdeo × GoMart contract</span></div><div class="gg">{''.join(f'<div><div class="dd">{a}</div>{b}</div>' for a, b in cells)}</div></div>
<div class="lower l18" style="top:180mm">{''.join(acts)}</div>"""
    return UN.P(110, '', body, dark=True)

def p111():
    T2A = table(['', 'Notes'], [[EXL + '&nbsp; Bottom line', '1,300 won per bar'], ['GoMart will want', ''], ['Our alternative', ''], ['We can offer', '']], 't mt wr keycol', ['35%', '65%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
    acts = [lex(ex(2, 'Listen to Leo and Rafael preparing the negotiation. Complete the notes.', 'i', 6, sub='a', audio='10.1', body=T2A), 'u10L2a'),
        ex(2, 'Why is a good alternative so important in a negotiation?', 'p', 4, sub='b')]
    cells = [('Cost', '≈ ₩1,250'), ('Bottom line', '?'), ('Alternative', '?'), ('They want', '?'), ('We can offer', '?')]
    body = f"""{OC}<style>.goals ul{{grid-template-columns:repeat(3,auto)!important;justify-content:space-between}}.wb{{width:122mm!important}}.wb .gg{{grid-template-columns:1.15fr 1.1fr 1.05fr .95fr 1.1fr!important}}.wb .gg>div{{min-height:17mm;box-sizing:border-box;padding-right:1mm!important}}</style>{hero('u10-noche', -25)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#2b4c7e"></i>preparing a negotiation</li><li><i style="background:#dd6a2a"></i>making proposals</li>
<li><i style="background:#1e5cab"></i>bargaining and conceding</li><li><i style="background:#b5463c"></i>dealing with conflict</li>
<li><i style="background:#1f86c9"></i>closing a deal</li></ul></div>
<div class="crd prod wb"><div class="gh">Whiteboard<span>Leo &amp; Rafael · the night before</span></div><div class="gg">{''.join(f'<div><div class="dd">{a}</div>{b}</div>' for a, b in cells)}</div></div>
<div class="sticky" style="position:absolute;left:143mm;top:143mm;width:52mm;box-sizing:border-box;transform:rotate(1.6deg);font-size:13px;line-height:1.4;z-index:4">Rule no. 1:<br>never give without<br>getting something back!<br>– R.</div>
<div class="lower" style="top:184mm">{''.join(acts)}</div>"""
    return UN.P(111, '', body, dark=True)

def p112():
    rows = [('negotiate', 'discuss something in order to reach an agreement'), ('terms', 'the conditions of an agreement'), ('volume', 'the amount in an order'), ('discount', 'a reduction in the usual price'),
            ('payment terms', 'when the customer has to pay'), ('exclusivity', 'the right to be the only company that sells something'), ('make a concession', 'give something up to help reach an agreement'),
            ('counter-offer', 'a new offer in reply'), ('bottom line', 'the lowest you can accept'), ('walk away', 'stop without a deal'),
            ('deadlock', 'a situation where neither side will change its position'), ('compromise · win-win', 'both accept less · good for both sides')]
    right = [ex(3, 'Match the verbs 1–7 with the words a–h to make expressions.', 'i', 4, hs='u10a3', body=mrows([('reach', 'd'), ('split', 'f'), ('meet', 'c'), ('break', 'h'), ('seal', 'a'), ('offer', 'g'), ('set', 'e'), ('lose', 'b')],
                ['the deal', 'money', 'in&nbsp;the&nbsp;middle', 'an agreement', 'a date', 'the&nbsp;difference', 'a discount', 'the deadlock'])),
             ex(4, "Complete Rafael's notes with words from the table on the left.", 'i', 5, hs='u10a4', body=f'<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:12.6px;margin-top:2.4mm;width:96%;line-height:1.75">GoMart – day 1<br>Their first offer was too low, so we made a&nbsp;{gx("counter", 16)}-offer.<br>They want&nbsp;{gp(1, 22)} in convenience stores.<br>We can\'t go below our <span style="white-space:nowrap">bottom&nbsp;{gp(2, 14)}.</span><br>We made one&nbsp;{gp(3, 20)}: longer payment terms.<br>Talks reached a&nbsp;{gp(4, 18)} over price – nobody would&nbsp;move.<br>Tomorrow: find a&nbsp;{gp(5, 12)}-win deal!</div>'),
             ex(5, 'Describe a deal you made (a car, a flat, a phone contract). Use five words from the table.', 'p', 5)]
    return UN.vocab(112, 'negotiation', 'Give and take', rows,
        ("When yes doesn't mean yes", 'In some cultures, "yes" can mean "I hear you" or "I understand", not "I agree". People may avoid saying "no" directly to protect the relationship and use phrases like "That might be difficult." Always check agreement with open questions – and a written summary.'), right)

def p113():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u10a6', body=table(['First conditional (real)', 'Second conditional (imaginary / softer)'], [
        ["<b>If</b> you <b>order</b> 20,000 bars, we<b>'ll give</b> you a discount.", "<b>If</b> we <b>sold</b> at 1,200, we<b>'d lose</b> money."],
        ["We<b>'ll deliver</b> weekly <b>as long as</b> you pay within 30 days.", "<b>If</b> you <b>ordered</b> more, we <b>could</b> lower the price."],
        ["We <b>won't</b> sign <b>unless</b> the price is right.", "<b>If</b> I <b>were</b> you, I<b>'d</b> accept."]], 't mt') +
        abc(ops(['In the first sentence, the situation is (<b><u>real&nbsp;and&nbsp;possible</u></b> / imaginary).', 'In <i>If we sold at 1,200</i>, the situation is (real / imaginary).', 'In the second conditional, <i>if</i> is followed by the (Past Simple / Present Simple).',
                 'In the other part of the sentence, we use (will / would or could).', 'Negotiators often use the second conditional because it sounds (more direct / softer).', '<i>Unless</i> means (if not / if).']), 1, nums(6))),
        ex(7, 'Join the two sentences with the word in brackets. Change the verbs if necessary.', 'i', 6, hs='u10a7', body=arrow_rows([
            ("You sign today. We'll include free delivery. <b>(provided&nbsp;that)</b>", "We'll include free delivery provided that you sign today."),
            ("You must lower the price. If not, we won't sign the contract. <b>(unless)</b>", ''),
            ("Our factory isn't bigger. That's why we can't produce 50,000 bars a&nbsp;month. <b>(if)</b>", ''),
            ('You pay within 45 days. Then we can offer a 3% discount. <b>(as&nbsp;long&nbsp;as)</b>', ''),
            ("We don't have more time. So we won't test the product in every&nbsp;store. <b>(if)</b>", '')], 82) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')]
    right = [box('gr', 'Check the rules', "<p><b>First conditional</b> – real, likely<br><b>if</b> + Present Simple, <b>will / can</b> + infinitive<br><i>If you <b>order</b> today, we<b>'ll deliver</b> on Monday.</i></p><hr><p><b>Second conditional</b> – imaginary, unlikely or softer<br><b>if</b> + Past Simple, <b>would / could</b> + infinitive<br><i>If you <b>ordered</b> more, we <b>could</b> lower the price.</i><br><i>If I <b>were</b> you, …</i> (advice)</p><hr><p><b>as long as / provided that</b> = only if<br><b>unless</b> = if not</p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">If we would sell cheaper, …</span><span class="ok">If we sold cheaper, …</span><span class="x">If I was you …</span><span class="ok">If I were you …</span><span class="x">Unless you don\'t pay, …</span><span class="ok">Unless you pay, …</span><span class="x">If you order, we would …</span><span class="ok">If you order, we\'ll …</span></div>'),
             ex(8, 'Bargain with a partner. Make proposals with first and second conditionals. Always ask for something back.', 'p', 5, body='<div class="wbox">a used car · a holiday flat for a month · a new laptop for the office</div>' + model('If you paid in cash, I could lower the price a little.'))]
    return UN.two(113, 'second conditional · first vs second', 'Language focus · Grammar', 'If we sold at 1,200, …', left, right)

B9 = ('<div class="abc" style="grid-template-columns:1fr;gap:.6mm;margin-top:2mm">' + ''.join(lrow(i, a, t) for i, (t, a) in enumerate([
        ('A strong BATNA means …', 'e'), ('A position is …', ''), ('An interest is …', ''), ('If you understand their interest, …', ''),
        ('If you give something for nothing, …', ''), ('A good relationship with the other side …', '')])) + '</div>'
      + abc(['you can often find a solution for both&nbsp;sides.', 'is often worth more than one extra&nbsp;per cent.', 'the other side will simply ask for&nbsp;more.',
             'what people say they&nbsp;want.', "you won't accept a bad offer out of&nbsp;fear.", 'the reason why they want&nbsp;something.']).replace('margin-top:2mm', 'margin-top:2.6mm', 1))

def p114():
    paras = ["<b>Know your alternative.</b> Your BATNA – Best Alternative To a Negotiated Agreement – is what you will do if there is no deal. A strong BATNA gives you confidence: you won't accept a bad offer just because you're afraid of leaving with nothing.",
             "<b>Talk about interests, not positions.</b> A position is what people say they want: \"We need a lower price.\" An interest is why they want it: \"Our margins are very small in convenience stores.\" When you understand the interest, you can often find a creative solution – a smaller pack, a longer contract, a shared risk.",
             "<b>Never give without getting.</b> Every concession should have a price. Not \"OK, we'll lower the price\", but \"If you increased the volume, we could lower the price.\" Otherwise, the other side will simply ask for more.",
             "<b>Separate the people from the problem.</b> Negotiations can become emotional. Be hard on the problem but soft on the people. You will probably work with them for years – a good relationship is often worth more than one extra per cent."]
    text = '<div class="text art"><div class="tk">Text 10.1 · From a negotiation course</div><h3>Four rules of win-win negotiation</h3>' + ''.join(f'<p><span class="pl">{i + 1}</span>{p}</p>' for i, p in enumerate(paras)) + '</div>'
    left = [text, '<div style="height:2.6mm"></div>' + ex(9, 'Read the text. Match the sentence beginnings 1–5 with the endings a–f.', 'i', 5, hs='u10a9', body=B9)]
    right = [ex(10, 'Choose the correct answer: a, b or&nbsp;c.', 'i', 5, hs='u10a10', body=mcq([
                 ('In paragraph 1, your BATNA is …', ['your first offer', 'what you will do if there is no deal', 'the lowest price you can accept'], 1),
                 ('In paragraph 2, which of these is not an example the writer gives?', ['a smaller pack', 'a longer contract', 'a lower price'], 2),
                 ('In paragraph 3, which is the better way to make a concession?', ['"If you increased the volume, we could lower the price."', '"OK, we\'ll lower the price."', '"We\'ll lower the price, and you can order less."'], 0),
                 ('In paragraph 4, why is a good relationship important?', ['It makes the negotiation faster.', 'They will give you a better price.', 'You will probably work with them for years.'], 2),
                 ('In paragraph 2, <i>We need a lower&nbsp;price</i>&nbsp;is …', ['a position', 'an interest', 'a BATNA'], 0)])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u10a11', body=abc(['the feeling of being sure about yourself (1) <b>confidence</b>', 'the profits made on each&nbsp;product&nbsp;(2)', 'full of new, clever ideas (2)', 'with strong feelings (4)'], 1, nums(4)))]
    return UN.two(114, 'preparing a negotiation', 'Reading', 'Everybody wins', left, right)

def p115():
    ul = table(['', 'Useful expressions'], [
        ['Making proposals', 'What if we …? · How would you feel about …? · We could offer …'],
        ['Conditions', 'If you …, we could … · as long as … · provided that … · only if …'],
        ['Rejecting politely', "I'm afraid that would be difficult for us. · I'm not sure we could agree to that."],
        ['Tentative language', 'We were hoping for something a little lower. · Perhaps we could meet in the middle?'],
        ['Dealing with deadlock', "Can I ask what's really important for you here? · Let's look at it another way."],
        ['Closing', "That's our final offer. · I think we have a deal. · So, to sum up what we agreed …"]], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo and Rafael negotiate with Ms Han. Underline the correct expression in each line. Then listen and check.', 'ip', 6, audio='10.2', hs='u10a12', body=dlgs([
        ('MS HAN', "We've looked at your proposal. 1,500 won is too high. We'd like 1,200."), ('LEO', f"I understand. But if we {ch(0, 'sold', 'would sell', 0)} at 1,200, we'd lose money on every&nbsp;bar."),
        ('MS HAN', 'Then what can you do?'),
        ('RAFAEL', f"{ch(1, 'What about', 'What if')} we looked at the volume? If you ordered 30,000 bars a month, we {ch(2, 'will', 'could')} go down to&nbsp;1,400."),
        ('MS HAN', f"30,000 is a lot for a new brand. {ch(3, 'What about', 'What if')} 20,000 at&nbsp;1,350?"), ('LEO', f"1,350 might be possible, {ch(4, 'unless', 'as long as')} you agree to a twelve-month&nbsp;contract."),
        ('MS HAN', f"Twelve months … only {ch(5, 'if', 'unless')} you give us exclusivity in convenience&nbsp;stores."), ('RAFAEL', f"Exclusivity is a big step. We'd need to {ch(6, 'discuss', 'discuss about')} it with our&nbsp;CEO.")], '15mm', '11.8px')),
        box('str', 'Strategy · Win-win negotiating', '<p>Prepare three things: your <b>bottom line</b>, your <b>alternative</b> and a list of things you can <b>trade</b>. In the meeting, ask questions to find the other side\'s real interests – then look for solutions where both sides win something.</p>')]
    right = [lex(ex(13, 'Tentative intonation. Listen. You hear each sentence twice (a and b). Tick the version that sounds polite and tentative.', 'i', 4, audio='10.3', body=abrows_ex(('We were hoping for something a little lower.', 'b'), ['That might be a bit difficult for us.', 'Would you consider a longer contract?', "I'm not sure we could agree to that.", 'Perhaps we could meet in the middle?'])), 'u10L13'),
             ex(14, 'Listen again and repeat. Then make these sentences softer: <i>That\'s too expensive. · We want a discount. · No.</i>', 'p', 3, audio='10.3b'),
             ex(15, 'Mini-negotiation. Read the situation. Make two proposals and one concession.', 'p', 8, body='<div class="cards"><div class="card"><b>A</b> is selling a used bike for €300. Bottom line: €220.</div><div class="card"><b>B</b> wants to buy it. Budget: €200–250.</div></div>' + model('If you paid today, I could go down to €260.'))]
    return UN.two(115, 'making proposals · bargaining', 'Functional language · Pronunciation', 'What if we …?', left, right,
                  top=box('ul', 'Useful language · Negotiating', ul, style='padding-bottom:2mm'), lw='50%')

_c10 = [('#cfe0fa', 'blue', 'c'), ('#bfe6e6', 'teal', 'd'), ('#fddf8e', 'amber', 'a'), ('#d9bfa3', 'brown', 'e'), ('#dde2e9', 'grey', 'b')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}">{['blue', 'teal', 'amber', 'brown', 'grey'].index(n) + 1}</span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c10)) + '</div>' + abc(['conditions', 'request for confirmation', 'thanks', 'what we agreed', 'next steps'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1)

def p116():
    m = mail('<b>To</b> Seo-yeon Han, GoMart · <b>Cc</b> Rafael Costa<br><b>Subject</b> Summary of our agreement', [
        '<span class="hl1">Dear Ms Han,<br>Thank you for a very productive meeting today. I am writing to confirm what we agreed.</span>',
        '<span class="hl2">Price: 1,350 won per bar. Volume: 20,000 bars a month for twelve months. Exclusivity in convenience stores, with a place by the till in 1,000 stores.</span>',
        '<span class="hl3">If bars remain unsold after 90 days, Verdeo will take back the stock at the original price.</span>',
        '<span class="hl4">Our lawyers will send you the contract by Friday&nbsp;6&nbsp;March.</span>',
        '<span class="hl6">Could you please confirm that this summary is correct?<br>Kind regards,<br>Leo Martins</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Deal with Ms Rossi (Milan)<br>– €4.20 / unit<br>– 5,000 units/month, 18 months<br>– delivery every 2 weeks<br>– payment 45 days<br>– displays free if orders &gt; 5,000<br>– contract by Fri 13 March</div>'
    left = [m, '<div style="height:1.6mm"></div>', ex(21, 'Match each part of the email (1–5) with its content <span style="white-space:nowrap">(a–e)</span>.', 'i', 3, hs='u10a16', body=B21),
            ex(22, 'Find the phrases in the email above that mean the same as these informal sentences. Write them.', 'i', 5, hs='u10a17', body=arrow_rows([
                ('Thanks for a great meeting today.', 'Thank you for a very productive meeting today.'), ('Is that all OK with you?', ''),
                ("We'll get the paperwork to you by Friday.", ''), ('Just a quick note about what we said.', ''),
                ("If the bars don't sell, we'll take them&nbsp;back.", '')], 80))]
    right = [box('ul', 'Useful phrases', "<p><b>Opening</b> Many thanks for your time today. · Here is a summary of our agreement.<br><b>Agreement</b> Price: … · Volume: … · Delivery: … · Payment: …<br><b>Conditions</b> If …, … will … · as long as … · provided that …<br><b>Next steps</b> You will receive … by …<br><b>Confirmation</b> Please let me know if anything is missing or incorrect.</p>"),
             box('str', 'Strategy · Write it down the same day', '<p>People\'s memories of a negotiation change fast. A clear summary on the same day avoids misunderstandings – especially when people come from different cultures or speak different first languages.</p>'),
             ex(23, 'Read the notes. Write a deal summary email (80–100 words). Use the five parts of the email on the left. Write in your notebook.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(117, 'closing a deal', 'Writing', 'A deal summary', left, right, intro='After a negotiation, a short written summary makes the deal clear for everybody – and gives the other side a chance to correct mistakes.')


def p117():
    cb = lambda n, t, on=False: f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx">{"✓" if on else ""}</span><span>{t}</span></span></div>'
    left = [ex(16, 'Look at the photo. Who looks happy and who looks worried? What do you think will happen?', 'p', 3),
            ex(17, 'Listen to the episode. The summary below has five mistakes. Find them and correct them.', 'i', 5, audio='10.4', hs='u10a20', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Summary</b> · Episode 10</div><div class="db" style="line-height:1.6">Leo and Rafael have talked to their lawyers. They offer GoMart exclusivity in convenience stores for {EX}&nbsp;<s>six</s>&nbsp;<b>twelve</b> months – if the bars go by the till in every store. After some hard bargaining, Ms Han explains that the price is her real worry. So Leo offers to collect any bars that don\'t sell in the first year, for a small fee. Ms Han accepts, and Leo promises to send her a summary next&nbsp;week.</div></div>'),
            ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='10.4b', hs='u10a21', body=lrows_ex(('The space by the till is cheap.', False), ['In the end, the price is 1,300&nbsp;won.', 'They agree on 1,000&nbsp;stores.', 'Rafael was ready to walk&nbsp;away.', 'Ms Han first offers 2,000&nbsp;stores.']))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 165.', 'i', 4, hs='u10a22', body=abc(['If the bars were by the till, sales <b>would</b> be much higher.', f'1,350 is our&nbsp;{bl(16)} offer.', f"Can I ask what's really&nbsp;{bl(20)} for you here?",
                f'So what&nbsp;{bl(12)} we shared the risk?', f"If the bars don't sell, we'll take&nbsp;{bl(14)} the unsold stock.", f"Without that question, we'd&nbsp;{bl(12)} on the plane home now."], 1, nums(6))),
             ex(20, 'Discuss. How did Leo break the deadlock? Was it a win-win deal? And why?', 'g', 5)]
    return connected(116, 10, 'Final offer', "After Leo's pitch, GoMart wants Verdeo's bars in its convenience stores. Today is the second day of negotiations. Rafael, now Verdeo's finance manager, has flown in from São Paulo to join Leo in Seoul. There's one big question left: exclusivity.",
        left, right, '<p>Episode 11: <i>The launch pitch</i> – Leo presents the Korea results to the board – and asks for something big.</p>')

T24 = table(['', 'Round 1', 'Round 2'], [[EXL + '&nbsp; Bottom line', '€15 per kg', '€35 per user'], ['Interests', '', ''], ['Alternative', '', ''], ['Things to trade', '', '']], 't mt wr keycol', ['30%', '35%', '35%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p118():
    left = [ex(24, 'Prepare. Read your two role cards (from your teacher) or invent two deals. For each round, write your bottom line, your interests, your alternative and three things you can trade.', 'i', 8, body=T24),
            ex(25, 'Negotiate. In round 1, A is the supplier and B is the buyer. In round 2, change roles. Use conditionals and tentative language.', 'p', 12)]
    right = [ex(26, 'Write the deal from round 2 in three or four lines: price, volume, conditions and next step.', 'p', 4, body=model('Price: €33 per user, provided that you sign a two-year contract.') + '<div class="lines"><div></div><div></div><div></div></div>'),
             ex(27, "Put your deals on the board. Read the other pairs' deals and vote for the best win-win deal. And why?", 'c', 6)]
    return task(118, 'Negotiate a supply deal',
        '<b>Scenario</b> A supplier and a buyer meet to agree a new contract. Both want the deal – but not at any price. <b>Your mission:</b> negotiate twice – once as the supplier and once as the buyer – make proposals, bargain, deal with deadlock and close two win-win deals.',
        [('Prepare', '8 min'), ('Negotiate', '2 × 6 min'), ('Summarise', '4 min'), ('Vote', '6 min')], left, right)

def p119():
    return UN.nutshell(119, [
        ('Negotiation', 'terms · volume · discount · payment terms · exclusivity · concession · counter-offer · bottom line · deadlock · compromise · win-win'),
        ('Proposals', 'What if we …? · How would you feel about …? · We could offer …'),
        ('Tentative language', 'We were hoping for … · That might be difficult. · Perhaps we could meet in the middle?'),
        ('Deadlock', "Can I ask what's really important for you? · Let's look at it another way."),
        ('Closing', "That's our final offer. · I think we have a deal.")],
        'First and second conditionals', [['first', '<b>If</b> you <b>order</b> today, we<b>\'ll</b> deliver.'], ['second', '<b>If</b> we <b>sold</b> cheaper, we<b>\'d</b> lose money.'],
        ['advice', '<b>If</b> I <b>were</b> you, I<b>\'d</b> …'], ['conditions', '<b>as long as · provided that · unless</b>']],
        'second conditional = imaginary or softer · no <i>would</i> after <i>if</i>',
        'Interactive exercises for this unit: negotiation words, conditionals, the win-win text and Episode 10.',
        ['prepare a negotiation: my bottom line, interests and alternative.', 'make proposals and counter-offers.', 'use first and second conditionals to bargain.',
         'make concessions and get something back.', 'deal with deadlock politely, with tentative language.', 'close a deal and summarise it in writing.'])

def css(fn, extra, sub=()):
    """Page with its own fine fitting; the wording is untouched."""
    def f():
        h = fn()
        for a, b in sub:
            assert a in h, a
            h = h.replace(a, b)
        i = h.index('>') + 1
        return h[:i] + '<style>' + extra + '</style>' + h[i:]
    return f
# FIT
p114 = css(p114, """.page.p-rea .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}.p-rea .cols>.col:first-child .abc{row-gap:.9mm!important;margin-top:1.4mm!important}""")
p115 = css(p115, """.p-spk .bx.ul table.t td{padding-top:1.1mm!important;padding-bottom:1.1mm!important}.p-spk .bx.ul{margin-bottom:4mm!important}.p-spk .ex{margin-bottom:3mm!important}.p-spk .dlg{line-height:1.4!important}.p-spk .fly{margin-top:4mm!important}.p-spk .trows{row-gap:1mm!important}""")
p116 = css(p116, """.hl4{background:#d9bfa3!important}.p-wri .cols{gap:6mm!important}.p-wri .cols>.col:first-child{flex-basis:57%!important}
.p-wri .doc .dh{padding:1.4mm 3.4mm!important}.p-wri .doc .db{padding:1.6mm 3.4mm 1.2mm!important;font-size:12px!important;line-height:1.42!important}.p-wri .doc .db p{margin:0 0 1.8mm!important;font-size:12px!important;line-height:1.42!important}.p-wri .doc .lbox{height:5.4mm}
.p-wri .ex{margin-bottom:2mm!important}.p-wri .abc{gap:.5mm!important;margin-top:1mm!important;font-size:11.8px!important;line-height:1.36!important}
.p-wri .bx.ul{margin-bottom:3mm!important}.p-wri .bx.ul .bb{line-height:1.38!important;font-size:11.4px!important;padding-bottom:2.2mm!important}.p-wri .bx.ul .bh{padding-top:2.8mm!important}.p-wri .fly{margin-bottom:3mm!important}
.p-wri .ex .sticky{font-size:12.2px!important;line-height:1.34!important;padding:2.4mm 3.4mm!important;margin:1.6mm 0 1mm!important;width:100%!important;box-sizing:border-box;min-height:0!important}.p-wri .lines>div{height:6mm!important}.p-wri .lines{margin-top:0!important}.p-wri .cols .fly .bx{font-size:11.6px!important;line-height:1.38!important}.p-wri .model{font-size:13px!important;line-height:1.35!important;margin-top:.6mm!important}.p-wri .hht{margin-bottom:-3mm}.p-wri .ckey{margin-top:1.4mm!important;gap:1mm 2mm!important}.p-wri .ckey{grid-template-columns:repeat(3,1fr)!important}.p-wri .hht{margin-bottom:0!important}.p-wri .lines>div{height:5.4mm!important}.p-wri .doc .db p{margin:0 0 1.4mm!important}""")
PAGES = [(n, pg(fn), lab) for n, fn, lab in [(110, p110, 'Opener'), (111, p111, 'Opener'), (112, p112, 'Vocabulary'), (113, p113, 'Grammar'), (114, p114, 'Reading'),
         (115, p115, 'Functional language & pronunciation'), (116, p117, 'Connected · Ep. 10'), (117, p116, 'Writing'), (118, p118, 'Real-world task'), (119, p119, 'In a nutshell')]]
