"""REDISEÑO (prueba, sin publicar; pp. 120-129) · copia de unit11.py con el aspecto de r1kit.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
from tfkit import lrows
import r1kit, ukit
from r1kit import box, RUnit
ukit.box = box   # the shared vocabulary template also uses the new boxes
r1kit.SECOF.update({120: 'open', 121: 'open', 122: 'voc', 123: 'gra', 124: 'rea', 125: 'spk', 126: 'con', 127: 'wri', 128: 'tsk', 129: 'nut'})


UN = RUnit(11, 'Presentations', 120)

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

LOCAL_CSS = LOCAL_CSS.replace('</style>', 'table.t.wr.tall td{height:19mm;vertical-align:top}</style>')

def graph(points, labels, color='#1ea898', title=''):
    """Small line graph: points as (x 0–100, y 0–100 where 100 = top)."""
    pts = ' '.join(f'{14 + x * 1.7:.0f},{86 - y * 0.72:.0f}' for x, y in points)
    lab = ''.join(f'<text x="{14 + x * 1.7:.0f}" y="98" font-size="8" fill="#9aa5b1" text-anchor="middle" font-family="Inter">{t}</text>' for x, t in labels)
    return (f'<svg viewBox="0 0 190 104" style="width:100%;display:block"><text x="4" y="10" font-size="9" font-weight="700" fill="#16223c" font-family="Montserrat">{title}</text>'
            f'<g stroke="#e8edf3"><line x1="14" y1="22" x2="186" y2="22"/><line x1="14" y1="50" x2="186" y2="50"/><line x1="14" y1="86" x2="186" y2="86"/></g>'
            f'<polyline fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round" points="{pts}"/>{lab}</svg>')


SPK_CSS = '<style>.mrow{display:flex;align-items:center;gap:1.4mm;min-height:6.4mm;font-size:12.9px;white-space:nowrap}.mrow .no{flex:0 0 5mm;text-align:right}.mrow .vb{flex:0 0 22mm}</style>'
def spk(rows):
    """Speaker rows with a worked example first: EX, speaker, answer box."""
    return SPK_CSS + '<div style="margin-top:2mm">' + ''.join(
        f'<div class="mrow"><span class="no">{EX if i == 0 else ""}</span><span class="vb">{w}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span></div>' for i, (w, l) in enumerate(rows)) + '</div>'

def arrow_rows(rows, mm=60):
    """Sentence, then → and the answer on its own line (EX filled in, in bold)."""
    out = ''
    for i, (t, a) in enumerate(rows):
        ans = f'<b>{a}</b>' if i == 0 else (a if a else bl(mm))
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{ans}</span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'

def lrow(i, ans, t, w='5mm'):
    """Answer box first (EX filled in), then the text; the rest numbered from 1."""
    return f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 {w};text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{ans if i == 0 else ""}</span><span>{t}</span></div>'
def lbox_list(rows, gap='1.2mm'):
    return f'<div class="abc" style="grid-template-columns:1fr;gap:{gap};margin-top:2.2mm">' + ''.join(lrow(i, a, t) for i, (t, a) in enumerate(rows)) + '</div>'
def ux(t): return f'{EX}&nbsp;<b><u>{t}</u></b>'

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


GR_CSS = """<style>.g4{left:15mm;top:146mm;width:180mm;display:grid;grid-template-columns:repeat(4,1fr);gap:3mm;position:absolute}.g4>div{position:relative;border:1px solid #c3cedc;border-radius:2mm;background:#fff;padding:2.2mm 2mm 1.4mm}.g4 .tgx{left:-1.6mm;top:-2.4mm}
.sld .gg{display:grid;grid-template-columns:86mm 1fr;gap:5mm;padding:2mm 4.4mm 2.4mm;align-items:center}.sld h4{font:700 13.6px Inter;color:#14233b;margin:0 0 2mm}.sld .kn{font-size:12.4px;line-height:1.6;color:#1b2535}.sld .kn b{color:#1e5cab}</style>"""
def mini(points, labels, color, title, W=118, H=70):
    """Small line graph for the opener cards, with type that stays readable in print."""
    X = lambda x: 8 + x / 100 * (W - 18); Y = lambda y: H - 15 - y / 100 * (H - 33)
    g = ''.join(f'<line x1="6" x2="{W - 4}" y1="{y:.0f}" y2="{y:.0f}"/>' for y in (Y(100), Y(50), Y(0)))
    t = f'<text x="8" y="8" font-size="8.6" font-weight="700" fill="#14233b" font-family="Inter">{title}</text>' if title else ''
    l = ''.join(f'<text x="{X(x):.0f}" y="{H - 3}" font-size="7.4" fill="#5d6b7e" text-anchor="{"start" if x == 0 else "middle"}" font-family="Inter">{s}</text>' for x, s in labels)
    return f'<svg viewBox="0 0 {W} {H}" style="width:100%;display:block">{t}<g stroke="#dfe5ec" stroke-width=".7">{g}</g><polyline fill="none" stroke="{color}" stroke-width="2.4" stroke-linejoin="round" stroke-linecap="round" points="{" ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in points)}"/>{l}</svg>'

def p120():
    acts = [ex(1, 'Look at the photo. How does the presenter keep the audience interested?', 'p', 3, sub='a'),
        ex(1, "Read Leo's slide. Then answer the questions.", 'i', 3, sub='b', hs='u11a1b', body=abc(['How many bars were sold in December? <b>8,000.</b>', 'When was the peak?', 'How many bars were sold at the peak?', 'What percentage are repeat customers?'], 1, nums(4))),
        ex(1, 'When did you last give or watch a presentation? Was it good? And why?', 'p', 4, sub='c')]
    sl = mini([(0, 2), (20, 6), (40, 32), (60, 55), (80, 98), (100, 92)], [(0, 'Dec'), (40, 'Feb'), (80, 'May')], '#1e5cab', '', 220, 72)
    body = f"""{OC}{GR_CSS}<style>.opk2,.opt2{{margin-left:9mm}}.opv{{margin-left:9mm}}</style>{hero('u11-auditorio', -13)}
<div class="opu">UNIT</div><div class="opn">11</div><div class="opv"></div>
<div class="opk2">Presentations</div>
<div class="opt2">The big<br>picture</div>
<div class="crd prod sld"><div class="gh">Slide 2 · Korea in numbers<span>Verdeo · Leo Martins</span></div><div class="gg" style="grid-template-columns:86mm 1fr"><div style="padding:0">{sl}</div><div style="border:0;padding:0"><h4>Six months, one big trend</h4><div class="kn"><b>8,000</b> bars in Dec → <b>92,000</b> in May<br>repeat customers <b>40%</b></div></div></div></div>
<div class="lower l18" style="top:192mm">{''.join(acts)}</div>"""
    return UN.P(120, '', body, dark=True)

def p121():
    gs = [('A', 'Costs', [(0, 60), (20, 75), (40, 55), (60, 70), (80, 20), (100, 15)], [(0, 'Q1'), (40, 'Q2'), (80, 'Q3')], '#b5463c'),
          ('B', 'Online orders', [(0, 10), (20, 12), (40, 14), (60, 16), (80, 80), (100, 85)], [(0, 'Aug'), (80, 'Nov')], '#1e5cab'),
          ('C', 'Users', [(0, 15), (20, 30), (40, 45), (60, 60), (80, 95), (100, 85)], [(0, 'Jan'), (58, 'Jun'), (82, 'Jul')], '#14233b'),
          ('D', 'Market share', [(0, 30), (25, 32), (50, 50), (75, 52), (100, 52)], [(0, '2025'), (93, 'now')], '#dd9a12')]
    cards = ''.join(f'<div><span class="tgx">{l}</span>{mini(p, lb, c, "&#160;&#160;" + t)}</div>' for l, t, p, lb, c in gs)
    acts = [lex(ex(2, 'Listen to four people describing graphs. Match each speaker with a graph A–D.', 'i', 6, sub='a', audio='11.1', body=spk([('Speaker 1', 'C'), ('Speaker 2', ''), ('Speaker 3', ''), ('Speaker 4', '')])), 'u11L2a'),
        ex(2, 'Describe one of the graphs. Your partner points to the right one.', 'p', 4, sub='b')]
    body = f"""{OC}{GR_CSS}<style>.goals ul{{grid-template-columns:repeat(3,auto)!important;justify-content:space-between}}</style>{hero('u11-saopaulo', -14)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#1f86c9"></i>structuring a presentation</li><li><i style="background:#dd6a2a"></i>signposting</li>
<li><i style="background:#2b4c7e"></i>describing trends and graphs</li><li><i style="background:#dd6a2a"></i>handling questions</li>
<li><i style="background:#14233b"></i>presenting online</li></ul></div>
<div class="g4">{cards}</div>
<div class="sticky" style="position:absolute;left:122mm;top:199mm;width:70mm;box-sizing:border-box;transform:rotate(1.4deg);font-size:13.4px;line-height:1.4;z-index:4">Rule of three: give your talk three parts – people remember threes!</div>
<div class="lower" style="top:184mm">{''.join(acts)}</div>"""
    return UN.P(121, '', body, dark=True)

def p122():
    rows = [('rise / increase / go up', 'move to a higher level'), ('fall / decrease / go down', 'move to a lower level'), ('peak', 'reach the highest point'),
            ('level off', 'stop rising or falling'), ('fluctuate', 'go up and down'), ('stand at', 'be at a particular level'), ('dramatically / sharply', 'very much and very fast'),
            ('steadily', 'slowly and regularly'), ('slightly', 'a little'), ('quarter (Q1–Q4)', 'a period of three months'),
            ('market share', 'the part of a market a company has'), ('forecast', 'what will probably happen')]
    right = [ex(3, 'Match the words 1–7 with the data a–h.', 'i', 4, hs='u11a3', body=mrows([('rise / increase', 'c'), ('fall / decrease', 'f'), ('peak', 'a'), ('level off', 'g'), ('fluctuate', 'b'), ('dramatically', 'h'), ('steadily', 'd'), ('slightly', 'e')],
                ['80 → 92 → 85: the top is 92', '40 → 60 → 35 → 70 → 45', 'from 10 to 15', '+2% every month', 'from 50.0 to 50.4', 'from 15 to 10', '20 → 30 → 40 → 40 → 40', 'from 10 to 90 in one month'])),
             ex(4, 'Replace the words in bold with words from the table on the left.', 'i', 5, hs='u11a4', body=abc([
                 f'Sales <b>went up</b> steadily from January to April. →&nbsp;{fb("rose", 18)}', f'They <b>hit their highest level</b> in May, at 90,000. →&nbsp;{bl(22)}',
                 f'In June they fell <b>by a small amount</b> – just 2%. →&nbsp;{bl(22)}', f'Then they <b>stayed at the same level</b>, at about 88,000. →&nbsp;{bl(22)}',
                 f'Prices <b>went up one month and down the next</b>. →&nbsp;{bl(22)}', f'Online orders increased <b>very fast and by a lot</b> – from 5,000 to 20,000. →&nbsp;{bl(22)}'], 1, nums(6))),
             ex(5, 'Draw a simple graph about your life (sleep, coffee, sport, screen time). Describe it to a partner.', 'p', 5)]
    return UN.vocab(122, 'trends and graphs', 'Up, down and level', rows,
        ('Presentation styles', 'In some cultures, presenters give the background and the data first and the conclusion at the end. In others, the audience wants the conclusion in the first minute. Some audiences enjoy stories and humour; others expect facts and detail. What do audiences expect in your country?'), right)

def p123():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u11a6', body=table(['Describing trends', 'Tenses for results'], [
        ['Sales <b>rose sharply</b>. (verb + adverb)', 'Last year, sales <b>rose</b> by 20%. (finished)'],
        ['There was <b>a sharp rise</b> in sales. (adjective + noun)', 'This year, sales <b>have risen</b> by 30%. (up to now)'],
        ['Costs <b>fell slightly</b> in May.', 'In May, sales <b>peaked</b> at 92,000.'],
        ['There was <b>a slight fall</b> in costs.', 'Since May, costs <b>have fallen</b> slightly.']], 't mt') +
        abc(ops(['In <i>Sales rose sharply</i>, <i>rose</i> is a (<b><u>verb</u></b> / noun).', 'In <i>a sharp rise</i>, <i>sharp</i> is an (adverb / adjective).', 'In <i>There was a slight fall</i>, <i>fall</i> is a (noun / verb).',
                 'For a finished period (<i>last year, in May</i>), we use the (Past Simple / Present Perfect).', 'For a period up to now (<i>this year, since May</i>), we use the (Past Simple / Present Perfect).']), 1, nums(5))),
        ex(7, 'Each sentence has one mistake. Find it and correct it.', 'i', 6, hs='u11a7', body=arrow_rows([
            ('Costs rose steady last year.', 'Costs rose steadily last year.'), ('There was a dramatically increase in&nbsp;orders.', ''),
            ('Since January, sales rose by&nbsp;15%.', ''), ('Prices increased of 10% in&nbsp;March.', ''), ('In May, sales have peaked at&nbsp;92,000.', ''),
            ('Our market share has stood at 2% last&nbsp;year.', '')], 70) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')]
    right = [box('gr', 'Check the rules', "<p><b>verb + adverb</b> rise sharply · fall slightly · increase steadily · grow dramatically<br><b>adjective + noun</b> a sharp rise · a slight fall · a steady increase · dramatic growth</p><p><b>Prepositions</b> rise <b>by</b> 20% (the change) · rise <b>to</b> 80k (the end point) · <b>from</b> 50k <b>to</b> 80k · a rise <b>of</b> 20% · stand <b>at</b> 60k</p><hr><p><b>Tenses for results</b><br>Past Simple – a finished time: <i>last year, in May, in Q1</i><br>Present Perfect – up to now: <i>this year, since May, so far</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">Sales were risen.</span><span class="ok">Sales rose.</span><span class="x">from 50k until 80k</span><span class="ok">from 50k to 80k</span><span class="x">Costs stood on 60k.</span><span class="ok">Costs stood at 60k.</span><span class="x">Sales have levelled.</span><span class="ok">Sales have levelled off.</span></div>'),
             ex(8, 'Describe the data in five sentences. Use both forms (verb + adverb, adjective + noun) and the correct tense.', 'p', 5, body=table(['Online shop', 'Last year', 'This year (so far)'], [['Orders', '24,000', '41,000'], ['Returns', '8%', '5%'], ['App users', '2,000', '9,500']], 't mt', ['30%', '26%', '44%']))]
    return UN.two(123, 'verbs and adverbs for trends · tenses for results', 'Language focus · Grammar', 'Sales rose sharply', left, right)

def p124():
    text = UN.reading_text('Text 11.1 · From a communication blog', 'Death by PowerPoint', [
        "Most of us have seen it: a speaker reads forty slides of small text while the audience looks at their phones. Experts call it \"death by PowerPoint\", and it is one of the biggest wastes of time in business.",
        "So what makes a presentation work? Start with a simple structure that the audience can follow: tell them what you are going to say, say it, then tell them what you said. Use signposts – \"First …\", \"Let's move on to …\", \"To sum up …\" – so they always know where they are.",
        "Keep the slides simple: one idea per slide, a big number or a clear picture, and only a few words. The slides support you; they are not your script. When you show a graph, tell people what to look at: \"As you can see, sales doubled after the campaign.\"",
        "Online, it is even more important. Look at the camera, not the screen. Stop every few minutes to ask a question. And always prepare for the hardest question you could get – because someone will ask it."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Choose the best summary: a, b or c.', 'i', 3, hs='u11a9', body=abc(['Online presentations are harder than presentations in a room, so speakers need more slides.',
                 'A good presentation has a clear structure, simple slides and a speaker who guides the&nbsp;audience.', "Most business presentations fail because speakers don't practise enough at&nbsp;home."]))]
    right = [ex(10, 'Read the text again. True or false?', 'i', 5, hs='u11a10', body=lrows_ex(('"Death by PowerPoint" wastes a lot of&nbsp;time.', True), [
                 'Online, you should look at the&nbsp;screen.', 'You tell the audience your main points three&nbsp;times.',
                 'You should explain what a graph&nbsp;shows.', 'Nobody will ask the hardest&nbsp;question.', 'A slide should have a lot of&nbsp;words.'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u11a11', body=abc(['words that show where you are in a talk (B) <b>signposts</b>', 'the text you read from (C)', 'help, give strength to (C)', 'get ready (D)'], 1, nums(4)))]
    return UN.two(124, 'structuring a presentation', 'Reading', 'Less is more', left, right)

def p125():
    ul = table(['', 'Useful expressions'], [
        ['Introduction', "Today I'd like to talk about … · I've divided my talk into three parts."],
        ['Sequencing', 'First, … · Then … · Finally, …'],
        ['Moving on', "That brings me to … · Let's move on to … · Now let's look at …"],
        ['Visuals', 'As you can see, … · If you look at this graph, … · The key number here is …'],
        ['Concluding', 'To sum up, … · So, the three key points are … · Thank you for listening.'],
        ['Questions', "That's a good question. · I'm coming to that. · Can I get back to you on that?"]], 't keycol', ['27%', '73%'])
    left = [ex(12, "Complete Leo's presentation with the phrases in the box. Then listen and check.", 'ip', 6, audio='11.2', hs='u11a12', body='<div class="wbox" style="line-height:1.6"><span style="white-space:nowrap">To sum up, then</span> · <span style="white-space:nowrap">Let\'s move on to our partners</span> · <span style="white-space:nowrap"><s>I\'ve divided my presentation into three parts</s></span> · <span style="white-space:nowrap">Please feel free to ask questions at the end</span> · <span style="white-space:nowrap">That brings me to the end of the first part</span> · <span style="white-space:nowrap">let\'s start with sales</span></div>' + dlgs([
        ('LEO', f"Good morning, everyone, and thanks for joining. Today I'd like to talk about our first six months in Korea. {ux('I&#39;ve divided my presentation into three parts')}. First, I'll show you the sales figures. Then I'll talk about our partners, Hanbit and GoMart. Finally, I'll look at the plan for next year. {gp(1, 52)}."),
        ('LEO', f"So,&nbsp;{gp(2, 40)}. … {gp(3, 56)}. {gp(4, 48)}. … {gp(5, 32)}: strong sales, two good partners and a clear plan. Thank you. I'm happy to take any questions.")], '12mm', '12px')),
        box('str', 'Strategy · The rule of three', '<p>People remember things in threes. Give three parts, three reasons or three key numbers – not seven. <i>Where we are, why it worked, what\'s next.</i></p>')]
    right = [lex(ex(13, 'Pausing and emphasis. Listen. Mark the pauses ( | ) and underline the stressed words.', 'i', 4, audio='11.3', body='<div class="wbox" style="font-size:12.6px;line-height:1.7"><span class="exl">EX</span>&nbsp; In our first six months | sales rose steadily | and in May | they reached | ninety-two <u>thousand</u> bars.<br>That\'s a rise of more than a thousand per cent.</div><p style="font-size:11.2px;color:#5d6b7e">Pause between chunks of meaning. Stress the key word in each chunk – usually a number or a new idea.</p>'), 'u11L13'),
             ex(14, 'Listen again and read the text aloud with the same pauses. Your partner says: too fast, too slow or just right?', 'p', 3, audio='11.3b'),
             ex(15, 'Handling questions. Talk about one of the graphs on page 121 for a minute. The group asks you difficult questions.', 'g', 8, body=model("That's a good question. Let me show you the figures again."))]
    return UN.two(125, 'signposting · handling questions', 'Functional language · Pronunciation', "Let's move on to …", left, right,
                  top=box('ul', 'Useful language · Signposting and questions', ul, style='padding-bottom:2mm'), lw='50%')

_c11 = [('#cfe0fa', 'blue', 'a'), ('#fddf8e', 'amber', 'c'), ('#bfe6e6', 'teal', 'b'), ('#d9bfa3', 'brown', 'd')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c11)) + '</div>' + abc(['title slide', 'key number', 'reason', 'next step'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1)
T23 = table(['Slide', 'On slide', 'Speaker notes'], [[EXL + '&nbsp; 1', 'Our online shop · this year', "Today I'd like to show you how our online shop has grown this year."], ['2', '', ''], ['3', '', '']], 't mt wr keycol tall', ['15%', '35%', '50%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
T24 = table(['Part', 'Key message', 'Signpost'], [[EXL + '&nbsp; 1', 'Users rose sharply from January to May.', 'First, …'], ['2', '', "Let's move on to …"], ['3', '', 'To sum up, …']], 't mt wr keycol tall', ['14%', '44%', '42%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p126():
    def slide(cls, t, sub):
        return f'<div class="{cls}" style="border:1.2px solid #d5dce5;border-radius:1.6mm;padding:2.4mm 3mm;margin-bottom:2mm"><div style="font:800 13px Montserrat">{t}</div><div style="font-size:11px;color:#5d6b7e">{sub}</div></div>'
    slides = ('<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:2mm">' + slide('', 'Korea · six months in numbers', 'Leo Martins · board meeting · June') + slide('', '+1,000%', '8,000 → 92,000 bars a month')
              + slide('', 'Why? Flavours · Influencer · GoMart', 'three reasons') + slide('', 'Next: Japan 2027', 'an Asia office in Seoul') + '</div>')
    notes = ('<div class="wbox" style="line-height:1.6"><span style="white-space:nowrap">That\'s a rise of</span> · <span style="white-space:nowrap"><s>As you can see</s></span> · <span style="white-space:nowrap">There are three reasons for this</span> · <span style="white-space:nowrap">That brings me to</span> · <span style="white-space:nowrap">After the influencer campaign</span></div>'
             f'<div class="doc" style="margin-top:2mm"><div class="dh"><b>Speaker notes</b> · slides 2 and 3</div><div class="db" style="line-height:1.85">{ux("As you can see")}, sales started slowly in December. {gp(1, 44)}, they rose dramatically, and in May they peaked at 92,000. {gp(2, 30)} more than a thousand per cent in six months. {gp(3, 50)}: our Korean flavours, Minji\'s video and the GoMart launch. {gp(4, 32)} my last slide: Japan.</div></div>')
    card = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Online shop · this year<br>– orders: 2,000 (Jan) → 7,500 (now)<br>– why? new app, free delivery, summer campaign<br>– forecast: 10,000/month by Dec</div>'
    left = [slides, ex(21, "Complete Leo's speaker notes for the slides above with the phrases in the box.", 'i', 4, hs='u11a16', body=notes),
            ex(22, 'Find these in the speaker notes. Write them.', 'i', 4, hs='u11a17', body=abc([f'a verb + adverb <b>started slowly</b>', f'another verb + adverb&nbsp;{bl(30)}', f'a verb + <i>at</i> + a number&nbsp;{bl(30)}', f'the three reasons for the rise&nbsp;{bl(40)}'], 1, nums(4)))]
    right = [box('ul', 'Useful phrases for notes', "<p><b>Start</b> Today I'd like to show you …<br><b>Graph</b> As you can see, … rose / fell / peaked …<br><b>Reasons</b> The main reason is … · This was because …<br><b>End</b> To sum up, … · So the next step is …</p>"),
             box('str', 'Strategy · Slides vs notes', '<p>Slides: one idea, a big number, under ten words. Notes: full sentences, signposts and the story behind the number. If you can read your slide in two seconds, it\'s a good slide.</p>'),
             ex(23, 'Read the data card. Write three slides and short speaker notes for each. Write in your notebook.', 'i', 15, body=card)]
    return UN.two(127, 'structuring a presentation', 'Writing', 'Slides and speaker notes', left, right, intro='Good slides are short. The story is in what you say – so write your speaker notes as carefully as your slides.')

def p127():
    cb = lambda n, t, on=False: f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx">{"✓" if on else ""}</span><span>{t}</span></span></div>'
    left = [ex(16, 'Look at the photo. What do you think Leo will ask the board for? How do you think he feels?', 'p', 3),
            ex(17, 'Listen to the episode. Number the events in the order you hear them (1&nbsp;=&nbsp;first, 6&nbsp;=&nbsp;last).', 'i', 4, audio='11.4', hs='u11a20', body=lbox_list([
                ('Leo proposes an Asia office in Seoul.', '5'), ('Leo talks about shipping costs.', ''), ('Marina asks Leo to stay on the call.', ''),
                ('Leo shares his screen.', ''), ('Leo describes the sales figures.', ''), ('Leo gives the summer forecast.', '')])),
            ex(18, 'Listen again. Who says it? Write L (Leo), M (Marina), R (Rafael) or J (Ji-woo). Then do activity 19.', 'i', 5, audio='11.4b', hs='u11a21', body=lbox_list([
                ('"Won\'t sales fall?"', 'R'), ('"Seoul is on the line."', ''), ('"No idea at all."', ''), ('"Yes, we can see it."', ''), ('"Very clear."', ''),
                ('"Why does Marina want to talk to you alone?"', '')]))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 166.', 'i', 4, hs='u11a22', body=abc(['Can everyone see the first <b>slide</b>?', f"I'd like to tell you&nbsp;{bl(16)} things today.", f'Then, after the influencer campaign, they rose&nbsp;{bl(22)}.',
                f"I'm&nbsp;{bl(20)} to that.", f"That's a good&nbsp;{bl(20)}.", f'Which&nbsp;{bl(16)} me to my third point.'], 1, nums(6))),
             ex(20, 'Discuss. Why was the presentation successful? What do you think Marina wants to talk to Leo about? And why?', 'g', 5)]
    return connected(126, 11, 'The launch pitch', "It's June. The bars are now in 1,000 GoMart stores. Leo presents the results of the first six months in Korea to Marina, Rafael and the board in São Paulo – online, from the Seoul office, late in the evening.",
        left, right, '<p>Episode 12: <i>One year later</i> – a lot has changed for Leo, Hana and Ji-woo. The final episode.</p>')

def p128():
    left = [ex(24, 'Prepare a three-minute presentation of the data on your card (from your teacher) or of the data card on page 127. Plan three parts, one graph, signposts and a conclusion.', 'g', 12, body=T24)]
    chk = table(['Did the speaker …', 'Talk 1', 'Talk 2', 'Talk 3'], [[c, '', '', ''] for c in ['give the talk three clear parts?', 'use signposts?', 'describe the trend accurately?', 'pause and stress the key numbers?', 'deal well with the surprise card?', 'answer the questions politely?']], 't mt', ['55%', '15%', '15%', '15%'])
    right = [ex(25, 'Give your presentation to the class. Halfway through, your teacher gives you a surprise card: change your talk. Then each listener asks one difficult question.', 'g', 12,
                body='<div class="cards"><div class="card"><b>Surprise card A</b><br>"Sorry – the board has to leave in one minute. Finish now!"</div><div class="card"><b>Surprise card B</b><br>"New figures just in: sales fell 10% last month. Explain why."</div></div>'),
             ex(26, 'Feedback. Tick (✓) what each speaker did. Which presentation would you remember tomorrow? And why?', 'c', 5, body=chk)]
    return task(128, 'Present the results',
        '<b>Scenario</b> The board wants to know how your company is doing. You have three minutes and one graph. <b>Your mission:</b> structure the talk, describe the trend clearly, use the rule of three, deal with a surprise and handle the hard questions.',
        [('Prepare', '12 min'), ('Present', '3 min each'), ('Questions', '2 min each'), ('Feedback', '5 min')], left, right)

def p129():
    return UN.nutshell(129, [
        ('Trends', 'rise · fall · peak · level off · fluctuate · stand at · dramatically · sharply · steadily · slightly'),
        ('Structure', "Today I'd like to … · I've divided my talk into three parts. · First, … Then … Finally, …"),
        ('Signposting', "That brings me to … · Let's move on to … · As you can see, … · To sum up, …"),
        ('Questions', "That's a good question. · I'm coming to that. · Can I get back to you on that?"),
        ('Data', 'Q1–Q4 · market share · forecast · from … to … · by 20%')],
        'Trends and tenses for results', [['verb + adverb', 'Sales <b>rose sharply</b>.'], ['adjective + noun', 'a <b>sharp rise</b> in sales'],
        ['Past Simple', 'Last year, sales <b>rose</b> by 20%.'], ['Present Perfect', 'This year, sales <b>have risen</b> by 30%.']],
        'rise <b>by</b> 20% · a rise <b>of</b> 20% · rise <b>to</b> 80k',
        'Interactive exercises for this unit: trends, tenses for results, the presentation blog and Episode 11.',
        ['structure a presentation with a clear beginning, middle and end.', 'use signposting language to guide my audience.', 'describe trends and graphs with verbs, nouns, adjectives and adverbs.',
         'choose the right tense for results.', 'handle questions politely after a presentation.', 'present effectively online.'])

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
p124 = css(p124, """.page.p-rea .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}""")
p127 = css(p127, """.page.p-con.hashero .cols .ex{margin-bottom:3.4mm!important}.page.p-con.hashero .cols .abc{row-gap:.7mm!important;margin-top:1.2mm!important}.page.p-con.hashero .cols .col:last-child .abc{row-gap:2.4mm!important}.page.p-con.hashero .cols .col:last-child .ex{margin-bottom:7mm!important}.p-con .abc .lbox{height:5.2mm}""")
p126 = css(p126, """.p-wri .cols{gap:6mm!important}.p-wri .cols>.col:first-child{flex-basis:56%!important}
.p-wri .doc .dh{padding:1.4mm 3.4mm!important}.p-wri .doc .db{padding:1.4mm 3.4mm!important;font-size:12px!important;line-height:1.54!important}.p-wri .t23 td{font-size:11.6px!important}
.p-wri .ex{margin-bottom:2.4mm!important}.p-wri .abc{gap:.6mm!important;margin-top:1mm!important;font-size:12px!important;line-height:1.38!important}
.p-wri .bx.ul{margin-bottom:3mm!important}.p-wri .bx.ul .bb{line-height:1.4!important;font-size:11.6px!important;padding-bottom:2.2mm!important}.p-wri .bx.ul .bh{padding-top:2.8mm!important}.p-wri .fly{margin-bottom:3mm!important}.p-wri .cols .fly .bx{font-size:11.6px!important;line-height:1.38!important}
.p-wri .wbox{padding:1.4mm 3mm!important}.p-wri .ex .sticky{font-size:12.2px!important;line-height:1.36!important;padding:2.4mm 3.4mm!important;margin:1.6mm 0 0!important;width:100%!important;box-sizing:border-box;min-height:0!important}
.p-wri .t23{margin-top:1.5mm}.p-wri .t23 table.t td{height:7.4mm;padding-top:1.1mm!important;padding-bottom:1.1mm!important;vertical-align:middle}.p-wri .t23 table{margin-top:0!important}""",
    [('font:800 13px Montserrat">', 'font:700 11.8px Montserrat;letter-spacing:-.01em">'), ('padding:2.4mm 3mm;margin-bottom:2mm', 'padding:1.2mm 2.6mm;margin-bottom:1.4mm'), ('</div><div class="ft">', '<div class="t23">' + T23 + '</div></div><div class="ft">')])
PAGES = [(n, pg(fn), lab) for n, fn, lab in [(120, p120, 'Opener'), (121, p121, 'Opener'), (122, p122, 'Vocabulary'), (123, p123, 'Grammar'), (124, p124, 'Reading'),
         (125, p125, 'Functional language & pronunciation'), (126, p127, 'Connected · Ep. 11'), (127, p126, 'Writing'), (128, p128, 'Real-world task'), (129, p129, 'In a nutshell')]]
