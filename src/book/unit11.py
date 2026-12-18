from ukit import *
from tfkit import lrows


UN = Unit(11, 'Presentations', 120)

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

def p120():
    card = ('<div class="wk">Slide 2 · Korea in numbers</div><div style="font:700 13.4px Montserrat;margin-bottom:1.4mm">Six months, one big trend</div>'
            + graph([(0, 2), (20, 6), (40, 32), (60, 55), (80, 98), (100, 92)], [(0, 'Dec'), (40, 'Feb'), (80, 'May')], '#2a6fd6')
            + '<div style="font-size:11.2px;margin-top:1mm"><b>8,000</b> bars in Dec → <b>92,000</b> in May · repeat customers <b>40%</b></div>')
    return UN.opener1(120, ['structuring a presentation', 'signposting', 'describing trends and graphs', 'handling questions', 'presenting online'],
        'Presentations', 'The big<br>picture',
        ('u11-hero', 'A presenter in front of a big screen with a graph, audience listening', 'Photorealistic editorial photo, confident young presenter on a small stage in a modern auditorium pointing at a large screen with a simple rising line graph, audience of professionals listening attentively, warm stage light, 3:2', 'center 40%'),
        card, [
        ex(1, 'Look at the photo. How does the presenter keep the audience interested?', 'p', 3, sub='a'),
        ex(1, "Read Leo's slide. Then answer the questions.", 'i', 3, sub='b', hs='u11a1b', body=abc(['How many bars were sold in December? <b>8,000.</b>', 'When was the peak?', 'How many bars were sold at the peak?', 'What percentage are repeat customers?'], 1, nums(4))),
        ex(1, 'When did you last give or watch a presentation? Was it good? And why?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:78mm')

def p121():
    gs = [('A', 'Costs', [(0, 60), (20, 75), (40, 55), (60, 70), (80, 20), (100, 15)], [(0, 'Q1'), (40, 'Q2'), (80, 'Q3')], '#c0392b'),
          ('B', 'Online orders', [(0, 10), (20, 12), (40, 14), (60, 16), (80, 80), (100, 85)], [(0, 'Aug'), (80, 'Nov')], '#2a6fd6'),
          ('C', 'Users', [(0, 15), (20, 30), (40, 45), (60, 60), (80, 95), (100, 85)], [(0, 'Jan'), (60, 'Jun'), (80, 'Jul')], '#1ea898'),
          ('D', 'Market share', [(0, 30), (25, 32), (50, 50), (75, 52), (100, 52)], [(0, '2025'), (93, 'now')], '#e8a038')]
    pos = [(15, 22), (106, 22), (15, 82), (106, 82)]
    collage = ''.join(f'<div class="tag" style="left:{x - 2}mm;top:{y - 2.5}mm;z-index:2">{l}</div><div class="wcard" style="left:{x}mm;top:{y}mm;width:89mm;height:54mm">{graph(p, lb, c, t)}</div>'
                      for (l, t, p, lb, c), (x, y) in zip(gs, pos))
    collage += '<div class="sticky" style="left:60mm;top:141mm;width:90mm;transform:rotate(-1.5deg);font-size:14px">Rule of three: give your talk three parts – people remember threes!</div>'
    return UN.opener2(121, collage, [
        lex(ex(2, 'Listen to four people describing graphs. Match each speaker with a graph A–D.', 'i', 6, sub='a', audio='11.1', body=spk([('Speaker 1', 'C'), ('Speaker 3', ''), ('Speaker 2', ''), ('Speaker 4', '')])), 'u11L2a'),
        ex(2, 'Describe one of the graphs. Your partner points to the right one.', 'p', 4, sub='b')])

def p122():
    rows = [('rise / increase / go up', 'move to a higher level'), ('fall / decrease / go down', 'move to a lower level'), ('peak', 'reach the highest point'),
            ('level off', 'stop rising or falling'), ('fluctuate', 'go up and down'), ('stand at', 'be at a particular level'), ('dramatically / sharply', 'very much and very fast'),
            ('steadily', 'slowly and regularly'), ('slightly', 'a little'), ('quarter (Q1–Q4)', 'a period of three months'),
            ('market share', 'the part of a market a company has'), ('forecast', 'what will probably happen')]
    right = [ex(3, 'Match the words 1–7 with the definitions a–h.', 'i', 4, hs='u11a3', body=mrows([('rise / increase', 'c'), ('fall / decrease', 'f'), ('peak', 'a'), ('level off', 'g'), ('fluctuate', 'b'), ('dramatically', 'h'), ('steadily', 'd'), ('slightly', 'e')],
                ['reach the highest point', 'go up and down', 'go up', 'slowly and regularly', 'a little', 'go down', 'stop changing', 'very much and very fast'])),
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
    right = [photo('u11-reading', 'A bored audience looking at phones during a presentation full of text', 'Photorealistic photo, bored audience in a meeting room looking at their phones while a presenter reads a slide full of tiny text and bullet points, one person yawning, slightly humorous mood, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Read the text again. True or false?', 'i', 5, hs='u11a10', body=lrows_ex(('"Death by PowerPoint" wastes a lot of&nbsp;time.', True), [
                 'Online, you should look at the&nbsp;screen.', 'You tell the audience your main points three&nbsp;times.',
                 'You should explain what a graph&nbsp;shows.', 'Nobody will ask the hardest&nbsp;question.', 'A slide should have a lot of&nbsp;words.'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u11a11', body=abc(['words that show where you are in a talk (B) <b>signposts</b>', 'the text you read from (C)', 'help, give strength to (C)', 'get ready for (D)'], 1, nums(4)))]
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
    right = [lex(ex(13, 'Pausing and emphasis. Listen. Mark the pauses ( | ) and underline the stressed words.', 'i', 4, audio='11.3', body='<div class="wbox" style="font-size:12.6px;line-height:1.7"><span class="exl">EX</span>&nbsp; In our first six months | sales rose steadily | and in May | they reached | ninety-two <i>thousand</i> bars.<br>That\'s a rise of more than a thousand percent.</div><p style="font-size:11.2px;color:#5d6b7e">Pause between chunks of meaning. Stress the key word in each chunk – usually a number or a new idea.</p>'), 'u11L13'),
             ex(14, 'Listen again and read the text aloud with the same pauses. Your partner says: too fast, too slow or just right?', 'p', 3, audio='11.3'),
             ex(15, 'Handling questions. Talk about one of the graphs on page 121 for a minute. The group asks you difficult questions.', 'g', 8, body=model("That's a good question. Let me show you the figures again."))]
    return UN.two(125, 'signposting · handling questions', 'Functional language · Pronunciation', "Let's move on to …", left, right,
                  top=box('ul', 'Useful language · Signposting and questions', ul, style='padding-bottom:2mm'), lw='50%')

_c11 = [('#dceefc', 'blue', 'a'), ('#fdeacc', 'amber', 'c'), ('#d9f3ec', 'teal', 'b'), ('#ece4fb', 'purple', 'd')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c11)) + '</div>' + abc(['title slide', 'key number', 'reason', 'next step'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1)
T23 = table(['Slide', 'On slide', 'Speaker notes'], [[EXL + '&nbsp; 1', 'Our online shop · this year', "Today I'd like to show you how our online shop has grown this year."], ['2', '', ''], ['3', '', '']], 't mt wr keycol tall', ['15%', '35%', '50%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
T24 = table(['Part', 'Key message', 'Signpost'], [[EXL + '&nbsp; 1', 'Users rose sharply from January to May.', 'First, …'], ['2', '', "Let's move on to …"], ['3', '', 'To sum up, …']], 't mt wr keycol tall', ['14%', '44%', '42%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p126():
    def slide(cls, t, sub):
        return f'<div class="{cls}" style="border:1.2px solid #d5dce5;border-radius:1.6mm;padding:2.4mm 3mm;margin-bottom:2mm"><div style="font:800 13px Montserrat">{t}</div><div style="font-size:11px;color:#5d6b7e">{sub}</div></div>'
    slides = ('<div style="display:grid;grid-template-columns:1fr 1fr;column-gap:2mm">' + slide('', 'Korea · six months in numbers', 'Leo Martins · board meeting · June') + slide('', '+1,000%', '8,000 → 92,000 bars a month')
              + slide('', 'Why? Flavours · Influencer · GoMart', 'three reasons') + slide('', 'Next: Japan 2027', 'an Asia office in Seoul') + '</div>')
    notes = ('<div class="wbox" style="line-height:1.6"><span style="white-space:nowrap">That\'s a rise of</span> · <span style="white-space:nowrap"><s>As you can see</s></span> · <span style="white-space:nowrap">There are three reasons for this</span> · <span style="white-space:nowrap">That brings me to</span> · <span style="white-space:nowrap">After the influencer campaign</span></div>'
             f'<div class="doc" style="margin-top:2mm"><div class="dh"><b>Speaker notes</b> · slides 2 and 3</div><div class="db" style="line-height:1.85">{ux("As you can see")}, sales started slowly in December. {gp(1, 44)}, they rose dramatically, and in May they peaked at 92,000. {gp(2, 30)} more than a thousand percent in six months. {gp(3, 50)}: our Korean flavours, Minji\'s video and the GoMart launch. {gp(4, 32)} my last slide: Japan.</div></div>')
    card = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Online shop · this year<br>– orders: 2,000 (Jan) → 7,500 (now)<br>– why? new app, free delivery, summer campaign<br>– forecast: 10,000/month by Dec</div>'
    left = [slides, ex(21, "Complete Leo's speaker notes for the slides above with the phrases in the box.", 'i', 4, hs='u11a16', body=notes),
            ex(22, 'Find these in the speaker notes. Write them.', 'i', 4, hs='u11a17', body=abc([f'a verb + adverb <b>started slowly</b>', f'another verb + adverb&nbsp;{bl(30)}', f'a verb + <i>at</i> + a number&nbsp;{bl(30)}', f'the three reasons for the rise&nbsp;{bl(40)}'], 1, nums(4)))]
    right = [box('ul', 'Useful phrases for notes', "<p><b>Start</b> Today I'd like to show you …<br><b>Graph</b> As you can see, … rose / fell / peaked …<br><b>Reasons</b> The main reason is … · This was because …<br><b>End</b> To sum up, … · So the next step is …</p>"),
             box('str', 'Strategy · Slides vs notes', '<p>Slides: one idea, a big number, under ten words. Notes: full sentences, signposts and the story behind the number. If you can read your slide in two seconds, it\'s a good slide.</p>'),
             ex(23, 'Read the data card. Write three slides and short speaker notes for each.', 'i', 15, body=card + T23)]
    return UN.two(127, 'structuring a presentation', 'Writing', 'Slides and speaker notes', left, right, intro='Good slides are short. The story is in what you say – so write your speaker notes as carefully as your slides.')

def p127():
    cb = lambda n, t, on=False: f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx">{"✓" if on else ""}</span><span>{t}</span></span></div>'
    left = [ex(16, 'Look at the photo. What do you think Leo will ask the board for? How do you think he feels?', 'p', 3),
            ex(17, 'Listen to the episode. Number the events in the order you hear them (1&nbsp;=&nbsp;first, 6&nbsp;=&nbsp;last).', 'i', 4, audio='11.4', hs='u11a20', body=lbox_list([
                ('Leo proposes an Asia office in Seoul.', '5'), ('Leo talks about shipping costs.', ''), ('Marina asks Leo to stay on the call.', ''),
                ('Leo shares his screen.', ''), ('Leo describes the sales figures.', ''), ('Leo gives the summer forecast.', '')])),
            ex(18, 'Listen again. Who says it? Write L (Leo), M (Marina), R (Rafael) or J (Ji-woo). Then do activity 19.', 'i', 5, audio='11.4', hs='u11a21', body=lbox_list([
                ('"Won\'t sales fall?"', 'R'), ('"Seoul is on the line."', ''), ('"No idea at all."', ''), ('"Yes, we can see it."', ''), ('"Very clear."', ''),
                ('"Why does Marina want to talk to you alone?"', '')]))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 166.', 'i', 4, hs='u11a22', body=abc(['Can everyone see the first <b>slide</b>?', f"I'd like to tell you&nbsp;{bl(16)} things today.", f'Then, after the influencer campaign, they rose&nbsp;{bl(22)}.',
                f"I'm&nbsp;{bl(20)} to that.", f"That's a good&nbsp;{bl(20)}.", f'Which&nbsp;{bl(16)} me to my third point.'], 1, nums(6))),
             ex(20, 'Discuss. Why was the presentation successful? What do you think Marina wants to talk to Leo about? And why?', 'g', 5)]
    return UN.connected(126, 11, 'The launch pitch', "It's June. The bars are now in 1,000 GoMart stores. Leo presents the results of the first six months in Korea to Marina, Rafael and the board in São Paulo – online, from the Seoul office, late in the evening.",
        ('u11-connected', 'Leo presenting online from a Seoul office at night, graph on screen', 'Photorealistic photo, a Brazilian man in his early thirties (Leo) presenting confidently on a video call from a small Seoul office at night, laptop camera, a second screen with a rising sales graph, city lights through the window, a young Korean woman (Ji-woo) watching nervously from the back, 16:9'),
        left, right, '<p>Episode 12: <i>One year later</i> – a lot has changed for Leo, Hana and Ji-woo. The final episode.</p>')

def p128():
    left = [ex(24, 'Prepare a three-minute presentation of the data on your card. Plan three parts, one graph, signposts and a conclusion.', 'g', 12, body=T24)]
    chk = table(['Did the speaker …', 'Talk 1', 'Talk 2', 'Talk 3'], [[c, '', '', ''] for c in ['give the talk three clear parts?', 'use signposts?', 'describe the trend accurately?', 'pause and stress the key numbers?', 'deal well with the surprise card?', 'answer the questions politely?']], 't mt', ['55%', '15%', '15%', '15%'])
    right = [ex(25, 'Give your presentation to the class. Halfway through, your teacher gives you a surprise card: change your talk. Then each listener asks one difficult question.', 'g', 12,
                body='<div class="cards"><div class="card"><b>Surprise card A</b><br>"Sorry – the board has to leave in one minute. Finish now!"</div><div class="card"><b>Surprise card B</b><br>"New figures just in: sales fell 10% last month. Explain why."</div></div>'),
             ex(26, 'Feedback. Tick (✓) what each speaker did. Which presentation would you remember tomorrow? And why?', 'c', 5, body=chk)]
    return UN.task(128, 'Present the results', ('u11-task', 'A small team presenting a chart to colleagues', 'Photorealistic wide banner photo, three young colleagues presenting a bar chart on a large screen to a small audience in a bright meeting room, one pointing at the chart, others listening, candid, 5:1 panoramic'),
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

PAGES = [(n, pg(fn), lab) for n, fn, lab in [(120, p120, 'Opener'), (121, p121, 'Opener'), (122, p122, 'Vocabulary'), (123, p123, 'Grammar'), (124, p124, 'Reading'),
         (125, p125, 'Functional language & pronunciation'), (126, p127, 'Connected · Ep. 11'), (127, p126, 'Writing'), (128, p128, 'Real-world task'), (129, p129, 'In a nutshell')]]
