"""REDISEÑO (prueba, sin publicar) · copia de unit1.py con el aspecto nuevo de r1kit.py.
Unit 1 · Professional Introductions & Networking (pp. 8–17), rebuilt in HTML so the pages stay sharp at any zoom.
Photos: src/book/img/u1-*.jpg (cut from the original pages with crops13.py)."""
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))   # src/book (kit.py, ukit.py, img/)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
import r1kit
from r1kit import box, RUnit, SI
r1kit.SECOF.update({8: 'open', 9: 'open', 10: 'voc', 11: 'gra', 12: 'rea', 13: 'spk', 14: 'con', 15: 'wri', 16: 'tsk', 17: 'nut'})

WHO.setdefault('ic', ('groups', 'Individual → class'))
UN = RUnit(1, 'Professional Introductions & Networking', 8)
LOCAL_CSS = '''<style>
ol.li.al{list-style:none;counter-reset:al;padding-left:6.2mm}
ol.li.al li{counter-increment:al;position:relative}
ol.li.al li::before{content:counter(al,lower-alpha) ")";position:absolute;left:-6mm;width:5.2mm;text-align:right}
.cb{display:inline-block;width:3.3mm;height:3.3mm;border:1.2px solid #6b7686;border-radius:.6mm;flex:0 0 3.3mm}
.chk{display:flex;align-items:center;gap:2.2mm}
.arow{display:flex;align-items:flex-start;gap:.8mm;margin-bottom:2.4mm}
.arow .no{flex:0 0 5.6mm;text-align:right}.arow .tx{flex:1;padding-right:3mm}
.dlg{margin-top:2.2mm;display:grid;grid-template-columns:5mm 1fr;column-gap:1.2mm;row-gap:.8mm;line-height:1.5}
.dlg b{text-align:left}
.qo{padding-left:3.2mm;line-height:1.42}
.model small{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal;margin-right:1.8mm}
</style>'''

def fx(h):
    """Unit 1 typography: an ellipsis or a middle dot never starts a line."""
    return h.replace(' …', '&nbsp;…').replace(' ·', '&nbsp;·')

_U1CSS = LOCAL_CSS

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

LOCAL_CSS = LOCAL_CSS + _U1CSS

def alpha(items, cls='li tight al'):
    return f'<ol class="{cls}">' + ''.join(f'<li>{i}</li>' for i in items) + '</ol>'

def cbs(items, cols=1, eg=False):
    if eg:   # worked example: the first expression is ticked and marked EX
        return ('<div style="display:grid;grid-template-columns:5mm 1fr;gap:1.6mm 1.4mm;margin-top:2mm;font-size:12.9px;line-height:1.4;align-items:center">'
                + ''.join(f'<span style="text-align:right">{EX if i == 0 else f"{i}."}</span><div class="chk"><span class="cbx" style="margin:0">{"✓" if i == 0 else ""}</span><span>{t}</span></div>' for i, t in enumerate(items)) + '</div>')
    return '<div style="display:grid;grid-template-columns:repeat(%d,1fr);gap:1.6mm 5mm;margin-top:2mm;font-size:12.9px;line-height:1.4">' % cols + ''.join(f'<div class="chk"><span class="cb"></span><span>{t}</span></div>' for t in items) + '</div>'

def arrows(items, eg=None):
    if eg:   # worked example in the first row
        no = lambda i: EX if i == 0 else f'{i}.'
        return '<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(f'<div class="arow"><span class="no">{no(i)}</span><span class="tx">{t}</span><span class="blank s{" f" if i == 0 else ""}" style="flex:0 0 12mm;align-self:flex-end;text-align:center">{eg if i == 0 else ""}</span></div>' for i, t in enumerate(items)) + '</div>'
    return _arrows(items)

def _arrows(items):
    return '<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(f'<div class="arow"><span class="no">{i + 1}.</span><span class="tx">{t}</span><span class="blank s" style="flex:0 0 12mm;align-self:flex-end"></span></div>' for i, t in enumerate(items)) + '</div>'

def dlg(lines, size='12.4px'):
    return f'<div class="dlg" style="font-size:{size}">' + ''.join(f'<b>{a}</b><span>{b}</span>' for a, b in lines) + '</div>'

def qopts(q, opts):
    return f'{q}<div class="qo">' + ' &nbsp; '.join(f'<span style="white-space:nowrap">{chr(97 + i)}) {o}</span>' for i, o in enumerate(opts)) + '</div>'

def person(tag, fx_, fy, fw, fh, slot, desc, side, name, city, text, pos='center'):
    """Photo + note card. Same rule for all four cards: the note is inset 4 mm from the outer edge of the frame,
    overhangs 3 mm towards the centre of the page and overlaps the photo by 8 mm."""
    nl, nw = (fx_ + 4, fw - 1) if side == 'L' else (fx_ - 3, fw - 1)
    nt = fy + fh - 8
    g = lambda v: f'{v:.1f}'
    return (f'<div class="tag" style="left:{g(fx_ - 2.6)}mm;top:{g(fy - 2.4)}mm;z-index:3">{tag}</div>'
            f'<div class="frame" style="left:{g(fx_)}mm;top:{g(fy)}mm;width:{g(fw)}mm;height:{g(fh)}mm">{photo(slot, desc, desc, pos=pos)}</div>'
            f'<div class="pfly" style="left:{g(nl)}mm;top:{g(nt)}mm;width:{g(nw)}mm;transform:rotate({"-1.4" if side == "L" else "1.2"}deg)">'
            f'<div class="pnote paper"><b>{name}</b> · {city}<br>{text}</div></div>')

FOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foto')
def hero(name, y=0):
    return f'<div class="hero"><img src="file://{FOTO}/{name}.jpg" style="top:{y}mm"><i></i></div>'
def pcard(tag, x, pw, slot, desc, name, city, text, pos='center'):
    """Compact person card (photo left, text right) over the lower edge of the city photo."""
    return (f'<div class="pcard" style="left:{x}mm"><div class="pp" style="flex:0 0 {pw}mm">{photo(slot, desc, desc, pos=pos)}</div>'
            f'<div class="pt2"><b>{name}</b> · {city}<p>{text}</p></div><span class="tg">{tag}</span></div>')

def p8():
    body = f'''{hero("tranvia")}
<div class="opu">UNIT</div><div class="opn">1</div><div class="opv"></div>
<div class="opk2">Professional Introductions &amp; Networking</div>
<div class="opt2">Nice to meet you!</div>
{pcard('A', 15, 35, 'u1-sofia', 'A businesswoman with a tablet in a hotel lobby', 'Sofia', 'Milan', "I'm a sales manager for a furniture company. I travel a lot, so I meet new people almost every week. My tip? Don't talk about yourself first – ask a question.", '50% 20%')}
{pcard('B', 108, 35, 'u1-james', 'A smiling consultant in a suit by an office window', 'James', 'Chicago', "I've worked as a management consultant for ten years. Before that, I was an engineer. I go to three or four conferences a year – that's where I find most of my clients.", '50% 15%')}
<div class="lower">
{ex(1, 'Look at the photos. Where are the people? What are they doing?', 'p', 3, sub='a')}
{ex(1, 'Read texts A–D on pages 8 and 9. Who …', 'i', 4, sub='b', hs='u1a1b', body=abc([f'has changed careers?&nbsp;{fb("James", 22)}', f'is new to the job?&nbsp;{bl(22)}', f"repeats people's names?&nbsp;{bl(22)}",
        f'meets clients at conferences?&nbsp;{bl(22)}', f'has a client meeting today?&nbsp;{bl(22)}', f'travels a lot for work?&nbsp;{bl(22)}'], 2, nums(6)).replace('class="abc" style="', 'class="abc" style="grid-auto-flow:column;grid-template-rows:repeat(3,auto);', 1))}
{ex(1, 'How do you meet new professional contacts? Make a mind map. Then compare with a partner.', 'ip', 4, sub='c', body=MIND)}
</div>'''
    return UN.P(8, '', body, dark=True)

MIND = '''<svg viewBox="0 0 700 140" style="width:172mm;height:34.4mm;margin-top:1.4mm;display:block;font-family:'Comic Relief',cursive" fill="none" stroke="#215690" stroke-width="1.6" stroke-linecap="round">
<ellipse cx="350" cy="70" rx="92" ry="27"/><path d="M280 54 L200 34M280 86 L200 106M420 54 L500 36M420 86 L500 108"/>
<path d="M510 36 H650M510 108 H650" stroke-dasharray="1 7" stroke-width="2"/>
<g fill="#215690" stroke="none" font-size="21" font-style="italic"><text x="350" y="77" text-anchor="middle">networking</text><text x="190" y="41" text-anchor="end">conferences</text><text x="190" y="113" text-anchor="end">LinkedIn</text></g></svg>'''

def p9():
    body = f'''{hero("terraza")}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#8fb0de"></i>introducing yourself</li><li><i style="background:#dd6a2a"></i>starting and ending conversations</li>
<li><i style="background:#2b4c7e"></i>talking about your job</li><li><i style="background:#1f86c9"></i>writing a professional profile</li>
<li><i style="background:#1e5cab"></i>describing your experience</li></ul></div>
{pcard('C', 15, 42, 'u1-mark', 'Two businessmen shaking hands in an office', 'Mark', 'Frankfurt', 'Today I\'m meeting a new client from Nairobi. The first five minutes are the most important: a smile, a handshake and a good question.', '50% 30%')}
{pcard('D', 108, 40, 'u1-kofi', 'A young IT support worker with a colleague at a laptop', 'Kofi', 'Accra', "I started my job in IT support last month, so everybody is new to me! I've learned forty names so far. My strategy: I repeat the name when I say hello.", '45% 30%')}
<div class="lower">
{lex(ex(2, 'Listen. Four people introduce themselves at the welcome session of a conference. Complete the table below.', 'i', 5, sub='a', audio='1.1',
        body=table(['Name', 'Job', 'Company / industry', 'City'], [[EXL + '&nbsp; Rania', 'accountant', 'engineering company', 'Cairo'], ['Mei', '', '', ''], ['David', '', '', ''], ['Lucas', '', '', '']], 't mt wr keycol', ['20%', '30%', '32%', '18%']).replace('<tr><td class=k>' + EXL, '<tr class="exr"><td class=k>' + EXL, 1)), 'u1L2a')}
{ex(2, 'And you? Walk around the room. Introduce yourself to three people. Remember their names!', 'c', 6, sub='b',
    body='<div class="model bubble"><small>EX</small>Hi, I\'m Natalia. I work in marketing for a bank in Quito. And you?</div>')}
</div>'''
    return UN.P(9, '', body, dark=True)

def p10():
    rows = [('professional background', 'My background is in finance, but I now work in HR.'), ('career path', 'My career path is unusual – I started as a teacher.'),
            ('area of expertise', 'My main area of expertise is supply chain management.'), ('industry', "I've worked in the hospitality industry for six years."),
            ('current position', 'In my current position, I manage a team of five.'), ('responsibilities', 'My responsibilities include training new staff.'),
            ('career goal', 'My long-term career goal is to move into project management.'), ('make / build connections', 'Conferences are a great place to make connections.'),
            ('build rapport', "Asking about someone's work helps you build rapport."), ('follow up (with / on)', "I'll follow up with you by email. / Let's follow up on our call."),
            ('exchange contact details', 'Before we left, we exchanged contact details.'), ('networking event', 'I met my manager at a networking event.')]
    left = [ex(3, 'Match the verbs 1–7 with the phrases a–h to make collocations.', 'i', 4, hs='u1a3',
               body=mrows([('exchange', 'g'), ('build', ''), ('follow up', ''), ('make', ''), ('gain', ''), ('take on', ''), ('achieve', ''), ('attend', '')],
                          ['a networking event', 'a good first impression', 'rapport with clients', 'your career goals', 'on a conversation', 'new responsibilities', 'contact details', 'relevant work experience'])),
            box('str', 'Strategy · Learn word groups', "<p>Don't learn single words – learn the words that go with them. Write collocations in your notebook: <i>build rapport, follow up on a conversation, have a background in law</i>.</p>")]
    right = [ex(4, 'Complete the sentences with expressions from the table above.', 'i', 4, hs='u1a4', body=abc([f"I've worked in retail for ten years, but I'd like to change my&nbsp;{fb('career path', 26)} and become a nurse.", f"I know a lot about data analysis – it's my main&nbsp;{bl(30)}.",
                f"Thanks for the meeting. I'll&nbsp;{bl(24)} on our discussion with a short email on Monday.", f'Small talk about hobbies helps you&nbsp;{bl(26)} with a new client.', f'Her&nbsp;{bl(28)} include planning events and managing the budget.'], 1, nums(5))),
             ex(5, 'Choose two of these sentences and complete them so they are true for you. Tell your partner. Your partner asks one follow-up question each time.', 'p', 5,
                body='<div class="model" style="font-size:13px">My professional background is in&nbsp;…<br>In my current position, I\'m responsible for&nbsp;…<br>In five years, my career goal is to&nbsp;…</div><p class="hint">Still studying? Talk about your studies or the job you\'d like to have.</p>')]
    tr = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
    body = f'''<div class="kick">Vocabulary</div><h1>The language of networking</h1>
<div class="intro">Twelve key expressions for talking about your work and building professional relationships.</div>
<style>table.t.vt td{{padding:.95mm 2mm}}table.t.vt th{{padding:1.5mm 2mm}}</style><table class="t vt" style="margin-bottom:4mm"><colgroup><col style="width:34%"><col></colgroup><tr><th>Expression</th><th>Example</th></tr>{tr}</table>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(10, 'talking about your job', body)

def p11():
    sents = ["I <b>develop</b> apps for the healthcare industry.<span style=\"white-space:nowrap\">&nbsp;–&nbsp;<i>Priya</i></span>", 'I <b>manage</b> projects for a solar energy company.<span style=\"white-space:nowrap\">&nbsp;–&nbsp;<i>Daniel</i></span>',
             "I<b>'ve worked</b> in renewable energy for eight years.<span style=\"white-space:nowrap\">&nbsp;–&nbsp;<i>Daniel</i></span>", "I<b>'ve managed</b> projects in four countries so far.<span style=\"white-space:nowrap\">&nbsp;–&nbsp;<i>Daniel</i></span>",
             'I <b>joined</b> the hospital group in 2019.<span style=\"white-space:nowrap\">&nbsp;–&nbsp;<i>Fatima</i></span>', 'Before that, I <b>studied</b> business in Rabat.<span style=\"white-space:nowrap\">&nbsp;–&nbsp;<i>Fatima</i></span>']
    left = [ex(6, 'Read what three professionals say about themselves. Then answer the questions with a partner.', 'ip', 6, hs='u1a6',
               body=alpha(sents) +
                    abc(['Which sentences describe a current job or a regular activity? <b>a and b</b>', 'Which sentences connect the past and the present?',
                        'Which describe finished actions at a specific time in the past?', 'Underline the time expressions. Which tense does each one go with?'], 1, nums(4))),
            ex(7, "Daniel's profile. Complete with the Present Simple, Present Perfect or Past Simple.", 'i', 6, hs='u1a7', body=abc([
                f'Daniel&nbsp;{fb("works", 24)} (work) as a project manager for a solar energy company.', f'He {B("l")} (study) engineering in Munich from 2009 to 2014.', f'He {B("l")} (manage) projects in four countries so far.',
                f'He {B("l")} (join) his current company in 2019.', f'He {B("l")} (live) in Hamburg since 2017.', f'Every month, he {B("l")} (visit) construction sites.',
                f'In 2015, he {B("l")} (spend) six months in Chile.', f'{B("s")} he ever {B("l")} (give) a presentation in Spanish?'], 1, nums(8)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
            ex(8, 'Write one true sentence about yourself in each tense. Read them to a partner, who asks a follow-up question.', 'ip', 4)]
    right = [box('gr', 'Check the rules', '<p><b>Present Simple</b> – your current job, routines and responsibilities.<br><i>I work … · She manages …</i> · currently, usually, every week</p><hr>'
                 '<p><b>Present Perfect</b> – experience up to now; situations that started in the past and continue.<br><i>have / has + past participle</i> · for, since, so far, ever, never</p><hr>'
                 '<p><b>Past Simple</b> – finished career events at a specific time.<br><i>worked, joined, studied</i> · in 2019, two years ago, before that</p><hr>'
                 "<p>I<b>'ve worked</b> here for five years. <br><span class=sm>(I still work here.)</span></p><p style=\"margin-top:1.6mm\">I <b>worked</b> there for five years.<br><span class=sm>(I don't work there now.)</span></p>"),
             box('ul', 'Describing skills and achievements', "<p><i>I specialise in + noun / -ing<br>I'm experienced in + -ing<br>I'm particularly good at + noun / -ing<br>I've successfully + past participle<br>One of my key achievements was …</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs" style="grid-template-columns:1.14fr 1fr;font-size:11.2px"><span class="x">I am working here since 2020.</span><span class="ok">I\'ve worked here since 2020.</span>'
                 '<span class="x">I have finished my degree in 2021.</span><span class="ok">I finished my degree in 2021.</span><span class="x">I work here since two years.</span><span class="ok">I\'ve worked here for two years.</span>'
                 '<span class="x">five years of experiences</span><span class="ok">five years of experience</span><span class="x">responsible of training</span><span class="ok">responsible for training</span></div>')]
    return UN.two(11, 'describing your experience', 'Language focus · Grammar', 'Presenting your professional profile', left, right)

def p12():
    text = UN.reading_text('Text 1.1 · A story from a forum', 'Ten minutes before the keynote', [
        'It was 8.45 a.m. at an international technology forum in Lisbon, and the conference hall was filling up fast. Priya Nair, a software engineer from Bangalore, was standing near the coffee station with her name badge and a slightly nervous smile. It was her first&nbsp;international&nbsp;event.',
        "A tall man in a grey suit joined the queue. 'Good morning. Is this the queue for coffee, or just for the pastries?' Priya laughed. 'Both, I hope!' He held out his hand. 'I'm Daniel Weber. I'm a project manager for a solar energy company in Hamburg.'",
        "'Nice to meet you, Daniel. I'm Priya. I develop apps for the healthcare industry.' 'Healthcare? That sounds fascinating. What kind of apps?'",
        'Priya explained that her team had built a tool that helps nurses plan their shifts. Daniel listened carefully and asked how hospitals had reacted to it. Soon they were comparing the challenges of introducing new technology into traditional organisations.',
        "A few minutes later, a woman approached them. 'Excuse me, I couldn't help overhearing. Did you say shift planning? I'm Fatima Hassan, operations director at a hospital group in Casablanca. We've been looking for exactly that kind of solution.' Priya tried to stay calm. 'It would be a pleasure to tell you more about it, Ms Hassan.' 'Please, call me Fatima,' she replied with&nbsp;a&nbsp;smile.",
        'When the bell rang for the keynote, the three of them exchanged business cards. Daniel promised to send Priya an article about digital tools in the energy sector, and Fatima suggested a video call the following week.',
        "Two months later, Priya's company signed its first contract outside India. When colleagues asked her how it had happened, Priya always gave the same answer: 'I didn't try to sell anything. I just asked questions&nbsp;and&nbsp;listened.'"], letters=False)
    right = [ex(9, 'Read the text quickly. Choose the best summary.', 'i', 2, hs='u1a9', body=alpha(['Priya gives a talk at a conference and sells her app to a hospital.', 'A friendly chat in a coffee queue leads to a new business contract.', 'Three people discuss the problems of hospital technology at&nbsp;the&nbsp;keynote.'])),
             ex(10, 'Read again and answer the questions.', 'i', 5, hs='u1a10', body=abc(["Where is Daniel's company based? <b>In Hamburg.</b>", "What does Priya's app help nurses do? Write three&nbsp;words.", "What is Fatima's job? Answer in a few&nbsp;words.", 'What did Daniel promise to send Priya? Answer in one&nbsp;sentence.', 'What happened two months after the forum? Answer in one&nbsp;sentence.'], 1, nums(5))),
             ex(11, 'Find words or phrases in the text that mean …', 'i', 3, hs='u1a11', body=abc(['becoming full of people <b>filling up</b>', 'hearing something by accident', 'the main talk at a conference', 'a formal business agreement'], 1, nums(4))),
             box('cul', 'Business culture · First names or surnames?', "<p>Fatima says <i>'Please, call me Fatima'</i>. In many international settings, people start with <i>Mr&nbsp;/&nbsp;Ms&nbsp;+&nbsp;surname</i> and move to first names when the other person invites them. What happens in your country? Is it different with older colleagues or clients?</p>")]
    return UN.two(12, 'reading about networking', 'Reading', 'Making connections', [text], right, top='<style>.text{line-height:1.55}.text p{margin-bottom:2.4mm}</style>', lw='55.5%')

def p13():
    ul = table(['Function', 'Semi-formal', 'More formal'], [
        ['A Starting a conversation', "Hi, mind if I join you? · Great talk, wasn't it?", "Excuse me, may I join you? · I don't think we've met."],
        ['B Introducing yourself', "I'm Leo, by the way. · I work in marketing.", 'Allow me to introduce myself. My name is …'],
        ['C Asking about backgrounds', 'So, what do you do? · How did you get into that?', 'What does your role involve?'],
        ['D Showing interest', "Oh, really? · That sounds great!", "That's fascinating. · I'd be very interested to hear more."],
        ['E Exchanging contact details', "Here's my card. · Shall we connect online? · Let's keep in touch.", "May I take your card? · I'll be in touch next week."],
        ['F Ending politely', "Anyway, I'll let you go. · Great talking to you.", "It's been a pleasure meeting you."]], 't keycol vt', ['21%', '41%', '38%'])
    dl = dlg([('S', f"Excuse me, I don't&nbsp;{gx('think we&#39;ve met', 30)}. Is this seat free?"), ('A', 'Yes, of course. Please, sit down.'), ('S', f"Thanks. I'm Sara,&nbsp;{gp(1, 22)}."),
                   ('A', f"Nice to meet you, Sara. I'm Ahmed. So,&nbsp;{gp(2, 26)}?"), ('S', "I'm an accountant for a hotel chain in Madrid."), ('A', f"{gp(3, 26)}! I've always wanted to work in tourism."),
                   ('S', 'Really? What about you?'), ('A', f"I'm in IT. I look after the network for a university. … Oh, the next session is starting. It's been a&nbsp;{gp(4, 26)}."), ('S', f"You too. Let's&nbsp;{gp(5, 22)}.")], '12.4px')
    left = [ex(12, 'Sara and Ahmed meet at a coffee break. Complete the dialogue with expressions from the Useful language box above. Then listen and check.', 'ip', 6, audio='1.2', hs='u1a12', body=dl),
            ex(13, 'Practise the dialogue with a partner. Then change the jobs and cities and practise again.', 'p', 4)]
    right = [lex(ex(14, 'Sentence stress. Listen. Which word has the main stress in each sentence? Then listen and repeat.', 'ip', 5, audio='1.3',
                    body=abc(['Nice to <i>meet</i> you.', 'What do you do?', 'Have you got a card?', "It's been a pleasure."], 1, nums(4)) +
                    '<p class="hint">The stressed words carry the meaning. Small words like <i>to, you, a</i> are short and quiet.</p>'), 'u1L14'),
             lex(ex(15, 'Up or down? Mark ↗ or ↘ at the end of each question. Listen and check. Then ask your partner.', 'p', 4, audio='1.3b',
                    body=arrows(['What brings you here?', 'Have you been to this event before?', 'How long have you worked there?', 'Oh, really?'], '↘') +
                    '<p class="hint">Wh- questions usually go down ↘. Yes/no questions and showing interest usually go up ↗.</p>'), 'u1L15')]
    strat = box('str', 'Strategy · Follow their lead', "<p>If the other person uses your first name or more relaxed language, you can do the same. If in doubt, start a little more formally – it's easier to relax later than to become formal again.</p>", style='margin:5mm 0 0')
    body = f'''<div class="kick">Functional language · Pronunciation</div><h1>Starting and ending conversations</h1>
<style>table.t.vt td{{padding:.9mm 2mm;font-size:11.2px}}table.t.vt th{{padding:1.4mm 2mm}}</style>{box('ul', 'Useful language', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>{strat}'''
    return UN.P(13, 'starting and ending conversations', body)

def p14():
    avatars = ''.join(f'''<div><div class="av">{photo('av-' + s, n, '', style='width:100%;height:100%')}</div>
<div><div class="nm">{n}</div><div class="ct">{c}</div></div></div>''' for s, n, c in (('leo', 'Leo Martins', 'São Paulo'), ('hana', 'Hana Kim', 'Seoul'), ('tom', 'Tom Clarke', 'Rotterdam')))
    left = [ex(16, 'Look at the name badges. Predict: what jobs might the three people have? What will they ask each other?', 'p', 3),
            ex(17, 'Listen to the episode. Choose the correct answer: a, b or c.', 'i', 3, audio='1.4', hs='u1a21', body=abc([
                qopts('Where does Tom work?', ['in London', '<b>in Rotterdam</b>', 'in Seoul']),
                qopts('How well do Hana and Tom know each other?', ['They have just met.', 'They are old colleagues.', 'They are friends.']),
                qopts('Why does the conversation end?', ['Hana has to make a call.', 'Leo needs to leave.', 'A session is starting.'])], 1, nums(3))),
            box('tip', 'Next in Connected', '<p>Episode 2: <i>You\'re on mute!</i> – Leo and Hana have their first video call.</p>', style='margin-top:4mm')]
    tk = ["Do you mind if I join you?", "May I introduce myself?", "What brings you to …?", "That must be challenging.", "I'd love to hear more about …", "Let's keep in touch.", "Sorry to interrupt, but …", "It's been really nice talking to you."]
    right = [lex(ex(18, 'Listen again and complete the table below. Then do activity 19.', 'i', 5, audio='1.4b', body=table(['Name', 'Job', 'Industry', 'Extra detail'], [[EXL + '&nbsp;Leo', 'marketing manager', 'food tech', 'launching in Asia'], ['Hana', '', '', ''], ['Tom', '', '', '']], 't mt wr keycol', ['20%', '27%', '23%', '30%']).replace('<tr><td class=k>' + EXL, '<tr class="exr"><td class=k>' + EXL, 1)), 'u1L22'),
             ex(19, 'Which expressions do the speakers use? Tick (✓) them. Then check your answers in the audioscript on page 156.', 'i', 3, hs='u1a23', body=cbs(tk, eg=True)),
             ex(20, 'What do you think happens next? Will Leo and Hana work together? Tell your partner.', 'p', 3)]
    body = f'''<div class="kick">Connected · Episode 1</div><h1>Do you mind if I join you?</h1>
<div class="intro">Late afternoon at an international trade summit: a networking break before the last session. Leo doesn't know anyone there …</div>
<div class="epb"><i>{r1kit.BI['next'].replace('#fff', '#14233b')}</i>Episode 1</div>
<div class="cast">{avatars}</div>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(14, 'Connected · Episode 1', body)

_c1 = [('#cfe0fa', 'blue', 'c'), ('#bfe6e6', 'teal', 'e'), ('#fddf8e', 'amber', 'a'), ('#d3ecb9', 'green', 'f'), ('#f8c198', 'orange', 'd'), ('#dde2e9', 'grey', 'b')]
B21 = ('<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}">{['blue', 'teal', 'amber', 'green', 'orange', 'grey'].index(n) + 1}</span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c1)) + '</div>'
       + abc(['past career history', 'invitation to connect', 'name, role and location', 'interests and goals', 'current responsibilities', 'achievements'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1))

def p15():
    model = ('<div class="text"><div class="tk">Model text · An online profile</div><p style="margin:1.6mm 0 1mm">'
             "<span class=hl1>Hello, I'm Marta Ruiz, a learning and development coordinator based in Valencia, Spain.</span> "
             '<span class=hl2>I currently design online training programmes for a logistics company with staff in six European countries.</span> '
             '<span class=hl3>My background is in education: I worked as a secondary school teacher for five years before moving into corporate training in 2021.</span> '
             "<span class=hl4>Since then, I've created more than thirty digital courses and helped new employees settle into their roles more quickly.</span> "
             "<span class=hl5>I'm particularly interested in how technology can support remote teams, and in the future I'd like to lead a digital learning department.</span> "
             "<span class=hl6>I'm always happy to connect with people working in HR, training or educational technology, so please feel free to get in touch.</span></p>"
             '<div style="text-align:right;font-size:11px;color:#7b8796">114 words</div></div>')
    left = [model, '<div style="height:4mm"></div>',
            ex(21, 'The model has six parts (numbered and colour-coded). Match each part to its purpose.', 'i', 4, hs='u1a16', body=B21),
            ex(22, 'Find three linking expressions in the model. Which tense does Marta use in each part? And why?', 'p', 3)]
    right = [box('ul', 'Useful linking', '<p><b>Time</b> currently · before that · since then · in the future<br><b>Addition</b> as well as · in addition<br><b>Result</b> so · which means that</p>'),
             ex(23, 'Plan your profile. Make notes for each part.', 'i', 6, body=table(['Part', 'My notes'], [[EXL + '&nbsp; Who I am', 'name, job, city'], ['What I do now', ''], ['My background', ''], ['An achievement', ''], ['Interests / goals', ''], ['Invitation', '']], 't mt wr keycol', ['42%', '58%']).replace('<tr><td class=k>' + EXL, '<tr class="exr"><td class=k>' + EXL, 1)),
             ex(24, 'Write your profile (100–130 words) in your notebook. Then swap profiles with a partner and check: Does it end with an invitation? Are the tenses correct?', 'ip', 15, body='<div class="lines">' + '<div></div>' * 11 + '</div>')]

    doav = box('tip', 'Do · Avoid', '<div class="errs" style="grid-template-columns:1fr 1fr"><span style="color:#1d7d48">✓ first person, full sentences</span><span style="color:#c0392b">× slang, emojis, abbreviations</span>'
                 "<span style=\"color:#1d7d48\">✓ specific and modest</span><span style=\"color:#c0392b\">× vague claims ('I'm the best')</span><span style=\"color:#1d7d48\">✓ end with an invitation</span><span style=\"color:#c0392b\">× every job you've ever had</span></div>")
    left.append('<div style="height:2mm"></div>' + doav)
    return UN.two(15, 'writing a professional profile', 'Writing', 'Your professional profile', left, right,
                  intro='A short written introduction is useful for an online profile, an event app or an email to a new contact.')

def p16():
    cards = [('Aisha Bello', 'Sustainability Consultant · Lagos', 'You help companies reduce their carbon emissions.', 'find a partner in logistics or transport.'),
             ('Omar Haddad', 'Logistics Manager · Dubai', 'You manage 300 trucks. Customers want greener transport.', 'find a sustainability expert.'),
             ('Mateo García', 'Revenue Manager · hotel chain, Madrid', 'Your website is slow and confusing.', 'find a web designer.'),
             ('Yuki Tanaka', 'Freelance UX Designer · Leipzig', 'You design easy-to-use apps, mostly for start-ups.', 'find clients in hospitality or HR.'),
             ('Clara Novak', 'HR Business Partner · Prague', 'Your company is growing fast and needs a training app.', 'find an app designer.'),
             ('Ravi Menon', 'Founder, fintech start-up · Singapore', 'You make fast, low-cost payment systems.', 'find clients in travel or transport.')]
    cg = '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:2.4mm">' + ''.join(
        f'<div class="card" style="font-size:11.2px;line-height:1.42;padding:2mm 2.6mm"><div style="font:700 12.2px Montserrat">{n}</div><div style="font-size:11px;color:#5d6b7e">{r}</div>{t}<br><b style="color:var(--coral-d)">Your goal:</b> <span style="color:var(--coral-d)">{g}</span></div>' for n, r, t, g in cards) + '</div>'
    st = ''.join(f'<div>{i + 1}. {a}<small>{b}</small></div>' for i, (a, b) in enumerate([('Prepare', '5 min'), ('Mingle', '15 min'), ('Report back', '5 min'), ('Feedback', '5 min')]))
    perf = ['I introduced myself clearly.', 'I found help with my goal.', 'I asked follow-up questions.', 'I exchanged contact details.', 'I showed interest.', 'I ended politely.']
    body = f'''<div class="kick">Real-world task</div><h1>The Networking Challenge</h1>
<div class="scen" style="padding:2.4mm 4mm"><b>Scenario</b> You are at the evening reception of an international business conference. Professionals from more than twenty countries are here. <b>Your mission:</b> in 15 minutes, make at least three professional connections and arrange one follow-up with someone who can help you.</div>
<div class="steps" style="margin:3mm 0 3.6mm">{st}</div>
{ex(25, 'Prepare your role. Your teacher gives you a card. Make notes – not full sentences – and think of three questions to ask. Or play yourself and choose your own goal.', 'i', 5, body=cg)}
<div class="cols"><div class="col">{ex(26, 'Mingle and connect. When your teacher rings a bell, end your conversation politely and find a new person.', 'c', 15,
    body='<p style="font-size:11.4px;color:#5d6b7e"><b>Rules</b> · no reading from your card · max. 4 minutes per conversation · English only</p><div class="model">Mind if I join you? · How did you get into …? · That must be … · Shall we connect online?</div>')}</div>
<div class="col">{ex(27, 'Networking log. Complete the table below. Then tell the class about your most useful connection.', 'ic', 5, body='<style>table.t.lg{table-layout:fixed;width:100%}table.t.lg th{font-size:9.6px;letter-spacing:.07em;padding-left:2.2mm;padding-right:1mm}</style>' + table(['Name &amp; job', 'Useful because …', 'Follow-up'], [['', '', ''], ['', '', ''], ['', '', '']], 't mt lg wr free', ['30%', '42%', '28%']).replace('<td></td>', '<td style="height:7.6mm"></td>'))}</div></div>
{box('tip', 'My performance', '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.6mm 6mm;font-size:12.4px">' + ''.join(f'<div class="chk"><span class="cb"></span><span>{p}</span></div>' for p in perf) + '</div>')}'''
    return UN.P(16, 'real-world task', body)

def p17():
    h = UN.nutshell(17, [
        ('Introducing yourself', "I'm …, by the way. · I work for / in … · I'm responsible for … · My background is in …"),
        ('Starting a conversation', "Do you mind if I join you? · I don't think we've met. · Great talk, wasn't it?"),
        ('Asking and showing interest', 'What brings you to …? · What does your role involve? · How did you get into that? · Oh, really? · That must be challenging.'),
        ('Exchanging contact details', "Here's my card. · Shall we connect online? · I'll be in touch next week."),
        ('Ending politely', "Anyway, I'll let you go. · It's been a pleasure meeting you. · Enjoy the rest of the event.")],
        'Present Simple · Present Perfect · Past Simple', [['now / routines', 'I <b>manage</b> a team of five.'], ['up to now', "I<b>'ve worked</b> here <b>for</b> six years / <b>since</b> 2019."],
                                                           ['finished past', 'I <b>joined</b> the company <b>in</b> 2019.']],
        '<i>for</i> + period (for six years) · <i>since</i> + point in time (since&nbsp;2019)',
        'Interactive exercises for this unit: vocabulary, grammar, listening and functional language.',
        ['introduce myself and my job clearly in a professional setting.', 'describe my professional experience using the correct tenses.', 'start, maintain and politely end a conversation with someone new.',
         'ask follow-up questions that show interest.', 'choose polite language for formal and informal situations.', 'write a short professional profile.'])
    h = h.replace('<div class="kick" style="color:#2a6fd6;margin:1mm 0 2mm">', '<div class="kick" style="color:#2a6fd6;margin:5mm 0 2.4mm">')
    return h.replace('<div class="cols">', '<style>.cols .col:last-child{display:flex;flex-direction:column}.cols .col:last-child .box:last-child{flex:1;margin-bottom:0}</style><div class="cols">', 1)

def pg(fn):
    return lambda: LOCAL_CSS + nogap(fx(fn()))

PAGES = [(8, pg(p8), 'Opener'), (9, pg(p9), 'Opener'), (10, pg(p10), 'Vocabulary'), (11, pg(p11), 'Grammar'), (12, pg(p12), 'Reading'), (13, pg(p13), 'Conversations & pronunciation'),
         (14, pg(p14), 'Connected · Episode 1'), (15, pg(p15), 'Writing'), (16, pg(p16), 'Real-world task'), (17, pg(p17), 'In a nutshell')]
