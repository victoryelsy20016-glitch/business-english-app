"""REDISEÑO (prueba, sin publicar; pp. 18-27) · copia de unit2.py con el aspecto de r1kit.py.
Unit 2 · Workplace Communication (pp. 18–27), rebuilt in HTML so the pages stay sharp at any zoom.
Photos: src/book/img/u2-*.jpg (cut from the original pages with crops13.py)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ukit import *
import r1kit
from r1kit import box, RUnit, SI
r1kit.SECOF.update({18: 'open', 19: 'open', 20: 'voc', 21: 'gra', 22: 'rea', 23: 'spk', 24: 'con', 25: 'wri', 26: 'tsk', 27: 'nut'})
UN = RUnit(2, 'Workplace Communication', 18)
SH = 'box-shadow:0 2mm 6mm rgba(0,0,0,.28)'
import re
EXL = '<span class="exl">EX</span>'
LOCAL_CSS = """<style>
.ex.au{margin-left:0}
.ex .q .ach{display:inline-flex;align-items:center;gap:.8mm;vertical-align:.2mm;margin-right:1.8mm;padding:.1mm 1.6mm .1mm 1mm;border-radius:1.2mm;background:#fdf1dc;color:#c0812a;font:800 9.4px/1.5 Montserrat}
.ex .q .ach svg{width:3.6mm;height:3.6mm;display:inline-block;margin:0}
.meta{margin-left:0}.sp{word-spacing:1.2mm}
.rk{display:inline-block;width:9mm;height:6mm;border:1px solid #6b7686;border-radius:1mm;vertical-align:middle;margin-right:1.6mm;background:#fff}.rk.s{width:7mm}
.rl{font-weight:700;margin-right:1.2mm}
.abc{display:grid;gap:.8mm 5mm;margin-top:2mm;font-size:12.9px;line-height:1.4}
li .abc{margin-top:.6mm;margin-bottom:1.4mm}
.abc>div{display:flex;gap:1.4mm}.abc .ol{flex:0 0 5mm;text-align:right}
.arow{display:flex;align-items:flex-start;gap:.8mm;margin-bottom:2.4mm}
.arow.u3{min-height:14.6mm}.arow.u{min-height:11.6mm;align-items:center;margin-bottom:0}.arow .no{flex:0 0 5.6mm;text-align:right}.arow .tx{flex:1;padding-right:3mm}
.lbox{flex:0 0 7mm;height:6mm;border:1.2px solid #6b7686;border-radius:1mm;background:#fff}
.lbox{display:inline-flex;align-items:center;justify-content:center;font:700 12px Montserrat;color:#16202e}.lbox.x{background:#e4f3ef}
.tf,.ab{flex:0 0 auto;display:flex;gap:1.4mm;align-items:center;font:700 10px Montserrat;color:#5d6b7e;padding-top:.5mm}
.tf i,.ab i{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;background:#fff}
.tf i{border-radius:.6mm}.ab i{border-radius:50%}
.nl{display:flex;gap:.8mm;margin-bottom:.6mm}.nl .no{flex:0 0 5.6mm;text-align:right}.nl>div{flex:1}
.wl{border-bottom:1px solid #c9d2dc;height:6.6mm}
.cb{display:inline-block;width:3.3mm;height:3.3mm;border:1.2px solid #6b7686;border-radius:.6mm;flex:0 0 3.3mm;margin-top:.8mm}
.chk{display:flex;align-items:flex-start;gap:2.2mm}
.dlg{margin-top:2.2mm;display:grid;grid-template-columns:5mm 1fr;column-gap:1.2mm;row-gap:1.3mm;line-height:1.5}
.wbox.k{color:#16202e;font-weight:600;background:#eef3fb}
.hg{display:flex;gap:1.6mm;margin-top:.8mm}.hg>span:first-child{flex:0 0 3mm}
.errs .x::before{content:"✗ ";display:inline-block;text-decoration:none}
.errs .ok::before{content:"✓ ";display:inline-block}
.blank.f{text-align:center;font-weight:700;color:#16202e;height:auto;line-height:1.2;vertical-align:baseline}
.wbox s{text-decoration:line-through;text-decoration-thickness:.35mm;color:#8a96a6}
table.t:not(.wr) td+td,table.t:not(.wr) th+th{border-left:1px solid #d5dde6}
table.t:not(.wr) th+th{border-left-color:rgba(255,255,255,.55)}
.exl{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal}
.model small{font:700 9.4px/1 Montserrat;letter-spacing:.18em;color:#7b8796;text-transform:uppercase;font-style:normal;margin-right:1.8mm}
.cols.bal .col{display:flex;flex-direction:column}.cols.bal .col>.box:last-child{margin-top:auto}
.wgrp{display:flex;border:1px solid #cfd6e0;border-radius:1mm;margin-top:1.4mm;overflow:hidden}
.wgrp .gl{flex:0 0 22mm;background:#f4f6f9;border-right:1px solid #cfd6e0;padding:1.4mm 2mm;font:700 11px/1.35 Montserrat}
.wgrp .gw{flex:1;padding:0 2mm}
.pg{display:flex;gap:2mm;margin-bottom:1.6mm}.pg b{flex:0 0 17mm}
.ckey{display:grid;grid-template-columns:repeat(3,1fr);gap:1.8mm 2mm;margin-top:2.6mm;font-size:11.4px}
.ckey div{display:grid;grid-template-columns:7mm 4mm auto;column-gap:1.8mm;align-items:center;justify-content:start}.ckey .rk{margin:0}.ckey .sw{display:inline-block;width:4mm;height:4mm;border-radius:.8mm;border:1px solid rgba(0,0,0,.08)}
.steps div{display:flex;flex-direction:column;font-size:13.4px}.steps small{margin-top:auto;padding-top:.8mm}
.card b{display:block;margin-bottom:.8mm}.card i{display:block;font-style:normal}
.opbig{right:15.5mm}
.l18 .ex.hassub>.abc,.l18 .ex.hassub>div:not(.q){margin-left:5.4mm}.l18 .abc .ol{text-align:left}
.cbx{display:inline-block;width:3.6mm;height:3.6mm;border:1.2px solid #6b7686;border-radius:.6mm;background:#fff;text-align:center;font:800 9.4px/3.4mm Inter;color:#16202e;margin-top:.7mm}
.ab i.on{background:#e4f3ef;position:relative}.ab i.on::after{content:"✓";position:absolute;left:.2mm;top:-1.3mm;font:800 10px Inter;color:#16202e}
.tf i.on{background:#e4f3ef;position:relative}.tf i.on::after{content:"✓";position:absolute;left:.3mm;top:-1.2mm;font:800 10px Inter;color:#16202e}
.optags{width:145mm}.optags span{white-space:nowrap}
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

def gb(w, mm): return f'<span style="white-space:nowrap">{w}&nbsp;{bl(mm)}</span>'
def bl(mm): return f'<span class="blank" style="width:{mm}mm"></span>'
def gl(t, mm=20):
    a, b = t.rsplit(' ', 1)
    return f'{a} <span style="white-space:nowrap">{b}&nbsp;{bl(mm)}</span>'
def abc(items, cols=1, labels=None):
    lab = labels or [f'{chr(97 + i)})' for i in range(len(items))]
    return f'<div class="abc" style="grid-template-columns:repeat({cols},1fr)">' + ''.join(f'<div><span class="ol">{l}</span><span>{t}</span></div>' for l, t in zip(lab, items)) + '</div>'
TF = '<span class="tf"><i></i>T <i></i>F</span>'
AB = '<span class="ab"><i></i>a <i></i>b</span>'
LB = '<span class="lbox"></span>'
def lrows(items, box=LB, cls=''):
    if cls:   # equal-height rows: number and text travel together, so the boxes sit at exact intervals
        return '<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(
            f'<div class="arow {cls}"><span class="tx" style="display:flex;gap:.8mm"><span style="flex:0 0 5.6mm;text-align:left">{i + 1}.</span><span>{t}</span></span>{box}</div>' for i, t in enumerate(items)) + '</div>'
    return '<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(f'<div class="arow"><span class="no">{i + 1}.</span><span class="tx">{t}</span>{box}</div>' for i, t in enumerate(items)) + '</div>'
def qi(q, opts):
    """Question with its options a) b) c) on one line (saves space and keeps the options together)."""
    return f'{q}<div style="padding-left:1mm">' + ' &nbsp; '.join(f'<span style="white-space:nowrap">{chr(97 + i)}) {o}</span>' for i, o in enumerate(opts)) + '</div>'
def nlines(items):
    return '<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(f'<div class="nl"><span class="no">{i + 1}.</span><div>{t}<div class="wl"></div></div></div>' for i, t in enumerate(items)) + '</div>'
def dlg2(lines, size='12.4px'):
    return f'<div class="dlg" style="font-size:{size}">' + ''.join(f'<b>{a}</b><span>{b}</span>' for a, b in lines) + '</div>'
def wgrp(label, n=2):
    return f'<div class="wgrp"><div class="gl">{label}</div><div class="gw">' + '<div class="wl"></div>' * n + '</div></div>'
def pg(fn):
    return lambda: LOCAL_CSS + nogap(fx(fn()))
def ch(n, a, b, k=None):
    """Choice (a / b) in a dialogue line: EX underlined in bold, the rest numbered."""
    if n == 0:
        a, b = [f'<b><u>{x}</u></b>' if j == k else x for j, x in enumerate((a, b))]
        lab = EXL
    else:
        lab = f'<span class="exl" style="letter-spacing:0">{n}</span>'
    return f'<span style="white-space:nowrap">{lab}&nbsp;({a}&nbsp;/&nbsp;{b})</span>'
def lrow(i, ans, t, w='5mm'):
    """Answer box first (EX filled in), then the text; the rest numbered from 1."""
    return f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 {w};text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{ans if i == 0 else ""}</span><span>{t}</span></div>'
def lbox_list(rows, gap='1.2mm'):
    return f'<div class="abc" style="grid-template-columns:1fr;gap:{gap};margin-top:2.2mm">' + ''.join(lrow(i, a, t) for i, (t, a) in enumerate(rows)) + '</div>'
def nums(n): return [EXL] + [f'{i}.' for i in range(1, n)]
from tfkit import CSS as TFCSS
def lrows_ex(first, items):
    """True / false rows with a worked example first (EX, T or F ticked); the rest numbered from 1."""
    t, ok = first
    tf_ex = '<span class="tf"><i class="on"></i>T <i></i>F</span>' if ok else '<span class="tf"><i></i>T <i class="on"></i>F</span>'
    rows = f'<div class="trow"><span class="tx"><span class="exl" style="padding-top:.6mm">EX</span><span>{t}</span></span>{tf_ex}</div>'
    rows += ''.join(f'<div class="trow"><span class="tx"><span>{i + 1}.</span><span>{x}</span></span><span class="tf"><i></i>T <i></i>F</span></div>' for i, x in enumerate(items))
    return TFCSS + '<div class="trows" style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + rows + '</div>'
CBX = '<span class="cbx" style="flex:0 0 3.6mm">{}</span>'


IC = {'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
      'chat': '<rect x="3" y="4" width="18" height="13" rx="2.5"/><path d="M8 21l3-4"/>',
      'phone': '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>'}

def icon(k, size='6mm'):
    return (f'<span style="flex:0 0 {size};height:{size};border-radius:1.4mm;background:#13223a;display:inline-flex;align-items:center;justify-content:center">'
            f'<svg viewBox="0 0 24 24" style="width:64%;height:64%" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg></span>')

FOTO = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'foto')
def hero(name, y=0):
    return f'<div class="hero"><img src="file://{FOTO}/{name}.jpg" style="top:{y}mm"><i></i></div>'
def mcard(tag, x, y, h, head, body):
    """Message card (A-D) over the lower edge of the city photo; same look as the person cards of Unit 1."""
    return (f'<div class="pcard mc" style="left:{x}mm;top:{y}mm;height:{h}mm"><div class="mh">{head}</div><div class="mb">{body}</div><span class="tg">{tag}</span></div>')
MC = """<style>.hero{height:126mm!important}.pcard.mc,.pcard.vm{border:1px solid #c3cedc;box-shadow:none;border-radius:2mm}.pcard.mc{display:block}.mc .mh{background:#eef3fa;border-bottom:1px solid #d5dde7;border-radius:1.4mm 1.4mm 0 0;padding:1.7mm 3.4mm 1.5mm 6.6mm;font-size:10.8px;line-height:1.45;color:#5d6b7e}
.mc .mh b{color:#16202e}.mc .mb{padding:1.7mm 3.4mm;font-size:11.6px;line-height:1.43}.mc .rp{background:#e8f0fa;border-radius:1.4mm;padding:.9mm 2.4mm;margin:1mm 0 1mm 5mm}.mc small{color:#7b8796;font-size:10px}
.mc .bub{display:inline-block;background:#e8f0fa;border-radius:2.4mm 2.4mm 2.4mm .4mm;padding:1.8mm 3mm}</style>"""

def p18():
    fr = lambda a, b, c: f'<b>From:</b> {a} &nbsp; <b>To:</b> {b}<br><b>Subject:</b> {c}'
    body = f"""{MC}{hero('u2-paulista', -10)}
<div class="opu">UNIT</div><div class="opn">2</div><div class="opv"></div>
<div class="opk2">Workplace Communication</div>
<div class="opt2" style="font-size:53px;top:23.6mm">Can you send me that?</div>
{mcard('A', 15, 132.5, 45.5, fr('Leo Martins', 'Hana Kim', 'Recruiting in Seoul – quick question'), 'Hi Hana,<br>Great to meet you at the summit! Could you tell me how long it usually takes to hire a marketing assistant in&nbsp;Seoul?<br>Thanks,<br>Leo')}
{mcard('B', 108, 132.5, 45.5, '<b># launch-asia</b><br>Verdeo Snacks', '<b>Ana</b> <small>09:14</small><br>Has anyone got the new price list?<div class="rp"><b>Leo</b> <small>09:16</small><br>I&#39;ll share it after lunch.</div><b>Ana</b> <small>09:17</small><br>Thanks! Could you also add the Korean version?')}
{mcard('C', 15, 182.5, 39, fr('Emma Visser', 'Leo Martins', 'Quote for Busan – please call'), 'Dear Mr Martins,<br>I tried to call you this morning. Could you please call me back when you have a moment?<br>Kind regards,<br>Emma Visser')}
{mcard('D', 108, 182.5, 25.5, '<b>Text message</b> · Pedro', '<span class="bub">hey! reminder – team meeting tmrw 10am, room&nbsp;3. bring the sales figures!</span>')}
<div class="lower l18" style="top:226mm">
{ex(1, 'Look at messages A–D. Which are formal? Which are informal? How do you know?', 'p', 4, sub='a')}
{ex(1, 'What does each message ask for? Match.', 'i', 3, sub='b', hs='u2a1b', body=abc(['information about recruitment', 'a call back', 'a document', 'a reminder about a meeting'], 2, ['1.', '3.', '2.', '4.'])
    + '<div style="font-size:12.8px;margin-top:2.4mm">' + ' &nbsp; &nbsp; '.join(f'<span class="rl">{c}</span><span class="rk s"></span>' for c in 'ABCD') + '</div>')}
{ex(1, 'Which channel would you use to …', 'p', 3, sub='c', body=abc(['ask a quick question?', 'send a contract?', 'apologise to a client?'], 3, ['1.', '2.', '3.']))}
</div>"""
    return UN.P(18, '', body, dark=True)

def p19():
    wave = ''.join(f'<span style="display:inline-block;width:.55mm;height:{h}mm;background:#1f86c9;margin-right:.45mm;vertical-align:middle;border-radius:.3mm"></span>'
                   for h in [2, 3.5, 2.5, 4, 3, 4.5, 2, 3, 4, 2.5, 3.5, 4.5, 3, 2, 4, 3, 2.5, 4, 3.5, 2, 3, 4.5, 2.5, 3, 4, 2, 3.5, 3, 4, 2.5, 2, 3.5, 4, 3, 2.5, 4.5, 3, 2, 3.5, 2.5, 4, 3, 2, 3.5, 2.5, 3])
    body = f"""{MC}{hero('u2-oficina', -24)}
<div class="goals"><div class="gk">In this unit</div><ul>
<li><i style="background:#2b4c7e"></i>choosing the right channel</li><li><i style="background:#dd6a2a"></i>making polite requests</li>
<li><i style="background:#1e5cab"></i>asking for information</li><li><i style="background:#1f86c9"></i>writing a clear email</li>
<li><i style="background:#8fb0de"></i>leaving and answering voicemails</li></ul></div>
<div class="pcard vm" style="left:15mm;top:135mm;width:92mm;height:23mm;padding:2.6mm 4mm;gap:3.6mm;align-items:center">
 <div style="flex:0 0 12mm;height:12mm;border-radius:50%;background:#14233b;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:5.4mm;height:5.4mm"><path d="M8 5v14l11-7z" fill="#fff"/></svg></div>
 <div style="min-width:0"><div style="font:700 13px Inter">New voicemail · Tom Clarke</div><div style="font-size:10.8px;color:#5d6b7e">Nordhaven Shipping · 0:42 · Tuesday 10:42</div><div style="white-space:nowrap;overflow:hidden;margin-top:1mm">{wave}</div></div></div>
<div class="sticky" style="left:130mm;top:132.5mm;width:63mm;font-size:14.4px;transform:rotate(1.6deg);z-index:2">Video call with Hana<br><b>Fri</b> · 8 a.m. São Paulo<br>= 8 p.m. Seoul!<br>→ send job description first</div>
<div class="lower" style="top:178mm">
{lex(ex(2, "Listen to Tom's voicemail. Complete the notes.", 'i', 5, sub='a', audio='2.1', body=table(['Message for Leo', ''], [
    ['Caller', 'Tom Clarke, Nordhaven Shipping'], ['About', ''], ['Tom needs to know', ''], ['Deadline', ''], ['Phone number', '+31 10 555 0147']], 't mt wr', ['36%', '64%'])), 'u2L2a')}
{ex(2, 'How do you communicate at work or at university? Put the channels in order (1&nbsp;=&nbsp;most used, 5&nbsp;=&nbsp;least used). Compare with a partner.', 'ip', 4, sub='b',
    body='<div style="font-size:12.8px;margin-top:2.4mm">' + ' &nbsp; &nbsp; '.join(f'<span class=rk></span>{c}' for c in ['email', 'chat', 'phone', 'video call', 'face to face']) + '</div>')}
</div>"""
    return UN.P(19, '', body, dark=True)

def p20():
    rows = [('send a reminder', "I'll send everyone a reminder the day before."), ('reply to all', "Please don't reply to all – just to me."), ('attach a file', "I've attached the price list as a PDF."),
            ('copy someone in (cc)', 'Could you copy Emma in on the email?'), ('forward a message', "I'll forward you Tom's message."), ('set a deadline', "Let's set a deadline of 15 May."),
            ('get back to someone', 'Can I get back to you on that tomorrow?'), ('keep someone in the loop', 'Please keep me in the loop about the launch.'), ('touch base', "Let's touch base again next Friday."),
            ('schedule a call', 'Could we schedule a call for Monday?'), ('flag an issue', "I'd like to flag an issue with the delivery date."), ('chase someone up (informal)', 'I need to chase up the designer – no logo yet!')]
    tr = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
    left = [ex(3, 'Complete the messages with the correct form of expressions from the table above.', 'i', 5, hs='u2a3', body=ol([
                f"Hi Ana, {gb(chr(73) + chr(39) + 've', 22)} the new price list. Let me know if anything is missing.", f"Sorry for the delay – {gb(chr(73) + chr(39) + 'll', 24)} to you by Thursday.",
                f"Could you {bl(20)} me in the loop? I'd like to know how the launch is going.", f"Emma hasn't sent the quote yet. {gb(chr(73) + chr(39) + 'll', 20)} her {bl(11)} this afternoon.",
                f"The meeting is on Monday. {gb(chr(73) + chr(39) + 'll', 38)} on Sunday evening so nobody forgets."])),
            ex(4, 'Which expressions are about … <b>a)</b> emails? <b>b)</b> meetings and calls? <b>c)</b> both? Make three lists.', 'p', 4, body=wgrp('a) emails') + wgrp('b) meetings and calls') + wgrp('c) both'))]
    right = [ex(5, 'Ask and answer with a partner.', 'p', 5, body=ol(['How many emails and chat messages do you get on a normal day?', 'Do you often reply to all? When is it a good idea?',
                                                                  'Who do you copy in on your emails? And why?', 'Do you prefer to call or write when there is a problem?'])),
             box('str', 'Strategy · Neutral or informal?', '<p>Some expressions are fine with colleagues but too informal for clients. <i>Chase someone up</i> (informal) → <i>follow up with someone</i> (neutral). Mark informal expressions in your notebook with (inf).</p>'),
             box('cul', 'Business culture · Response times', '<p>In some companies, people expect an answer to an email within a few hours; in others, two days is normal. What is a polite response time in your workplace – for emails, for chat messages and for voicemails?</p>')]
    body = f'''<style>table.t.vt td{{padding:.5mm 2mm}}table.t.vt th{{padding:1.2mm 2mm}}.p-voc .ex{{margin-bottom:3.4mm}}.p-voc .bx.cul{{padding:3mm 3.6mm 2.4mm!important;font-size:11.8px!important}}.p-voc .wl{{height:5.7mm}}.p-voc .ex:last-child{{margin-bottom:0}}.p-voc .fly{{margin-bottom:3mm!important}}</style>
<div class="kick">Vocabulary</div><h1>Emails, chats and calls</h1>
<div class="intro">Twelve everyday expressions for working with colleagues, clients and partners.</div>
<table class="t vt" style="margin-bottom:3.2mm"><colgroup><col style="width:36%"><col></colgroup><tr><th>Expression</th><th>Example</th></tr>{tr}</table>
<div class="cols bal"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(20, 'choosing the right words', body)

def p21():
    left = [ex(6, 'Compare the direct and the polite versions. Then answer the questions with a partner.', 'ip', 6, hs='u2a6', body=table(['Direct', 'More polite'], [
                ['What time is the meeting?', '<b>Could you tell me</b> what time the meeting <b>is</b>?'], ['Is the report ready?', '<b>Do you know if</b> the report <b>is</b> ready?'],
                ['Where does Emma work?', '<b>Do you know</b> where Emma <b>works</b>?'], ['Send me the file.', '<b>Could you</b> please send&nbsp;me&nbsp;the&nbsp;file?'],
                ['Wait a moment.', '<b>Would you mind</b> wait<b>ing</b> a moment, please?'], ['Help me with the slides.', '<b>I was wondering if you could</b> help me with the slides.']], 't mt vt', ['40%', '60%'])
                + ol(['What happens to the word order in the polite questions?', 'Where is <i>does</i> in the direct question? What happens to it in the polite version?', 'When do we use <i>if</i>?', 'Which form comes after <i>Would you mind …</i>?'], 'li tight')),
            ex(7, 'Make the questions and requests more polite. Use the words in brackets. Add <i>please</i> where it fits.', 'i', 6, hs='u2a7', body=nlines([
                'Where is the meeting room? (Could you tell me …)', 'Has Tom sent the quote? (Do you know if …)', 'When does the delivery arrive? (Do you know …)',
                'Call me back. (Could you …)', 'Check the figures. (Would you mind …)', 'Can you help me? (I was wondering if …)']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')]
    right = [box('gr', 'Check the rules', '<p><b>Indirect questions</b><br>After <i>Could you tell me … / Do you know …</i>, use statement word order (subject + verb). No <i>do / does / did</i>.<br><i>Could you tell me where the office <b>is</b>?<br>Do you know when the train <b>leaves</b>?</i></p>'
                 '<p>For yes/no questions, use <b>if</b> or <b>whether</b>.<br><i>Do you know <b>if</b> Hana is free?</i></p><hr>'
                 '<p><b>Polite requests</b> – from less to more polite:<br>Can you …? → Could you …? → Would you mind + <b>-ing</b>? → I was wondering if you could …</p>'),
             box('tip', "Answering 'Would you mind …?'", "<p><i>Would you mind sending me the file?</i></p><div class=\"hg\"><span>✓</span><span><b>No, not at all. / Of course not.</b> = Yes, I'll do it!</span></div><div class=\"hg\"><span>✗</span><span><i>Yes, I mind.</i> = No (very direct)</span></div>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">Could you tell me where is the office?</span><span class="ok">… where the office is?</span>'
                 '<span class="x">Do you know when does it start?</span><span class="ok">… when it starts?</span><span class="x">Would you mind to send it?</span><span class="ok">… mind sending it?</span>'
                 '<span class="x">Do you know is she free?</span><span class="ok">… if she is free?</span></div>'),
             '<div style="height:2mm"></div>',
             ex(8, "Write three polite questions about your partner's workplace or university. Ask and answer.", 'p', 4, body='<div class="model"><small>EX</small>Could you tell me how many people work in your team?</div><div class="lines"><div></div><div></div><div></div></div>')]
    return '<style>table.t.vt td{padding:1.05mm 2mm}.p-gra .wl{height:6.1mm}.p-gra .bx{margin-bottom:3.6mm!important}.p-gra .bx.gr{padding:3.4mm 4.4mm 3mm}.p-gra .col:last-child .lines>div{height:6.4mm!important}</style>' + UN.two(21, 'asking for information', 'Language focus · Grammar', 'Asking politely', left, right)

def p22():
    text = UN.reading_text('Text 2.1 · From a business blog', 'Email, chat or call? Choosing the right channel', [
        'The average office worker sends and receives more than a hundred messages a day. Yet many communication problems at work have nothing to do with grammar or vocabulary. They happen because the message travels through the wrong channel.',
        '<b>Email</b> is still the best choice for anything that needs a record: decisions, prices, deadlines and agreements. It also works well for people in other time zones, who can reply when their working day starts. But email is slow for solving problems. If a thread has more than five replies and nobody agrees, it is time to make a call.',
        "<b>Chat tools</b> are perfect for quick questions and short updates: 'Is the meeting still at three?' They create a friendly team atmosphere. However, important information gets lost in long chat histories, and people often feel they must reply immediately – even at 9 p.m.",
        '<b>Phone and video calls</b> are best for sensitive topics, complex questions and anything that might cause a misunderstanding. Tone of voice carries information that text cannot. A two-minute call can save twenty emails. Just remember to follow up with a short email that summarises what you agreed.',
        '<b>Face-to-face conversations</b> remain the most powerful channel for building trust, giving difficult feedback and celebrating success.',
        "So before you press 'send', ask yourself three questions: How urgent is it? How complex is it? Do I need a written record? The answers will usually tell you which channel to choose."], letters=False)
    parts = text.split('<p>')
    text = parts[0] + ''.join(f'<p><span class="pl">{n}</span>{p}' for n, p in enumerate(parts[1:], 1))
    left = [text.replace('<div class="text">', '<div class="text" style="font-size:12.2px;line-height:1.56;margin-bottom:4mm">')]
    cul = box('cul', 'Business culture · Direct or indirect?', "<p>In some cultures, people say exactly what they mean: <i>'Send me the report by Friday.'</i> In others, requests are softer: <i>'I was wondering if the report might be ready by Friday?'</i> Both are polite – in their own culture. Which style is more common in your country? How could this cause problems in an international team?</p>")
    right = [ex(9, 'Which paragraph (1–6) …? Write the number.', 'i', 4, hs='u2a9', body=lbox_list([
                ('… lists three questions to ask yourself?', '6'), ('… compares one call with a lot of emails?', ''), ('… mentions messages late in the evening?', ''),
                ('… gives the number of messages per day?', ''), ('… says when to stop writing emails?', ''), ('… mentions celebrating success?', '')], '1mm')),
             ex(10, 'True or false?', 'i', 5, hs='u2a10', body=lrows_ex(('Most communication problems are caused by grammar mistakes.', False), ['Email is good for people in other time zones.',
                 'Chat messages are easy to find later.', 'The writer thinks difficult feedback should be given by email.', 'After a call, it is a good idea to send a summary.'])),
             ex(11, 'Find words in the text that mean …', 'i', 3, hs='u2a11', body=abc(['a series of emails on one topic (paragraph&nbsp;2) → <b>thread</b>'] + [gl(t, 17) for t in [
                 'at once, without waiting (paragraph&nbsp;3)', 'when people understand something wrongly (paragraph&nbsp;4)', 'a written document you can check later (paragraph&nbsp;6)']],
                 labels=[EXL, '1.', '2.', '3.'])),
             ]
    h = UN.two(22, 'choosing the right channel', 'Reading', 'The right channel', left, right, top='<style>.trows{grid-auto-rows:minmax(8.6mm,auto)!important;row-gap:.7mm}.p-rea .ex{margin-bottom:2.4mm}.p-rea .trows{font-size:12.3px!important;line-height:1.36!important}.p-rea .trow .tx{padding-right:1mm!important}.p-rea .tf{gap:1mm}.p-rea .abc{font-size:12.3px;line-height:1.36}</style>', lw='52.6%')
    return h.replace('<div class="ft">', '<div class="culf">' + cul + '</div><div class="ft">', 1)

def p23():
    ul = table(['', 'Neutral', 'More polite'], [
        ['Making a request', 'Can you …? · Could you …?', 'Would you mind + -ing …? · I was wondering if you could …'], ['Saying yes', 'Sure. · No problem. · Of course.', "Not at all. · I'd be happy to."],
        ['Saying no politely', "Sorry, I can't today.", "I'm afraid I won't be able to … · Unfortunately, …"], ['Asking for time', 'Can I get back to you on that?', 'Would it be possible to send it on Monday?'],
        ['Following up', 'Just checking: did you get my email?', "I'm writing to follow up on …"]], 't keycol vt', ['24%', '34%', '42%'])
    dl = dlg2([('L', f"Verdeo Snacks, Leo Martins {ch(0, 'speaking', 'talking', 0)}."), ('E', 'Hello, Mr Martins. This is Emma Visser from Nordhaven Shipping. Tom Clarke gave me your number.'),
               ('L', 'Oh, hello. Please, call me Leo.'), ('E', f"Thank you, Leo. I was wondering {ch(1, 'if you could', 'could you')} help me. We're preparing a quote for your shipment to&nbsp;Busan."),
               ('L', 'Of course. What do you need to know?'), ('E', f"Could you tell me how many containers {ch(2, 'do you need', 'you need')}?"), ('L', 'Two for the first order.'),
               ('E', f"Great. And do you know when {ch(3, 'the goods will be', 'will the goods be')} ready?"), ('L', f"{ch(4, 'I fear', "I'm afraid")} I'm not sure yet. Can I {ch(5, 'come back', 'get back')} to you on&nbsp;that?"),
               ('E', f"{ch(6, 'No problem', 'No worry')}. Would you mind {ch(7, 'sending', 'to send')} me an email when you&nbsp;know?"), ('L', f"{ch(8, 'Yes, I mind', 'Not at all')}. I'll do it by Friday."), ('E', 'Perfect. Thanks, Leo.')], '12.2px')
    left = [ex(12, 'Emma Visser from Nordhaven Shipping calls Leo. Underline the correct expression in each line. Then listen and check.', 'ip', 6, audio='2.2', hs='u2a12',
               body=dl)]
    right = [lex(ex(13, 'Polite intonation. Listen to each request twice. Which version sounds friendly – <b>a</b> or <b>b</b>?', 'i', 4, audio='2.3', body='<div style="margin-top:2mm;font-size:12.9px;line-height:1.4">' + ''.join(f'<div class="arow"><span class="no{" exl" if i == 0 else ""}">{"EX" if i == 0 else f"{i}."}</span><span class="tx">{t}</span>{AB.replace("<i></i>b", "<i class=\"on\"></i>b") if i == 0 else AB}</div>' for i, t in enumerate(['Could you send me the file?', 'Would you mind waiting a moment?', 'Sorry, could you repeat that?', 'Thanks so much!'])) + '</div>'
                 + '<p style="font-size:11.2px;color:#5d6b7e">A friendly voice goes up and down more. A flat voice can sound bored or even rude – even when the words are polite.</p>'), 'u2L13'),
             ex(14, 'Listen again and repeat the friendly versions.', 'p', 3, audio='2.3b'),
             ex(15, 'Role-play. Student A makes a request; Student B says yes, says no politely or asks for more time. Then swap.', 'p', 6,
                body='<div class="cards"><div class="card"><b>Student A</b>You need:<i>• the sales figures by tomorrow</i><i>• a lift to the airport</i><i>• a colleague to join a call at 7&nbsp;a.m.</i></div><div class="card"><b>Student B</b>You are very busy this week, but you want to help if you can. Be polite!</div></div>')]
    body = f'''<style>table.t.vt td{{padding:1mm 2mm;font-size:11.2px}}table.t.vt th{{padding:1.4mm 2mm}}</style>
<div class="kick">Functional language · Pronunciation</div><h1>Making and answering requests</h1>
{box('ul', 'Useful language', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col" style="flex:0 0 53.5%">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(23, 'making polite requests', body)

def p24():
    def tile(slot, label, extra=''):
        return (f'<div style="flex:1;position:relative;border-radius:2mm;overflow:hidden;height:36.5mm">{photo(slot, label, "", style="width:100%;height:100%")}'
                f'<div style="position:absolute;left:2mm;bottom:2mm;background:rgba(19,34,58,.82);color:#fff;font:700 10.4px Montserrat;padding:.8mm 2.2mm;border-radius:1mm">{label}</div>{extra}</div>')
    mute = ('<div style="position:absolute;right:2.4mm;top:2.4mm;width:7mm;height:7mm;border-radius:50%;background:#d9443a;display:flex;align-items:center;justify-content:center">'
            '<svg viewBox="0 0 24 24" style="width:4.2mm;height:4.2mm" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M3 3l18 18"/></svg></div>')
    join = '<div style="position:absolute;right:2mm;bottom:2mm;background:#e8a038;color:#13223a;font:700 10.4px Montserrat;padding:1mm 2.6mm;border-radius:3mm">Tom wants to join</div>'
    screen = (f'<div style="background:#13223a;border-radius:2mm;padding:2mm;display:flex;gap:2mm;margin-bottom:4.6mm">'
              f'{tile("u2-call-leo", "Leo · São Paulo · 8:02 a.m.", mute)}{tile("u2-call-hana", "Hana · Seoul · 8:02 p.m.", join)}</div>')
    left = [ex(16, 'Look at the screen. How do you think Leo feels? What will they talk about?', 'p', 3),
            ex(17, 'Listen to the episode and tick (✓) the true sentences.', 'i', 4, audio='2.4', hs='u2a20', body='<div class="abc" style="grid-template-columns:1fr;margin-top:1.6mm">' + ''.join(
                f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm">{CBX.format("✓" if n == EXL else "")}<span>{t}</span></span></div>' for n, t in zip(nums(6), [
                'It is evening in Seoul.', "Hana hasn't read Leo's email yet.", "Verdeo's launch is in September.", 'Hana wants a long, detailed job description.',
                'Tom apologises for interrupting.', 'Tom has a question for Leo too.'])) + '</div>'),
            ex(18, 'Listen again. The summary below has five mistakes. Find them and correct them. Then do activity 19.', 'i', 5, audio='2.4b', hs='u2L21',
               body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Summary</b> · Episode 2</div><div class="db" style="line-height:1.6;font-size:12.4px">Hana asks Leo to send a job description, and Leo says he can send it on {EXL}&nbsp;<s>Friday</s>&nbsp;<b>Wednesday</b>. The new marketing assistant will probably work two days a week in the office. The recruitment process usually lasts about four weeks. Then Tom joins the call: he would like Hana to send him a report. Leo promises to email Tom the prices tomorrow. At the end, Hana tells Leo to check his camera next&nbsp;time.</div></div>')]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 157.', 'i', 4, hs='u2a22', body=abc(['Thanks for <b>staying</b> late, Hana.', f"You'd&nbsp;{bl(16)} a marketing assistant, right?",
                f'Could you tell me how long the process usually&nbsp;{bl(16)}?', f'Would Wednesday&nbsp;{bl(12)} OK?', f'Can I get&nbsp;{bl(14)} to you on that?', f"Let's touch&nbsp;{bl(14)} again next Friday?"], 1, nums(6))),
             ex(20, "Discuss. What are the 'rules' for video calls in your company or country? Camera on or off? Who speaks first? Is it OK to eat?", 'g', 5),
             box('tip', 'Next in Connected', "<p>Episode 3: <i>Welcome to Verdeo</i> – Hana visits Verdeo's office in São Paulo.</p>")]
    body = f'''<div class="kick">Connected · Episode 2</div><h1>You're on mute!</h1>
<div class="intro">Three weeks after the summit. Leo and Hana have their first video call – 8 a.m. in São Paulo, 8 p.m. in Seoul.</div>
{screen}
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(24, 'Connected · Episode 2', body)

def p25():
    def para(i, n, t):
        lab = f'<span class="exl" style="flex:0 0 5mm;text-align:right">EX</span>' if i == 0 else '<span style="flex:0 0 5mm"></span>'
        return f'<div style="display:flex;gap:2mm;align-items:flex-start">{lab}<span class="lbox{" x" if i == 0 else ""}" style="margin-top:.4mm">{n if i == 0 else ""}</span><span>{t}</span></div>'
    paras = [('As we discussed, we would like to hire a marketing assistant for our Seoul office before the launch in September. Could you send me three or four candidate profiles by 15 May?', 2),
             ('If you need any more information, please let me know.', None),
             ('Thank you for your call yesterday. It was very helpful to hear how recruitment works in Seoul.', None),
             ('Ideally, candidates should speak Korean and English and have some experience in food or retail marketing. I would also be grateful if you could let me know your fees for this kind of search.', None)]
    m = mail('<b>From:</b> Leo Martins &nbsp; <b>To:</b> Hana Kim', ['<b>Subject:</b> Marketing assistant – candidate profiles by 15&nbsp;May?', 'Dear Hana,']
             + [para(i, n, t) for i, (t, n) in enumerate(paras)] + ['Best regards,<br>Leo Martins<br>Marketing Manager · Verdeo Snacks · São Paulo'])
    left = [m, '<div style="height:4mm"></div>',
            ex(21, "The paragraphs of Leo's email above are in the wrong order. Number them 1–4.", 'i', 3, hs='u2a16'),
            ex(22, 'Rewrite this chat message as a polite email to a client.', 'ip', 5, body='<div class="wbox" style="font-size:12.4px;color:#16202e;background:#fff;border:1.2px solid #dde3ea">hey, need the signed contract asap. send by fri?? thx</div><div class="lines"><div></div><div></div><div></div></div>')]
    right = [box('ul', 'Useful phrases', '<div class="pg"><b>Asking</b><span>Could you …? · I would be grateful if you could … · Would it be possible to …?</span></div>'
                 '<div class="pg"><b>Timing</b><span>by Friday · before the end of the month · at your earliest convenience</span></div>'
                 '<div class="pg"><b>Opening</b><span>Thank you for … · Following our call, … · As we discussed, …</span></div>'
                 '<div class="pg"><b>Closing</b><span>If you need any more information, please let me know. · I look forward to hearing from you.</span></div>'),
             box('str', 'Strategy · Write a subject line that works', '<p>Put the topic and the action in the subject line: <i>Q3 report – comments by Monday?</i> is better than <i>Report</i>.</p>'),
             ex(23, "Write a request email (80–120 words) to a supplier, a colleague or a university office. Use Leo's email as a model.", 'i', 12, body='<div class="lines">' + '<div></div>' * 11 + '</div>')]
    return UN.two(25, 'writing a clear email', 'Writing', 'A clear request email', left, right,
                  intro='A good request email is short, polite and easy to answer. The reader knows what you need and by when.')

def p26():
    msgs = [('mail', '1 · Email · Ms Rahman, client', "We still haven't received the invoice for March. Could you send it today, please?"),
            ('chat', '2 · Chat · Pedro, colleague', "Lunch on Friday for Ana's birthday – are you&nbsp;in?"),
            ('phone', '3 · Voicemail · Kraft Packaging, supplier', 'Your box delivery has been delayed by two weeks. Please call us back.'),
            ('mail', '4 · Email · your manager', "Could you prepare three slides on Q2 sales for Thursday's meeting?"),
            ('chat', '5 · Chat · Lina, new colleague', 'Hi! Do you know where I can find the holiday request form?')]
    def reply(n):
        return wgrp(f'Reply to message&nbsp;{n}', 3)
    inbox = ''.join(f'<div style="display:flex;gap:2.6mm;border:1.2px solid #dde3ea;border-radius:2mm;padding:1.6mm 2.6mm;margin-bottom:2mm;font-size:11.6px;line-height:1.45">{icon(k)}'
                    f'<div><div style="font:700 11.6px Montserrat">{h}</div>{t}</div></div>' for k, h, t in msgs)
    st = ''.join(f'<div>{i + 1}. {a}<small>{b}</small></div>' for i, (a, b) in enumerate([('Prioritise', '5 min'), ('Choose the channel', '3 min'), ('Respond', '15 min'), ('Compare', '5 min')]))
    right = [ex(24, 'Prioritise the messages. Complete the table below.', 'i', 8, body=table(['No.', 'Urgent? (✓)', 'Channel', 'My action'], [[EXL, '✓', 'email', 'send the invoice today']] + [[str(i), '', '', ''] for i in range(1, 5)], 't mt wr', ['11%', '19%', '22%', '48%']).replace('<tr><td>' + EXL + '</td>', '<tr class="exr"><td>' + EXL + '</td>', 1)),
             ex(25, 'Write replies to messages 1 and 5. Use polite requests and indirect questions.', 'i', 10),
             ex(26, 'Role-play. Student A: call Kraft Packaging about message 3. Nobody answers, so leave a voicemail: say who you are, what you need (the boxes before the 20th) and how to reach you. Student B: you work for Kraft Packaging. Listen, then call back.', 'p', 5),
             ex(27, 'Compare your decisions with another pair. Did you choose the same channels? Why / why not?', 'g', 5)]
    chk = ['I answered the most urgent message first.', 'My emails have clear subject lines.', 'I chose the right channel for each message.', 'I said no politely when necessary.',
           'I used polite requests (Could you …? Would you mind …?).', 'I gave a deadline or a next step.']
    body = f'''<div class="kick amber">Real-world task</div><h1>Back to work: clear your inbox</h1>
<div class="scen" style="margin-top:0;padding:2.4mm 4mm"><b>Scenario:</b> It's Monday, 9 a.m. You work in the sales team of a food company and you're back after three days off. Five new messages are waiting for you. <b>Your mission:</b> decide what to do first, choose the right channel and answer every message politely.</div>
<div class="steps" style="margin:3mm 0 3.6mm">{st}</div>
<div class="cols"><div class="col" style="flex:0 0 46%">{inbox}{reply(1)}{reply(5)}</div><div class="col">{''.join(right)}</div></div>
{box('tip', 'Checklist', '<div style="display:grid;grid-template-columns:1.42fr 1fr;gap:.6mm 5mm;font-size:12px">' + ''.join(f'<div class="chk"><span class="cb"></span><span>{c}</span></div>' for c in chk) + '</div>')}'''
    return UN.P(26, 'real-world task', body)

def p27():
    h = UN.nutshell(27, [
        ('Making requests', 'Could you …? · Would you mind + -ing …? · I was wondering if you could … · I would be grateful if you could …'),
        ('Answering requests', "Sure. · Not at all. · I'm afraid I can't … · Can I get back to you on that?"),
        ('On the phone', 'Verdeo Snacks, Leo speaking. · This is … from … · Could you call me back? · You can reach me on …'),
        ('In emails', 'As we discussed, … · Could you send me … by …? · If you need any more information, please let me know.'),
        ('Following up', "Just checking: did you get my email? · I'm writing to follow up on … · Let's touch base next week.")],
        'Indirect questions · polite requests', [['wh- questions', 'Could you tell me where the&nbsp;office&nbsp;<b>is</b>?'], ['yes/no questions', 'Do you know <b>if</b> Hana is free?'],
                                                 ['requests', 'Would you mind <b>sending</b> it today?']],
        'No <i>do / does / did</i> in indirect questions · <i>mind</i> + <i>-ing</i>',
        'Interactive exercises for this unit: vocabulary, indirect questions, the voicemail and Episode 2.',
        ['choose the right channel for different messages.', 'make polite requests and answer them.', 'ask for information with indirect questions.',
         'leave and understand a voicemail.', 'write a clear, polite request email.', 'say no or ask for more time without sounding rude.'])
    h = h.replace('margin:1mm 0 2mm">How well', 'margin:4mm 0 2mm">How well')
    h = h.replace('<table class="t cando"', '<style>table.t.cando td{padding-top:1.95mm!important;padding-bottom:1.95mm!important}</style><table class="t cando"', 1)
    h = h.replace('<col style="width:30%"><col style="width:70%">', '<col style="width:38%"><col style="width:62%">')
    return h

PAGES = [(18, pg(p18), 'Opener'), (19, pg(p19), 'Opener'), (20, pg(p20), 'Vocabulary'), (21, pg(p21), 'Grammar'), (22, pg(p22), 'Reading'), (23, pg(p23), 'Conversations & pronunciation'),
         (24, pg(p24), 'Connected · Episode 2'), (25, pg(p25), 'Writing'), (26, pg(p26), 'Real-world task'), (27, pg(p27), 'In a nutshell')]
