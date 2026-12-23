"""REDISEÑO (prueba, sin publicar; pp. 96-105) · copia de unit9.py con el aspecto de r1kit.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
from tfkit import lrows
import r1kit, ukit
from r1kit import box, RUnit
ukit.box = box   # the shared vocabulary template also uses the new boxes
r1kit.SECOF.update({96: 'open', 97: 'open', 98: 'voc', 99: 'gra', 100: 'rea', 101: 'spk', 102: 'con', 103: 'wri', 104: 'tsk', 105: 'nut'})


UN = RUnit(9, 'Marketing & Sales', 96)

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
    return TFCSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4;grid-auto-rows:minmax(8.6mm,1fr)">' + rows + '</div>'

def arrow_rows(rows, mm=60):
    """Sentence, then → and the answer on its own line (EX filled in, in bold)."""
    out = ''
    for i, (t, a) in enumerate(rows):
        ans = f'<b>{a}</b>' if i == 0 else (a if a else bl(mm))
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{ans}</span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'

def ops(L):
    return [re.sub(r'\(([^()]* / [^()]*)\)', lambda m: '(' + m.group(1).replace(' / ', '&nbsp;/&nbsp;') + ')', t) for t in L]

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

def p96():
    acts = [ex(1, 'Look at the photo. What is the woman doing? Have you ever bought something because of a post?', 'p', 3, sub='a'),
        ex(1, 'Read the dashboard. Then answer the questions.', 'i', 3, sub='b', hs='u9a1b', body=abc(['How long did the campaign run? <b>Four weeks.</b>', 'How many times were the videos watched?', 'By how much did sales go up?', 'What was the budget?'], 1, nums(4))),
        ex(1, 'Which works best for you: adverts, influencers or recommendations from friends? And why?', 'p', 4, sub='c')]
    cells = [('4', 'weeks'), ('3', 'videos'), ('1.8M', 'views'), ('9.4%', 'engagement'), ('+65%', 'sales'), ('$12,500', 'budget')]
    body = f"""{OC}<style>.kpi .gg{{grid-template-columns:repeat(6,1fr)!important}}.kpi .gg>div{{text-align:center;padding:3mm 1mm 3.4mm!important}}.kpi b{{display:block;font:800 19px/1.25 Inter;color:#1e5cab}}</style>{hero('u9-influencer', -16)}
<div class="opu">UNIT</div><div class="opn">9</div><div class="opv"></div>
<div class="opk2">Marketing &amp; Sales</div>
<div class="opt2">Spread the word</div>
<div class="crd prod kpi"><div class="gh">Influencer test · Minji × Verdeo<span>Campaign dashboard · Korea</span></div><div class="gg">{''.join(f'<div><b>{a}</b>{b}</div>' for a, b in cells)}</div></div>
<div class="lower l18" style="top:184mm">{''.join(acts)}</div>"""
    return UN.P(96, '', body, dark=True)

def p97():
    notes = abc(["Customer 1 saw the bars on <b>Minji's</b> channel.", f"Customer 2's favourite flavour is&nbsp;{bl(22)}.", f'Customer 2 says the box is hard to&nbsp;{bl(22)}.', f'Customer 3 says the bars are a bit&nbsp;{bl(22)}.',
                 f"Customer 4 didn't know the bars were&nbsp;{bl(22)}.", f'Customer 5 wants to buy the bars in&nbsp;{bl(22)} stores.'], 1, nums(6))
    acts = [lex(ex(2, 'Listen to five customers. Complete the notes.', 'i', 6, sub='a', audio='9.1', body=notes), 'u9L2a'),
        ex(2, 'Which two comments are the most useful for Verdeo? What should the company do about them?', 'p', 4, sub='b')]
    said = ["\"I saw it on Minji's channel …\"", '"Yuzu is my favourite …"', '"A bit …"', '"Brazilian? …"', '"Do you sell it …?"']
    body = f"""{OC}<style>.say .gg{{grid-template-columns:1.2fr 1.1fr .8fr .95fr 1.05fr!important}}.say .gg>div{{min-height:19mm;box-sizing:border-box}}</style>{hero('u9-han', -24)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#2b4c7e"></i>describing a campaign</li><li><i style="background:#dd6a2a"></i>talking about results</li>
<li><i style="background:#1e5cab"></i>reporting what customers said</li><li><i style="background:#b5463c"></i>pitching a product</li></ul></div>
<div class="crd prod say"><div class="gh">Customer survey · Hanbit test stores<span>Ji-woo Park</span></div><div class="gg">{''.join(f'<div><div class="dd">Customer {i + 1}</div>{t}</div>' for i, t in enumerate(said))}</div></div>
<div class="lower" style="top:188mm">{''.join(acts)}</div>"""
    return UN.P(97, '', body, dark=True)

# ex 3 · word families (one gap per row, never in the same column twice in a row)
T3 = table(['', 'Verb', 'Noun · thing', 'Noun · person'], [[EXL, 'advertise', 'advertisement', 'advertiser'], ['1', 'market', '', 'marketer'], ['2', '', 'sale', 'seller'],
           ['3', 'influence', 'influence', ''], ['4', 'consume', '', 'consumer'], ['5', 'invest', 'investment', '']], 't mt wr', ['10%', '28%', '34%', '28%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
# ex 4 · first letter given, one dash for each missing letter
def fl(n, c, k): return f'<span style="white-space:nowrap"><b>{c}</b>{" _" * (k - 1)}&nbsp;({n})</span>'

def p98():
    rows = [('campaign', 'a series of planned activities to promote or sell something'), ('target market', 'the people you want to sell to'), ('brand awareness', 'how many people know a brand'),
            ('launch a campaign', 'start a campaign'), ('influencer', 'a person with many online followers who promotes products'), ('reach', 'how many people see an ad or a post'),
            ('engagement', 'likes, comments and shares'), ('conversion rate', 'the percentage of people who buy'), ('free sample', 'a small amount of a product that people can try for free'),
            ('word of mouth', 'people telling friends about a product'), ('lead', 'a person or company that might buy'), ('return on investment (ROI)', 'what you earn compared with what you spend')]
    right = [ex(3, 'Complete the word families in the table below.', 'i', 4, hs='u9a3', body=T3),
             ex(4, "Complete the words in Ji-woo's post. The first letter of each word is given.", 'i', 5, hs='u9a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Ji-woo Park</b> · Verdeo Korea · team chat</div><div class="db" style="line-height:1.9">Our summer {EX}&nbsp;<b>campaign</b> starts today! 🎉 Our&nbsp;{fl(1, "t", 6)} market: young office workers in Seoul. We\'re giving out 5,000 free&nbsp;{fl(2, "s", 7)} at subway stations to build brand&nbsp;{fl(3, "a", 9)} fast. Please share this post –&nbsp;{fl(4, "w", 4)} of mouth is everything! PS: last month\'s posts had great&nbsp;{fl(5, "e", 10)}: 9% likes, comments and shares.</div></div>'),
             ex(5, 'Describe a campaign you liked. Who was the target market? How did it reach people?', 'p', 5)]
    return UN.vocab(98, 'marketing and sales · social media', 'Getting noticed', rows,
        ('Advertising across cultures', 'Humour, family, success, tradition – an advert that works in one country can fail in another. Some brands have changed their names or slogans because of embarrassing translations. In some markets, people trust influencers; in others, they trust experts or friends. What kind of advert would NOT work in your country? And why?'), right)

def p99():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u9a6', body=table(['The past passive', 'Reported speech'], [
        ['Three videos <b>were posted</b> in four weeks.', '"It\'s tasty." → She <b>said</b> it <b>was</b> tasty.'],
        ['The campaign <b>was launched</b> in May.', '"We\'ll order more." → They <b>said</b> they <b>would</b> order more.'],
        ['The bars <b>were made</b> in Brazil.', '"I saw the video." → He <b>told me</b> he <b>had seen</b> the video.'],
        ['The videos <b>were watched</b> 1.8 million times.', '"I can\'t open the box." → She <b>told us</b> she <b>couldn\'t</b> open the box.']], 't mt') +
        abc(ops(['We make the past passive with (<b><u>was&nbsp;or&nbsp;were</u></b> / did) + past participle.', 'We use the passive when the (person / action) is more important.', 'In reported speech, <i>will</i> usually becomes (would / was).',
                 '<i>I saw the video</i> becomes <i>He said he (saw / had seen) the video.</i>', 'After <i>tell</i>, we need (no person / a person).', 'We use (said / told) without a person after it.']), 1, nums(6))),
        ex(7, 'Rewrite the sentences. Use the past passive or reported speech.', 'i', 5, hs='u9a7', body=arrow_rows([
            ('Minji posted three videos.', 'Three videos were posted.'), ('"I love the yuzu bar," she said.', f'She said she&nbsp;{bl(30)} the yuzu bar.'),
            ('The team gave out 5,000 samples.', f'5,000 samples&nbsp;{bl(34)}.'), ('"I can\'t find the bars," he told me.', f'He told me he&nbsp;{bl(30)} the bars.'),
            ('Leo sent the report to Marina.', f'The report&nbsp;{bl(30)} to Marina.'), ('"I saw it on her channel," he said.', f'He said he&nbsp;{bl(28)} it on her channel.'),
            ('A journalist saw the post.', f'The post&nbsp;{bl(30)} by a journalist.')]).replace('<b>Three videos were posted.</b>', 'Three videos <b>were posted</b>.') + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')]
    right = [box('gr', 'Check the rules', "<p><b>Past passive</b><br>was / were + past participle<br>We use it when the action is more important than the person who did it: <i>The video <b>was posted</b> on Friday.</i><br>Add <i><b>by</b> Minji</i> only if it is important.</p><hr><p><b>Reported speech</b><br>the tense usually moves back:<br>is → was · will → would · saw → had seen · can → could</p><hr><p><b>say</b> (that) …<br><i>She <b>said</b> (that) it was good.</i><br><b>tell</b> + person (that) …<br><i>She <b>told me</b> (that) it was good.</i><br>Pronouns change too: <i>\"<b>I</b> love it.\"</i> → <i>She said <b>she</b> loved it.</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">He told that it was good.</span><span class="ok">He said that it was good.</span><span class="x">She said she will order more.</span><span class="ok">She said she would order more.</span><span class="x">The bars made in Brazil.</span><span class="ok">The bars were made in Brazil.</span><span class="x">She said me …</span><span class="ok">She told me …</span></div>'),
             ex(8, 'Report what the four customers said.', 'p', 5, body=abc(['"It\'s really tasty." <b>One customer said it was really tasty.</b>', f'"The box is hard to open."<div>{bl(54)}</div>', f'"I\'ll buy it again if there\'s a discount."<div>{bl(54)}</div>', f'"I didn\'t know it was Brazilian."<div>{bl(54)}</div>'], 1, nums(4)))]
    return UN.two(99, 'the passive (past) · reported speech', 'Language focus · Grammar', 'It was posted … She said …', left, right)

# ex 9 · summary with one word from the text in each gap
B9 = (f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Summary</b> · Text 9.1</div><div class="db" style="line-height:1.8">A small tea company from Kenya had a tiny marketing&nbsp;{gx("budget", 16)}. It sent free&nbsp;{gp(1, 18)} to office managers in Europe, each with a card from the&nbsp;{gp(2, 16)}. '
      f'Many managers posted&nbsp;{gp(3, 16)} of the cards online. Customers said they loved the&nbsp;{gp(4, 14)}, and the campaign showed that&nbsp;{gp(5, 14)} is not everything.</div></div>')

def p100():
    text = UN.reading_text('Text 9.1 · From a business magazine', 'The small campaign that went big', [
        "When a small tea company in Kenya wanted to sell in Europe, it had a tiny marketing budget. So instead of buying ads, the team sent free samples to two hundred office managers in Berlin and Amsterdam. Each box contained a handwritten card from the farmer who grew the tea.",
        "The results exceeded all expectations. Forty office managers ordered tea for their teams in the first month. Many of them posted photos of the cards online, and the posts were seen by half a million people. A food journalist saw one, called the company and asked if she could visit the farm.",
        "When the marketing director was asked what made the campaign work, she said it wasn't the tea. \"People told us they loved the story,\" she explained. \"They said they felt they knew the farmer.\" The return on investment was more than twelve to one.",
        "The lesson? Reach is not everything. A small campaign with a real story can create something that money often can't buy: word of mouth."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Complete the summary with one word from the text in each gap.', 'i', 4, hs='u9a9', body=B9)]
    right = [ex(10, 'Answer the questions. Write no more than five words.', 'i', 5, hs='u9a10', body=abc(['In paragraph A, where were the office managers? <b>In Berlin and Amsterdam.</b>', 'In paragraph C, who explained why the campaign worked?',
                 'In paragraph B, what did the journalist ask?', 'In paragraph D, what can money often not buy?', 'In paragraph B, how many managers ordered tea in the first month?'], 1, nums(5))),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u9a11', body=abc(['very small (A) <b>tiny</b>', 'a person who writes for newspapers (B)', 'written by hand (A)', 'was better than (B)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Find two examples of the past passive and three of reported speech in the text. Then tell a partner about a small brand with a big story.</p>')]
    return UN.two(100, 'describing a campaign', 'Reading', 'Small budget, big story', left, right)

# ex 12 · the lines of 9.2 in the wrong order (EX = line 3); the words are the audioscript, word for word
_l12 = [('MARINA', 'And sales?', 3), ('LEO', 'Some told us it was a bit expensive, and one customer said she couldn\'t find the bars in convenience stores.', None),
        ('MARINA', 'So, Leo, how did the influencer test go?', None), ('LEO', 'Sales went up by 65%. Almost two thirds of customers said they had seen the bars on Minji\'s channel.', None),
        ('MARINA', 'Any negative comments?', None), ('LEO', 'Better than we expected. Three videos were posted in four weeks. They were watched 1.8 million times.', None)]
B12 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm;font-size:12.2px">' + ''.join(
    f'<div style="align-items:flex-start;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right;padding-top:1.6mm">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{n if i == 0 else ""}</span><b style="flex:0 0 15mm;padding-top:.6mm">{who}</b><span style="padding-top:.6mm">{t}</span></div>' for i, (who, t, n) in enumerate(_l12)) + '</div>'

def p101():
    ul = table(['', 'Useful expressions'], [
        ['Describing a campaign', 'The aim was to … · We targeted … · Three videos were posted …'],
        ['Results', 'The figures show that … · Sales went up / rose by 65%. · It exceeded our expectations.'],
        ['What people said', 'Customers told us that … · Many said they had … · One customer said she couldn\'t …'],
        ['Starting a pitch', 'Imagine if … · Let me tell you a story. · Last year, …'],
        ['Proof', 'In our test, … · 40% of buyers came back. · One customer told us …'],
        ['Closing', 'So what we\'re proposing is … · Can we start with …? · What would it take for you to say yes?']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo reports the results to Marina. Number the lines of the conversation in the correct order (1 = first, 6 = last). Then listen and check.', 'ip', 6, audio='9.2', hs='u9a12', body=B12),
        box('str', 'Strategy · Storytelling in sales', '<p>Facts tell, stories sell. Start with a person and a problem (<i>Every morning, Mina has no time for breakfast …</i>), show how your product helps, then add one or two figures as proof. End with a clear next step.</p>')]
    right = [lex(ex(13, 'Numbers and percentages. Listen and write the numbers you hear.', 'i', 4, audio='9.3', body=abc(['<b>1.8 million</b>'] + [bl(26)] * 5, 2, nums(6)) + '<p style="font-size:11.2px;color:#5d6b7e">No -s: <i>two million, five thousand, ten percent</i>. Decimals: <i>point</i>.</p>'), 'u9L13'),
             ex(14, 'Listen again and repeat. Then write six numbers for your partner to say.', 'p', 3, audio='9.3'),
             ex(15, 'Report a campaign in one minute. Use the passive, two numbers and one thing a customer said.', 'p', 8, body='<div class="wbox" style="font-size:12px">Summer sale · 2,000 posters · 4 weeks · visits +32% · "Great prices!" · "The website is slow."</div>' + model('Two thousand posters were put up over four weeks. One customer said the prices were great.'))]
    return UN.two(101, 'talking about results', 'Functional language · Pronunciation', 'The figures show that …', left, right,
                  top=box('ul', 'Useful language · Results and pitching', ul, style='padding-bottom:2mm'), lw='50%')

# ex 21 · improve a weak draft (a different event, so nothing can be copied from the report)
B21 = arrow_rows([('"We wanted office workers to know our bars."', 'The aim of the event was to build brand awareness among office workers.'), ('"We gave out 5,000 bars at three stations."', None),
                  ('"Loads more people bought them – sales up 20%!"', None), ('"People said: \'The bar is too small.\'"', None), ('"Let\'s do it again at more stations!"', None)], 62)

def p102():
    m = mail('<b>Report</b> · Influencer test, Seoul · <b>To</b> Marina Lopes · <b>From</b> Leo Martins', [
        '<b>Aim</b> The aim of the campaign was to build brand awareness among young office workers in Seoul.',
        '<b>What we did</b> Three videos were posted by the influencer Minji over four weeks, and 5,000 samples were given out at subway stations.',
        '<b>Results</b> Sales in the twenty test stores rose by 65%, and the videos were watched 1.8 million times. ROI: nearly 5:1.',
        '<b>Feedback</b> Customers told us that the box was hard to open. Many said they had discovered us on Minji\'s channel.',
        '<b>Recommendations</b> We recommend redesigning the box and talking to convenience store chains.'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Cold brew coffee · Lisbon<br>– aim: students know it<br>– May: 3,000 samples, 2 unis + video<br>– video 240k views, sales +38%<br>– "love the taste" / "can is too big"<br>– café: "deliver twice a week?"</div>'
    left = [m, '<div style="height:3.5mm"></div>', ex(21, "Ji-woo's draft about another event is too informal. Rewrite her sentences in the style of the report above.", 'i', 4, hs='u9a16', body=B21),
            ex(22, 'Underline two more examples of the past passive in the report above.', 'p', 4, body=model('Three videos <u>were posted</u> by the influencer Minji over four weeks.'))]
    right = [box('ul', 'Useful phrases', "<p><b>Aim</b> The aim of the campaign was to …<br><b>What we did</b> … were given out / posted / sent …<br><b>Results</b> Sales rose / fell by … · … was / were seen by …<br><b>Feedback</b> Customers told us that … · Many said (that) … · Some told us they couldn't …<br><b>Recommendations</b> We recommend +&nbsp;‑ing … · We suggest …</p>"),
             box('str', 'Strategy · Headings and numbers', '<p>Busy managers scan reports. Use short headings, put the most important number in the first line of each part, and keep opinions for the recommendations.</p>'),
             ex(23, 'Read the notes. Write a campaign report (about 150 words). Use the five headings of the report on the left. Write in your notebook.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(103, 'describing results', 'Writing', 'A campaign report', left, right, intro='A short report tells busy readers what you did, what happened and what to do next – in under a minute.')

# ex 17 · Ji-woo's notes, grouped by topic
def _nl(n, t): return f'<div><span class="ol{" exl" if n == "EX" else ""}">{n if n == "EX" else n + "."}</span><span>{t}</span></div>'
N17 = ('<div class="sticky" style="position:relative;transform:rotate(-.6deg);font-size:12.6px;line-height:1.6;margin-top:2.4mm;width:97%">'
       '<b>The video</b><div class="abc" style="grid-template-columns:1fr;gap:.4mm;margin:.6mm 0 1.4mm;font-size:12.6px">' + _nl('EX', 'Minji is eating a yuzu bar on the <b>subway</b>.') + _nl('1', f'Views in two days:&nbsp;{bl(14)} million') + _nl('2', f'Sold out in&nbsp;{bl(14)} stores') + '</div>'
       '<b>GoMart</b><div class="abc" style="grid-template-columns:1fr;gap:.4mm;margin-top:.6mm;font-size:12.6px">' + _nl('3', f'Ms Han, director of new&nbsp;{bl(20)}') + _nl('4', f'{bl(16)}&nbsp;convenience stores') + _nl('5', f'Meeting on&nbsp;{bl(20)} – ten minutes') + '</div></div>')

def p103():
    cb = lambda n, t, on=False: f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx" style="flex:0 0 3.6mm">{"✓" if on else ""}</span><span>{t}</span></span></div>'
    left = [ex(16, 'Look at the photo. Why are Ji-woo and Leo so excited?', 'p', 3),
            ex(17, "Listen to the episode. Complete Ji‑woo's notes.", 'i', 4, audio='9.4', hs='u9a20', body=N17),
            ex(18, 'Listen again and tick (✓) the true sentences. Then do activity 19.', 'i', 5, audio='9.4', hs='u9a21', body='<div class="abc" style="grid-template-columns:1fr;margin-top:1.6mm">' + ''.join(cb(n, t, n == EX) for n, t in zip(nums(6), ["Ms Han's daughter showed her the video.", 'The video was posted on Monday.', 'Customers say the bars taste like home.', 'Leo says Korean customers helped with the flavours.', 'Ms Han asked for a long presentation.', 'Leo already knows Ms Han.'])) + '</div>')]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 164.', 'i', 4, hs='u9a22', body=abc(["It <b>was</b> posted on Friday night.", f'Hundreds of people said they&nbsp;{bl(20)} to buy the bars.', f'She said the bars&nbsp;{bl(14)} sold out in eleven stores.',
                f'My team&nbsp;{bl(16)} me it was your product.', f'The flavours were&nbsp;{bl(20)} here&nbsp;in&nbsp;Seoul.', f'She said she wanted to&nbsp;{bl(16)} our story.'], 1, nums(6))),
             ex(20, "Discuss. Why does Ms Han want a story, not a product presentation? Write the first sentence of Leo's pitch.", 'g', 5)]
    return connected(102, 9, 'Going viral', "The bars are in twenty Hanbit stores, and the influencer test with Minji is almost finished. It's Monday morning at the small Verdeo office in Seoul. Ji-woo has news.",
        left, right, '<p>Episode 10: <i>Final offer</i> – Leo and Rafael negotiate with GoMart. Can they reach a deal?</p>')

T24 = table(['Part', 'Your notes'], [[EXL + '&nbsp; Hook · Imagine if …', 'Imagine if you never had to skip breakfast again.'], ['Story · a customer and a problem', ''], ['Proof · two figures', ''], ['Next step', '']], 't mt wr', ['38%', '62%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

T26 = table(['Pitch by', '★ One strength', '→ One thing to improve'], [[EXL + '&nbsp; Sara', 'a great hook: "Imagine if …"', 'say the numbers more slowly'], ['', '', ''], ['', '', ''], ['', '', '']], 't mt wr', ['22%', '39%', '39%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p104():
    left = [ex(24, 'Prepare a 60-second pitch for a product (your own idea or a card from your teacher).', 'i', 10, body=T24)]
    right = [ex(25, 'Pitch in groups of four. The others are buyers: after each pitch they say yes or no – and why.', 'g', 10),
             ex(26, 'Feedback. For each pitch, write one strength and one thing to improve. Then choose the best pitch. And why?', 'g', 5, body=T26)]
    return task(104, 'The 60-second pitch',
        '<b>Scenario</b> You meet an important buyer in the lift. You have 60 seconds before the doors open. <b>Your mission:</b> tell a short story, prove it with numbers and what customers said, and get a meeting.',
        [('Prepare', '10 min'), ('Pitch', '60 sec each'), ('Decide', '2 min'), ('Feedback', '5 min')], left, right)

def p105():
    return UN.nutshell(105, [
        ('Marketing and sales', 'campaign · target market · brand awareness · influencer · reach · engagement · conversion rate · word of mouth · lead · ROI'),
        ('Describing results', 'The figures show that … · Sales went up / rose by … · It exceeded our expectations.'),
        ('Reporting', 'Customers told us that … · Many said they had … · One customer said she couldn\'t …'),
        ('Pitching', 'Imagine if … · Let me tell you a story. · What would it take for you to say yes?'),
        ('Numbers', '1.8 million · 9.4% · 12,500 · two thirds · five to one')],
        'The past passive · reported speech', [['past passive', 'The video <b>was posted</b> on Friday.'], ['say', 'She <b>said</b> (that) it <b>was</b> tasty.'],
        ['tell', 'He <b>told me</b> (that) he <b>had seen</b> it.'], ['tense moves back', 'is → was · will → would · can → could']],
        'say (that) … · tell + person (that) … · no person after <i>say</i>',
        'Interactive exercises for this unit: marketing words, the passive, reported speech and Episode 9.',
        ['describe a marketing campaign and its aims.', 'talk about results with numbers and percentages.', 'use the past passive to describe what was done.',
         'report what customers and colleagues said.', 'tell a story to make a sales pitch.', 'write a short campaign report.'])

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
p100 = css(p100, """.page.p-rea .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}.p-rea .col:last-child .abc{row-gap:1.4mm!important}""")
p101 = css(p101, """.p-spk .bx.ul table.t td{padding-top:1.1mm!important;padding-bottom:1.1mm!important}.p-spk .bx.ul{margin-bottom:4mm!important}.p-spk .ex{margin-bottom:3mm!important}""")
p103 = css(p103, """.page.p-con.hashero .cols .ex{margin-bottom:4mm!important}.page.p-con.hashero .cols .col:first-child .abc{row-gap:1.1mm!important;margin-top:1mm!important}.page.p-con.hashero .cols .col:first-child .sticky{padding-top:3mm!important;padding-bottom:3mm!important;min-height:0!important}.page.p-con.hashero .cols .col:last-child .abc{row-gap:2.4mm!important}""")
p102 = css(p102, """.p-wri .cols{gap:6mm!important}.p-wri .cols>.col:first-child{flex-basis:57%!important}
.p-wri .doc .dh{padding:1.4mm 3.4mm!important}.p-wri .doc .db{padding:1.6mm 3.4mm 1.2mm!important;font-size:12px!important;line-height:1.42!important}.p-wri .doc .db p{margin:0 0 1.8mm!important;font-size:12px!important;line-height:1.42!important}.p-wri .doc .lbox{height:5.4mm}
.p-wri .ex{margin-bottom:2mm!important}.p-wri .abc{gap:.5mm!important;margin-top:1mm!important;font-size:11.8px!important;line-height:1.36!important}
.p-wri .bx.ul{margin-bottom:3mm!important}.p-wri .bx.ul .bb{line-height:1.38!important;font-size:11.4px!important;padding-bottom:2.2mm!important}.p-wri .bx.ul .bh{padding-top:2.8mm!important}.p-wri .fly{margin-bottom:3mm!important}
.p-wri .ex .sticky{font-size:12.2px!important;line-height:1.34!important;padding:2.4mm 3.4mm!important;margin:1.6mm 0 1mm!important;width:100%!important;box-sizing:border-box;min-height:0!important}.p-wri .lines>div{height:6mm!important}.p-wri .lines{margin-top:0!important}.p-wri .cols .fly .bx{font-size:11.6px!important;line-height:1.38!important}.p-wri .model{font-size:13px!important;line-height:1.35!important;margin-top:.6mm!important}.p-wri .hht{margin-bottom:-3mm}""")
PAGES = [(n, pg(fn), lab) for n, fn, lab in [(96, p96, 'Opener'), (97, p97, 'Opener'), (98, p98, 'Vocabulary'), (99, p99, 'Grammar'), (100, p100, 'Reading'),
         (101, p101, 'Functional language & pronunciation'), (102, p103, 'Connected · Ep. 9'), (103, p102, 'Writing'), (104, p104, 'Real-world task'), (105, p105, 'In a nutshell')]]

import reviews as _rv
_rv.H.update(ex=ex, abc=abc, nums=nums, gx=gx, EXL=EXL, model=model)

