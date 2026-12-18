from ukit import *
from tfkit import lrows

U, T = 4, 'Meetings'
UN = Unit(4, 'Meetings', 42)
P = UN.P
import re
# same page rules as Unit 2: audio chip inline (every number on one left edge), equal answer rows, writing tables in the "wr" style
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
.tf i.on{background:#e4f3ef;position:relative}.tf i.on::after{content:"✓";position:absolute;left:.3mm;top:-1.2mm;font:800 10px Inter;color:#16202e}
.cbx{display:inline-block;flex:0 0 3.6mm;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;border-radius:.6mm;background:#fff;text-align:center;font:800 9.4px/3.4mm Inter;color:#16202e;margin-top:.7mm}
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
def arrow_rows(rows, mm=60):
    """Sentence, then → and the answer on its own line (EX filled in, in bold)."""
    out = ''
    for i, (t, a) in enumerate(rows):
        ans = f'<b>{a}</b>' if i == 0 else (a if a else bl(mm))
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{ans}</span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'
def mcq1(rows):
    """Question, then the options a) b) c) on one line (EX answer in bold)."""
    out = ''
    for i, (q, ops, k) in enumerate(rows):
        o = '&ensp; '.join(f'<span style="white-space:nowrap">{chr(97 + j)})&nbsp;' + (f'<b>{x}</b>' if (i == 0 and j == k) else x) + '</span>' for j, x in enumerate(ops))
        out += f'<div><span class="ol">{EX if i == 0 else f"{i}."}</span><span>{q}<br><span style="font-size:12.2px">{o}</span></span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.4mm;margin-top:2mm">{out}</div>'
def lrow(i, ans, t, w='5mm'):
    """Answer box first (EX filled in), then the text; the rest numbered from 1."""
    return f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 {w};text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{ans if i == 0 else ""}</span><span>{t}</span></div>'
def lbox_list(rows, gap='1.4mm'):
    return f'<div class="abc" style="grid-template-columns:1fr;gap:{gap};margin-top:2.2mm">' + ''.join(lrow(i, a, t) for i, (t, a) in enumerate(rows)) + '</div>'
CB = '<span class="cbx">{}</span>'


def p42():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="optags">preparing an agenda <b>|</b> giving and asking for opinions <b>|</b> agreeing and disagreeing politely <b>|</b> interrupting <b>|</b> summarising action points</div>
<div class="opbig">4</div>
<div class="opk">UNIT 4 · MEETINGS</div>
<div class="opt">Let's get<br>started</div>
<div class="frame" style="left:15mm;right:15mm;top:59mm;height:103mm">{photo('u4-hero', 'Verdeo marketing team in a glass meeting room, a woman chairing at the head of the table', 'Photorealistic editorial photo, modern bright meeting room with glass walls in a São Paulo food-tech company, six diverse colleagues around a wooden table with laptops, notebooks and coffee, a confident Brazilian woman in her fifties (the CEO) standing at the head of the table pointing at a screen with a simple chart, plants, natural daylight, warm tones, candid, 3:2', pos='center top')}</div>
<div class="wcard" style="left:19mm;top:63mm;width:74mm">
 <div class="wk">Verdeo Snacks · Agenda</div>
 <div style="font:700 13.4px Montserrat;margin-bottom:1mm">Asia launch – planning meeting</div>
 <div style="color:#5d6b7e;font-size:11.2px;margin-bottom:1.6mm">Tuesday 13 May · 9.30–10.30 · Room 3 + online<br>Chair: Marina Lopes · Minutes: Rafael Costa</div>
 <div><b>1</b> Launch date and cities</div><div><b>2</b> Marketing budget</div><div><b>3</b> Recruitment update (Hana Kim)</div><div><b>4</b> AOB</div>
</div>
<div class="lower">
{ex(1, 'Look at the photo. What kind of meeting is it? How many meetings do you have in a typical week?', 'p', 3, sub='a')}
{ex(1, 'Read the agenda. Then answer the questions.', 'i', 3, sub='a'.replace('a','b'), hs='u4a1b', body=abc(['When is the meeting, and how long is it? <b>On Tuesday 13 May. It lasts an hour.</b>', 'Who is chairing the meeting?', 'Who is taking the minutes?', 'Where is the meeting? Is everyone in the same room?', 'What do you think <i>AOB</i> means?'], 1, [EX, '1.', '2.', '3.', '4.']))}
{ex(1, 'Which meetings are useful in your job or studies? Which ones are a waste of time? Tell your partner.', 'p', 4, sub='c')}
</div>'''
    return P(42, '', body, dark=True)

def p43():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u4-standup', 'Morning stand-up meeting in a factory', 'Photorealistic photo, short morning stand-up meeting on a clean food factory floor, five workers in white coats and hairnets standing in a semicircle around a whiteboard with a production plan, a female supervisor with a tablet leading, natural light, candid, 4:3')}<div class="cap"><b>Ana Ribeiro</b> · Production</div></div>
<div class="tag" style="left:102mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:108mm;top:37mm;width:87mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">Invitation · Monthly budget review</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div><b>When</b> First Monday of the month · 14.00–16.00</div>
  <div><b>Who</b> Rafael Costa + all department heads</div>
  <div><b>Where</b> Board room</div>
  <div style="color:#c0392b;margin-top:1mm">⚠ Last meeting ran over time (2 h 45 min)</div>
  <div style="display:flex;gap:2mm;margin-top:2mm"><span style="background:#1ea898;color:#fff;border-radius:1.4mm;padding:.6mm 3mm;font-weight:600">Accept</span><span style="border:1px solid #cfd6df;border-radius:1.4mm;padding:.6mm 3mm">Maybe</span><span style="border:1px solid #cfd6df;border-radius:1.4mm;padding:.6mm 3mm">Decline</span></div>
 </div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u4-hybrid', 'Hybrid meeting: people in the room and faces on a big screen', 'Photorealistic photo, hybrid meeting in a modern office, three colleagues at a table facing a large wall screen showing four remote participants in a video call grid, one Korean woman on screen talking, laptop and conference speaker on table, soft daylight, 4:3')}<div class="cap"><b>Helena Duarte</b> · HR</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Team meeting Friday<br>– 12 people, 1 hour<br>– same 3 people talk!<br>→ <b>no decision again</b> ☹</div>
<div class="lower">
{lex(ex(2, 'Four people talk about meetings at Verdeo. Listen and complete the table below.', 'i', 6, sub='a', audio='4.1', hs=None, body=table(['', 'Type of meeting', 'How often?', 'Problem'], [[EXL + '&nbsp; A Ana', 'stand-up meeting', 'every morning', 'noise from the machines'], ['B Rafael', '', '', ''], ['C Helena', '', '', ''], ['D Leo', '', '', '']], 't mt wr', ['18%', '27%', '25%', '30%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)), 'u4L2a')}
{ex(2, 'Which of these problems happen in your meetings? What can you do about them?', 'p', 4, sub='b')}
</div>'''
    return P(43, '', body, dark=True)

def p44():
    vocab = [
        ('chair a meeting', 'lead it and make sure it runs well'),
        ('set / circulate an agenda', 'write / send the list of points'),
        ('take the minutes', 'write a record of what is said and decided'),
        ('stick to the agenda', 'talk only about the points on the list'),
        ('raise an issue', 'bring up a problem for discussion'),
        ('make a proposal', 'suggest a plan for others to accept'),
        ('reach a decision / an agreement', 'finally decide / agree'),
        ('run over time', 'take longer than planned'),
        ('postpone / put off', 'move to a later date'),
        ('action points', 'tasks for people after the meeting'),
        ('follow up on', 'check on progress or take further action later'),
        ('AOB', '<i>any other business</i>: last point for other topics'),
    ]
    rows = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in vocab)
    left = f'''<table class="t"><colgroup><col style="width:46%"><col></colgroup><tr><th>Expression</th><th>Meaning</th></tr>{rows}</table>
<div style="height:4mm"></div>
{box('cul', 'Business culture · Who speaks first?', '<p>In some meetings the most senior person speaks first and the others follow. In others, the boss speaks last so that everyone else feels free to give an opinion. Some teams go round the table: everyone speaks once before the discussion starts. What happens in your meetings? Who speaks most – and who never speaks?</p>')}'''
    right = f'''{ex(3, 'Match the verbs 1–8 with the words a–h to make collocations.', 'i', 4, hs='u4a3', body='<style>.mrow{display:flex;align-items:center;gap:1.4mm;min-height:7.4mm;font-size:12.6px;white-space:nowrap}.mrow .no{flex:0 0 5mm;text-align:right}.mrow .vb{flex:0 0 19.5mm}</style><div style="display:flex;gap:4mm;margin-top:2mm"><div><div class="mrow"><span class="no"><span class="exl">EX</span></span><span class="vb">chair</span><span class="lbox x">g</span></div><div class="mrow"><span class="no">1.</span><span class="vb">take</span><span class="lbox"></span></div><div class="mrow"><span class="no">2.</span><span class="vb">reach</span><span class="lbox"></span></div><div class="mrow"><span class="no">3.</span><span class="vb">raise</span><span class="lbox"></span></div><div class="mrow"><span class="no">4.</span><span class="vb">run</span><span class="lbox"></span></div><div class="mrow"><span class="no">5.</span><span class="vb">meet</span><span class="lbox"></span></div><div class="mrow"><span class="no">6.</span><span class="vb">stick to</span><span class="lbox"></span></div><div class="mrow"><span class="no">7.</span><span class="vb">follow up on</span><span class="lbox"></span></div></div><div><div class="mrow"><span class="no">a)</span><span>a deadline</span></div><div class="mrow"><span class="no">b)</span><span>an issue</span></div><div class="mrow"><span class="no">c)</span><span>the minutes</span></div><div class="mrow"><span class="no">d)</span><span>the agenda</span></div><div class="mrow"><span class="no">e)</span><span>an agreement</span></div><div class="mrow"><span class="no">f)</span><span>the action points</span></div><div class="mrow"><span class="no">g)</span><span>a meeting</span></div><div class="mrow"><span class="no">h)</span><span>over time</span></div></div></div>')}
{ex(4, 'Complete Rafael\'s message with words from the collocations above.', 'i', 5, hs='u4a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Rafael Costa</b> · Marketing team chat</div><div class="db">Hi all, quick update. Our meeting yesterday&nbsp;<span style="white-space:nowrap">{EXL}&nbsp;{fb('ran', 24)}&nbsp;(1)</span> over time again – two hours! We didn\'t&nbsp;<span style="white-space:nowrap">{B()}&nbsp;(2)</span> a decision on the budget, so Marina wants to&nbsp;<span style="white-space:nowrap">{B()}&nbsp;(3)</span> it until next week. I took the&nbsp;<span style="white-space:nowrap">{B()}&nbsp;(4)</span> – they\'re in the shared folder. Please read your&nbsp;<span style="white-space:nowrap">{B()}&nbsp;(5)</span> points before Friday. And next time, let\'s&nbsp;<span style="white-space:nowrap">{B()}&nbsp;(6)</span> to the agenda! 😉</div></div>')}
{ex(5, 'Think about the last meeting you went to. Who chaired it? Did people stick to the agenda? Did you reach a decision? Tell a partner.', 'p', 5)}'''
    body = f'''<div class="kick">Vocabulary</div><h1>Meetings and decisions</h1>
<div class="cols"><div class="col" style="flex:0 0 48%">{left}</div><div class="col">{right}</div></div>'''
    return P(44, '', body).replace('<div class="lb"></div>', '<div class="lb">meetings and decisions</div>')

def p45():
    left = f'''{ex(6, 'Read the sentences from Verdeo meetings. Then answer the questions.', 'ip', 6, hs='u4a6', body=table(['Opinions', 'Suggestions'], [
        ['We <b>should</b> launch in Seoul first.', '<b>Why don\'t we</b> ask Hana?'],
        ['We <b>must</b> finish the packaging by June.', '<b>How about</b> test<b>ing</b> the flavours online?'],
        ['The budget <b>might not</b> be enough.', 'We <b>could</b> use local influencers.'],
        ['I don\'t think we <b>should</b> spend more on TV.', '<b>Shall we</b> take a short break?']], 't mt') + abc(['Which modal shows a strong opinion or something necessary? <b>must</b>', 'Which modals show that something is possible but not certain?', 'Which form is followed by <i>-ing</i>?', 'What form of the verb follows <i>should, must, might</i> and <i>could</i>?'], 1, [EX, '1.', '2.', '3.']))}
{ex(7, 'Each sentence has one mistake. Find it and correct it.', 'i', 6, hs='u4a7', body=arrow_rows([('We should to send the agenda the day before.', 'We should send the agenda the day before.'),
    ('How about to move the meeting to Thursday?', ''), ('The launch must be in September, but we aren\'t sure yet.', ''), ('Why we don\'t start with the budget?', ''),
    ('We mustn\'t decide today – there\'s no hurry.', ''), ('Will I take the minutes today?', ''), ('I think we can to try a 15-minute stand-up instead.', '')], 66) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')}
{ex(8, 'Your team wants better meetings. Make three suggestions using different forms. Your partner agrees or disagrees.', 'p', 5, body='<div class="model">Why don\'t we start every meeting on time, even if people are late?</div>')}'''
    right = f'''{box('gr', 'Check the rules', '<p><b>Opinions</b><br><b>should / shouldn\'t</b> – what you think is a good idea: <i>We <b>should</b> wait.</i><br><b>must</b> – strong opinion, something necessary: <i>We <b>must</b> finish by June.</i><br><b>might / may / could</b> – possible, not certain: <i>It <b>might</b> rain.</i></p><hr><p><b>Suggestions</b><br><i>We <b>could</b> …</i> · <i><b>Shall we</b> …?</i> · <i><b>Let\'s</b> …</i> · <i><b>Why don\'t we</b> …?</i> + infinitive<br><i><b>How / What about</b> …?</i> + <b>-ing</b></p><hr><p class="sm">Modal + infinitive without <i>to</i>: <i>should go</i>, not <i>should to go</i>.<br><b>mustn\'t</b> = don\'t do it! · <b>don\'t have to</b> = it isn\'t necessary.</p>')}
{box('tip', 'Softening your opinion', '<p>It often sounds more professional to soften a strong opinion:<br><i>I think we should … · Maybe we could … · It might be better to … · I\'m not sure we should …</i></p>')}'''
    body = f'''<div class="kick">Language focus · Grammar</div><h1>What should we do?</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(45, 'giving opinions and suggestions', body)

def p46():
    text = '''<div class="text"><div class="tk">Text 4.1 · From the Verdeo staff blog</div>
<h3>Fewer, shorter, better: how we fixed our meetings</h3>
<p><span class="pl">A</span>A year ago, our managers spent around fifteen hours a week in meetings. Most started late, ran over time and ended without a decision. 'We were busy, but we weren't productive,' says CEO Marina Lopes. So we tried an experiment.</p>
<p><span class="pl">B</span>First, every meeting now needs an agenda, and it must be circulated the day before. If there's no agenda, people can decline the invitation – even if the boss sent it.</p>
<p><span class="pl">C</span>Second, we made meetings shorter. The standard slot is now 25 minutes, not an hour. Production teams have a 10-minute stand-up every morning, and nobody sits down, so nobody wants to talk for too long.</p>
<p><span class="pl">D</span>Third, the chair gives everyone a voice. We start by going round the table, and the most senior person speaks last. 'Our junior staff often have the best ideas,' says Marina, 'but they won't share them if the CEO has already decided.'</p>
<p><span class="pl">E</span>Finally, every meeting ends with action points: who does what, and by when. The minutes go out the same day. The result? Meeting time is down by 40%, and decisions are made faster. We still have a few long meetings – but now they're worth it.</p></div>'''
    left = f'''{text}
{ex(9, 'Read the text. Write the paragraph (A–E) for each heading.', 'i', 4, hs='u4a9', body=lbox_list([('Keep it short', 'C'), ('Always end with tasks', ''), ('The problem', ''), ('Everyone speaks', ''), ('No agenda, no meeting', '')]))}'''
    right = f'''{photo('u4-reading', 'Short stand-up meeting at a high table, no chairs', 'Photorealistic photo, four young colleagues having a quick stand-up meeting around a high table without chairs in a modern open office, one holding a phone timer, sticky notes on a glass wall, relaxed and energetic, natural light, 3:2', 'round', 'height:52mm;margin-bottom:4mm')}
{ex(10, 'Choose the correct answer: a, b or c.', 'i', 5, hs='u4a10', body=mcq1([('A year ago, the managers spent about … in meetings.', ['five hours a week', 'fifteen hours a week', 'fifteen hours a day'], 1),
    ('If there is no agenda, people can …', ['cancel the meeting', 'write one', 'decline the invitation'], 2), ('Production teams stand up so that …', ['nobody talks for too long', 'they can see the machines', 'the boss can speak first'], 0),
    ('The most senior person speaks last because …', ['they are often late', 'junior staff won\'t share ideas otherwise', 'they take the minutes'], 1), ('Since the experiment, meeting time has …', ['gone down by 40%', 'gone up by 40%', 'stayed the same'], 0)]))}
{ex(11, 'Find words or phrases in the text that mean …', 'i', 4, hs='u4a11', body=abc(['say no to an invitation (B) <b>decline</b>', 'a period of time in a plan or calendar (C)', 'the right to give your opinion (D)', 'have value; be useful (E)'], 1, [EX, '1.', '2.', '3.']))}'''
    body = f'''<div class="kick">Reading</div><h1>Fewer, shorter, better</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(46, 'preparing an agenda', body)

def p47():
    ul = table(['', 'Useful expressions'], [
        ['Asking for opinions', 'What do you think, Rafael? · How do you feel about …? · Any thoughts on this?'],
        ['Giving opinions', 'In my opinion, … · I think we should … · From a finance point of view, …'],
        ['Agreeing', 'I agree. · Absolutely. · That\'s a good point. · I couldn\'t agree more.'],
        ['Disagreeing politely', 'I see what you mean, but … · I\'m not sure about that. · I\'m afraid I disagree.'],
        ['Interrupting', 'Sorry to interrupt, but … · Can I just come in here? · If I could just add something …'],
        ['Dealing with interruptions', 'Could I just finish? · Just a moment, please. · Go ahead.'],
        ['Summarising', 'So, to sum up, … · Let\'s go over the action points. · Leo will … by Friday.']], 't keycol', ['27%', '73%'])
    l12 = [('BIA', 'Could I just finish? Green shows that the bars are plant-based.', 4), ('LEO', "That's a good point. Why don't we test two designs with Korean customers?", None),
           ('LEO', 'So, the packaging for Korea. What do you think, Bia?', None), ('BIA', 'OK. So, to sum up: two designs, one online test, then we decide.', None),
           ('CAIO', 'Sorry. Can I just come in here? In Korea, green is everywhere on snacks.', None), ('CAIO', 'I see what you mean, but we need to stand out on the shelf.', None),
           ('BIA', "I think we should use green. It's our brand colour and –", None)]
    b12 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm;font-size:12.2px">' + ''.join(
        f'<div style="align-items:flex-start;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right;padding-top:1.6mm">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{n if i == 0 else ""}</span><b style="flex:0 0 11mm;padding-top:.6mm">{who}</b><span style="padding-top:.6mm">{t}</span></div>' for i, (who, t, n) in enumerate(l12)) + '</div>'
    left = f'''{ex(12, "Listen to part of Leo's Friday team meeting about the packaging for Korea. Number the lines in the correct order (1&nbsp;=&nbsp;first, 7&nbsp;=&nbsp;last). Then listen and check.", 'ip', 6, audio='4.2', hs='u4a12', body=b12)}
{box('str', 'Strategy · Listening for action points', '<p>At the end of a meeting, listen for three things: <b>who</b> (<i>Leo will …</i>), <b>what</b> (<i>… send the proposal …</i>) and <b>when</b> (<i>… by Friday</i>). Check straight away: <i>So, I\'ll send it by Friday, right?</i></p>')}'''
    right = f'''{ex(13, 'Stress for contrast. Listen. Which word is stressed in each answer?', 'i', 4, audio='4.3', hs='u4L13', body=abc(['Q) Is the launch in <i>September</i>?<br>A) No, it\'s in <b>November</b>.', 'Q) So we need <i>two</i> influencers?<br>A) No, we need three.', 'Q) Is Marina taking the minutes?<br>A) No, Rafael is taking them.', 'Q) Should we test it in Seoul?<br>A) No, we should test it online.'], 1, [EX, '1.', '2.', '3.']) + '<p style="font-size:11.2px;color:#5d6b7e">We stress the word that corrects or contrasts with what the other person said.</p>')}
{ex(14, 'Listen again and repeat the answers. Then make your own mini-dialogues.', 'p', 3, audio='4.3b')}
{ex(15, 'Role-play. Decide how to spend the team budget. Use the expressions in the table above.', 'g', 8, body='<div class="cards"><div class="card"><b>A (chair)</b> Your team has €5,000 for a team event. Ask everyone\'s opinion and summarise.</div><div class="card"><b>B</b> You want a weekend trip. Interrupt politely if needed.</div><div class="card"><b>C</b> You think a training course is better. Disagree politely.</div></div>')}
'''
    body = f'''<div class="kick">Functional language · Pronunciation</div><h1>Can I just come in here?</h1>
{box('ul', 'Useful language · Opinions, agreeing and interrupting', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(47, 'agreeing and disagreeing politely', body)

def p48():
    g = lambda n, mm: f'<span style="white-space:nowrap">({n})&nbsp;{bl(mm)}</span>'
    mail = f'''<div class="doc"><div class="dh"><b>To</b> Marketing team · <b>Cc</b> Marina Lopes<br><b>Subject</b> Action points – Asia launch meeting, 13 May</div><div class="db">
<p class="m">Hi everyone,<br><span style="white-space:nowrap">{EX}&nbsp;<b>Thanks for a really useful meeting</b></span> this morning. {g(1, 40)}.</p>
<p class="m">{g(2, 40)} in Seoul first, in November, rather than across the whole country. {g(3, 34)} one influencer for one month before spending any more.</p>
<p class="m"><b>Action points</b><br>• Leo: send the influencer proposal to Marina by Friday<br>• Rafael: prepare a new budget by Wednesday<br>• Hana: organise interviews for the marketing assistant role in October</p>
<p class="m">{g(4, 38)} Tuesday 20 May at 9.30.</p>
<p class="m" style="margin:0">{g(5, 62)}.<br>Best, Rafael</p></div></div>'''
    box21 = '<div class="wbox" style="margin-top:2mm;line-height:1.7">' + ' · '.join(f'<span style="white-space:nowrap">{x}</span>' for x in [
        'We decided to test', "Please let me know if I've missed anything", '<s>Thanks for a really useful meeting</s>', 'Our next meeting is on', "Here's a quick summary", 'We agreed to launch']) + '</div>'
    i22 = [('instead of the whole country', 'rather than across the whole country'), ('before we spend more money', None), ('set up the interviews', None),
           ('get the new budget ready by Wed', None), ('Leo – influencer thing to Marina by Fri', None)]
    b22 = '<div class="abc" style="grid-template-columns:1fr;gap:1.4mm;margin-top:2mm">' + ''.join(
        f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{f"<b>{a}</b>" if a else bl(62)}</span></div>' for i, (t, a) in enumerate(i22)) + '</div>'
    left = f'''{mail}
{ex(21, "Complete Rafael's email above with the phrases from the box below.", 'i', 4, hs='u4a16', style='margin-top:3mm', body=box21)}
{ex(22, "Rafael's first notes were too informal. Find the phrase in his email that he used instead.", 'i', 4, hs='u4w22', body=b22)}'''
    notes = '''<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:14px;margin:2.4mm 0 4mm;width:96%">Team event – meeting 3 June<br>– weekend trip ✗ too expensive<br>– cooking class ✓ 28 June<br>– Sara: book venue (Fri)<br>– Tom: ask about dietary needs (Wed)<br>– next mtg 10 June 2 p.m.</div>'''
    right = f'''{box('ul', 'Useful phrases', "<p><b>Opening</b> Thank you all for coming today. · Just a short follow-up on …<br><b>Decisions</b> Everyone agreed that … · It was decided (not) to … · … is still open.<br><b>Action points</b> Ana will … by … · Could you … by …?<br><b>Next meeting</b> We'll meet again on … at …<br><b>Closing</b> If you have any questions, just ask.</p>")}
{box('str', 'Strategy · Who, what, when', '<p>Make action points easy to scan: one line for each task, with a <b>name</b>, a <b>verb</b> and a <b>deadline</b>. Send them the same day – people forget fast!</p>')}
{ex(23, 'Read the notes from a meeting. Write a follow-up email to the team (80–120 words). Use the five parts of the model.', 'i', 15, body=notes + '<div class="lines"><div></div><div></div><div></div><div></div><div></div><div></div></div>')}'''
    body = f'''<div class="kick">Writing</div><h1>A follow-up email</h1><div class="intro">After a meeting, a short email with decisions and action points makes sure everyone does what they agreed to do – and nobody forgets.</div>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(49, 'summarising action points', body)

def p49():
    left = f'''{ex(16, 'Look at the photo. How do you think Leo feels before his first meeting with the CEO?', 'p', 3)}
{ex(17, 'Listen to the episode. What do they decide? Tick (✓) the three decisions.', 'i', 4, audio='4.4', hs='u4a20', body='<div class="abc" style="grid-template-columns:1fr;margin-top:1.6mm">' + ''.join(
    f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm">{CB.format("✓" if n == EX else "")}<span>{t}</span></span></div>' for n, t in zip(nums(6), [
    'to launch in Seoul first, in November', 'to launch in all of Korea in September', 'to test one influencer for a month', 'to stop the TV campaign in Brazil',
    'to hire two marketing assistants', 'to interview candidates in October'])) + '</div>')}
{ex(18, 'Listen again. Choose the correct answer: a, b or c. Then do activity 19.', 'i', 5, audio='4.4b', hs='u4a21', body=mcq1([('Who is taking the minutes?', ['Hana', 'Rafael', 'Leo'], 1),
    ("What is Rafael's problem with Leo's plan?", ['the budget', 'the sound', 'the time'], 0), ('What is Leo worried about?', ['the costs', 'the competitors', 'the influencers'], 1),
    ('What does Marina ask Leo to write?', ['the minutes', 'a proposal', 'an agenda'], 1), ("When is Rafael's new budget due?", ['by Friday', 'by Monday', 'by Wednesday'], 2),
    ('How does the meeting end?', ['on time', 'late', 'with a break'], 0)]))}'''
    right = f'''{ex(19, 'Complete what they say. Then check your answers in the audioscript on page 159.', 'i', 4, hs='u4a22', body=abc(['Let\'s <b>get</b> started. We\'ve got a lot to cover.', f'Leo, what do you&nbsp;{bl(22)}?', f'Sorry to&nbsp;{bl(22)}, but that\'s a lot of money.', f'I see what you&nbsp;{bl(22)}, but …', f'So, to&nbsp;{bl(22)}&nbsp;up: …', f'Is there any other&nbsp;{bl(22)}?'], 1, [EX, '1.', '2.', '3.', '4.', '5.']))}
{ex(20, 'Discuss. Was Marina a good chair? Explain why / why not. Would you like her as your boss?', 'g', 5)}
{box('tip', 'Next in Connected', '<p>Episode 5: <i>Can we move the call?</i> – Leo has to change his plans before his trip, but the video call with Hana doesn\'t go well.</p>')}'''
    body = f'''<span class="conn"><span class="ci">{ICONS["link"]}</span>CONNECTED · Episode 4</span>
<h1 style="margin-top:3mm">Any other business?</h1>
<div class="intro">Three weeks later. Leo has his first big meeting with the CEO, Marina Lopes, about the Asia launch. Rafael from Finance is there too, and Hana joins online from Seoul.</div>
{photo('u4-connected', 'Leo presenting to Marina (CEO) and Rafael; Hana on a screen', 'Photorealistic photo, meeting room in a São Paulo office: a Brazilian man in his early thirties with short dark hair and a teal shirt (Leo) presenting with a slightly nervous smile, a confident Brazilian woman in her fifties with short grey hair (CEO) listening at the head of the table, a young man with glasses taking notes on a laptop, a Korean woman in her thirties visible on a wall screen, natural light, 16:9', 'round', 'height:50mm;margin-bottom:4mm', pos='center 30%')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(48, 'Connected · Episode 4', body)

def p50():
    left = f'''{ex(24, 'Prepare. In groups of four, choose a situation from the box below. Write a short agenda with three points + AOB.', 'g', 7, body='<div class="wbox" style="font-size:12px;line-height:1.6"><div style="display:flex;gap:2mm"><span>•</span><span>Your company has €20,000 to improve the office.</span></div><div style="display:flex;gap:2mm"><span>•</span><span>Your department must cut travel costs by 30%.</span></div><div style="display:flex;gap:2mm"><span>•</span><span>Your school wants a new online learning tool.</span></div></div>')}
{ex(25, 'Choose roles. Read your role card and prepare two opinions and one suggestion.', 'g', 5, body=table(['Role', 'Your job in the meeting'], [['Chair', 'start and end on time · ask everyone for their opinion · summarise'], ['Minute-taker', 'write decisions and action points'], ['Enthusiast', 'loves new ideas · interrupts a little too often'], ['Sceptic', 'worries about cost and time · disagrees politely']], 't mt keycol', ['30%', '70%']))}'''
    right = f'''{ex(26, 'Hold the meeting (15 minutes maximum). The minute-taker reads the action points at the end.', 'g', 15)}
{ex(27, 'Feedback. Another group watches your meeting and gives you stars for each point.', 'g', 5, body=table(['Criteria', '★', '★★', '★★★'], [['Clear agenda, started and ended on time', '', '', ''], ['Everyone gave an opinion', '', '', ''], ['Polite disagreement and interruptions', '', '', ''], ['Modals for opinions and suggestions', '', '', ''], ['Clear decisions and action points', '', '', '']], 't mt wr', ['52%', '16%', '16%', '16%']).replace('<th>★', '<th style="text-align:center">★'))}'''
    body = f'''<div class="kick amber">Real-world task</div><h1>The 15-minute meeting</h1>
{photo('u4-task', 'Small team meeting, one person writing action points on a whiteboard', 'Photorealistic wide banner photo, four diverse colleagues in a small meeting room, one woman writing a numbered list of action points on a whiteboard, the others discussing and gesturing, a timer on the table, bright modern office, candid, 5:1 panoramic', 'round', 'height:34mm')}
<div class="scen"><b>Scenario</b> Your team needs to make a decision – fast. <b>Your mission:</b> hold a 15-minute meeting with a clear agenda, give and ask for opinions, disagree politely, reach a decision and agree on action points.</div>
<div class="steps"><div>1. Prepare<small>7 min</small></div><div>2. Roles<small>5 min</small></div><div>3. Meeting<small>15 min</small></div><div>4. Feedback<small>5 min</small></div></div>
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(50, 'real-world task', body)

def p51():
    nut = '''<div class="nut"><h4>Meetings</h4><p>chair a meeting · circulate the agenda · take the minutes · stick to the agenda · reach a decision · run over time · AOB</p>
<h4>Asking for and giving opinions</h4><p>What do you think? · How do you feel about …? · In my opinion, … · I think we should …</p>
<h4>Agreeing and disagreeing</h4><p>Absolutely. · That's a good point. · I see what you mean, but … · I'm not sure about that.</p>
<h4>Interrupting</h4><p>Sorry to interrupt, but … · Can I just come in here? · Could I just finish?</p>
<h4>Action points</h4><p>So, to sum up, … · Leo will send the proposal by Friday. · We agreed to …</p></div>'''
    gr = box('gr', 'Modals for opinions and suggestions', table([], [['opinion', 'We <b>should</b> launch in Seoul.'], ['necessary', 'We <b>must</b> finish by June.'], ['possible', 'It <b>might / could</b> be too expensive.'], ['suggestion', '<b>Why don\'t we</b> ask Hana? · <b>How about</b> test<b>ing</b> it?']], 't keycol', ['30%', '70%']) + '<p class="sm" style="margin-top:2mm">modal + infinitive without <i>to</i> · <i>How / What about</i> + -ing · <i>mustn\'t</i> ≠ <i>don\'t have to</i></p>')
    app = box('app', 'In the app', '<p>Interactive exercises for this unit: meeting collocations, modals, the Verdeo blog and Episode 4.</p>')
    cans = ['prepare and understand a meeting agenda.', 'ask for and give opinions in a meeting.', 'agree and disagree politely.', 'interrupt and deal with interruptions.', 'make suggestions with modals and other forms.', 'summarise decisions and write action points.']
    rows = ''.join(f'<tr><td>{c}</td><td class="o"><span></span></td><td class="o"><span></span></td><td class="o"><span></span></td></tr>' for c in cans)
    body = f'''<div class="kick">In a nutshell</div><h1>Useful language and grammar</h1>
<div class="cols"><div class="col">{nut}</div><div class="col">{gr}{app}</div></div>
<div class="kick" style="color:#2a6fd6;margin:1mm 0 2mm">How well can you do these things now?</div>
<table class="t cando"><tr><th>I can …</th><th style="text-align:center">Not yet</th><th style="text-align:center">With help</th><th style="text-align:center;width:24mm">Confidently</th></tr>{rows}</table>
<div class="refl"><div>The most useful thing I learned:<div class="lines"><div></div><div></div></div></div><div>Where I will use it this month:<div class="lines"><div></div><div></div></div></div></div>'''
    return P(51, 'in a nutshell', body).replace('<table class="t cando">', '<table class="t cando" data-ex="u4can" style="margin-top:0">', 1)

PAGES = [(42, pg(p42), 'Opener'), (43, pg(p43), 'Opener'), (44, pg(p44), 'Vocabulary'), (45, pg(p45), 'Grammar'), (46, pg(p46), 'Reading'),
         (47, pg(p47), 'Functional language & pronunciation'), (48, pg(p49), 'Connected · Ep. 4'), (49, pg(p48), 'Writing'), (50, pg(p50), 'Real-world task'), (51, pg(p51), 'In a nutshell')]
