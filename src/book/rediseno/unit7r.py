"""REDISEÑO (prueba, sin publicar; pp. 76-85) · copia de unit7.py con el aspecto de r1kit.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
from tfkit import lrows
import r1kit, ukit
from r1kit import box, RUnit
ukit.box = box   # the shared vocabulary template also uses the new boxes
r1kit.SECOF.update({76: 'open', 77: 'open', 78: 'voc', 79: 'gra', 80: 'rea', 81: 'spk', 82: 'con', 83: 'wri', 84: 'tsk', 85: 'nut'})


UN = RUnit(7, 'Customer Service', 76)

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
    return h.replace('<span class="meta">', '<span class="sp"> </span><span class="meta">')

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
def vb(v, mm=22): return f'<span style="white-space:nowrap">{bl(mm)}&nbsp;({v})</span>'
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
    return TFCSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4;grid-auto-rows:minmax(8.6mm,1fr)">' + rows + '</div>'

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
.invc{left:59mm;top:146mm;width:55mm;height:46mm}.invc .gh{padding:1.7mm 2mm 1.6mm 5.6mm;font-size:10.2px;white-space:nowrap;letter-spacing:-.01em}.invc .gb{padding:2.4mm 3mm;font-size:11.4px;line-height:1.5}.invc .gb div{display:flex;justify-content:space-between;padding:.9mm 0}.invc .dup{color:#b5332e}.invc .tot{border-top:1px solid #d5dde7;font-weight:700;margin-top:.8mm}.invc p{color:#5d6b7e;margin:1.4mm 0 0;font-size:10.6px}</style>"""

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

def p76():
    acts = [ex(1, 'Look at the photo. What do these people do? Would you like their job? Explain why / why not.', 'p', 3, sub='a'),
        ex(1, "Read Yuna's email to Leo. Then answer the questions.", 'i', 3, sub='b', hs='u7a1b', body=abc(['Which company is the email from? <b>Hanbit Foods.</b>', 'What is the order number?', 'What is wrong with the labels?', 'When do the stores need the products?'], 1, nums(4))),
        ex(1, 'When did you last complain about a product or a service? What happened?', 'p', 4, sub='c')]
    body = f"""{OC}{hero('u7-atencion', -13)}
<div class="opu">UNIT</div><div class="opn">7</div><div class="opv"></div>
<div class="opk2">Customer Service</div>
<div class="opt2">We have a problem</div>
<div class="crd mailc"><div class="gh">Email · Hanbit Foods<span>From Yuna Seo · To Leo Martins</span></div><div class="gb"><b class="s">Order KO-2291 – wrong products</b>Dear Leo, I am afraid there is a problem with our first order. The labels are in <b>Portuguese</b> and the flavours are not the Korean ones. Our stores need the correct products by <b>Friday 21&nbsp;November</b>. Could you call me today? Best, Yuna</div></div>
<div class="lower l18" style="top:189mm">{''.join(acts)}</div>"""
    return UN.P(76, '', body, dark=True)

T2A = table(['Call', 'Problem', 'Solution'], [[EXL + '&nbsp; 1', "the coffee machine hasn't arrived", 'a new machine today, with free express delivery'], ['2', '', ''], ['3', '', '']], 't mt wr', ['14%', '40%', '46%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p77():
    acts = [lex(ex(2, 'Listen to three customer service calls. Complete the table below.', 'i', 6, sub='a', audio='7.1', body=T2A), 'u7L2a'),
        ex(2, 'Give each agent a mark out of 10. Who was the best? And why?', 'p', 4, sub='b')]
    body = f"""{OC}{hero('u7-santos', -24)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#2b4c7e"></i>handling complaints</li><li><i style="background:#dd6a2a"></i>apologising and offering solutions</li>
<li><i style="background:#1e5cab"></i>explaining what went wrong</li><li><i style="background:#8fb0de"></i>replying to a complaint in writing</li></ul></div>
<div class="crd pers" style="left:15mm;width:40mm"><div class="im">{photo('u7-parcel', 'An empty doorstep and a delivery app showing "delayed"', "", style="width:100%;height:100%")}</div><div class="nm"><b>Call 1</b><br>Online order</div><span class="tg">A</span></div>
<div class="crd invc"><div class="gh">Invoice 40877 · Office Supplies Ltd</div><div class="gb"><div>Printer paper, 20 boxes<span>€185.00</span></div><div class="dup">Printer paper, 20 boxes<span>€185.00</span></div><div class="tot">Total<span>€370.00</span></div><p>Call 2 · paid by card, 2&nbsp;March</p></div><b class="tg">B</b></div>
<div class="crd pers" style="left:118mm;width:40mm"><div class="im">{photo('u7-software', 'A frustrated team looking at a frozen screen', "", style="width:100%;height:100%")}</div><div class="nm"><b>Call 3</b><br>Software</div><span class="tg">C</span></div>
<div class="sticky" style="left:163mm;top:146mm;width:32mm;min-height:44mm;box-sizing:border-box;font-size:12.6px;line-height:1.5;padding:5mm 2mm 3mm 3.6mm;transform:rotate(1.2deg);z-index:2">Good service =&nbsp;LAST<br><b>L</b>isten<br><b>A</b>pologise<br><b>S</b>olve<br><b>T</b>hank ✓</div>
<span class="tgx" style="left:161mm;top:143.6mm">D</span>
<div class="lower" style="top:201mm">{''.join(acts)}</div>"""
    return UN.P(77, '', body, dark=True)

# ex 3 · odd one out: the odd word is never in the same place twice in a row
_odd = [(['faulty', 'damaged', 'a refund', 'missing'], 2), (['a replacement', 'delayed', 'compensation', 'a goodwill gesture'], 1),
        (['look into', 'sort out', 'deal with', 'damaged'], 3), (['a goodwill gesture', 'missing', 'faulty', 'delayed'], 0),
        (['escalate', 'look into', 'compensation', 'sort out'], 2), (['a refund', 'faulty', 'a replacement', 'compensation'], 1)]
def _orow(i, ws, k):
    w = ' · '.join(f'<span class="circ">{x}</span>' if (i == 0 and j == k) else x.replace(' ', '&nbsp;') for j, x in enumerate(ws))
    why = '<br><span style="color:#5d6b7e">It\'s a solution, not a problem.</span>' if i == 0 else ''
    return f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{w}{why}</span></div>'
B3 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(_orow(i, ws, k) for i, (ws, k) in enumerate(_odd)) + '</div>'

# ex 4 · replace the words in bold
_rep = [("The Korean flavours are <b>not there</b> – Hanbit got Brazilian bars.", 'missing'), ("I'll <b>find out the facts about</b> it with Diego today.", None),
        ("Some boxes are also <b>broken</b>.", None), ("Offer them <b>their money back</b> or a replacement?", None),
        ("Maybe <b>a little present to keep them happy</b>: free samples.", None), ("We'll <b>solve the problem</b> by Wednesday!", None)]
def _rrow(i, t, a):
    ans = gx(a, 20) if i == 0 else gp(i, 30)
    return f'<div style="margin-bottom:1.4mm">{t}<br><span style="white-space:nowrap">→&nbsp;{ans}</span></div>'
B4 = '<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:12.8px;line-height:1.45;margin-top:2.4mm;width:96%">' + ''.join(_rrow(i, t, a) for i, (t, a) in enumerate(_rep)) + '</div>'

def p78():
    rows = [('make a complaint', 'say you are not happy with something'), ('deal with', 'take action to solve a problem'), ('faulty', 'not working correctly'), ('damaged', 'broken or harmed'),
            ('delayed / missing', 'late / not there'), ('look into', 'try to find out the facts'), ('sort out', 'solve a problem'), ('a refund', 'money you give back'),
            ('a replacement', 'a new product instead of a broken one'), ('compensation', 'money or a service because of a problem'), ('a goodwill gesture', 'something you give to keep a good relationship'),
            ('escalate', 'pass a problem to a more senior person')]
    right = [ex(3, 'Circle the odd one out in each group. And why?', 'i', 4, hs='u7a3', body=B3),
             ex(4, "Replace the words in bold in Leo's notes with words from the table on the left.", 'i', 5, hs='u7a4', body=B4),
             ex(5, 'Tell a partner about a problem you had with a product or service. What did the company do? What should it have done?', 'p', 5)]
    return UN.vocab(78, 'problems and solutions', 'What seems to be the problem?', rows,
        ('Complaining across cultures', 'In some countries, customers complain directly and expect a fast answer. In others, people prefer not to complain at all – they just don\'t come back. A silent customer is not always a happy customer! How do people complain in your country: face to face, by phone, online?'), right)

def p79():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u7a6', body=table(['Polite language', 'Past Continuous and Past Simple'], [
        ['<b>I\'m afraid</b> there <b>seems to be</b> a problem.', 'We <b>were loading</b> the container <b>when</b> the system <b>crashed</b>.'],
        ['<b>Would you mind</b> send<b>ing</b> me the photos?', '<b>While</b> they <b>were unpacking</b>, they <b>noticed</b> the labels.'],
        ['<b>I was wondering if</b> you could call me.', 'What <b>were</b> you <b>doing</b> when it <b>happened</b>?'],
        ['<b>Could</b> you <b>possibly</b> check the address?', 'The box <b>was</b> already damaged.']], 't mt') +
        abc(["We use <i>I'm afraid</i> to give (<b><u>bad</u></b> / good) news.", '<i>Would you mind …?</i> takes (to send / sending).', '<i>Could you possibly …?</i> is a (polite / direct) request.',
            'Past Continuous = the (longer / shorter) action.', 'The Past Simple action (continues / interrupts).', 'Use (when / while) before the Past Continuous.'], 1, nums(6))),
        ex(7, 'Complete the sentences with the correct form of the verbs in brackets.', 'i', 5, hs='u7a7', body=abc([
            f"While we&nbsp;{fb('were checking', 26)} (check) the order, it crashed.", f'While Emma&nbsp;{vb("talk", 18)}, the line went dead.',
            f'Would you mind&nbsp;{vb("send", 18)} the invoice?', f'When I&nbsp;{vb("open", 18)} the box, I saw the problem.',
            f'We&nbsp;{vb("unpack", 18)} the boxes when we saw the labels.', f'There&nbsp;{vb("seem", 18)} to be a problem.',
            f'I was wondering if you&nbsp;{vb("can", 18)} call me.'], 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Explain what went wrong – politely! Use the prompts.', 'p', 5, body='<div class="wbox"><s>update the website → crash</s> · move to a new warehouse → lose orders · print labels → printer stop</div>' + model("I'm afraid we were updating the website when it crashed, so your order wasn't saved."))]
    right = [box('gr', 'Check the rules', "<p><b>Polite language</b><br><i>I'm afraid …</i> (bad news) · <i>There seems to be …</i><br><i>Would you mind</i> + <b>-ing</b>? · <i>Could you possibly …?</i><br><i>I was wondering if you could …</i> · <i>I'd be grateful if you could …</i></p><hr><p><b>Past Continuous</b> (was / were + -ing) – a longer action in progress, the background.<br><b>Past Simple</b> – a short action, often one that interrupts.<br><i>We <b>were loading</b> the truck <b>when</b> it <b>started</b> to rain.</i><br><i><b>While</b> I <b>was talking</b> to her, the line <b>went</b> dead.</i></p><p class='sm'>State verbs (be, know, seem) are not usually continuous.</p>"),
             box('tip', 'Explaining, not making excuses', '<p>Explain what went wrong in one or two clear sentences, then move on to the solution. <i>While we were moving warehouses, some orders were delayed. We\'ll send yours today.</i></p>'),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">Would you mind to send it?</span><span class="ok">Would you mind sending it?</span><span class="x">When I was arriving, it rained.</span><span class="ok">When I arrived, it was raining.</span><span class="x">We were knowing about it.</span><span class="ok">We knew about it.</span><span class="x">I was wondering that you …</span><span class="ok">I was wondering if you …</span></div>')]
    return UN.two(79, 'polite language · Past Continuous and Past Simple', 'Language focus · Grammar', 'While we were loading, …', left, right)

# ex 9 · steps in the order the text gives them (the list is mixed; EX is step 3)
_steps = [('Explain what went wrong in simple words.', 3), ('Follow up a week later.', None), ('Listen without interrupting.', None),
          ('Offer a solution – and a choice if possible.', None), ('Apologise sincerely.', None)]
B9 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{n if i == 0 else ""}</span><span>{h}</span></div>' for i, (h, n) in enumerate(_steps)) + '</div>'

# ex 10 · a, b or c (the EX answer in bold)
def mcq(rows):
    out = ''
    for i, (q, ops, k) in enumerate(rows):
        o = '<br>'.join(f'{chr(97 + j)})&nbsp;' + (f'<b>{x}</b>' if (i == 0 and j == k) else x) for j, x in enumerate(ops))
        no = EX if i == 0 else f'{i}.'
        out += f'<div><span class="ol">{no}</span><span>{q}<br><span style="display:block;margin:.2mm 0 .4mm 1mm;font-size:11.8px;line-height:1.35">{o}</span></span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'
_q10 = [('In paragraph A, after a problem is solved well, customers …', ['They never come back.', 'They can become more loyal.', 'Good service costs too much.'], 1),
        ('In paragraph B, what should agents do while the customer is talking?', ['offer a quick solution', 'check the computer', 'listen without interrupting'], 2),
        ('In paragraph C, which apology is better?', ['"We\'re sorry, we made a mistake."', '"We\'re sorry if you were unhappy."', '"We\'re sorry for any problems."'], 0),
        ('In paragraph D, why do good agents offer a choice?', ['It is cheaper for the company.', 'The customer feels in control.', 'The manager asks them to.'], 1),
        ('In paragraph E, what happens to a complaint without an answer?', ['It becomes a one-star review.', 'It disappears after a week.', 'It goes to the manager.'], 0)]

def p80():
    text = UN.reading_text('Text 7.1 · From a customer service magazine', 'Turning angry customers into fans', [
        "A customer who complains is a customer who still cares. Research suggests that when a company solves a problem quickly and well, customers are often more loyal than before the problem happened. Experts call this the <i>service recovery paradox</i>.",
        "So what do the best companies do? First, they listen. They let the customer explain everything without interrupting – even when the agent already knows the answer. Frustrated people need to feel heard before they can listen to a solution.",
        "Second, they apologise sincerely. Not \"We're sorry if you were unhappy\", but \"We're sorry, we made a mistake.\" Then they explain what went wrong in simple words. Customers don't want excuses, but they do want to understand.",
        "Then comes the solution: a replacement, a refund or a goodwill gesture. Good agents offer a choice when they can, so the customer feels in control. Finally, they follow up. A short message a week later – \"Is everything OK now?\" – can turn an angry customer into a fan who tells their friends.",
        "The one thing that never works? Silence. A complaint without an answer quickly becomes a one-star review – and thousands of people read it."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Number the steps of good service in the order the text gives them (1 = first, 5 = last).', 'i', 4, hs='u7a9', body=B9)]
    right = [ex(10, 'Choose the correct answer: a, b or c.', 'i', 5, hs='u7a10', body=mcq(_q10)),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u7a11', body=abc(['faithful, buying again from the same company (A) <b>loyal</b>', 'reasons you give to avoid blame (C)', 'honestly, really meaning it (C)', 'angry and impatient (B)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Think of a company that solved a problem for you very well – or very badly. Which steps in the text did it follow?</p>')]
    return UN.two(80, 'handling complaints', 'Reading', 'Complaints are a gift', left, right)

def p81():
    ul = table(['LAST', 'Useful expressions'], [
        ['<b>L</b>isten', 'I see. · Could you tell me exactly what happened? · Can I just check: …?'],
        ['<b>A</b>pologise', "I'm really sorry about that. · I do apologise. · I completely understand – that must be very frustrating."],
        ['Explain', 'We\'ve looked into it. · While we were …, … · I\'m afraid there was a mistake in …'],
        ['<b>S</b>olve', "What I can do is … · We'll send you … by … · Would you prefer a refund or a replacement?"],
        ['<b>T</b>hank', 'Thank you for letting us know. · Thanks for your patience. · It won\'t happen again.']], 't keycol', ['20%', '80%'])
    left = [ex(12, 'Yuna calls Leo about the delivery. Complete the call with the words in the box. Then listen and check.', 'ip', 6, audio='7.2', hs='u7a12', body='<div class="wbox">possibly · mind · <s>seems</s> · sorry · were · understand</div>' + dlgs([
        ('YUNA', f"Leo, it's Yuna from Hanbit Foods. I'm afraid there&nbsp;{gx('seems', 16)} to be a problem with your first delivery."), ('LEO', "Oh no. What's happened?"),
        ('YUNA', f"We&nbsp;{gp(1, 14)} unpacking the boxes this morning when we noticed the labels. They're in Portuguese. And the flavours are wrong – there's no yuzu, no sesame. These are your Brazilian bars."),
        ('LEO', f"I'm really&nbsp;{gp(2, 16)}, Yuna. That's not what you ordered. Would you&nbsp;{gp(3, 14)} sending me some photos of the labels?"), ('YUNA', 'Of course. But our stores are expecting the Korean flavours next week.'),
        ('LEO', f"I completely&nbsp;{gp(4, 18)}. I'll find out what happened today. Could I&nbsp;{gp(5, 18)} call you back by five o'clock with a solution?"), ('YUNA', "Yes, please. I'll be in the office.")], '12mm')),
        box('str', 'Strategy · The LAST method', '<p><b>LAST</b> = <b>L</b>isten · <b>A</b>pologise · <b>S</b>olve · <b>T</b>hank. Use the four steps in order: <b>Listen</b> without interrupting, <b>Apologise</b> sincerely, <b>Solve</b> the problem with a clear next step and a time, and <b>Thank</b> the customer. Don\'t argue about who was right.</p>')]
    right = [lex(ex(13, 'Sounding sympathetic. Listen. You hear each sentence twice (a and b). Tick the version that sounds warm and sympathetic.', 'i', 4, audio='7.3', body=abrows_ex(("I'm really sorry about that.", 'b'), ['I do apologise.', 'I completely understand.', 'That must be very frustrating.', 'Let me sort it out for you.']) + '<p style="font-size:11.2px;color:#5d6b7e">A sympathetic voice is a little slower, with a clear fall at the end.</p>'), 'u7L13'),
             ex(14, 'Listen again and repeat with a warm voice. Then react to your partner\'s problems.', 'p', 3, audio='7.3'),
             ex(15, 'Role-play. Student A is a customer, Student B an agent. Use LAST. Then change roles.', 'p', 8, body='<div class="cards"><div class="card"><b>1</b> Your hotel room was noisy all night.</div><div class="card"><b>2</b> Your new phone stopped charging.</div><div class="card"><b>3</b> The restaurant forgot your vegetarian meal.</div></div>')]
    return UN.two(81, 'handling complaints', 'Functional language · Pronunciation', 'I completely understand', left, right,
                  top=box('ul', 'Useful language · Handling a complaint', ul, style='padding-bottom:2mm'), lw='50%')


# ex 21 · the email in the wrong order (EX = paragraph 4); the parts: thanks 1, apology 2, explanation 3, solution 4, closing 5
_mparas = [('The correct products will arrive by air on Wednesday 19 November, and we will collect the wrong boxes at no cost to you. As a goodwill gesture, we would like to offer you 500 free samples for your stores.', 4),
           ('I am very sorry for the inconvenience this has caused you and your stores.', None),
           ('Thank you again for your patience. Please do not hesitate to contact me if you have any questions.', None),
           ('We have looked into the matter. While our team was loading two containers on 3 October, our system crashed and the labels were swapped.', None),
           ('Thank you for letting us know about the problem with order KO-2291, and for sending the photos so quickly.', None)]
# ex 22 · informal → formal (the phrases are in the email)
_inf = [('Thanks for telling us about …', 'Thank you for letting us know about …'), ('We checked what happened.', None), ('Call me if you need anything.', None),
        ('Sorry about the mess.', None), ("Here's something free to say sorry: …", None)]
def _irow(i, t, a):
    ans = f'<b>{a}</b>' if a else bl(62)
    return f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{ans}</span></div>'
B22 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2mm">' + ''.join(_irow(i, t, a) for i, (t, a) in enumerate(_inf)) + '</div>'

def p82():
    def para(i, n, t):
        lab = f'<span class="exl" style="flex:0 0 5mm;text-align:right">EX</span>' if i == 0 else '<span style="flex:0 0 5mm"></span>'
        return f'<div style="display:flex;gap:2mm;align-items:flex-start">{lab}<span class="lbox{" x" if i == 0 else ""}" style="margin-top:.4mm">{n if i == 0 else ""}</span><span>{t}</span></div>'
    m = mail('<b>To</b> Yuna Seo, Hanbit Foods<br><b>Subject</b> RE: Order KO-2291 – wrong products', ['Dear Ms Seo,'] + [para(i, n, t) for i, (t, n) in enumerate(_mparas)] + ['Kind regards,<br>Leo Martins'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.6px;margin:2.4mm 0 4mm;width:96%">Customer: Mr Alves<br>– hotel booking paid twice (€180)<br>– why? system update 3 March<br>– solution: refund in 5 days<br>– gesture: free breakfast next stay</div>'
    left = [m, '<div style="height:3.5mm"></div>', ex(21, "The paragraphs of Leo's email above are in the wrong order. Number them 1–5.", 'i', 3, hs='u7a16'),
            ex(22, "Leo's first draft was too informal. Find the phrase in his email that he used instead.", 'i', 4, hs='u7w22', body=B22)]
    right = [box('ul', 'Useful phrases', "<p><b>Thanks</b> Thank you for your email. · Thank you for contacting us.<br><b>Apology</b> Please accept our apologies for … · We apologise for the delay.<br><b>Explanation</b> While we were …, … · Unfortunately, …<br><b>Solution</b> We will … by … · We have already …<br><b>Closing</b> If you have any questions, please let me know. · We look forward to working with you again.</p>"),
             box('str', 'Strategy · Reply fast, promise carefully', '<p>Answer within 24 hours, even if you don\'t have the full solution yet. Never promise a date you can\'t keep – a second disappointment is worse than the first.</p>'),
             ex(23, 'Read the notes. Write a reply to the customer (120–150 words). Use the five parts of the model. Write in your notebook.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(83, 'replying to a complaint', 'Writing', 'A reply to a complaint', left, right, intro='A good reply turns a problem into trust: thank, apologise, explain briefly, solve – and close warmly.')

# ex 17 · events in the order you hear them (EX = event 2)
_ev = [('The labels were swapped.', 2), ('Emma offered to send the Korean bars by air.', None), ('Ji-woo checked every box with Yuna.', None),
       ('The computer system crashed.', None), ('Leo phoned Yuna.', None), ('The customer in Lisbon called Diego.', None)]
B17 = '<div class="abc" style="grid-template-columns:1fr;gap:1.4mm;margin-top:2mm">' + ''.join(f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{n if i == 0 else ""}</span><span>{h}</span></div>' for i, (h, n) in enumerate(_ev)) + '</div>'

# ex 18 · a, b or c with short options on one line
def mcq1(rows):
    out = ''
    for i, (q, ops, k) in enumerate(rows):
        o = '&ensp; '.join(f'<span style="white-space:nowrap">{chr(97 + j)})&nbsp;' + (f'<b>{x}</b>' if (i == 0 and j == k) else x) + '</span>' for j, x in enumerate(ops))
        out += f'<div><span class="ol">{EX if i == 0 else f"{i}."}</span><span>{q}<br><span style="font-size:12.2px">{o}</span></span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.4mm;margin-top:2mm">{out}</div>'
_q18 = [('Where were the containers?', ['in Lisbon', 'in Seoul', 'in Santos'], 2),
        ('How many containers was Nordhaven moving that day?', ['forty', 'four', 'two'], 0),
        ('When will the Korean bars arrive?', ['on Friday', 'on Wednesday', 'next week'], 1),
        ('Who pays for the air freight?', ['Verdeo', 'Hanbit', 'Nordhaven'], 2),
        ('Why does Yuna thank Leo?', ['He is honest.', 'He is fast.', 'He is funny.'], 0)]

def p83():
    left = [ex(16, 'Look at the photo. How does Leo feel? What do you think went wrong – and who is responsible?', 'p', 3),
            ex(17, 'Listen to the episode and number the events in the order you hear them (1 = first, 6 = last).', 'i', 4, audio='7.4', hs='u7a20', body=B17),
            ex(18, 'Listen again. Choose the correct answer: a, b or c. Then do activity 19.', 'i', 5, audio='7.4', hs='u7a21', body=mcq1(_q18))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 162.', 'i', 4, hs='u7a22', body=abc(['While they were <b>loading</b>, the computer system crashed.', f'Nobody&nbsp;{bl(22)}.', f'The mistake&nbsp;{bl(22)} in our system.',
                f'First, thank you for being so&nbsp;{bl(22)}.', f"We've found&nbsp;{bl(14)} what went wrong.", f"It's our job to&nbsp;{bl(14)} it."], 1, nums(6))),
             ex(20, 'Discuss. Which LAST steps does Leo use with Yuna? Would you buy from Verdeo again? Explain why / why not.', 'g', 5)]
    return connected(82, 7, 'The wrong delivery', "After the trade fair, Yuna placed a small first order to try the Korean flavours in five Hanbit stores. The shipment has arrived – but Yuna isn't happy. Leo calls an urgent video meeting.",
        left, right, '<p>Episode 8: <i>The taste test</i> – Leo and Ji-woo present the new flavours to Hanbit\'s toughest manager.</p>')

def p84():
    chk = table(['Did your agent …', 'Call 1', 'Call 2', 'Call 3'], [[c, '', '', ''] for c in ['listen without interrupting?', 'apologise with a warm voice?', 'explain what went wrong?', 'offer a solution and a time?', 'thank you?', 'send a clear follow-up message?']], 't mt', ['55%', '15%', '15%', '15%'])
    left = [ex(24, 'Prepare. Customers: choose a problem and prepare your story. Agents: prepare one phrase for each LAST step.', 'p', 6, body='<div class="wbox" style="font-size:12px;line-height:1.6">• What happened? When? How do you feel?<br>• What do you want: a refund, a replacement, an apology?<br>• Agents: explain what went wrong with the Past Continuous.</div>'),
            ex(25, 'Role-play three calls, four minutes each. Change roles after each call.', 'p', 12),
            ex(26, 'Follow up. Agents: write a short message to one of your customers. Check that everything is OK now.', 'i', 4, body=model('Dear Mr Alves, I just wanted to check that the refund has arrived. Is everything OK now? Best wishes, Laura') + '<div class="lines"><div></div><div></div></div>')]
    right = [ex(27, 'Feedback. Customers: tick (✓) what your agent did. Would you buy from this company again? And why?', 'p', 4, body=chk)]
    return task(84, 'The complaints desk',
        '<b>Scenario</b> You work on the customer service desk of an online company. Today is a busy day. <b>Your mission:</b> deal with three complaints using LAST, explain what went wrong, follow up – and keep every customer.',
        [('Prepare', '6 min'), ('Calls 1–3', '12 min'), ('Follow-up', '4 min'), ('Feedback', '4 min')], left, right)

def p85():
    return UN.nutshell(85, [
        ('Problems and solutions', 'faulty · damaged · delayed · look into · sort out · a refund · a replacement · compensation · a goodwill gesture'),
        ('Listen and apologise', 'Could you tell me exactly what happened? · I\'m really sorry about that. · I completely understand.'),
        ('Explain and solve', 'We\'ve looked into it. · What I can do is … · Would you prefer a refund or a replacement?'),
        ('Thank', 'Thank you for letting us know. · Thanks for your patience. · It won\'t happen again.'),
        ('Writing', 'I am very sorry for the inconvenience. · Please do not hesitate to contact me.')],
        'Polite language · past tenses', [['polite request', '<b>Would you mind</b> send<b>ing</b> …? · <b>Could you possibly</b> …?'], ['bad news', '<b>I\'m afraid</b> there <b>seems to be</b> a problem.'],
        ['Past Continuous', 'We <b>were loading</b> the truck …'], ['Past Simple', '… <b>when</b> the system <b>crashed</b>.']],
        '<i>while</i> + Past Continuous · <i>when</i> + Past Simple',
        'Interactive exercises for this unit: problems and solutions, polite language, past tenses and Episode 7.',
        ['listen to a complaint and show that I understand.', 'apologise sincerely and sound sympathetic.', 'explain what went wrong with the Past Continuous and Past Simple.',
         'use polite language to make requests.', 'offer solutions such as a refund or a replacement.', 'reply to a complaint in writing.'])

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
p79 = css(p79, """.p-gra .ex{margin-bottom:2.6mm!important}.p-gra table.t td{padding-top:1.2mm!important;padding-bottom:1.2mm!important;line-height:1.34!important}.p-gra .abc{gap:.5mm!important;margin-top:1.4mm!important;line-height:1.36!important}""")
p80 = css(p80, """.page.p-rea .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}.page.p-rea .text.art{margin-bottom:0!important}.p-rea .cols>.col:first-child{flex-basis:54%!important}
.p-rea .col:last-child .ex{margin-bottom:2.4mm!important}.p-rea .col:last-child .abc{gap:.6mm!important;margin-top:1.2mm!important;font-size:12.2px!important;line-height:1.33!important}.p-rea .col:last-child .bx{margin-bottom:0!important}.p-rea .col:last-child .bx .bb{line-height:1.42!important;padding-bottom:2.4mm!important}""")
p81 = css(p81, """.p-spk .bx.ul table.t td{padding-top:1.1mm!important;padding-bottom:1.1mm!important}.p-spk .bx.ul{margin-bottom:4mm!important}.p-spk .dlg{line-height:1.38!important;row-gap:.3mm!important}.p-spk .ex{margin-bottom:2.8mm!important}.p-spk .wbox{padding:1.4mm 3mm!important;margin:1.4mm 0!important}""")
p83 = css(p83, """.page.p-con.hashero .cols .col:first-child .abc{row-gap:1.7mm!important;margin-top:1.6mm!important}.page.p-con.hashero .cols .col:last-child .abc{row-gap:3.4mm!important}.page.p-con.hashero .cols .ex{margin-bottom:4.4mm!important}""")
p82 = css(p82, """.p-wri .cols{gap:6mm!important}.p-wri .cols>.col:first-child{flex-basis:57%!important}
.p-wri .doc .dh{padding:1.4mm 3.4mm!important}.p-wri .doc .db{padding:1.6mm 3.4mm 1.2mm!important;font-size:11.4px!important;line-height:1.37!important}.p-wri .doc .db p{margin:0 0 1.2mm!important;font-size:11.4px!important;line-height:1.37!important}.p-wri .doc .lbox{height:5.4mm}
.p-wri .ex{margin-bottom:2mm!important}.p-wri .abc{gap:.5mm!important;margin-top:1mm!important;font-size:11.8px!important;line-height:1.36!important}
.p-wri .bx.ul{margin-bottom:3mm!important}.p-wri .bx.ul .bb{line-height:1.38!important;font-size:11.4px!important;padding-bottom:2.2mm!important}.p-wri .bx.ul .bh{padding-top:2.8mm!important}.p-wri .fly{margin-bottom:3mm!important}
.p-wri .ex .sticky{font-size:12.2px!important;line-height:1.34!important;padding:2.4mm 3.4mm!important;margin:1.6mm 0 1mm!important;width:100%!important;box-sizing:border-box;min-height:0!important}.p-wri .lines>div{height:6mm!important}.p-wri .lines{margin-top:0!important}""")
PAGES = [(n, pg(fn), lab) for n, fn, lab in [(76, p76, 'Opener'), (77, p77, 'Opener'), (78, p78, 'Vocabulary'), (79, p79, 'Grammar'), (80, p80, 'Reading'),
         (81, p81, 'Functional language & pronunciation'), (82, p83, 'Connected · Ep. 7'), (83, p82, 'Writing'), (84, p84, 'Real-world task'), (85, p85, 'In a nutshell')]]
