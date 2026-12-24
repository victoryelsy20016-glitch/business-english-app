"""REDISEÑO (prueba, sin publicar; pp. 130-139) · copia de unit12.py con el aspecto de r1kit.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
from tfkit import lrows
import r1kit, ukit
from r1kit import box, RUnit
ukit.box = box   # the shared vocabulary template also uses the new boxes
r1kit.SECOF.update({130: 'open', 131: 'open', 132: 'voc', 133: 'gra', 134: 'rea', 135: 'spk', 136: 'con', 137: 'wri', 138: 'tsk', 139: 'nut'})


UN = RUnit(12, 'Leadership & Career Development', 130)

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
    return lambda: LOCAL_CSS + fx(fn())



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

LOCAL_CSS = LOCAL_CSS.replace('</style>', 'table.t.wr.tall td{height:19mm;vertical-align:top}</style>')

def pg(fn):
    return lambda: LOCAL_CSS + nogap(fx(fn()))

_abc = abc
def abc(items, cols=1, labels=None):
    """No orphan words: the last two words of each item stay together."""
    return _abc([re.sub(r' ([^ <>]+(?:</[a-z]+>)*)$', r'&nbsp;\1', t) for t in items], cols, labels)

def vb(v, mm=22): return f'<span style="white-space:nowrap">{bl(mm)}&nbsp;({v})</span>'
def fl(n, c, k): return f'<span style="white-space:nowrap"><b>{c}</b>{" _" * (k - 1)}&nbsp;({n})</span>'
def mcq(rows, one=()):
    """a / b / c: EX answer in bold; rows in `one` keep their options on one line."""
    out = ''
    for i, (q, op, k) in enumerate(rows):
        o = [f'{chr(97 + j)})&nbsp;' + (f'<b>{x}</b>' if (i == 0 and j == k) else x) for j, x in enumerate(op)]
        o = '&ensp;'.join(f'<span style="white-space:nowrap">{x}</span>' for x in o) if i in one else '<br>'.join(o)
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{q}<br><span style="display:block;margin:.2mm 0 .4mm 1mm;font-size:11.8px;line-height:1.35">{o}</span></span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'

def cb(n, t, on=False):
    return f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx">{"✓" if on else ""}</span><span>{t}</span></span></div>'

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


def p130():
    acts = [ex(1, 'Look at the photo. What are they talking about? Who has helped you most in your career or studies?', 'p', 3, sub='a'),
        ex(1, "Read Leo's profile. Then answer the questions.", 'i', 3, sub='b', hs='u12a1b', body=abc(["What is Leo's job now? <b>Head of Asia.</b>", 'Where is he based?', 'How long has he been working for Verdeo?', 'How big is his team?'], 1, nums(4))),
        ex(1, 'Where do you see yourself in five years? What do you need to get there?', 'p', 4, sub='c')]
    cells = [('Based in', 'Seoul<br>(since last June)'), ('With Verdeo', 'for 5 years'), ('Team', '22 people · Korea, soon Japan'), ('Reports to', 'Marina Lopes,<br>CEO')]
    body = f"""{OC}<style>.opk2,.opt2{{margin-left:9mm}}.opv{{margin-left:9mm}}.lp .gg{{grid-template-columns:1.1fr .8fr 1.15fr .95fr!important}}.lp .qt{{border-top:1px solid #d5dde7;padding:1.8mm 4.4mm 2.2mm;font:italic 12.6px/1.4 "Source Serif 4";color:#14233b}}</style>{hero('u12-terraza', -10)}
<div class="opu">UNIT</div><div class="opn">12</div><div class="opv"></div>
<div class="opk2">Leadership &amp; Career Development</div>
<div class="opt2">What comes next?</div>
<div class="crd prod lp"><div class="gh">Leo Martins · Head of Asia<span>Profile · Verdeo intranet</span></div><div class="gg">{''.join(f'<div><div class="dd">{a}</div>{b}</div>' for a, b in cells)}</div><div class="qt">"My job is to help the team do their best work."</div></div>
<div class="lower l18" style="top:188mm">{''.join(acts)}</div>"""
    return UN.P(130, '', body, dark=True)

def p131():
    T2A = table(['', 'What did the boss do?', 'Result'], [[EXL + '&nbsp; 1 Ruth', 'let her decide', 'she felt trusted'], ['2 Hotel manager', '', ''], ['3 First manager', '', '']], 't mt wr keycol', ['30%', '38%', '32%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
    acts = [lex(ex(2, 'Listen to three people talking about their best boss. Complete the table.', 'i', 6, sub='a', audio='12.1', body=T2A), 'u12L2a'),
        ex(2, 'Which boss would you like to work for? And why?', 'p', 4, sub='b')]
    img = os.path.normpath(os.path.join(FOTO, '../../img'))
    bosses = ''.join(f'<div class="crd pers" style="left:{x}mm"><span class="tg">{i}</span><div class="im"><img style="object-position:{p}" src="file://{img}/u12-boss{i}.jpg"></div><div class="nm">{n}</div></div>'
                     for i, (x, n, p) in enumerate([(15, 'Ruth', '50% 22%'), (57, 'The hotel manager', '20% 34%'), (99, 'The first manager', '40% 36%')], 1))
    body = f"""{OC}<style>.goals ul{{grid-template-columns:repeat(3,auto)!important;justify-content:space-between}}.pers{{width:38mm}}</style>{hero('u12-seul', 0)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#2b4c7e"></i>describing leadership styles</li><li><i style="background:#dd6a2a"></i>giving feedback</li>
<li><i style="background:#1e5cab"></i>setting goals</li><li><i style="background:#b5463c"></i>job interviews</li>
<li><i style="background:#1f86c9"></i>planning your career</li></ul></div>
{bosses}
<div class="sticky" style="position:absolute;left:143mm;top:149mm;width:52mm;box-sizing:border-box;transform:rotate(1.6deg);font-size:13.4px;line-height:1.45;z-index:4">A good boss …<br>? is always right<br>? knows every answer<br>? works the longest hours<br><b>True or false?</b></div>
<div class="lower" style="top:200mm">{''.join(acts)}</div>"""
    return UN.P(131, '', body, dark=True)

def p132():
    rows = [('leadership style', 'the way a person leads a team'), ('delegate', 'give part of your work to someone'), ('empower', 'give people freedom to decide'), ('motivate', 'make someone want to work hard'),
            ('give feedback', 'say what someone does well and can improve'), ('constructive', 'helpful, with the aim of improving'), ('strengths and weaknesses', 'what you are good and not so good at'),
            ('set a goal', 'decide what you want to achieve'), ('promotion', 'a move to a more important job'), ('relocate', 'move to live and work in another place'),
            ('mentor', 'an experienced adviser'), ('work-life balance', 'a healthy mix of work and private life')]
    goals = ('<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:13.2px;margin-top:2.4mm;width:96%">My goals this year'
             + abc([f'Get a&nbsp;{fb("promotion", 22)} to manager within a year.', f"Learn to&nbsp;{bl(20)} – I can't do everything!", f'Ask Leo to be my&nbsp;{bl(20)}.',
                    f'Ask for&nbsp;{bl(20)} feedback every month.', f'Be ready to&nbsp;{bl(20)} to Tokyo.', f'Better work-life&nbsp;{bl(20)}: no emails after 9&nbsp;p.m.!'], 1, nums(6)).replace('class="abc" style="', 'class="abc" style="font-size:13.2px;line-height:1.6;', 1) + '</div>')
    right = [ex(3, 'Underline the correct word or expression in each sentence.', 'i', 4, hs='u12a3', body=abc(ops([
                "Ruth's (promotion / <b><u>leadership style</u></b>) is very open – she always asks for our ideas.",
                'Good managers (relocate / empower) their teams, so people can make their own decisions.',
                'A simple "thank you" can (motivate / delegate) people more than money.',
                'Every Friday, my manager (gives feedback / sets a goal) on our work.',
                'At the start of the year, we each (empower / set a goal) and then check it in December.',
                'Be honest about your (strengths and weaknesses / work-life balance): "I\'m great with numbers, but I need to work on deadlines."']), 1, nums(6))),
             ex(4, "Complete Ji-woo's goals with words from the table on the left.", 'i', 5, hs='u12a4', body=goals),
             ex(5, 'Write three goals for your career or studies. Use words from the table on the left. Share them with a partner.', 'ip', 5)]
    return UN.vocab(132, 'leadership and careers', 'Lead the way', rows,
        ('Feedback styles', 'Some cultures give direct negative feedback ("This is wrong."); others soften it a lot ("Maybe we could look at this again?"). In some places, people praise a lot; in others, "not bad" is a big compliment! In international teams, ask people how they like to receive feedback.'), right)

def p133():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u12a6', body=table(['Present Perfect Continuous', 'Third conditional'], [
        ["I<b>'ve been working</b> here for a year.", "If Leo <b>hadn't gone</b> to Busan, he <b>wouldn't have met</b> Yuna."],
        ["Hana <b>has been interviewing</b> all week.", "If he<b>'d slept</b> on the plane, he <b>wouldn't have been</b> so tired."],
        ["How long <b>have</b> you <b>been learning</b> English?", "If I<b>'d seen</b> the advert, I <b>would have applied</b> for the job."]], 't mt') +
        abc(ops(["In <i>I've been working here for a year</i>, I (<b><u>still work</u></b> / don't work) here.", 'We make the Present Perfect Continuous with (had been / have been) + <i>-ing</i>.',
                 "In <i>If Leo hadn't gone to Busan, …</i>, Leo (didn't go / went) to Busan.", 'After <i>if</i> in the third conditional, we use the (Past Perfect / Past Simple).',
                 'In the other part of the sentence, we use (would + infinitive / would have + past participle).']), 1, nums(5))),
        ex(7, 'Complete the sentences with the correct form of the verbs in brackets.', 'i', 5, hs='u12a7', body=abc([
            f"Ji-woo&nbsp;{fb('has been working', 30)} (work) late every night this week.", f'How long&nbsp;{vb("you / look", 22)} for a new job?',
            f'We&nbsp;{vb("call", 18)} twenty customers so far today.', f'Hana&nbsp;{vb("prepare", 18)} for the Tokyo launch since January.',
            f"If we&nbsp;{vb('not sign', 20)} the GoMart deal, we wouldn't have hired so many people.", f'If you had left earlier, you&nbsp;{vb("catch", 18)} the train.',
            f'If I&nbsp;{vb("read", 18)} the email, I would have answered it.'], 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Tell your partner what you have been doing lately – and imagine a different past.', 'p', 5, body=model("I've been learning to cook. If I hadn't moved out, I wouldn't have learned!"))]
    right = [box('gr', 'Check the rules', "<p><b>Present Perfect Continuous</b> have / has + been + -ing<br>An activity that started in the past and continues now, or has just stopped: <i>I<b>'ve been waiting</b> for an hour.</i><br>With <i>for, since, How long&nbsp;…?, all day, lately</i>.<br>Use the simple form for results and numbers: <i>I<b>'ve written</b> three emails.</i></p><hr><p><b>Third conditional</b> – an imaginary past, the opposite of what really happened:<br><b>If</b> + Past Perfect, <b>would have</b> + past participle<br><i>If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean.</i> (I moved, and I learned it.)<br>Short forms: <i>If I<b>'d</b> known</i> (= had), <i>I<b>'d</b> have called</i> (= would).</p><p class='sm'><b>Going further · mixed conditionals</b> A past condition can have a result <b>now</b>: <i>If I hadn't moved, I wouldn't speak Korean now.</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">I\'m working here since May.</span><span class="ok">I\'ve been working here since May.</span><span class="x">I\'ve been writing 3 reports.</span><span class="ok">I\'ve written 3 reports.</span><span class="x">If I would have known, I would have called.</span><span class="ok">If I had known, I would have called.</span></div>')]
    return UN.two(133, 'Present Perfect Continuous · third conditional', 'Language focus · Grammar', "I've been working here for a year", left, right)

def p134():
    text = UN.reading_text('Text 12.1 · From a leadership magazine', 'What makes a good leader?', [
        "For many years, people thought that leaders were born, not made: confident, loud and always in control. Today, most research tells a different story. Many of the best leaders are quiet people who are very good at listening.",
        "In a large study of successful teams, one factor was more important than any other: psychological safety. In these teams, people were not afraid to make mistakes, ask questions or disagree with the boss. And the person who made people feel safe was usually the leader.",
        "Good leaders do three things well. They delegate, which means trusting people to do work their own way. They give regular feedback, both positive and constructive – not just once a year. And they help each person grow, often by acting as a mentor.",
        "Leadership styles also change with culture. A style that seems direct and efficient in one country can feel rude in another. The best international leaders learn to adapt – and they never stop asking their teams what they need."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u12a9', body=heads([('Old ideas', 'A'), ('Culture', ''), ('Feeling safe', ''), ('Three things good leaders do', '')]))]
    right = [ex(10, 'Answer the questions.', 'i', 5, hs='u12a10', body=abc(['In paragraph A, what did people use to think about leaders? <b>They were born, not made.</b>', 'In paragraph B, what was the most important factor in successful teams? Write two words.',
                 'In paragraph C, what does <i>delegate</i> mean? Answer in one sentence.', 'In paragraph C, how often do good leaders give feedback? Write one word.', 'In paragraph D, what do the best international leaders learn to do? Write one word.'], 1, nums(5))),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u12a11', body=abc(['a reason that helps something happen (B) <b>factor</b>', 'protected, not in danger (B)', 'develop, become better (C)', 'working well and quickly (D)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Think of the best leader you know. Which of the three things in paragraph C do they do?</p>')]
    return UN.two(134, 'describing leadership styles', 'Reading', 'Quiet leaders', left, right)

def p135():
    ul = table(['', 'Useful expressions'], [
        ['Starting feedback', "Have you got ten minutes? · I'd like to give you some feedback on&nbsp;…"],
        ['Positive feedback', 'I was really impressed by&nbsp;… · … was excellent because&nbsp;…'],
        ['Constructive feedback', 'One thing you could improve is&nbsp;… · Next time, you could try&nbsp;…'],
        ['Receiving feedback', "Thanks, that's useful. · You're right. · Could you give me an example?"],
        ['Interview answers', "I've been working as&nbsp;… for&nbsp;… · My greatest strength is&nbsp;… · In my last job,&nbsp;…"],
        ['The STAR method', 'Situation: Last year,&nbsp;… · Task: I had to&nbsp;… · Action: So I&nbsp;… · Result: In the end,&nbsp;…']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Complete the conversation. The first letter of each word is given. Then listen and check.', 'ip', 6, audio='12.2', hs='u12a12', body=dlgs([
        ('LEO', f"Ji-woo, have you got ten minutes? I'd like to give you some&nbsp;{EX}&nbsp;<b>feedback</b> on the GoMart launch."),
        ('JI-WOO', f'Sure. Should I be&nbsp;{fl(1, "w", 7)}?'),
        ('LEO', f"Not at all. First, the store displays were excellent. GoMart said they were the best they'd seen this year. You've been&nbsp;{fl(2, 'm', 8)} fifty stores on your own – that's amazing."),
        ('JI-WOO', 'Thank you!'),
        ('LEO', f"One thing you could improve is asking for help&nbsp;{fl(3, 'e', 7)}. You've been working until midnight all week. Next time, tell me, and we'll get you more help."),
        ('JI-WOO', "You're right. I didn't want to look like I couldn't do it."),
        ('LEO', f"I understand. But asking for help isn't a&nbsp;{fl(4, 'w', 8)}. So, what would you like to do next?"),
        ('JI-WOO', "I'd love to manage a campaign on my own."),
        ('LEO', f"Then let's make that your&nbsp;{fl(5, 'g', 4)} for next quarter.")], '15mm', '11.8px')),
            box('str', 'Strategy · STAR answers', '<p>When an interviewer asks <i>Tell me about a time when&nbsp;…</i>, answer in four steps: <b>S</b>ituation, <b>T</b>ask, <b>A</b>ction (what <i>you</i> did), <b>R</b>esult (with a number).</p>')]
    right = [lex(ex(13, 'Sounding confident. Listen. You hear each sentence twice (a and b). Tick (✓) the confident version.', 'i', 4, audio='12.3', body=abrows_ex(("I'm very interested in this position.", 'a'), ["I've been leading a team of twelve people.", 'My greatest strength is solving problems.', "I'm ready to take on a new challenge.", "I'd be happy to relocate."]) + '<p style="font-size:11.2px;color:#5d6b7e">A clear fall sounds confident. A rise can sound unsure.</p>'), 'u12L13'),
             ex(14, 'Listen again and repeat in a confident voice.', 'p', 3, audio='12.3b'),
             ex(15, 'Prepare a STAR answer to one question. Tell it to your partner in one minute.', 'p', 8, body=abc(['Tell me about a problem you solved.', 'Tell me about a team project.', 'Tell me about a mistake you learned from.']))]
    return UN.two(135, 'giving feedback · job interviews', 'Functional language · Pronunciation', 'One thing you could improve is …', left, right,
                  top=box('ul', 'Useful language · Feedback and interviews', ul, style='padding-bottom:2mm'), lw='50%')

_c12 = [('#cfe0fa', 'blue', 'c'), ('#bfe6e6', 'teal', 'b'), ('#fddf8e', 'amber', 'd'), ('#d9bfa3', 'brown', 'a')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}">{['blue', 'teal', 'amber', 'brown'].index(n) + 1}</span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c12)) + '</div>' + abc(['closing', 'experience', 'reason for writing', 'strengths and fit'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1)
T24 = table(['STAR', 'My notes'], [[EXL + '&nbsp; Situation', 'Last year, a big order went to the wrong customer.'], ['Task', ''], ['Action', ''], ['Result', '']], 't mt wr keycol', ['30%', '70%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p136():
    m = mail('<b>To</b> careers@verdeo.com · <b>Subject</b> Application: Marketing Manager, Japan launch', [
        '<span class="hl1">Dear Ms Kim,<br>I am writing to apply for the position of Marketing Manager for the Japan launch, advertised on the Verdeo intranet.</span>',
        '<span class="hl2">For the past year and a half, I have been working as a Marketing Assistant in the Seoul office. I have been managing our convenience store campaigns, and last year I organised the launch in 50 GoMart stores, which increased sales by 40%.</span>',
        '<span class="hl3">I am particularly good at solving problems under pressure, and I enjoy working with partners from different cultures. I speak Korean, English and some Japanese, and I would be happy to relocate to Tokyo.</span>',
        '<span class="hl4">I would welcome the opportunity to discuss my application at an interview. Thank you for your time.<br>Yours sincerely,<br>Ji-woo Park</span>'])
    ad = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.2px;margin:2.4mm 0 4mm;width:96%">JOB · Events Coordinator<br>Global conference company&nbsp;·&nbsp;Lisbon<br>– events for 300+ guests<br>– English + one other language<br>– problem-solver, team player<br>– apply with CV + cover letter</div>'
    left = [m, '<div style="height:3.4mm"></div>', ex(21, 'Match each part of the letter (1–4) to its content.', 'i', 3, hs='u12a16', body=B21),
            ex(22, "What words does Ji-woo use for these? Find them in the letter above.", 'i', 4, hs='u12a17', body=abc([
                'the Present Perfect Continuous for her job&nbsp;<b style="white-space:nowrap">have been working</b>', f'the same tense for her campaigns&nbsp;{bl(20)}',
                f'her best result, with a number&nbsp;{bl(30)}', f'a word for "move to another city for work"&nbsp;{bl(20)}'], 1, nums(4)))]
    right = [box('ul', 'Useful phrases', "<p><b>Reason</b> I am writing to apply for the position of&nbsp;… advertised on / in&nbsp;…<br><b>Experience</b> For the past&nbsp;… years, I have been working as&nbsp;… · In my current role, I&nbsp;…<br><b>Strengths</b> I am particularly good at&nbsp;… · I would bring&nbsp;… to your team.<br><b>Closing</b> I would welcome the opportunity to&nbsp;… · Thank you for your time. · Yours sincerely,</p>"),
             box('str', 'Strategy · Match the advert', '<p>Underline the three most important things in the job advert. Then give one example from your experience for each – with a number if you can. Keep it to one page.</p>'),
             ex(23, 'Read the job advert. Write a cover letter (about 120 words). Use the four parts of the model. Write in your notebook.', 'i', 15, body=ad + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(137, 'planning your career', 'Writing', 'A cover letter', left, right, intro='A cover letter answers one question for the employer: why you, for this job? Keep it short, specific and confident.')

def p137():
    left = [ex(16, 'Look at the photo. What has changed since Episode 6 in Busan?', 'p', 3),
            ex(17, 'Listen to the episode. Choose the correct answer: a, b or c.', 'i', 4, audio='12.4', hs='u12a20', body=mcq([
                ('How does Leo say his first year as Head of Asia felt?', ['like five years', 'like a holiday', 'like a month'], 0),
                ('How many people are in the team now?', ['twelve', 'twenty-two', 'fifty'], 1),
                ('What job does Ji-woo get?', ['Head of People', 'Marketing Manager for Japan', 'Head of Asia'], 1),
                ('Who offers Ji-woo the job?', ['Leo', 'Hana', 'Marina'], 2),
                ('Why is Leo still wearing the shirt?', ["It's his lucky shirt.", 'It was a present.', "It's comfortable."], 0)], one=(0, 1, 2, 3, 4)))]
    right = [ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='12.4b', hs='u12a21', body=lrows_ex(("Leo thinks it's the best job he has ever had.", True), ['Hana has been building the team since June.', "Ji-woo's interview answer followed the STAR method.", 'Marina tells Ji-woo to delegate more.', "Ji-woo's interview was last week."])),
             ex(19, 'Complete what they say. Then check your answers in the audioscript on page 167.', 'i', 4, hs='u12a22', body=abc(["We've been working non-<b>stop</b> since the GoMart deal.", f"She's been&nbsp;{bl(22)} all week for the Japan launch.", f"She's been doing half of that job for&nbsp;{bl(18)} already.",
                f"I won't let you&nbsp;{bl(16)}.", f"If you'd asked for help last year, you&nbsp;{bl(20)} have been so tired.", f"If you hadn't hired Ji-woo, we wouldn't have&nbsp;{bl(18)} our Japan manager."], 1, nums(6))),
             ex(20, 'Discuss. Which character has changed most since Unit 1? And why? Where will they be in five years?', 'g', 5)]
    nxt = '<p><b>The end.</b> Thank you for following Leo, Hana and Ji-woo! Review 4 follows on page 140.</p>'
    end = box('tip', 'Next in Connected', nxt)   # the closing box sits under activity 17, so the right column fits
    return (connected(136, 12, 'One year later', "A year has passed. Leo has been Head of Asia in Seoul since last June, and Hana has joined Verdeo as Head of People. Marina is visiting the Seoul office.",
        left + ['<div style="height:2mm"></div>' + end], right, nxt).replace(end, '', 2).replace('<div style="height:2mm"></div>', '<div style="height:2mm"></div>' + end, 1))

T26 = table(['', 'One strength', 'One thing to improve'], [[EXL + '&nbsp; Ji&#8209;woo', 'a clear STAR answer with a result', 'ask the interviewers a question at the end'], ['My candidate', '', '']], 't mt wr keycol tall', ['28%', '36%', '36%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p138():
    left = [ex(24, 'Prepare. Candidates: prepare two STAR answers. Interviewers: prepare five questions and one follow-up.', 'i', 10, body=T24)]
    right = [ex(25, 'Interview for five minutes. Then change roles.', 'p', 10),
             ex(26, 'Feedback. Interviewers: write one strength and one thing to improve for your candidate. Then tell them – the way Leo did.', 'p', 5, body=T26)]
    return task(138, 'The job interview',
        '<b>Scenario</b> You are applying for an international job. The interview is today. <b>Your mission:</b> present your experience, answer with STAR stories, sound confident – and give the other candidate useful feedback.',
        [('Prepare', '10 min'), ('Interview 1', '5 min'), ('Interview 2', '5 min'), ('Feedback', '5 min')], left, right)

def p139():
    return UN.nutshell(139, [
        ('Leadership and careers', 'leadership style · delegate · empower · motivate · constructive feedback · promotion · relocate · mentor · work-life balance'),
        ('Giving feedback', "I'd like to give you some feedback on&nbsp;… · I was really impressed by&nbsp;… · One thing you could improve is&nbsp;…"),
        ('Receiving feedback', "Thanks, that's useful. · Could you give me an example?"),
        ('Interviews', "I've been working as&nbsp;… for&nbsp;… · My greatest strength is&nbsp;… · STAR: Situation, Task, Action, Result"),
        ('Cover letters', 'I am writing to apply for&nbsp;… · I would welcome the opportunity to&nbsp;…')],
        'Present Perfect Continuous · third conditional', [['Present Perfect Continuous', "I<b>'ve been working</b> here for a year."], ['simple for results', "I<b>'ve written</b> three reports."],
        ['third conditional', "If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean."], ['short forms', "If I<b>'d known</b>, I<b>'d have called</b>."]],
        'for · since · How long&nbsp;…? · all day · lately',
        'Interactive exercises for this unit: career words, the Present Perfect Continuous, the third conditional and the final episode.',
        ['describe leadership styles.', 'give and receive constructive feedback.', 'talk about my experience with the Present Perfect Continuous.',
         'imagine a different past with the third conditional.', 'answer interview questions with the STAR method.', 'write a cover letter.'])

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
p134 = css(p134, """.page.p-rea .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}""")
p133 = css(p133, ".p-gra .ex{margin-bottom:3mm!important}.p-gra .bx.gr .bb{line-height:1.46!important}")
p135 = css(p135, ".p-spk .bx.ul table.t td{padding-top:1.1mm!important;padding-bottom:1.1mm!important}.p-spk .bx.ul{margin-bottom:4mm!important}.p-spk .ex{margin-bottom:3mm!important}.p-spk .dlg{line-height:1.4!important}.p-spk .fly{margin-top:4mm!important}")
p139 = css(p139, "table.cando td{padding-top:1.7mm!important;padding-bottom:1.7mm!important}")
p137 = css(p137, """.page.p-con.hashero .cols .ex{margin-bottom:4mm!important}.page.p-con.hashero .cols .abc{row-gap:1.4mm!important}""")
p136 = css(p136, """.hl4{background:#d9bfa3!important}.p-wri .cols{gap:6mm!important}.p-wri .cols>.col:first-child{flex-basis:57%!important}
.p-wri .doc .dh{padding:1.4mm 3.4mm!important}.p-wri .doc .db{padding:1.6mm 3.4mm 1.2mm!important;font-size:12px!important;line-height:1.42!important}.p-wri .doc .db p{margin:0 0 1.8mm!important;font-size:12px!important;line-height:1.42!important}.p-wri .doc .lbox{height:5.4mm}
.p-wri .ex{margin-bottom:2mm!important}.p-wri .abc{gap:.5mm!important;margin-top:1mm!important;font-size:11.8px!important;line-height:1.36!important}
.p-wri .bx.ul{margin-bottom:3mm!important}.p-wri .bx.ul .bb{line-height:1.38!important;font-size:11.4px!important;padding-bottom:2.2mm!important}.p-wri .bx.ul .bh{padding-top:2.8mm!important}.p-wri .fly{margin-bottom:3mm!important}
.p-wri .ex .sticky{font-size:12.2px!important;line-height:1.34!important;padding:2.4mm 3.4mm!important;margin:1.6mm 0 1mm!important;width:100%!important;box-sizing:border-box;min-height:0!important}.p-wri .lines>div{height:6mm!important}.p-wri .lines{margin-top:0!important}.p-wri .cols .fly .bx{font-size:11.6px!important;line-height:1.38!important}.p-wri .model{font-size:13px!important;line-height:1.35!important;margin-top:.6mm!important}.p-wri .hht{margin-bottom:-3mm}.p-wri .ckey{margin-top:1.4mm!important;gap:1mm 2mm!important}.p-wri .ckey{grid-template-columns:repeat(3,1fr)!important}.p-wri .hht{margin-bottom:0!important}.p-wri .lines>div{height:5.4mm!important}.p-wri .doc .db p{margin:0 0 1.4mm!important}""")
PAGES = [(n, pg(fn), lab) for n, fn, lab in [(130, p130, 'Opener'), (131, p131, 'Opener'), (132, p132, 'Vocabulary'), (133, p133, 'Grammar'), (134, p134, 'Reading'),
         (135, p135, 'Functional language & pronunciation'), (136, p137, 'Connected · Ep. 12'), (137, p136, 'Writing'), (138, p138, 'Real-world task'), (139, p139, 'In a nutshell')]]

