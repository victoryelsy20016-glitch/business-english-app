"""REDISEÑO (prueba, sin publicar; pp. 62-71) · copia de unit6.py con el aspecto de r1kit.py."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
import r1kit, ukit
from r1kit import box, RUnit
ukit.box = box   # the shared vocabulary template also uses the new boxes
r1kit.SECOF.update({62: 'open', 63: 'open', 64: 'voc', 65: 'gra', 66: 'rea', 67: 'spk', 68: 'con', 69: 'wri', 70: 'tsk', 71: 'nut'})
from tfkit import lrows


UN = RUnit(6, 'Business Travel & Events', 62)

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
def gx(t, mm=22): return f'<span style="white-space:nowrap">{EX}&nbsp;{fb(t, mm)}</span>'


def mrows(rows, defs):
    """Matching with a worked example: words (EX + 1..n) with an answer box in two columns, definitions a)–h) below."""
    r = ''
    for i, (w, l) in enumerate(rows):
        no = EX if i == 0 else f'{i}.'
        r += f'<div class="mrow"><span class="no">{no}</span><span class="vb">{w}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span></div>'
    d = ''.join(f'<div><span class="ol">{chr(97 + i)})</span><span>{t}</span></div>' for i, t in enumerate(defs))
    return ('<style>.mrow{display:flex;align-items:center;gap:1.4mm;min-height:5.8mm;font-size:12.2px;white-space:nowrap}.mrow .no{flex:0 0 5mm;text-align:right}.mrow .vb{flex:0 0 27mm}'
            '.mdef{display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(4,auto);gap:.4mm 3mm;margin-top:2mm;font-size:11.4px;line-height:1.35}.mdef>div{display:flex;gap:1.2mm}.mdef .ol{flex:0 0 4mm;text-align:right}</style>'
            f'<div style="display:grid;grid-template-columns:1fr 1fr;grid-auto-flow:column;grid-template-rows:repeat(4,auto);gap:0 2mm;margin-top:2mm">{r}</div><div class="mdef">{d}</div>')

def dlgs(lines, w='11mm', fs='12.2px'):
    return f'<div class="dlg" style="grid-template-columns:{w} 1fr;font-size:{fs};line-height:1.45;row-gap:.5mm">' + ''.join(f'<b>{s}</b><span>{t}</span>' for s, t in lines) + '</div>'

FERIA = ('../../img/u6-hero', -1)   # provisional: la foto del libro, hasta que llegue la feria nueva de Busan (foto/u6-feria.jpg)
FOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foto')
def hero(name, y=0, h=138):
    return f'<div class="hero" style="height:{h}mm!important"><img src="file://{FOTO}/{name}.jpg" style="top:{y}mm"><i></i></div>'
OC = """<style>.crd{position:absolute;box-sizing:border-box;border:1px solid #c3cedc;border-radius:2mm;background:#fff}.crd .gh{background:#eef3fa;border-bottom:1px solid #d5dde7;border-radius:1.8mm 1.8mm 0 0;padding:1.9mm 4.4mm;font:700 11.4px Inter;color:#14233b}
.wk5{left:15mm;top:146mm;width:180mm}.wk5 .gh span{font-weight:400;color:#5d6b7e;float:right;font-size:11px}.wk5 .gg{display:grid;grid-template-columns:repeat(5,1fr)}.wk5 .gg>div{padding:2.2mm 2mm 2.6mm 3mm;font-size:11.4px;line-height:1.42;min-height:27mm}.wk5 .gg>div+div{border-left:1px solid #d5dde7}.wk5 .dd{font:800 11.6px Inter;color:#1e5cab;margin-bottom:.8mm}.wk5 .gg i{font-style:normal;color:#5d6b7e}.wk5 .gg p{margin:0 0 1.2mm}
.pers{top:146mm;width:40mm;height:46mm}.pers .im{height:36mm;border-radius:1.8mm 1.8mm 0 0;overflow:hidden}.pers .im img{width:100%;height:100%;object-fit:cover;object-position:50% 20%;display:block}.pers .nm{font:600 11px/1.35 Inter;text-align:center;color:#14233b;padding-top:1mm}
.crd .tg,.tgx{position:absolute;left:-2mm;top:-2.4mm;width:6.6mm;height:6.6mm;border-radius:1.4mm;background:#14233b;color:#fff;font:700 12.4px/6.6mm Inter;text-align:center;z-index:3}
.vcall{left:56mm;top:146mm;width:55mm;height:46mm;background:#14233b;border-color:#14233b}.vcall .w{background:#b5332e;color:#fff;font:600 9.4px Inter;padding:1.5mm 2mm 1.4mm 6mm;border-radius:1.8mm 1.8mm 0 0;white-space:nowrap}.vcall .t{display:grid;grid-template-columns:1fr 1fr;gap:1.2mm;padding:1.4mm 1.6mm}.vcall .t>div{height:17.6mm;background:#2a3d58;border-radius:1.2mm;position:relative;color:#fff;font-size:9px}.vcall .t>div.r{grid-column:span 2;height:8.6mm;display:flex;align-items:center;gap:2mm;padding:0 2mm}
.vcall .av{width:9.6mm;height:9.6mm;border-radius:50%;font:800 12px/9.6mm Inter;text-align:center;position:absolute;left:50%;top:1.8mm;margin-left:-4.8mm}.vcall .r .av{position:static;margin:0;width:6mm;height:6mm;font:800 9px/6mm Inter}.vcall .t span{position:absolute;left:0;right:0;bottom:1mm;text-align:center}.vcall .bt{display:flex;justify-content:center;gap:2mm}.vcall .bt i{width:4.6mm;height:4.6mm;border-radius:50%;background:#3b506e}.vcall .bt i:last-child{width:8mm;border-radius:2.3mm;background:#b5332e}.itin{left:15mm;top:145mm;width:180mm}.itin .gh span{font-weight:400;color:#5d6b7e;float:right;font-size:11px}.itin .gg{display:grid;grid-template-columns:1.12fr 1.12fr .8fr 1.16fr}.itin .gg>div{padding:2.2mm 2.4mm 2.4mm 3.4mm;font-size:11.8px;line-height:1.45}.itin .gg>div+div{border-left:1px solid #d5dde7}.itin .dd{font:800 11.8px Inter;color:#1e5cab;margin-bottom:.8mm}
.gift{left:153mm;top:146mm;width:42mm;height:46mm}.gift .gh{padding:1.7mm 2mm 1.6mm 5.6mm;font-size:10.6px;white-space:nowrap}.gift .gb{padding:1.8mm 2.4mm;font-size:10.4px;line-height:1.36}.gift .gb div{padding-left:3.4mm;text-indent:-3.4mm;margin-bottom:.7mm}.gift .gb p{color:#5d6b7e;margin:1.2mm 0 0}</style>"""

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

def p62():
    d = [('Fri 10 Oct', '23.40 São Paulo (GRU) → Tokyo&nbsp;(NRT)'), ('Sun 12 Oct', '18.20 Tokyo → Busan (PUS), arr.&nbsp;20.25'), ('Hotel', 'Haeundae Bay · 4&nbsp;nights'),
         ('Mon 13 Oct', 'Food Expo · Verdeo stand <b>B14</b><br>10.00 interviews with Hana&nbsp;Kim')]
    trip = ''.join(f'<div><div class="dd">{a}</div>{b}</div>' for a, b in d)
    acts = [ex(1, 'Look at the photo. Where are the people? Have you ever been to an event like this?', 'p', 3, sub='a'),
        ex(1, "Read Leo's itinerary. Then answer the questions.", 'i', 3, sub='b', hs='u6a1b', body=abc(['Where does Leo change planes? <b>In Tokyo.</b>', 'How many nights is he staying at the hotel?', "What is Verdeo's stand number?", 'What time are the interviews?'], 1, nums(4))),
        ex(1, 'How often do you travel for work or study? What do you love and hate about it?', 'p', 4, sub='c')]
    body = f"""{OC}{hero(FERIA[0], FERIA[1])}
<div class="opu">UNIT</div><div class="opn">6</div><div class="opv"></div>
<div class="opk2">Business Travel &amp; Events</div>
<div class="opt2">Safe travels</div>
<div class="crd itin"><div class="gh">Trip itinerary · Leo Martins<span>Food Expo Busan</span></div><div class="gg">{trip}</div></div>
<div class="lower l18" style="top:189mm">{''.join(acts)}</div>"""
    return UN.P(62, '', body, dark=True)

def p63():
    t2a = table(['Speaker', 'Picture', 'Where?', 'Tip'], [[EXL + '&nbsp; 1', 'B', 'Frankfurt', 'Check in online the night before.'], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', '']], 't mt wr', ['14%', '14%', '24%', '48%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
    acts = [lex(ex(2, 'Four business travellers give tips. Listen and complete the table below. Match each speaker with a picture (A–D). Where do they travel? What tip do they give?', 'i', 6, sub='a', audio='6.1', body=t2a), 'u6L2a'),
        ex(2, 'Which tip is the most useful for you? What is your best travel tip?', 'p', 4, sub='b')]
    body = f"""{OC}{hero('u6-gamcheon', -22)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#2b4c7e"></i>booking travel and hotels</li><li><i style="background:#1e5cab"></i>dealing with travel problems</li>
<li><i style="background:#8fb0de"></i>planning an event</li><li><i style="background:#dd6a2a"></i>small talk abroad</li><li><i style="background:#e0a019"></i>giving recommendations</li></ul></div>
<div class="crd pers" style="left:15mm;width:43mm"><div class="im">{photo('u6-event', 'A conference room being set up for an event', "", style="width:100%;height:100%")}</div><div class="nm"><b>Amara Okafor</b><br>Events, Lagos</div><span class="tg">A</span></div>
<div class="crd pers" style="left:62mm;width:43mm"><div class="im">{photo('u6-airport', 'A departures board with delays at an airport', "", style="width:100%;height:100%")}</div><div class="nm"><b>Sara Weber</b><br>Sales, Hamburg</div><span class="tg">B</span></div>
<div class="sticky" style="left:109mm;top:146mm;width:40mm;min-height:44mm;font-size:12.4px;line-height:1.5;padding:4.4mm 2.6mm 3mm 4mm;transform:rotate(-1.2deg);z-index:2">Asia trip – jet lag plan<br>– morning flight ✈<br>– NO sleep before 10&nbsp;p.m.!<br>– coffee, daylight, walk&nbsp;☀</div>
<span class="tgx" style="left:107mm;top:143.6mm">C</span>
<div class="crd gift"><div class="gh">Gift guide · Kenji Mori</div><div class="gb"><div>✓ something small from your city</div><div>✓ nice wrapping</div><div>✗ anything too expensive</div><div>✗ knives or clocks in some countries</div><p>Next trip: Mexico City, 3&nbsp;clients</p></div><b class="tg">D</b></div>
<div class="lower" style="top:201mm">{''.join(acts)}</div>"""
    return UN.P(63, '', body, dark=True)

def p64():
    rows = [('book a flight / a hotel', 'reserve a seat or a room'), ('check in / check out', 'say you have arrived / leave and pay'), ('boarding pass', 'the document you show to get on a plane'),
            ('connecting flight', 'a second flight to complete a journey'), ('delayed / cancelled', 'later than planned / not happening'), ('lost luggage', 'bags the airline cannot find'),
            ('jet lag', 'tiredness after a long flight'), ('itinerary', 'a detailed plan of a trip'), ('venue', 'the place where an event happens'),
            ('trade fair · stand', 'a big product event · a company\'s space there'), ('catering', 'the food and drink at an event'), ('guest list', 'the names of the people invited')]
    def ch(n, a_, b_, k=None):
        if n == 0:
            a_, b_ = [f'<b><u>{x}</u></b>' if j == k else x for j, x in enumerate((a_, b_))]
            lab = EX
        else:
            lab = f'<span class="exl" style="letter-spacing:0">{n}</span>'
        return f'<span style="white-space:nowrap">{lab}&nbsp;({a_}&nbsp;/&nbsp;{b_})</span>'
    msg = f'<div class="doc" style="margin-top:2mm"><div class="dh"><b>Leo Martins</b> → Hana Kim</div><div class="db" style="line-height:1.6;font-size:11.6px">Hi Hana, bad news! My flight is {ch(0, "delayed", "cancelled", 0)} – seven hours late, so I\'ll miss my {ch(1, "boarding", "connecting")} flight in Tokyo. I\'ve got a boarding {ch(2, "pass", "list")} for the next one, so I\'ll {ch(3, "book", "check")} in at the hotel around midnight. Can you send me the {ch(4, "venue", "guest")} list for Monday\'s dinner? PS I\'ll have terrible {ch(5, "jet lag", "itinerary")} tomorrow! 😴</div></div>'
    hnt = "hasn't"
    d4b = dlgs([('LEO', f"Excuse me. My suitcase&nbsp;{gx(hnt, 16)} arrived."), ('AGENT', f"I'm sorry. Can I see your baggage&nbsp;{gp(1, 14)}, please?"),
                ('LEO', "Here you are. It's a big black one."), ('AGENT', f"It's still in Tokyo. Could you&nbsp;{gp(2, 12)} in this form?"),
                ('LEO', f"Sure. How long will it&nbsp;{gp(3, 12)}?"), ('AGENT', f"If it's on the morning flight, we'll&nbsp;{gp(4, 14)} it to your hotel.")], '13mm', '11.6px')
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u6a3', body=mrows([('boarding pass', 'd'), ('connecting flight', 'f'), ('jet lag', 'a'), ('itinerary', 'g'), ('venue', 'b'), ('catering', 'h'), ('guest list', 'c'), ('stand', 'e')],
                ['tiredness after flying', 'where an event happens', 'the names of the guests', 'you show it to get on a plane', 'a space at a trade fair', 'a second flight', 'a detailed plan of a trip', 'food and drink'])),
             ex(4, "Underline the correct word or expression in Leo's message to Hana.", 'i', 5, sub='a', hs='u6a4', body=msg),
             ex(4, "Leo's suitcase is not in Busan. Complete the conversation with the words in the box below. Then practise it in pairs.", 'ip', 5, sub='b', hs='u6a4b', body='<div class="wbox" style="margin-bottom:1.6mm">take · deliver · <s>hasn\'t</s> · fill · tag</div>' + d4b),
             ex(5, 'Tell a partner about your last trip. Use at least five words from the vocabulary box.', 'p', 5)]
    return UN.vocab(64, 'travel, hotels and events', 'On the road', rows,
        ('Gifts and hospitality', 'In Korea and Japan, people often give and receive gifts with both hands and may not open them at once. In Brazil or Mexico, people usually open a gift immediately and say thank you. In some countries, business gifts are not allowed at all. What is a good business gift from your country? What would you never give?'), right,
        extra=box('ul', 'Useful language · Lost luggage', "<p style='font-size:11.4px;line-height:1.5'>My suitcase hasn't arrived. · Can I see your baggage tag? · Could you fill in this form? · How long will it take? · We'll deliver it to your hotel.</p>", style='padding-bottom:2mm'))

def p65():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u6a6', body=table(['First conditional', 'Phrasal verbs for travel'], [
        ['<b>If</b> you check in online, you<b>\'ll</b> get a good seat.', 'We <b>set off</b> at six. (start a journey)'],
        ['<b>If</b> the flight <b>is</b> late, we<b>\'ll miss</b> the dinner.', 'The plane <b>took off</b> late. (left the ground)'],
        ['<b>Unless</b> we book today, the hotel <b>will</b> be full.', 'Can you <b>pick me up</b>? (collect by car)'],
        ['<b>When</b> I arrive, I<b>\'ll</b> call you.', 'I\'ll <b>drop</b> the bag <b>off</b>. (leave sth somewhere)']], 't mt') +
        abc(['Which tense do we use after <i>if</i>? <b>The Present Simple.</b>', 'Which form do we use in the other part of the sentence?', 'What does <i>unless</i> mean?', 'In the last sentence, is the speaker sure that he will arrive?'], 1, nums(4))),
        ex(7, 'Underline the correct option in each sentence.', 'i', 5, hs='u6a7', body=abc(["If the flight (<b><u>is</u></b> / will&nbsp;be) late, we'll miss the dinner.", "I'll call you when I (arrive / will&nbsp;arrive) at the hotel.",
            '(If / Unless) you book today, the hotel will be full.', "If you have time, you (love / will&nbsp;love) the fish market.", 'The plane took (out / off) at 23.40.',
            'Can you pick (me&nbsp;up / up&nbsp;me) at the airport?', 'We need to set (on / off) early tomorrow.'], 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Travel chain. In groups, make a chain of first conditional sentences.', 'g', 5, body=model("If my flight is delayed, I'll miss my connection. – If I miss my connection, I'll …"))]
    right = [box('gr', 'Check the rules', "<p><b>First conditional</b> – a real, possible situation in the future and its result:<br><b>if</b> + Present Simple, <b>will / won't</b> + infinitive<br><i>If it <b>rains</b>, we<b>'ll stay</b> inside.</i></p><p><b>unless</b> = if not: <i><b>Unless</b> we leave now, we'll be late.</i><br><b>when</b> = I'm sure it will happen: <i><b>When</b> I land, I'll text you.</i></p><hr><p><b>Phrasal verbs</b><br>Some are separable – a pronoun goes in the middle: <i>pick <b>me</b> up, drop <b>it</b> off</i>.<br>Some are not: <i>get on the plane, look around the city</i>.</p><p class='sm'>No <i>will</i> after <i>if, when, unless</i>: <i>When I arrive</i>, not <i>When I will arrive</i>.</p>"),
             box('tip', 'More travel phrasal verbs', '<p><i>check in / out · get in</i> (arrive) · <i>get on / off</i> (a plane, a train) · <i>look around</i> (visit a place) · <i>fill in</i> (a form) · <i>hold up</i> (delay): <i>We were held up in traffic.</i></p>'),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">If it will rain, we stay inside.</span><span class="ok">If it rains, we\'ll stay inside.</span><span class="x">Can you pick up me?</span><span class="ok">Can you pick me up?</span><span class="x">When I will arrive, I call you.</span><span class="ok">When I arrive, I\'ll call you.</span><span class="x">Unless you don\'t hurry, …</span><span class="ok">Unless you hurry, …</span></div>')]
    return UN.two(65, 'first conditional · phrasal verbs', 'Language focus · Grammar', "If you check in online, …", left, right)

def p66():
    text = UN.reading_text('Text 6.1 · From the Events Today blog', 'Planning a launch event? Five tips from the professionals', [
        "Before you book anything, decide on one goal. Do you want new customers, journalists or partners? If you don't know why you're having the event, your guests won't know either – and they won't remember it.",
        "Good venues get booked up months in advance, especially in big cities. If you book early, you'll get a better price and more choice. Always visit the venue in person: check the sound, the lighting, wheelchair access and the Wi-Fi.",
        "Think about your guests before the day. Ask about dietary needs when they reply. If guests are coming from abroad, send them an itinerary and some tips for getting around the city. Small things – a name badge, a warm welcome – make a big difference.",
        "Keep the programme short. Speeches should be under ten minutes, and nobody wants to stand for an hour. If people are bored or tired, they'll leave early – and they'll leave with your free samples, not with your message.",
        "The event doesn't end when the guests go home. Follow up within 48 hours: thank everyone, send the best photos and give one clear next step. If you wait two weeks, people will have forgotten you."])
    heads = ['Know why', 'The day after', 'Book early', 'Keep it short', 'Look after your guests']
    ans = ['A', 'E', 'B', 'D', 'C']
    b9 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{ans[i] if i == 0 else ""}</span><span>{h}</span></div>' for i, h in enumerate(heads)) + '</div>'
    left = [text, ex(9, 'Read the text. Write the paragraph (A–E) for each heading.', 'i', 4, hs='u6a9', body=b9)]
    right = [ex(10, 'Answer the questions.', 'i', 5, hs='u6a10', body=abc(["Why do you need one clear goal? <b>If you don't know why, your guests won't know either.</b>", 'What happens if you book the venue early?', 'What should you send to guests from abroad?', 'How long should speeches be?', 'What should you do within 48 hours?'], 1, nums(5))),
             ex(11, 'Find words or phrases in the text that mean …', 'i', 4, hs='u6a11', body=abc(['completely reserved (B) <b>booked up</b>', 'food that some people can\'t or don\'t eat (C)', 'travel from place to place in a city (C)', 'contact someone again after an event (E)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Which tip is the most important? Think of an event you went to. Which tips did the organisers follow?</p>')]
    return UN.two(66, 'planning an event', 'Reading', 'Fewer speeches, more memories', left, right)

def p67():
    ul = table(['', 'Useful expressions'], [
        ['Starting', 'Is this your first time in …? · How was your trip? · Are you enjoying the fair?'],
        ['Keeping it going', 'Where are you staying? · How long are you here for? · What brings you to …?'],
        ['Asking for recommendations', 'Can you recommend anywhere to eat? · What should I see while I\'m here?'],
        ['Recommending', 'You should try … · If you like …, you\'ll love … · I\'d really recommend …'],
        ['Responding', 'That sounds great. · I\'ll definitely try it. · Thanks for the tip!'],
        ['Ending', 'It was great talking to you. · Let\'s keep in touch. · Enjoy the rest of the fair!']], 't keycol', ['27%', '73%'])
    q12 = [('YUNA', 'Is this your first time in Busan?', 'c'), ('YUNA', 'Where are you staying?', ''), ('LEO', 'Can you recommend anywhere to eat?', ''),
           ('LEO', "And how's the fair going for Hanbit?", ''), ('YUNA', "If you have a minute, I'd love to hear about your bars.", '')]
    a12 = ["Of course. Here's my card – and a sample.", 'Near Haeundae Beach.', 'It is, yes. I got in on Sunday night.', 'Very busy!',
           'If you like fish, you should try Jagalchi market.', 'About twenty minutes by taxi.']
    d12 = ('<div class="abc" style="grid-template-columns:1fr;gap:1.4mm;margin-top:2.2mm">' + ''.join(
        f'<div style="align-items:flex-start;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right;padding-top:1.2mm">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{l}</span><b style="flex:0 0 11mm;padding-top:.6mm">{w}</b><span style="padding-top:.6mm">{t}</span></div>'
        for i, (w, t, l) in enumerate(q12)) + '</div>'
        + abc([f'<s>{x}</s>' if j == 2 else x for j, x in enumerate(a12)], 1).replace('class="abc"', 'class="abc" style="margin-top:3mm;border-top:1px solid #dde3ea;padding-top:2mm"', 1).replace('style="margin-top:3mm;border-top:1px solid #dde3ea;padding-top:2mm" style="grid-template-columns:repeat(1,1fr)"', 'style="grid-template-columns:1fr;margin-top:3mm;border-top:1px solid #dde3ea;padding-top:2mm"', 1))
    left = [ex(12, 'Leo meets Yuna Seo at the trade fair. Match the questions 1–4 with the answers a–f. Then listen and check.', 'ip', 6, audio='6.2', hs='u6a12', body=d12),
        box('str', 'Strategy · Safe small-talk topics', '<p><b>Safe:</b> the trip, the city, food, the event, sport, weather.<br><b>Risky with new contacts:</b> money and salaries, politics, religion, age, family problems. Ask open questions and listen for something to follow up.</p>')]
    pgs = ''.join(f'<div class="pg"><b>{a}</b><span>{b}</span></div>' for a, b in [('Start', 'a conversation on a safe topic.'), ('Ask for', 'and give one recommendation.'), ('End', 'politely and move on.')])
    b13 = abc(['check in <b>k + i</b>', 'pick it up', 'get on a plane', 'look around'], 1, nums(4)) + '<p style="font-size:11.2px;color:#5d6b7e">A consonant at the end of a word often links to a vowel at the start of the next word: <i>pi-ki-tup</i>.</p>'
    right = [lex(ex(13, 'Linking sounds. Listen. Which sounds link?', 'i', 4, audio='6.3', body=b13), 'u6L13'),
             ex(14, 'Listen again and repeat the sentences. Then make your own sentences with <i>check in, drop it off, set off early</i>.', 'p', 3, audio='6.3'),
             ex(15, 'Mingle. You are at a trade fair. Talk to three people for two minutes each.', 'c', 8, body=f'<div class="wbox" style="margin-top:2mm;font-size:12.6px;line-height:1.5">{pgs}</div>')]
    return UN.two(67, 'small talk abroad', 'Functional language · Pronunciation', 'Is this your first time here?', left, right,
                  top=box('ul', 'Useful language · Small talk and recommendations', ul, style='padding-bottom:2mm'), lw='50%')

def p68():
    m = mail('<b>To</b> Yuna Seo, Hanbit Foods<br><b>Subject</b> Invitation: Verdeo launch party, Seoul', [
        '<span>Dear Ms Seo,<br>We are delighted to invite you to the launch party for Verdeo Snacks in Korea.</span>',
        '<span>The party will take place on Friday 28 November from 7 to 10 p.m. at the Sky Garden, Lotte Hotel, Myeongdong.</span>',
        '<span>After a short welcome at 7.30, our CEO will present our new Korean flavours, and you will be able to taste them. Dinner will be served at 8.15.</span>',
        '<span>Please let us know by 14 November whether you will be able to attend, and tell us about any dietary needs.</span>',
        '<span>We look forward to seeing you there.<br>Kind regards,<br>Ji-woo Park · Marketing Assistant, Verdeo Snacks</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:14px;margin:2.4mm 0 4mm;width:96%">End-of-year dinner<br>– Fri 12 Dec, 7 p.m.<br>– Casa Verde, Rua Augusta 24<br>– CEO: results 7.45 / dinner 8.30<br>– reply to Ana by 1 Dec<br>– smart casual</div>'
    cols = [('#dceefc', 'blue'), ('#d9f3ec', 'green'), ('#fdeacc', 'orange'), ('#ece4fb', 'purple'), ('#e7eaef', 'grey')]
    b21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{"e" if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n) in enumerate(cols)) + '</div>' + abc(['programme', 'reply', 'closing', 'date, time and venue', 'greeting and purpose'], 2).replace('class="abc"', 'class="abc" data-x="1"', 1).replace('repeat(2,1fr)', '1fr;margin-top:2.6mm', 1)
    b21 = '<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">' + ''.join(
        f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{f"<b>{a}</b>" if a else bl(64)}</span></div>' for i, (t, a) in enumerate([('"Hey! Wanna come to our tasting day?"', 'We are delighted to invite you to our tasting day.'), ('"It\'s on Thu 5 June, 6–9, at our São Paulo office."', None), ('"Our chef shows the new bars at 6.30, then there\'s food at 7."', None), ('"Tell us by 20 May if you\'re coming – and if you can\'t eat anything!"', None), ('"See you there! Cheers, Bia"', None)])) + '</div>'
    left = [m, '<div style="height:3.5mm"></div>', ex(21, "Bia's draft invitation to another event is too informal. Rewrite her sentences in the style of the invitation above.", 'i', 6, hs='u6a16', body=b21),
            ex(22, 'Find four formal phrases in the invitation. How would you say them in a message to a friend?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Purpose</b> We are delighted / pleased to invite you to …<br><b>Details</b> The event will take place on … at … · It starts at … and ends at …<br><b>Programme</b> After a welcome drink, … · There will be …<br><b>Reply</b> Please let us know by … whether you will be able to attend. · Please RSVP by …<br><b>Closing</b> We look forward to seeing you. · Kind regards,</p>"),
             box('str', 'Strategy · Make it easy to say yes', '<p>Put the date, time and place in the first two lines. Say clearly how and by when to reply – and ask about dietary needs or access.</p>'),
             ex(23, 'Read the notes below. Write the invitation <span style="white-space:nowrap">(100–130 words)</span>. Use the five parts of the model invitation.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div><div></div></div>')]
    return UN.two(69, 'planning an event', 'Writing', 'An invitation', left, right, intro='A good invitation answers every question before the guest asks it: what, when, where, why – and how to reply.')

def p69():
    left = [ex(16, 'Look at the photo. How does Leo look? What do you think happened to him?', 'p', 3),
            ex(17, 'Listen to the episode and tick (✓) the true sentences.', 'i', 4, audio='6.4', hs='u6a20', body='<div class="abc" style="grid-template-columns:1fr;margin-top:1.6mm">' + ''.join(f'<div><span class="ol">{n}</span><span><span class="cbx">{"✓" if n == EX else ""}</span>{t}</span></div>' for n, t in zip(nums(6), ['His phone died on the plane.', 'His suitcase went to Tokyo.', 'A taxi driver who spoke Portuguese helped him.', 'He took the metro to the hotel.', 'He bought a suit at the fair.', 'His suitcase arrives at the end.'])) + '</div>'),
            ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='6.4', hs='u6a21', body=lrows_ex(('Hana called Leo ten times.', True), ['Ji-woo solved a problem at a launch event.', 'It was sunny when Leo arrived.', 'Min-jun arrived early for his interview.', 'Leo wants to hire Ji-woo.']))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 161.', 'i', 4, hs='u6a22', body=abc(['A taxi driver picked me <b>up</b>.', f"If the airline doesn't find my bag, I'll&nbsp;{bl(22)} to buy a suit.", f"If they find it, they'll drop it&nbsp;{bl(22)} at your hotel.",
                f'What will you do if a big event&nbsp;{bl(22)} wrong?', f'If you join Verdeo, what&nbsp;{bl(22)} you do in your first month?', f'Your suitcase has&nbsp;{bl(22)} from Tokyo!'], 1, nums(6))),
             ex(20, 'Discuss. Who would you hire, Ji-woo or Min-jun? And why? What question would you ask in a job interview?', 'g', 5)]
    return connected(68, 6, 'Lost in Busan', 'Leo has arrived in Busan for the food trade fair. He is meeting Hana at the Verdeo stand before the interviews for the marketing assistant job. But his journey was … interesting.',
        left, right, '<p>Episode 7: <i>The wrong delivery</i> – the first Verdeo shipment arrives in Seoul. But something is wrong …</p>')

def p70():
    left = [ex(24, 'Plan. In groups, read the brief below and plan the event: venue, programme, catering, a gift for guests and the budget.', 'g', 10, body='<div class="wbox" style="font-size:12px;line-height:1.6">• Launch party for a new product, 120 guests (30 from abroad)<br>• Friday evening, 3 hours · budget €12,000<br>• Goal: meet new distributors and journalists</div>'),
            ex(25, 'Problems! Your teacher will give you a problem card. Prepare solutions with the first conditional.', 'g', 5, body=model("If the venue is booked up, we'll use the art gallery instead."))]
    crit = table(['Criteria', '★', '★★', '★★★'], [['Clear goal and programme', '', '', ''], ['Good for guests from abroad', '', '', ''], ['Within budget', '', '', ''], ['Good solutions to problems', '', '', ''], ['First conditional and travel vocabulary', '', '', '']], 't mt wr', ['55%', '15%', '15%', '15%']).replace('<th>★', '<th style="text-align:center;padding-left:0;padding-right:0;letter-spacing:0">★').replace('class="t mt wr"', 'class="t mt wr" style="table-layout:fixed"', 1)
    right = [ex(26, 'Present your plan in two minutes. Everyone in the group must speak.', 'g', 8),
             ex(27, "Vote. Give stars to each group's plan.", 'c', 4, body=crit)]
    return task(70, 'Plan a launch event',
        '<b>Scenario</b> Your company is launching a new product in another country. <b>Your mission:</b> plan the launch party, solve problems before they happen, and present your plan to the class.',
        [('Plan', '10 min'), ('Problems', '5 min'), ('Present', '8 min'), ('Vote', '4 min')], left, right)

def p71():
    return UN.nutshell(71, [
        ('Travel and events', 'book a flight · check in / out · boarding pass · connecting flight · delayed · jet lag · itinerary · venue · catering · guest list'),
        ('Lost luggage', 'My suitcase hasn\'t arrived. · Could you fill in this form? · We\'ll deliver it to your hotel.'),
        ('Small talk', 'Is this your first time in …? · How was your trip? · Where are you staying?'),
        ('Recommendations', 'Can you recommend …? · You should try … · If you like …, you\'ll love …'),
        ('Responding and ending', 'That sounds great. · Thanks for the tip! · It was great talking to you.'),
        ('Invitations', 'We are delighted to invite you … · Please let us know by …')],
        'First conditional · phrasal verbs', [['first conditional', '<b>If</b> it <b>rains</b>, we<b>\'ll stay</b> inside.'], ['unless', '<b>Unless</b> we hurry, we\'ll be late.'],
        ['when', '<b>When</b> I land, I\'ll call you.'], ['phrasal verbs', 'pick <b>me</b> up · drop <b>it</b> off · set off · take off']],
        'if / when / unless + Present Simple · no <i>will</i> after <i>if</i>',
        'Interactive exercises for this unit: travel words, the first conditional, the events blog and Episode 6.',
        ['book travel and hotels and ask for services.', 'deal with travel problems.', 'talk about possible future situations with the first conditional.',
         'make small talk with new contacts on safe topics.', 'give and ask for recommendations.', 'plan an event and write an invitation.'])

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
p64 = css(p64, """.p-voc table.t td{padding-top:1.4mm!important;padding-bottom:1.4mm!important;font-size:11.3px!important;line-height:1.32!important}.p-voc table.t col:first-child{width:41%!important}
.p-voc div:has(>.mrow){grid-template-columns:43mm 1fr!important}.p-voc .mrow .vb{flex:1 1 auto!important}.p-voc .mrow{min-height:5.6mm!important}.p-voc .mrow .lbox{height:5.2mm}.p-voc .mdef{font-size:10.7px!important;grid-template-columns:auto auto!important;gap:.3mm 2mm!important;letter-spacing:-.01em;white-space:nowrap;margin-left:-3mm!important}.p-voc .ex{margin-bottom:2.6mm!important}
.p-voc .doc .dh{padding:1.4mm 3mm!important}.p-voc .doc .db{padding:1.8mm 3mm!important;font-size:11.6px!important;line-height:1.5!important}.p-voc .doc .db *{font-size:inherit;line-height:inherit}.p-voc .wbox{padding:1.4mm 3mm!important;margin-top:1.4mm!important;margin-bottom:1.4mm!important}
.p-voc .bx.cul,.p-voc .bx.ul{margin:0!important}.p-voc .bx .bb{font-size:11.4px!important;line-height:1.44!important}""")
p66 = css(p66, ".page.p-rea .text.art p:first-of-type::first-letter{float:none;font:inherit;color:inherit;padding:0}.page.p-rea .text.art{margin-bottom:4.4mm!important}")
p68 = css(p68, """.p-wri .doc .dh{padding:1.6mm 3.4mm!important}.p-wri .doc .db{padding:2mm 3.4mm 1mm!important}.p-wri .doc .db p{margin:0 0 1.5mm!important;font-size:11.7px!important;line-height:1.42!important}.p-wri .ex{margin-bottom:2.6mm!important}.p-wri .bx.ul .bb{line-height:1.4!important;font-size:11.5px!important}.p-wri .bx.ul{margin-bottom:3mm!important}.p-wri .bx.ul .bb{padding-bottom:2.4mm!important}.p-wri .bx.ul .bh{padding-top:3mm!important}.p-wri .fly{margin-bottom:3mm!important}
.p-wri .abc{gap:.7mm!important;font-size:12px!important;line-height:1.36!important}.p-wri .sticky{font-size:12.4px!important;line-height:1.36!important;padding:2.6mm 3.4mm!important;margin:1.6mm 0 1mm!important;width:100%!important;box-sizing:border-box;min-height:0!important}.p-wri .lines>div{height:6mm!important}.p-wri .lines{margin-top:0!important}""", [('<div class="lines"><div></div>', '<div class="lines"><div></div><div></div>')])
p71 = css(p71, "table.t.cando td{padding-top:1.7mm!important;padding-bottom:1.7mm!important}.p-nut .cols{margin-bottom:0!important}.p-nut .subk{margin-top:2mm!important}.p-nut .nutl h4{margin-top:1.6mm!important}.p-nut .nutl p{line-height:1.45!important;margin-bottom:0!important}")

PAGES = [(62, pg(p62), 'Opener'), (63, pg(p63), 'Opener'), (64, pg(p64), 'Vocabulary'), (65, pg(p65), 'Grammar'), (66, pg(p66), 'Reading'),
         (67, pg(p67), 'Functional language & pronunciation'), (68, pg(p69), 'Connected · Ep. 6'), (69, pg(p68), 'Writing'), (70, pg(p70), 'Real-world task'), (71, pg(p71), 'In a nutshell')]

