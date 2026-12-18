from ukit import *
from tfkit import lrows


UN = Unit(7, 'Customer Service', 76)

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

def p76():
    card = ('<div class="wk">Email · Hanbit Foods</div><div style="font:700 13.4px Montserrat;margin-bottom:1mm">Order KO-2291 – wrong products</div>'
            '<div style="color:#5d6b7e;font-size:11.2px;margin-bottom:1.6mm">From Yuna Seo · To Leo Martins</div>'
            '<div style="font-size:11.4px;line-height:1.55">Dear Leo, I am afraid there is a problem with our first order. The labels are in <b>Portuguese</b> and the flavours are not the Korean ones. Our stores need the correct products by <b>Friday 21 November</b>. Could you call me today? Best, Yuna</div>')
    return UN.opener1(76, ['handling complaints', 'apologising and offering solutions', 'explaining what went wrong', 'replying to a complaint in writing'],
        'Customer Service', 'We have a<br>problem',
        ('u7-hero', 'A customer service team with headsets in a bright office', 'Photorealistic editorial photo, modern customer service centre, diverse young agents with headsets at their desks, one woman in focus listening carefully and taking notes with a calm, friendly face, screens with customer tickets, plants, natural light, 3:2', 'center 35%'),
        card, [
        ex(1, 'Look at the photo. What do these people do? Would you like their job? Explain why / why not.', 'p', 3, sub='a'),
        ex(1, "Read Yuna's email to Leo. Then answer the questions.", 'i', 3, sub='b', hs='u7a1b', body=abc(['Which company is the email from? <b>Hanbit Foods.</b>', 'What is the order number?', 'What is wrong with the labels?', 'When do the stores need the products?'], 1, nums(4))),
        ex(1, 'When did you last complain about a product or a service? What happened?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:84mm')

T2A = table(['Call', 'Problem', 'Solution'], [[EXL + '&nbsp; 1', "the coffee machine hasn't arrived", 'a new machine today, with free express delivery'], ['2', '', ''], ['3', '', '']], 't mt wr', ['14%', '40%', '46%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p77():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u7-parcel', 'An empty doorstep and a delivery app showing "delayed"', 'Photorealistic photo, close-up of a hand holding a phone showing a delivery tracking app with the status DELAYED in red, an empty apartment doorstep in the background, evening light, 4:3')}<div class="cap"><b>Call 1</b> · Online order</div></div>
<div class="tag" style="left:104mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:106mm;top:37mm;width:89mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">Invoice 40877 · Office Supplies Ltd</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div>Printer paper, 20 boxes ……… €185.00</div><div style="color:#c0392b">Printer paper, 20 boxes ……… €185.00</div>
  <div style="border-top:1px solid #dde3ea;margin-top:1mm;padding-top:1mm"><b>Total €370.00</b></div>
  <div style="color:#5d6b7e;margin-top:1mm">Call 2 · paid by card, 2 March</div></div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u7-software', 'A frustrated team looking at a frozen screen', 'Photorealistic photo, three frustrated colleagues in a meeting room looking at a laptop with an error message on the screen, one holding her head, presentation slides printed on the table, office at late afternoon, 4:3')}<div class="cap"><b>Call 3</b> · Software</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Good service = LAST<br><b>L</b>isten<br><b>A</b>pologise<br><b>S</b>olve<br><b>T</b>hank ✓</div>'''
    return UN.opener2(77, collage, [
        lex(ex(2, 'Listen to three customer service calls. Complete the table below.', 'i', 6, sub='a', audio='7.1', body=T2A), 'u7L2a'),
        ex(2, 'Give each agent a mark out of 10. Who was the best? And why?', 'p', 4, sub='b')])

def p78():
    rows = [('make a complaint', 'say you are not happy with something'), ('deal with', 'take action to solve a problem'), ('faulty', 'not working correctly'), ('damaged', 'broken or harmed'),
            ('delayed / missing', 'late / not there'), ('look into', 'try to find out the facts'), ('sort out', 'solve a problem'), ('a refund', 'money you give back'),
            ('a replacement', 'a new product instead of a broken one'), ('compensation', 'money or a service because of a problem'), ('a goodwill gesture', 'something you give to keep a good relationship'),
            ('escalate', 'pass a problem to a more senior person')]
    right = [ex(3, 'Match the words 1–7 with the definitions a–h.', 'i', 4, hs='u7a3', body=mrows([('a refund', 'c'), ('a replacement', 'e'), ('faulty', 'a'), ('damaged', 'g'), ('look into', 'b'), ('sort out', 'h'), ('compensation', 'd'), ('a goodwill gesture', 'f')],
                ['not working correctly', 'try to find out the facts', 'money you give back', 'money or a service because of a problem', 'a new product instead of a broken one', 'something you give to keep a good relationship', 'broken or harmed', 'solve a problem'])),
             ex(4, "Complete Leo's notes with words from the table on the left.", 'i', 5, hs='u7a4', body=f'<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:13.4px;margin-top:2.4mm;width:96%">The Korean flavours are&nbsp;{gx("missing", 17)} – Hanbit got Brazilian bars.<br>I\'ll&nbsp;{gp(1, 15)} into it with Diego today.<br>Some boxes are also&nbsp;{gp(2, 15)}.<br>Offer a full&nbsp;{gp(3, 14)} or a replacement?<br>Maybe a goodwill&nbsp;{gp(4, 15)}: free samples.<br>We\'ll&nbsp;{gp(5, 12)} it out by Wednesday!</div>'),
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
        ex(7, 'Underline the correct option in each sentence.', 'i', 5, hs='u7a7', body=abc(['The system crashed while we (<b><u>were checking</u></b> / checked) the order.', 'While Emma (was talking / talked), the line went dead.',
            'Would you mind (to send / sending) the invoice?', 'I was wondering (if / that) you could call me back.', "There (is seeming / seems) to be a problem.",
            'We (unpacked / were unpacking) when we saw the labels.', 'Could you (possibly / possible) check this?'], 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Explain what went wrong – politely! Use the prompts.', 'p', 5, body='<div class="wbox"><s>update the website → crash</s> · move to a new warehouse → lose orders · print labels → printer stop</div>' + model("I'm afraid we were updating the website when it crashed, so your order wasn't saved."))]
    right = [box('gr', 'Check the rules', "<p><b>Polite language</b><br><i>I'm afraid …</i> (bad news) · <i>There seems to be …</i><br><i>Would you mind</i> + <b>-ing</b>? · <i>Could you possibly …?</i><br><i>I was wondering if you could …</i> · <i>I'd be grateful if you could …</i></p><hr><p><b>Past Continuous</b> (was / were + -ing) – a longer action in progress, the background.<br><b>Past Simple</b> – a short action, often one that interrupts.<br><i>We <b>were loading</b> the truck <b>when</b> it <b>started</b> to rain.</i><br><i><b>While</b> I <b>was talking</b> to her, the line <b>went</b> dead.</i></p><p class='sm'>State verbs (be, know, seem) are not usually continuous.</p>"),
             box('tip', 'Explaining, not making excuses', '<p>Explain what went wrong in one or two clear sentences, then move on to the solution. <i>While we were moving warehouses, some orders were delayed. We\'ll send yours today.</i></p>'),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">Would you mind to send it?</span><span class="ok">Would you mind sending it?</span><span class="x">When I was arriving, it rained.</span><span class="ok">When I arrived, it was raining.</span><span class="x">We were knowing about it.</span><span class="ok">We knew about it.</span><span class="x">I was wondering that you …</span><span class="ok">I was wondering if you …</span></div>')]
    return UN.two(79, 'polite language · Past Continuous and Past Simple', 'Language focus · Grammar', 'While we were loading, …', left, right)

_heads = ['Complaints are good news', 'Solve and follow up', 'Listen first', 'The danger of silence', 'A real apology']
_ans = ['A', 'D', 'B', 'E', 'C']
B9 = '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{_ans[i] if i == 0 else ""}</span><span>{h}</span></div>' for i, h in enumerate(_heads)) + '</div>'

def p80():
    text = UN.reading_text('Text 7.1 · From a customer service magazine', 'Turning angry customers into fans', [
        "A customer who complains is a customer who still cares. Research suggests that when a company solves a problem quickly and well, customers are often more loyal than before the problem happened. Experts call this the <i>service recovery paradox</i>.",
        "So what do the best companies do? First, they listen. They let the customer explain everything without interrupting – even when the agent already knows the answer. Frustrated people need to feel heard before they can listen to a solution.",
        "Second, they apologise sincerely. Not \"We're sorry if you were unhappy\", but \"We're sorry, we made a mistake.\" Then they explain what went wrong in simple words. Customers don't want excuses, but they do want to understand.",
        "Then comes the solution: a replacement, a refund or a goodwill gesture. Good agents offer a choice when they can, so the customer feels in control. Finally, they follow up. A short message a week later – \"Is everything OK now?\" – can turn an angry customer into a fan who tells their friends.",
        "The one thing that never works? Silence. A complaint without an answer quickly becomes a one-star review – and thousands of people read it."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Write the paragraph (A–E) for each heading.', 'i', 4, hs='u7a9', body=B9)]
    right = [photo('u7-reading', 'A happy customer receiving a replacement at the door', 'Photorealistic photo, smiling middle-aged woman opening her front door to a friendly courier who hands her a new parcel and a small card, warm morning light, candid, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u7a10', body=abc(['What is the service recovery paradox? <b>Customers can be more loyal after a problem is solved well.</b>', 'What should agents do while the customer is talking?', 'In paragraph C, what is the difference between the two apologies?', 'Why do good agents offer a choice?', 'What happens to a complaint without an answer?'], 1, nums(5))),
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

_cols = [('#dceefc', 'blue', 'c'), ('#e7eaef', 'grey', 'e'), ('#fdeacc', 'orange', 'a'), ('#ece4fb', 'purple', 'd'), ('#d9f3ec', 'green', 'b')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else ""}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_cols)) + '</div>' + abc(['explanation', 'apology', 'thanks', 'solution', 'closing'], 2).replace('class="abc"', 'class="abc" data-x="1"', 1).replace('repeat(2,1fr)', '1fr;margin-top:2.6mm', 1)

def p82():
    m = mail('<b>To</b> Yuna Seo, Hanbit Foods<br><b>Subject</b> RE: Order KO-2291 – wrong products', [
        '<span class="hl1">Dear Ms Seo,<br>Thank you for letting us know about the problem with order KO-2291, and for sending the photos so quickly.</span>',
        '<span class="hl2">I am very sorry for the inconvenience this has caused you and your stores.</span>',
        '<span class="hl3">We have looked into the matter. While our team was loading two containers on 3 October, our system crashed and the labels were swapped.</span>',
        '<span class="hl4">The correct products will arrive by air on Wednesday 19 November, and we will collect the wrong boxes at no cost to you. As a goodwill gesture, we would like to offer you 500 free samples for your stores.</span>',
        '<span class="hl6">Thank you again for your patience. Please do not hesitate to contact me if you have any questions.<br>Kind regards,<br>Leo Martins</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.6px;margin:2.4mm 0 4mm;width:96%">Customer: Mr Alves<br>– hotel booking paid twice (€180)<br>– why? system update 3 March<br>– solution: refund in 5 days<br>– gesture: free breakfast next stay</div>'
    left = [m, '<div style="height:3.5mm"></div>', ex(21, 'Match each colour in the email with a part (a–e).', 'i', 3, hs='u7a16', body=B21),
            ex(22, 'Find five formal phrases in Leo\'s email. Which ones would you use in a phone call?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Thanks</b> Thank you for letting us know about … · Thank you for your email.<br><b>Apology</b> I am very sorry for the inconvenience. · Please accept our apologies for …<br><b>Explanation</b> We have looked into the matter. · While we were …, …<br><b>Solution</b> We will … by … · As a goodwill gesture, …<br><b>Closing</b> Please do not hesitate to contact me. · Thank you again for your patience.</p>"),
             box('str', 'Strategy · Reply fast, promise carefully', '<p>Answer within 24 hours, even if you don\'t have the full solution yet. Never promise a date you can\'t keep – a second disappointment is worse than the first.</p>'),
             ex(23, 'Read the notes. Write a reply to the customer (120–150 words). Use the five parts of the model.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(83, 'replying to a complaint', 'Writing', 'A reply to a complaint', left, right, intro='A good reply turns a problem into trust: thank, apologise, explain briefly, solve – and close warmly.')

def p83():
    left = [ex(16, 'Look at the photo. How does Leo feel? What do you think went wrong – and who is responsible?', 'p', 3),
            ex(17, 'Listen to the episode and tick (✓) the true sentences.', 'i', 4, audio='7.4', hs='u7a20', body='<div class="abc" style="grid-template-columns:1fr;margin-top:1.6mm">' + ''.join(f'<div><span class="ol">{n}</span><span><span class="cbx">{"✓" if n == EX else ""}</span>{t}</span></div>' for n, t in zip(nums(6), ['The team was loading two containers.', 'The system crashed.', 'A truck had an accident.', 'The labels were swapped.', 'The Korean bars went to Lisbon.', 'Verdeo pays for the air freight.'])) + '</div>'),
            ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='7.4', hs='u7a21', body=lrows_ex(('The containers were in Santos.', True), ['Nordhaven was moving four containers that day.', 'The Korean bars will arrive on Wednesday.', 'Yuna thanks Leo for being honest.', 'Yuna is angry with Leo at the end.']))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 162.', 'i', 4, hs='u7a22', body=abc(['While they were <b>loading</b>, the computer system crashed.', f'Nobody&nbsp;{bl(22)}.', f'The mistake&nbsp;{bl(22)} in our system.',
                f'First, thank you for being so&nbsp;{bl(22)}.', f"We've found&nbsp;{bl(14)} what went wrong.", f"It's our job to&nbsp;{bl(14)} it."], 1, nums(6))),
             ex(20, 'Discuss. Which LAST steps does Leo use with Yuna? Would you buy from Verdeo again? Explain why / why not.', 'g', 5)]
    return UN.connected(82, 7, 'The wrong delivery', "After the trade fair, Yuna placed a small first order to try the Korean flavours in five Hanbit stores. The shipment has arrived – but Yuna isn't happy. Leo calls an urgent video meeting.",
        ('u7-connected', 'Leo on a video call with Diego and Emma, serious faces', 'Photorealistic photo, a Brazilian man in his early thirties with short dark hair (Leo) at a desk in a small Seoul office at night, on a video call on his laptop with two people on screen: a Brazilian man in a warehouse with containers behind him (Diego) and a Dutch woman in her thirties with blond hair in an office (Emma), serious but calm faces, a box of snack bars with Portuguese labels on the desk, 16:9'),
        left, right, '<p>Episode 8: <i>The taste test</i> – Leo and Ji-woo present the new flavours to Hanbit\'s toughest manager.</p>')

def p84():
    left = [ex(24, 'Prepare. Customers: choose a problem and prepare your story. Agents: prepare one phrase for each LAST step.', 'p', 6, body='<div class="wbox" style="font-size:12px;line-height:1.6">• What happened? When? How do you feel?<br>• What do you want: a refund, a replacement, an apology?<br>• Agents: explain what went wrong with the Past Continuous.</div>'),
            ex(25, 'Role-play three calls, four minutes each. Change roles after each call.', 'p', 12)]
    right = [ex(26, 'Feedback. Customers give stars to their agent.', 'p', 5, body=stars(['Listened without interrupting', 'Apologised sincerely, with a sympathetic voice', 'Explained what went wrong clearly', 'Offered a good solution with a time', 'Polite language and a warm thank-you']))]
    return UN.task(84, 'The complaints desk', ('u7-task', 'Two colleagues role-playing a customer call with headsets', 'Photorealistic wide banner photo, two young professionals sitting back to back in a training room, both with headsets, one acting as an angry customer and gesturing, the other calmly taking notes, a trainer watching, bright room, candid, 5:1 panoramic'),
        '<b>Scenario</b> You work on the customer service desk of an online company. Today is a busy day. <b>Your mission:</b> deal with three complaints using LAST, explain what went wrong and keep every customer.',
        [('Prepare', '6 min'), ('Call 1', '4 min'), ('Calls 2–3', '8 min'), ('Feedback', '5 min')], left, right)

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

PAGES = [(n, pg(fn), lab) for n, fn, lab in [(76, p76, 'Opener'), (77, p77, 'Opener'), (78, p78, 'Vocabulary'), (79, p79, 'Grammar'), (80, p80, 'Reading'),
         (81, p81, 'Functional language & pronunciation'), (82, p83, 'Connected · Ep. 7'), (83, p82, 'Writing'), (84, p84, 'Real-world task'), (85, p85, 'In a nutshell')]]
