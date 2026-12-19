from ukit import *
from tfkit import lrows

U, T = 5, 'Phone & Video Calls'
UN = Unit(5, 'Phone & Video Calls', 52)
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
def vb(v, mm=22): return f'<span style="white-space:nowrap">{bl(mm)}&nbsp;({v})</span>'
def gp(n, mm=22): return f'<span style="white-space:nowrap">{bl(mm)}&nbsp;({n})</span>'
def gx(t, mm=22): return f'<span style="white-space:nowrap">{EX}&nbsp;{fb(t, mm)}</span>'

def p52():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="optags">arranging and changing appointments <b>|</b> dealing with technical problems <b>|</b> checking and clarifying <b>|</b> leaving messages</div>
<div class="opbig">5</div>
<div class="opk">UNIT 5 · PHONE &amp; VIDEO CALLS</div>
<div class="opt">Can you<br>hear me?</div>
<div class="frame" style="left:15mm;right:15mm;top:59mm;height:103mm">{photo('u5-hero', 'Man with a headset on a video call at a desk, laptop and city view', 'Photorealistic editorial photo, Brazilian man in his early thirties with short dark hair and a teal shirt wearing a light headset, smiling and waving at his laptop on a video call, modern office desk by a window with São Paulo skyline, notebook and coffee, natural light, 3:2')}</div>
<div class="wcard" style="right:18mm;top:84mm;width:80mm">
 <div class="wk">Leo's week · 6–10 October</div>
 <div style="color:#5d6b7e;font-size:10.6px;margin-bottom:1.6mm">All times São Paulo (Rotterdam +5 h · Seoul +12 h)</div>
 <table style="width:100%;font-size:11.6px;line-height:1.5;border-collapse:collapse">
 <tr><td style="font-weight:700;width:11mm;vertical-align:top">Mon</td><td>9.00 Call with Tom <span style="color:#5d6b7e">(14.00 Rotterdam)</span></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Tue</td><td>8.00 Video call with Hana <span style="color:#5d6b7e">(20.00 Seoul)</span></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Wed</td><td>15.00 Launch meeting with Marina – <b>in&nbsp;person</b></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Thu</td><td><s style="color:#8a95a3">10.00 Supplier call</s> → Fri 9.00<br>21.00 Interviews with Hana <span style="color:#5d6b7e;white-space:nowrap">(Fri 9.00 Seoul)</span></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Fri</td><td>23.40 ✈ Flight to Busan</td></tr></table>
</div>
<div class="lower">
{ex(1, 'Look at the photo. Do you prefer phone calls, video calls or face-to-face meetings? And why?', 'p', 3, sub='a')}
{ex(1, 'Look at Leo\'s calendar. Then answer the questions.', 'i', 3, sub='b', hs='u5a1b', body=abc(['What time is Leo\'s video call with Hana, Seoul time? <b>At 20.00 (8 p.m.).</b>', 'Which meeting is face to face?', 'Which call has Leo moved? When is it now?', 'What is Leo doing on Friday night?'], 1, nums(4)))}
{ex(1, 'Tell your partner about three calls or meetings you have next week.', 'p', 4, sub='c')}
</div>'''
    return P(52, '', body, dark=True)

def p53():
    vc = '''<div class="wcard" style="left:15mm;top:25mm;width:96mm;padding:0;overflow:hidden;background:#0f1a2b">
 <div style="background:#c0392b;color:#fff;font-size:11px;padding:1.4mm 3mm;font-weight:600">⚠ Your internet connection is unstable</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:1.6mm;padding:2mm">
  <div style="height:27mm;background:#24364f;border-radius:1.4mm;display:flex;align-items:center;justify-content:center;position:relative"><div style="width:13mm;height:13mm;border-radius:50%;background:#1ea898;color:#fff;font:800 15px/13mm Montserrat;text-align:center">LM</div><span style="position:absolute;left:1.6mm;bottom:1.2mm;color:#fff;font-size:9.6px">Leo Martins 🔇</span></div>
  <div style="height:27mm;background:#24364f;border-radius:1.4mm;display:flex;align-items:center;justify-content:center;position:relative"><div style="width:13mm;height:13mm;border-radius:50%;background:#7a5bd0;color:#fff;font:800 15px/13mm Montserrat;text-align:center">HK</div><span style="position:absolute;left:1.6mm;bottom:1.2mm;color:#fff;font-size:9.6px">Hana Kim</span></div>
  <div style="grid-column:span 2;height:13mm;background:#24364f;border-radius:1.4mm;display:flex;align-items:center;gap:2.4mm;padding:0 3mm;color:#dfe6ef;font-size:10.6px"><div style="width:8mm;height:8mm;border-radius:50%;background:#e8a038;color:#13223a;font:800 11px/8mm Montserrat;text-align:center">TC</div>Tom Clarke · reconnecting …</div>
 </div>
 <div style="display:flex;justify-content:center;gap:3mm;padding:0 0 2.4mm"><span style="width:7mm;height:7mm;border-radius:50%;background:#34465f"></span><span style="width:7mm;height:7mm;border-radius:50%;background:#34465f"></span><span style="width:11mm;height:7mm;border-radius:3.5mm;background:#c0392b"></span></div>
</div>'''
    phone = '''<div class="wcard" style="left:122mm;top:30mm;width:60mm;padding:0;overflow:hidden;border-radius:5mm;border:2mm solid #0f1a2b">
 <div style="background:#f4f6f9;padding:2mm 3mm;font-size:9.6px;color:#5d6b7e;display:flex;justify-content:space-between"><span>10:42</span><span>●●● 4G</span></div>
 <div style="padding:2.6mm 3mm"><div style="font:700 11.6px Montserrat;color:#c0392b">3 missed calls</div><div style="font-size:11px">Emma Visser · Nordhaven</div>
 <div style="margin-top:2.4mm;font:700 11.6px Montserrat">Voicemail · 0:38</div><div style="height:4mm;margin-top:1mm;background:repeating-linear-gradient(90deg,#1ea898 0 1mm,transparent 1mm 2mm);border-radius:1mm"></div>
 <div style="display:flex;gap:2mm;margin-top:2.6mm"><span style="flex:1;text-align:center;background:#1ea898;color:#fff;border-radius:1.4mm;padding:1mm 0;font-size:10.4px;font-weight:600">Call back</span><span style="flex:1;text-align:center;border:1px solid #cfd6df;border-radius:1.4mm;padding:1mm 0;font-size:10.4px">Message</span></div></div></div>'''
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="tag" style="left:13mm;top:22.5mm;z-index:2">B</div>{vc}
<div class="tag" style="left:120mm;top:27.5mm;z-index:2">C</div>{phone}
<div class="tag" style="left:13mm;top:97mm;z-index:2">D</div>
<div class="frame" style="left:15mm;top:99.5mm;width:92mm;height:62mm">{photo('u5-cafe', 'Woman on the phone in a noisy café, hand over one ear', 'Photorealistic photo, young businesswoman in a busy noisy café holding a smartphone to her ear and covering her other ear with her hand, frowning slightly as she tries to hear, people and coffee machine blurred in the background, warm light, 3:2')}<div class="cap"><b>Sara</b> · Sales, at a café</div></div>
<div class="tag" style="left:118mm;top:106mm;z-index:2">A</div>
<div class="sticky" style="left:120mm;top:108mm;width:72mm;transform:rotate(-2deg)">Call Tom back re: Busan dates!<br>– before 4 p.m. <b>HIS</b> time<br>= 11 a.m. here ✓</div>
<div class="lower">
{lex(ex(2, 'Listen to four short calls and complete the table below. Match each call with a picture (A–D). What is the problem? What do the people do?', 'i', 6, sub='a', audio='5.1', body=table(['Call', 'Picture', 'Problem', 'What do they do?'], [[EXL + '&nbsp; 1', 'B', 'the video freezes', 'Leo switches off his camera'], ['2', '', '', ''], ['3', '', '', ''], ['4', '', '', '']], 't mt wr', ['14%', '14%', '34%', '38%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)), 'u5L2a')}
{ex(2, 'What problems do you have on calls at work or at university? How do you solve them?', 'p', 4, sub='b')}
</div>'''
    return P(53, '', body, dark=True)

def p54():
    vocab = [('set up a call', 'organise a call'), ('bring forward', 'move to an earlier time'), ('put back / push back', 'move to a later time'),
             ('call off', 'cancel'), ('fit someone in', 'find time for someone on a busy day'), ('a slot', 'a free period in a calendar'),
             ('get through (to someone)', 'manage to talk to someone on the phone'), ('put someone through', 'connect a caller to another person'),
             ('hold on / hang on', 'wait a moment (on the phone)'), ('call back / return a call', 'phone someone who called you'),
             ('break up / cut out', 'the sound stops for a moment'), ('freeze', 'the picture on the screen stops moving')]
    rows = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in vocab)
    left = f'''<table class="t"><colgroup><col style="width:46%"><col></colgroup><tr><th>Expression</th><th>Meaning</th></tr>{rows}</table>
<div style="height:4mm"></div>
{box('cul', 'Business culture · Punctuality and time', '<p>In some countries, a meeting at ten starts at ten – or at 9.55. In others, it starts when everyone has arrived, and ten minutes late is normal. For video calls, joining a minute early is polite almost everywhere. What does <i>on time</i> mean in your country? How late is too late – for a meeting, a call or a dinner?</p>')}'''
    right = f'''{ex(3, 'Underline the correct option in each sentence.', 'i', 4, hs='u5a3', body=abc(['The call was at 3 p.m. Now it\'s at 1 p.m. We\'ve (<b><u>brought&nbsp;it&nbsp;forward</u></b> / put&nbsp;it&nbsp;back).', 'The meeting was on Monday. Now it\'s on Thursday. They\'ve (called&nbsp;it&nbsp;off / put&nbsp;it&nbsp;back).', 'There\'s no meeting this week. They\'ve (brought&nbsp;it&nbsp;forward / called&nbsp;it&nbsp;off).', 'Can we (put&nbsp;back / bring&nbsp;forward) the call by an hour? I\'m stuck in&nbsp;traffic.', 'Marina has to leave at three. Can we (bring&nbsp;forward / put&nbsp;back) the meeting to&nbsp;two?'], 1, nums(5)))}
{ex(4, 'Complete the phone call using expressions from the vocabulary box.', 'i', 5, hs='u5a4', body=f'''<div class="dlg"><b>R</b><span>Nordhaven Shipping, good morning.</span><b>LEO</b><span>Hi, could you put me&nbsp;{gx('through')} to Tom Clarke, please?</span><b>R</b><span>Of course. Hold&nbsp;{gp(1)}, please. … I'm sorry, he's in a meeting. Can he call you&nbsp;{gp(2)}?</span><b>LEO</b><span>Yes, please. I'm free until 12. After that, I'm afraid I can't&nbsp;{gp(3)} him in.</span><b>R</b><span>Sorry, you're breaking&nbsp;{gp(4)}. Did you say 12?</span><b>LEO</b><span>Yes, 12 o'clock. Thanks!</span></div>''')}
{ex(5, 'Do you prefer to plan meetings and calls weeks ahead or at the last minute? Has anyone ever called off a meeting with you at the last minute? Tell your partner.', 'p', 5)}'''
    body = f'''<div class="kick">Vocabulary</div><h1>Calls and scheduling</h1>
<div class="cols"><div class="col" style="flex:0 0 48%">{left}</div><div class="col">{right}</div></div>'''
    return P(54, 'calls and scheduling', body)

def p55():
    left = f'''{ex(6, 'Read the sentences from Leo\'s calls. Then answer the questions.', 'ip', 6, hs='u5a6', body='<div class="doc" style="margin-top:2.4mm"><div class="db" style="line-height:1.7;font-size:12.4px">a) I\'m <b>flying</b> to Busan on Friday at 23.40.<br>b) We\'re <b>meeting</b> the candidates on Monday.<br>c) I\'m <b>going to ask</b> Marina for more budget.<br>d) The battery is at 2% – it\'s <b>going to die</b>!<br>e) Hang on, I\'<b>ll call</b> you back in five minutes.<br>f) I think the launch <b>will be</b> a big success.</div></div>' + abc(['Which sentences are about arrangements with a fixed time, often with other people? <b>a and b</b>', 'Which sentence is a plan that Leo made earlier?', 'Which sentence is a decision at the moment of speaking?', 'Which two sentences are predictions? Which one is based on what Leo can see now?'], 1, nums(4)))}
{ex(7, 'Complete the sentences with the correct future form of the verbs in brackets.', 'i', 6, hs='u5a7', body=abc(['A) The line is terrible.<br>B) OK, <span style="white-space:nowrap">' + fb("I'll call", 22) + '&nbsp;(call)</span> you on your mobile.',
    f'We&nbsp;{vb("have", 24)} a video call with the Seoul team at 8 a.m. tomorrow. It\'s in the calendar.', f'Look at the queue! We&nbsp;{vb("miss", 30)} the&nbsp;train.',
    f'A) I can\'t find the link.<br>B) Don\'t worry,&nbsp;{vb("send", 24)} it again.', f'We\'ve decided: we&nbsp;{vb("hire", 30)} two assistants next&nbsp;year.',
    f'Hana&nbsp;{vb("visit", 24)} the Busan office on Monday – her train ticket is booked.', f'I\'m sure Hana&nbsp;{vb("like", 22)} the&nbsp;candidates.'], 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')}
'''
    right = f'''{box('gr', 'Check the rules', '<p><i>Present Continuous</i> – arrangements: plans with a time, a place or other people.<br><i>I\'<i>m meeting</i> Tom at ten.</i></p><p><i>going to</i> – plans and intentions: you have already decided.<br><i>I\'<i>m going to</i> ask for more budget.</i><br>– predictions from what you see now: <i>It\'s <i>going to</i> rain.</i></p><p><i>will</i> – decisions at the moment of speaking, offers and promises.<br><i>I\'<i>ll</i> send it now. I\'<i>ll</i> call you back.</i><br>– predictions and opinions: <i>I think it <i>will</i> work.</i></p><hr><p class="sm">Offers with <i>Shall I</i> …? <i>Shall I send you the link?</i><br>Often with will: <i>I think / I\'m sure / probably / maybe</i></p>')}
{box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">Are you going come?</span><span class="ok">Are you going to come?</span><span class="x">Will you to join the call?</span><span class="ok">Will you join the call?</span><span class="x">I\'m going call him.</span><span class="ok">I\'m going to call him.</span><span class="x">Shall I sending the link?</span><span class="ok">Shall I send the link?</span></div>')}
{box('tip', 'Tip', '<p>When you speak, the short forms sound more natural: <i>I\'ll, we\'re, she\'s going to</i>. In a formal email, you can write <i>I will</i>.</p>')}
{ex(8, 'Find a time for a 30-minute call next week. Use your real diary.', 'p', 5, body=model('What are you doing on Tuesday afternoon? – I\'m meeting a client at two, but I\'ll be free after four.'))}'''
    body = f'''<div class="kick">Language focus · Grammar</div><h1>What are you doing on Friday?</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(55, 'arranging and changing appointments', body)

def p56():
    text = '''<div class="text"><div class="tk">Text 5.1 · From the Nordhaven Shipping newsletter</div>
<h3>Three time zones, one team</h3>
<p>Our customer team works from Rotterdam, Singapore and São Paulo. Here are five lessons we've learned – some of them the hard way.</p>
<p><span class="pl">A</span><b>Share the pain.</b> If the same people always join calls at 7 a.m. or 10 p.m., they get tired – and quiet. We change the meeting time every month, so everyone gets some early calls and some late ones.</p>
<p><span class="pl">B</span><b>Always write the time zone.</b> '3 p.m.' means nothing in a global team. Write '15.00 CET / 22.00 SGT' and send a calendar invite, so it appears in everyone's own time.</p>
<p><span class="pl">C</span><b>Not everything needs a call.</b> Updates and simple questions work well in writing or in a short recorded video. Save live calls for discussions and decisions.</p>
<p><span class="pl">D</span><b>Agree on camera rules.</b> Some people love video, others hate it. We keep cameras on for the first five minutes to say hello, then people can switch them off.</p>
<p><span class="pl">E</span><b>Check, then check again.</b> On a bad line, it's easy to hear 15 instead of 50. Repeat important numbers and dates, and send a short summary after every call.</p>
<p style="margin:0;color:#5d6b7e;font-size:11.4px">Emma Visser, Sales Manager</p></div>'''
    left = f'''{text}'''
    right = f'''{photo('u5-reading', 'Woman on a late-evening video call, world clocks on the wall', 'Photorealistic photo, Dutch woman in her late thirties with blond hair tied back, working late in a home office in the evening, on a video call on her laptop with colleagues, three wall clocks labelled with cities behind her, warm desk lamp, cosy and professional, 3:2', 'round', 'height:50mm;margin-bottom:4mm')}
{ex(9, 'Read the text. Which tip (A–E) helps in each situation?', 'i', 4, hs='u5a9', body='<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{"A" if i == 0 else ""}</span><span>{t}</span></div>' for i, t in enumerate(['A colleague in Singapore is always tired in your 9 a.m. meetings.', 'You only want to tell the team that the report is ready.', 'A customer thinks the price is €15, not €50.', 'Half the team arrives an hour late for a call.', 'A new colleague feels shy on camera.'])) + '</div>')}
{ex(10, 'True or false?', 'i', 4, hs='u5a10', body=lrows_ex(('The team has offices in three countries.', True), ['Nordhaven always has meetings at the same time.', 'Calls are best for discussions and decisions.', 'Cameras must be on for the whole meeting.']))}
{ex(11, 'Find words in the text that mean …', 'i', 3, hs='u5a11', body=abc(['the difficult or unpleasant part&nbsp;(A)&nbsp;<b>pain</b>', 'filmed and saved to watch later (C)', 'turn off (D)', 'a phone connection (E)'], 1, nums(4)))}'''
    body = f'''<div class="kick">Reading</div><h1>Three time zones, one team</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}
{box('tip', 'Over to you', '<p>Which tip is the most useful for you? Do you work or study with people in other time zones? What problems do you have?</p>', style='margin-top:4mm')}</div><div class="col">{right}</div></div>'''
    return P(56, 'working across time zones', body)

def p57():
    ul = table(['', 'Useful expressions'], [
        ['Answering', 'Verdeo Snacks, Leo speaking. · Good morning, how can I help you?'],
        ['Asking for someone', 'Could I speak to …, please? · Could you put me through to …?'],
        ['Taking a message', 'I\'m afraid she\'s not available. · Can I take a message? · Can I tell her who\'s calling?'],
        ['Leaving a message', 'Could you ask him to call me back? · My number is … · It\'s about …'],
        ['Technical problems', 'Sorry, you\'re breaking up. · I think you\'re on mute. · Your screen has frozen.'],
        ['Checking and clarifying', 'Sorry, did you say 15 or 50? · Could you spell that, please? · So that\'s …, right?'],
        ['Ending the call', 'Thanks for calling. · I\'ll get back to you by … · Speak soon.']], 't keycol', ['27%', '73%'])
    pad = f'''<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Message for Leo</b> · Verdeo reception</div><div class="db" style="line-height:2">
Caller: Emma&nbsp;{gx('Visser', 20)}<br>Company: Nordhaven Shipping<br>Phone: +31 10 555&nbsp;{gp(1, 18)}<br><span style="white-space:nowrap">The ship leaves on&nbsp;{gp(2, 14)}&nbsp;October</span><br>Containers at the port by:&nbsp;{gp(3, 18)}<br><span style="white-space:nowrap">Call back before:&nbsp;{gp(4, 12)}&nbsp;São Paulo time</span></div></div>'''
    left = f'''{ex(12, 'Emma calls Verdeo, but Leo isn\'t there. Listen and complete the message below.', 'i', 5, audio='5.2', hs='u5a12', body=pad)}
{box('str', 'Strategy · Asking for clarification', '<p>Never pretend to understand! On the phone it\'s normal to check. Repeat the important information: <i>So that\'s the 14th, right?</i> Ask for spelling: <i>Is that V for Victor?</i> And ask people to slow down: <i>Could you say that again a bit more slowly?</i></p>')}'''
    right = f'''{ex(13, 'Numbers, dates and spelling. Listen and circle what you hear.', 'i', 4, audio='5.3', hs='u5L13', body=abc(['13 / <span class="circ">30</span>', '50 / 15', 'the 3rd / the 23rd', 'BISSER / VISSER', '0162 / 0612', 'J / G'], 2, nums(6)))}
{ex(14, 'Write the letters in the box below in the correct group. Then listen and check.', 'i', 4, audio='5.3', hs='u5a14', body='<div class="wbox" style="letter-spacing:.14em"><s>A</s> B C E F G I J K M O Q R S T U W X Y</div>' + table(['/eɪ/ H', '/iː/ D P V', '/e/ L N Z', '/aɪ/', '/əʊ/', '/uː/', '/ɑː/'], [['<span class="exl">EX</span>&nbsp;<b>A</b>', '', '', '', '', '', ''], ['', '', '', '', '', '', '']], 't', None).replace('<th>', '<th style="text-transform:none;letter-spacing:0;text-align:center;padding:1.8mm .6mm;font:600 12px Inter;white-space:nowrap">').replace('<td>', '<td style="text-align:center;height:6mm;padding:1.4mm .6mm;font-size:11.4px">'))}
{ex(15, 'Role-play. Student A calls; Student B answers and takes a message. Then swap.', 'p', 6, body='<div class="cards"><div class="card"><b>A</b> You want to speak to Ms Okafor about an invoice. Give your name (spell it!), your number and a good time to call&nbsp;you&nbsp;back.</div><div class="card"><b>B</b> Ms Okafor is in a meeting. Take a message and check all the details.</div></div>')}'''
    body = f'''<div class="kick">Functional language · Pronunciation</div><h1>Sorry, could you repeat that?</h1>
{box('ul', 'Useful language · On the phone', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(57, 'checking and clarifying', body)

def p58():
    mail = '''<div class="doc"><div class="dh"><b>To</b> Hana Kim<br><b>Subject</b> Can we move Thursday's interviews?</div><div class="db">
<p><span class="hl6">Hi Hana,</span></p>
<p><span class="hl1">I'm really sorry, but I'm afraid I can't do the interviews on Thursday. Marina has moved the launch meeting to Thursday evening, and it's going to finish very late.</span></p>
<p><span class="hl2">Would Friday work for you instead? I could do 8.00–10.00 São Paulo time (20.00–22.00 in Seoul). Alternatively, we could meet the candidates in person in Busan on Monday the 13th.</span></p>
<p><span class="hl3">Could you let me know which option works better for you? I'll send a new invite as soon as you confirm.</span></p>
<p style="margin:0"><span class="hl4">Sorry again, and thanks for being so flexible!<br>Best, Leo</span></p></div></div>'''
    left = f'''{mail}
{ex(21, 'Match each colour in the email with what it contains.', 'i', 3, hs='u5a16', style='margin-top:3mm', body='<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{"c" if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n) in enumerate([('#dceefc', 'blue'), ('#d9f3ec', 'green'), ('#fdeacc', 'orange'), ('#ece4fb', 'purple')])) + '</div>' + abc(['suggesting new times', 'thanks and closing', 'apologising and giving a reason', 'asking for confirmation'], 2).replace('class="abc"', 'class="abc" data-x="1"', 1).replace('repeat(2,1fr)', '1fr;margin-top:2.6mm', 1))}
{ex(22, 'How does Leo make the time clear for Hana? Find two future forms in the email. Why does he use them?', 'p', 4)}'''
    right = f'''{box('ul', 'Useful phrases', '<p><b>Apologising</b> I\'m really sorry, but … · I\'m afraid I can\'t make …<br><b>Reason</b> Something urgent has come up. · I\'m going to be travelling.<br><b>New time</b> Would … work for you instead? · How about …? · I could do …<br><b>Confirming</b> Could you let me know …? · Please confirm …<br><b>Closing</b> Thanks for being so flexible. · Sorry for any inconvenience.</p>')}
{box('str', 'Strategy · Always add the time zone', '<p>Write times in both zones: <i>8.00 São Paulo / 20.00 Seoul</i>. Offer two options so the other person can choose quickly – and send a new calendar invite when they confirm.</p>')}
{ex(23, 'Choose a situation. Write an email <span style="white-space:nowrap">(70–100 words)</span> to move the call. Use the four parts of Leo\'s email.', 'i', 12, body='<div class="wbox" style="font-size:12px;line-height:1.6"><b>A</b> You have a call with a client in London on Thursday at 10.00 (their time), but you\'re flying that day.<br><b>B</b> You have a team call with a colleague in Mexico City tomorrow, but you\'re ill.</div><div class="lines"><div></div><div></div><div></div><div></div><div></div></div>')}'''
    body = f'''<div class="kick">Writing</div><h1>Can we move our call?</h1><div class="intro">Plans change. A clear, polite email helps you move a meeting without problems – and keep a good relationship.</div>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(59, 'changing appointments', body)

def p59():
    notes = f'''<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Hana's notes</b></div><div class="db" style="line-height:2">New day:&nbsp;{gx('Monday', 20)} the 13th<br>Place:&nbsp;{gp(1, 18)}, at the trade fair<br>Time:&nbsp;{gp(2, 14)} a.m.<br><span style="white-space:nowrap">Candidates: Ji-woo&nbsp;{gp(3, 10)} and Min-jun Lee</span><br><span style="white-space:nowrap">Leo's hotel: Haeundae&nbsp;{gp(4, 14)} Hotel</span></div></div>'''
    left = f'''{ex(16, 'Look at the photo. What problem is Leo having? What do you think he needs to ask Hana?', 'p', 3)}
{ex(17, 'Listen to the episode and number the events in the order you hear them (1&nbsp;=&nbsp;first, 6&nbsp;=&nbsp;last).', 'i', 4, audio='5.4', hs='u5a20', body='<div class="abc" style="grid-template-columns:1fr;gap:1.4mm;margin-top:2mm">' + ''.join(f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{n if i == 0 else ""}</span><span>{h}</span></div>' for i, (h, n) in enumerate([('Leo switches off his camera.', '2'), ("Leo's battery starts to die.", ''), ("Hana can't hear Leo well.", ''), ('Hana checks the time.', ''), ('Leo asks where Hana is staying.', ''), ('Leo apologises about Thursday.', '')])) + '</div>')}
{ex(18, 'Listen again and complete Hana\'s notes. Then do activity 19.', 'i', 5, audio='5.4', hs='u5a21', body=notes)}'''
    right = f'''{ex(19, 'Complete what they say. Then check your answers in the audioscript on page 160.', 'i', 4, hs='u5a22', body=abc(['Leo? You\'re <b>breaking</b> up. Can you hear me?', f'I\'m afraid I can\'t&nbsp;{bl(22)} Thursday.', f'Would Monday&nbsp;{bl(22)} for you&nbsp;instead?', f'Sorry, did you&nbsp;{bl(22)} nine or ten?', f'Could you&nbsp;{bl(22)} that, please?', f'I\'ll&nbsp;{bl(22)} you the details by email.'], 1, nums(6)))}
{ex(20, 'Discuss. Are job interviews better on video or in person? Explain why.', 'g', 5)}
{box('tip', 'Next in Connected', '<p>Episode 6: <i>Lost in Busan</i> – Leo arrives in Korea for the trade fair. What could possibly go wrong?</p>')}'''
    body = f'''<span class="conn"><span class="ci">{ICONS["link"]}</span>CONNECTED · Episode 5</span>
<h1 style="margin-top:3mm">Can we move the call?</h1>
<div class="intro">October. Leo is flying to Busan on Friday for a food trade fair. Before he goes, he needs to talk to Hana about the interviews for his new marketing assistant.</div>
{photo('u5-connected', 'Leo on a laptop video call, frustrated; Hana on screen', 'Photorealistic photo, Brazilian man in his early thirties with short dark hair and a teal shirt sitting at a desk with a packed suitcase next to him, leaning towards his laptop with a frustrated smile, the laptop screen shows a Korean woman in her thirties in a Seoul office with a frozen, pixelated image, evening light, 16:9', 'round', 'height:64mm;margin-bottom:4.4mm', pos='center 25%')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(58, 'Connected · Episode 5', body)

def p60():
    cards = '''<div class="cards" style="margin-top:2.4mm;font-size:11px;white-space:nowrap">
<div class="card" style="font-size:11.2px;padding:2.4mm 2.4mm"><b style="color:#1ea898">A · Leo</b><br><span class="meta" style="margin:0">São Paulo · UTC−3</span><br>Mon 7.00–10.00<br>Tue 7.00–8.30<br>Thu 14.00–16.00</div>
<div class="card" style="font-size:11.2px;padding:2.4mm 2.4mm"><b style="color:#2a6fd6">B · Tom</b><br><span class="meta" style="margin:0">Rotterdam · UTC+2</span><br>Mon 9.00–11.00<br>Tue 11.30–14.00<br>Thu 13.00–15.00</div>
<div class="card" style="font-size:11.2px;padding:2.4mm 2.4mm"><b style="color:#7a5bd0">C · Hana</b><br><span class="meta" style="margin:0">Seoul · UTC+9</span><br>Mon 21.00–23.00<br>Tue 18.30–20.30<br>Thu 22.00–24.00</div></div>'''
    left = f'''{ex(24, 'Work in groups of three. Choose a role. Look only at your own free times (in your local time).', 'g', 3, body=cards)}
{ex(25, 'Call your colleagues and find a slot for a 45-minute call next week. Ask, suggest and check the times.', 'g', 10, body=model('Are you free on Monday morning, my time? – I\'m afraid I\'m meeting a client then. How about&nbsp;…?'))}
{ex(26, 'Problem! Student C: you now have a meeting on Tuesday until 19.30 (Seoul time). Call the others and move the call.', 'g', 5)}'''
    right = f'''{ex(27, 'Write a short message for the team chat to confirm the call, with the time in all three cities. Then give each other feedback.', 'g', 7, body=table(['Criteria', '★', '★★', '★★★'], [['Clear phone language: answering, asking, ending', '', '', ''], ['Checked and clarified times and numbers', '', '', ''], ['Future forms used correctly', '', '', ''], ['Polite when moving the call', '', '', ''], ['Correct time in all three cities', '', '', '']], 't mt wr', ['55%', '15%', '15%', '15%']).replace('<th>★', '<th style="text-align:center;padding-left:0;padding-right:0;letter-spacing:0">★').replace('class="t mt wr"', 'class="t mt wr" style="table-layout:fixed"', 1))}
{box('tip', 'Useful tip', '<p>Work in one time zone first (for example UTC), then convert it for each city. Write it down and read it back: <i>So that\'s Tuesday, 7&nbsp;a.m. for me and 12&nbsp;noon for you, right?</i></p>')}'''
    body = f'''<div class="kick amber">Real-world task</div><h1>One call, three time zones</h1>
{photo('u5-task', 'Three colleagues in three cities on one video call', 'Photorealistic wide banner photo, split composition of three people in three different cities each on a video call with a laptop: a Brazilian man in a bright morning office, a Dutch man at midday in an office by a canal, a Korean woman in the evening with city lights behind her, 5:1 panoramic', 'round', 'height:34mm')}
<div class="scen"><b>Scenario</b> Your project team works in São Paulo, Rotterdam and Seoul. <b>Your mission:</b> find a time for a 45&#8209;minute video call next week, deal with a last-minute change and confirm the call in writing.</div>
<div class="steps"><div>1. Your diary<small>3 min</small></div><div>2. Call<small>10 min</small></div><div>3. Problem!<small>5 min</small></div><div>4. Confirm<small>7 min</small></div></div>
<div class="cols"><div class="col" style="flex:0 0 54%">{left}</div><div class="col">{right}</div></div>'''
    return P(60, 'real-world task', body)

def p61():
    nut = '''<div class="nut"><h4>Calls and scheduling</h4><p>set up a call · bring forward · put back · call off · fit someone in · a slot · get through · put someone through · hold on</p>
<h4>On the phone</h4><p>Could I speak to …? · Can I take a message? · Could you ask him to call me back? · Thanks for calling.</p>
<h4>Technical problems</h4><p>You're breaking up. · I think you're on mute. · Your screen has frozen.</p>
<h4>Checking and clarifying</h4><p>Sorry, did you say 15 or 50? · Could you spell that, please? · So that's …, right?</p>
<h4>Changing appointments</h4><p>I'm afraid I can't make … · Would … work for you instead? · Could you let me know …?</p></div>'''
    gr = box('gr', 'Future forms', table([], [['arrangement', 'I\'<b>m flying</b> to Busan on Friday.'], ['plan', 'I\'<b>m going to</b> ask for more budget.'], ['evidence', 'It\'s <b>going to</b> die – 2% battery!'], ['decision now', 'I\'<b>ll</b> call you back.'], ['prediction', 'I think it <b>will</b> be a success.']], 't keycol', ['33%', '67%']) + '<p class="sm" style="margin-top:2mm">offers: <i>I\'ll …</i> / <i>Shall I …?</i> · promises: <i>I\'ll …</i></p>')
    app = box('app', 'In the app', '<p>Interactive exercises for this unit: scheduling verbs, future forms, numbers and spelling, and Episode 5.</p>')
    cans = ['arrange, move and cancel calls and meetings.', 'deal with technical problems on a call.', 'check and clarify numbers, dates and spelling.', 'take and leave a phone message.', 'use future forms for plans, arrangements and decisions.', 'write a polite email to move an appointment.']
    rows = ''.join(f'<tr><td>{c}</td><td class="o"><span></span></td><td class="o"><span></span></td><td class="o"><span></span></td></tr>' for c in cans)
    body = f'''<div class="kick">In a nutshell</div><h1>Useful language and grammar</h1>
<div class="cols"><div class="col">{nut}</div><div class="col">{gr}{app}</div></div>
<div class="kick" style="color:#2a6fd6;margin:1mm 0 2mm">How well can you do these things now?</div>
<table class="t cando" data-ex="u5can"><tr><th>I can …</th><th style="text-align:center">Not yet</th><th style="text-align:center">With help</th><th style="text-align:center;width:24mm">Confidently</th></tr>{rows}</table>
<div class="refl"><div>The most useful thing I learned:<div class="lines"><div></div><div></div></div></div><div>Where I will use it this month:<div class="lines"><div></div><div></div></div></div></div>'''
    return P(61, 'in a nutshell', body)

PAGES = [(52, pg(p52), 'Opener'), (53, pg(p53), 'Opener'), (54, pg(p54), 'Vocabulary'), (55, pg(p55), 'Grammar'), (56, pg(p56), 'Reading'),
         (57, pg(p57), 'Functional language & pronunciation'), (58, pg(p59), 'Connected · Ep. 5'), (59, pg(p58), 'Writing'), (60, pg(p60), 'Real-world task'), (61, pg(p61), 'In a nutshell')]
