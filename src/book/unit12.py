from ukit import *
from tfkit import lrows


UN = Unit(12, 'Leadership & Career Development', 130)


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

def pg(fn):
    return lambda: LOCAL_CSS + nogap(fx(fn()))

_abc = abc
def abc(items, cols=1, labels=None):
    """No orphan words: the last two words of each item stay together."""
    return _abc([re.sub(r' ([^ <>]+(?:</[a-z]+>)*)$', r'&nbsp;\1', t) for t in items], cols, labels)

def vb(v, mm=22): return f'<span style="white-space:nowrap">{bl(mm)}&nbsp;({v})</span>'
def fl(n, c, k): return f'<span style="white-space:nowrap"><b>{c}</b>{" _" * (k - 1)}&nbsp;({n})</span>'
def mcq(rows, one=()):
    """a / b / c: EX answer in bold; rows in `one` keep their options on one line."""
    out = ''
    for i, (q, op, k) in enumerate(rows):
        o = [f'{chr(97 + j)})&nbsp;' + (f'<b>{x}</b>' if (i == 0 and j == k) else x) for j, x in enumerate(op)]
        o = '&ensp;'.join(f'<span style="white-space:nowrap">{x}</span>' for x in o) if i in one else '<br>'.join(o)
        out += f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{q}<br><span style="display:block;margin:.2mm 0 .4mm 1mm;font-size:11.8px;line-height:1.35">{o}</span></span></div>'
    return f'<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">{out}</div>'

def cb(n, t, on=False):
    return f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx">{"✓" if on else ""}</span><span>{t}</span></span></div>'

def p130():
    card = card_doc('Profile · Verdeo intranet', 'Leo Martins · Head of Asia', [
        '<b>Based in</b> Seoul (since last June)', '<b>With Verdeo</b> for 5 years', '<b>Team</b> 22 people · Korea, soon Japan',
        '<b>Reports to</b> Marina Lopes, CEO', '<i>"My job is to help the team do their best work."</i>'])
    return UN.opener1(130, ['describing leadership styles', 'giving feedback', 'setting goals', 'job interviews', 'planning your career'],
        'Leadership & Career Development', 'What comes<br>next?',
        ('u12-hero', 'A manager mentoring a young colleague over coffee', 'Photorealistic editorial photo, an experienced manager in her forties mentoring a young professional over coffee by a big window in a modern Seoul office, both smiling, a notebook with a career plan on the table, warm natural light, 3:2', 'center 40%'),
        card, [
        ex(1, 'Look at the photo. What are they talking about? Who has helped you most in your career or studies?', 'p', 3, sub='a'),
        ex(1, "Read Leo's profile. Then answer the questions.", 'i', 3, sub='b', hs='u12a1b', body=abc(["What is Leo's job now? <b>Head of Asia.</b>", 'Where is he based?', 'How long has he been working for Verdeo?', 'How big is his team?'], 1, nums(4))),
        ex(1, 'Where would you like to be in five years? What do you need to get there?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:80mm')

def p131():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">1</div>
<div class="frame" style="left:15mm;top:25mm;width:56mm;height:66mm">{photo('u12-boss1', 'A woman manager listening to her team', 'Photorealistic portrait, calm British woman manager in her fifties listening to a team member with a warm smile, office background, 3:4')}<div class="cap"><b>Ruth</b></div></div>
<div class="tag" style="left:75mm;top:22.5mm;z-index:2">2</div>
<div class="frame" style="left:77mm;top:25mm;width:56mm;height:66mm">{photo('u12-boss2', 'A hotel manager giving feedback in a lobby', 'Photorealistic portrait, Portuguese hotel manager in his forties in a suit talking to a young receptionist in a hotel lobby, kind but serious, 3:4')}<div class="cap"><b>The hotel manager</b></div></div>
<div class="tag" style="left:137mm;top:22.5mm;z-index:2">3</div>
<div class="frame" style="left:139mm;top:25mm;width:56mm;height:66mm">{photo('u12-boss3', 'A manager encouraging a young employee', 'Photorealistic portrait, an Indian woman manager in her forties encouraging a nervous young colleague holding a job advert, bright office, 3:4')}<div class="cap"><b>The first manager</b></div></div>
<div class="sticky" style="left:52mm;top:102mm;width:106mm;transform:rotate(-1.5deg);font-size:15px">A good boss …<br>✓ listens · ✓ trusts · ✓ gives feedback · ✓ helps you grow</div>'''
    T2A = table(['', 'What did the boss do?', 'Result'], [[EXL + '&nbsp; 1 Ruth', 'let her decide', 'she felt trusted'], ['2 Hotel manager', '', ''], ['3 First manager', '', '']], 't mt wr keycol', ['30%', '38%', '32%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
    return UN.opener2(131, collage, [
        lex(ex(2, 'Listen to three people talking about their best boss. Complete the table.', 'i', 6, sub='a', audio='12.1', body=T2A), 'u12L2a'),
        ex(2, 'Which boss would you like to work for? And why?', 'p', 4, sub='b')])

def p132():
    rows = [('leadership style', 'the way a person leads a team'), ('delegate', 'give part of your work to someone'), ('empower', 'give people freedom to decide'), ('motivate', 'make someone want to work hard'),
            ('give feedback', 'say what someone does well and can improve'), ('constructive', 'helpful, with the aim of improving'), ('strengths and weaknesses', 'what you are good and not so good at'),
            ('set a goal', 'decide what you want to achieve'), ('promotion', 'a move to a more important job'), ('relocate', 'move to live and work in another place'),
            ('mentor', 'an experienced adviser'), ('work-life balance', 'a healthy mix of work and private life')]
    goals = ('<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:13.2px;margin-top:2.4mm;width:96%">My goals this year'
             + abc([f'Get a&nbsp;{fb("promotion", 22)} to manager within a year.', f"Learn to&nbsp;{bl(20)} – I can't do everything!", f'Ask Leo to be my&nbsp;{bl(20)}.',
                    f'Ask for&nbsp;{bl(20)} feedback every month.', f'Be ready to&nbsp;{bl(20)} to Tokyo.', f'Better work-life&nbsp;{bl(20)}: no emails after 9&nbsp;p.m.!'], 1, nums(6)).replace('class="abc" style="', 'class="abc" style="font-size:13.2px;line-height:1.6;', 1) + '</div>')
    right = [ex(3, 'Underline the correct word or expression in each sentence.', 'i', 4, hs='u12a3', body=abc(ops([
                "Ruth's (promotion / <b><u>leadership style</u></b>) is very open – she always asks for our ideas.",
                'Good managers (relocate / empower) their teams, so people can make their own decisions.',
                'A simple "thank you" can (motivate / delegate) people more than money.',
                'Every Friday, my manager would (give feedback / set a goal) on our work.',
                'At the start of the year, we each (empower / set a goal) and then check it in December.',
                'Be honest about your (strengths and weaknesses / work-life balance): "I\'m great with numbers, but I need to work on deadlines."']), 1, nums(6))),
             ex(4, "Complete Ji-woo's goals with words from the table on the left.", 'i', 5, hs='u12a4', body=goals),
             ex(5, 'Write three goals for your career or studies. Use words from the table on the left. Share them with a partner.', 'ip', 5)]
    return UN.vocab(132, 'leadership and careers', 'Lead the way', rows,
        ('Feedback styles', 'Some cultures give direct negative feedback ("This is wrong."); others soften it a lot ("Maybe we could look at this again?"). In some places, people praise a lot; in others, "not bad" is a big compliment! In international teams, ask people how they like to receive feedback.'), right)

def p133():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u12a6', body=table(['Present Perfect Continuous', 'Third conditional'], [
        ["I<b>'ve been working</b> here for a year.", "If Leo <b>hadn't gone</b> to Busan, he <b>wouldn't have met</b> Yuna."],
        ["Hana <b>has been interviewing</b> all week.", "If he<b>'d slept</b> on the plane, he <b>wouldn't have been</b> so tired."],
        ["How long <b>have</b> you <b>been learning</b> English?", "If I<b>'d seen</b> the advert, I <b>would have applied</b> for the job."]], 't mt') +
        abc(ops(["In <i>I've been working here for a year</i>, I (<b><u>still work</u></b> / don't work) here.", 'We make the Present Perfect Continuous with (had been / have been) + <i>-ing</i>.',
                 "In <i>If Leo hadn't gone to Busan, …</i>, Leo (didn't go / went) to Busan.", 'After <i>if</i> in the third conditional, we use the (Past Perfect / Past Simple).',
                 'In the other part of the sentence, we use (would + infinitive / would have + past participle).']), 1, nums(5))),
        ex(7, 'Complete the sentences with the correct form of the verbs in brackets.', 'i', 5, hs='u12a7', body=abc([
            f"Ji-woo&nbsp;{fb('has been working', 30)} (work) late every night this week.", f'How long&nbsp;{vb("you / look", 22)} for a new job?',
            f'We&nbsp;{vb("call", 18)} twenty customers so far today.', f'Hana&nbsp;{vb("prepare", 18)} for the Tokyo launch since January.',
            f"If we&nbsp;{vb('not sign', 20)} the GoMart deal, we wouldn't have hired so many people.", f'If you had left earlier, you&nbsp;{vb("catch", 18)} the train.',
            f'If I&nbsp;{vb("read", 18)} the email, I would have answered it.'], 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Tell your partner what you have been doing lately – and imagine a different past.', 'p', 5, body=model("I've been learning to cook. If I hadn't moved out, I wouldn't have learned!"))]
    right = [box('gr', 'Check the rules', "<p><b>Present Perfect Continuous</b> have / has + been + -ing<br>An activity that started in the past and continues now, or has just stopped: <i>I<b>'ve been waiting</b> for an hour.</i><br>With <i>for, since, How long&nbsp;…?, all day, lately</i>.<br>Use the simple form for results and numbers: <i>I<b>'ve written</b> three emails.</i></p><hr><p><b>Third conditional</b> – an imaginary past, the opposite of what really happened:<br><b>If</b> + Past Perfect, <b>would have</b> + past participle<br><i>If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean.</i> (I moved, and I learned it.)<br>Short forms: <i>If I<b>'d</b> known</i> (= had), <i>I<b>'d</b> have called</i> (= would).</p><p class='sm'><b>Going further · mixed conditionals</b> A past condition can have a result <b>now</b>: <i>If I hadn't moved, I wouldn't speak Korean now.</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">I\'m working here since May.</span><span class="ok">I\'ve been working here since May.</span><span class="x">I\'ve been writing 3 reports.</span><span class="ok">I\'ve written 3 reports.</span><span class="x">If I would have known, I would have called.</span><span class="ok">If I had known, I would have called.</span></div>')]
    return UN.two(133, 'Present Perfect Continuous · third conditional', 'Language focus · Grammar', "I've been working here for a year", left, right)

def p134():
    text = UN.reading_text('Text 12.1 · From a leadership magazine', 'What makes a good leader?', [
        "For many years, people thought that leaders were born, not made: confident, loud and always in control. Today, most research tells a different story. Many of the best leaders are quiet people who are very good at listening.",
        "In a large study of successful teams, one factor was more important than any other: psychological safety. In these teams, people were not afraid to make mistakes, ask questions or disagree with the boss. And the person who made people feel safe was usually the leader.",
        "Good leaders do three things well. They delegate, which means trusting people to do work their own way. They give regular feedback, both positive and constructive – not just once a year. And they help each person grow, often by acting as a mentor.",
        "Leadership styles also change with culture. A style that seems direct and efficient in one country can feel rude in another. The best international leaders learn to adapt – and they never stop asking their teams what they need."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u12a9', body=heads([('Old ideas', 'A'), ('Culture', ''), ('Feeling safe', ''), ('Three things good leaders do', '')]))]
    right = [photo('u12-reading', 'A relaxed team meeting where a junior colleague disagrees with the boss', 'Photorealistic photo, relaxed team meeting, a young colleague confidently disagreeing with a senior manager who listens with interest, other team members nodding, bright modern office, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u12a10', body=abc(['In paragraph A, what did people use to think about leaders? <b>They were born, not made.</b>', 'In paragraph B, what was the most important factor in successful teams? Write&nbsp;two&nbsp;words.',
                 'In paragraph C, what does <i>delegate</i> mean? Answer&nbsp;in&nbsp;one&nbsp;sentence.', 'In paragraph C, how often do good leaders give feedback? Write&nbsp;one&nbsp;word.', 'In paragraph D, what do the best international leaders learn to do? Write&nbsp;one&nbsp;word.'], 1, nums(5))),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u12a11', body=abc(['a reason that helps something happen (B) <b>factor</b>', 'not worried about what others will think (B)', 'develop, become better (C)', 'change to suit a new situation (D)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Think of the best leader you know. Which of the three things in paragraph C do they do?</p>')]
    return UN.two(134, 'describing leadership styles', 'Reading', 'Quiet leaders', left, right)

def p135():
    ul = table(['', 'Useful expressions'], [
        ['Starting feedback', "Have you got ten minutes? · I'd like to give you some feedback on&nbsp;…"],
        ['Positive feedback', 'I was really impressed by&nbsp;… · … was excellent because&nbsp;…'],
        ['Constructive feedback', 'One thing you could improve is&nbsp;… · Next time, you could try&nbsp;…'],
        ['Receiving feedback', "Thanks, that's useful. · You're right. · Could you give me an example?"],
        ['Interview answers', "I've been working as&nbsp;… for&nbsp;… · My greatest strength is&nbsp;… · In my last job,&nbsp;…"],
        ['The STAR method', 'Situation: Last year,&nbsp;… · Task: I had to&nbsp;… · Action: So I&nbsp;… · Result: In the end,&nbsp;…']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Complete the conversation. The first letter of each word is given. Then listen and check.', 'ip', 6, audio='12.2', hs='u12a12', body=dlgs([
        ('LEO', f"Ji-woo, have you got ten minutes? I'd like to give you some&nbsp;{EX}&nbsp;<b>feedback</b> on the GoMart launch."),
        ('JI-WOO', f'Sure. Should I be&nbsp;{fl(1, "w", 7)}?'),
        ('LEO', f"Not at all. First, the store displays were excellent. GoMart said they were the best they'd seen this year. You've been&nbsp;{fl(2, 'm', 8)} fifty stores on your own – that's amazing."),
        ('JI-WOO', 'Thank you!'),
        ('LEO', f"One thing you could improve is asking for help&nbsp;{fl(3, 'e', 7)}. You've been working until midnight all week. Next time, tell me, and we'll get you more help."),
        ('JI-WOO', "You're right. I didn't want to look like I couldn't do it."),
        ('LEO', f"I understand. But asking for help isn't a&nbsp;{fl(4, 'w', 8)}. So, what would you like to do next?"),
        ('JI-WOO', "I'd love to manage a campaign on my own."),
        ('LEO', f"Then let's make that your&nbsp;{fl(5, 'g', 4)} for next quarter.")], '15mm', '11.8px'))]
    right = [lex(ex(13, 'Sounding confident. Listen. You hear each sentence twice (a and b). Tick (✓) the confident version.', 'i', 4, audio='12.3', body=abrows_ex(("I'm very interested in this position.", 'a'), ["I've been leading a team of twelve people.", 'My greatest strength is solving problems.', "I'm ready to take on a new challenge.", "I'd be happy to relocate."]) + '<p style="font-size:11.2px;color:#5d6b7e">A clear fall sounds confident. A rise can sound unsure.</p>'), 'u12L13'),
             ex(14, 'Listen again and repeat in a confident voice.', 'p', 3, audio='12.3'),
             ex(15, 'Prepare a STAR answer to one question. Tell it to your partner in one minute.', 'p', 8, body=abc(['Tell me about a problem you solved.', 'Tell me about a team project.', 'Tell me about a mistake you learned from.'])),
             box('str', 'Strategy · STAR answers', '<p>When an interviewer asks <i>Tell me about a time when&nbsp;…</i>, answer in four steps: <b>S</b>ituation, <b>T</b>ask, <b>A</b>ction (what <i>you</i> did), <b>R</b>esult (with a number).</p>')]
    return UN.two(135, 'giving feedback · job interviews', 'Functional language · Pronunciation', 'One thing you could improve is …', left, right,
                  top=box('ul', 'Useful language · Feedback and interviews', ul, style='padding-bottom:2mm'), lw='50%')

_c12 = [('#dceefc', 'blue', 'c'), ('#fdeacc', 'amber', 'd'), ('#d9f3ec', 'teal', 'b'), ('#ece4fb', 'purple', 'a')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c12)) + '</div>' + abc(['closing', 'experience', 'reason for writing', 'strengths and fit'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1)
T24 = table(['STAR', 'My notes'], [[EXL + '&nbsp; Situation', 'Last year, a big order went to the wrong customer.'], ['Task', ''], ['Action', ''], ['Result', '']], 't mt wr keycol', ['30%', '70%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p136():
    m = mail('<b>To</b> careers@verdeo.com · <b>Subject</b> Application: Marketing Manager, Japan launch', [
        '<span class="hl1">Dear Ms Kim,<br>I am writing to apply for the position of Marketing Manager for the Japan launch, advertised on the Verdeo intranet.</span>',
        '<span class="hl2">For the past year and a half, I have been working as a Marketing Assistant in the Seoul office. I have been managing our convenience store campaigns, and last year I organised the launch in 50 GoMart stores, which increased sales by 40%.</span>',
        '<span class="hl3">I am particularly good at solving problems under pressure, and I enjoy working with partners from different cultures. I speak Korean, English and some Japanese, and I would be happy to relocate to Tokyo.</span>',
        '<span class="hl4">I would welcome the opportunity to discuss my application at an interview. Thank you for your time.<br>Yours sincerely,<br>Ji-woo Park</span>'])
    ad = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.2px;margin:2.4mm 0 4mm;width:96%">JOB · Events Coordinator<br>Global conference company&nbsp;·&nbsp;Lisbon<br>– events for 300+ guests<br>– English + one other language<br>– problem-solver, team player<br>– apply with CV + cover letter</div>'
    left = [m, '<div style="height:3.4mm"></div>', ex(21, 'Match each colour in the letter to its part.', 'i', 3, hs='u12a16', body=B21),
            ex(22, "What words does Ji-woo use for these? Find them in the letter above.", 'i', 4, hs='u12a17', body=abc([
                'the Present Perfect Continuous for her job&nbsp;<b style="white-space:nowrap">have been working</b>', f'the same tense for her campaigns&nbsp;{bl(20)}',
                f'her best result, with a number&nbsp;{bl(30)}', f'a word for "move to another city for work"&nbsp;{bl(20)}'], 1, nums(4)))]
    right = [box('ul', 'Useful phrases', "<p><b>Reason</b> I am writing to apply for the position of&nbsp;… advertised on / in&nbsp;…<br><b>Experience</b> For the past&nbsp;… years, I have been working as&nbsp;… · In my current role, I&nbsp;…<br><b>Strengths</b> I am particularly good at&nbsp;… · I would bring&nbsp;… to your team.<br><b>Closing</b> I would welcome the opportunity to&nbsp;… · Thank you for your time. · Yours sincerely,</p>"),
             box('str', 'Strategy · Match the advert', '<p>Underline the three most important things in the job advert. Then give one example from your experience for each – with a number if you can. Keep it to one page.</p>'),
             ex(23, 'Read the job advert. Write a cover letter (150–180 words). Use the four parts of the model.', 'i', 15, body=ad + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(137, 'planning your career', 'Writing', 'A cover letter', left, right, intro='A cover letter answers one question for the employer: why you, for this job? Keep it short, specific and confident.')

def _lowph(h): return h.replace('height:66mm;margin-bottom:4.4mm', 'height:50mm;margin-bottom:4mm', 1)

def p137():
    left = [ex(16, 'Look at the photo. What has changed since Episode 6 in Busan?', 'p', 3),
            ex(17, 'Listen to the episode. Choose the correct answer: a, b or c.', 'i', 4, audio='12.4', hs='u12a20', body=mcq([
                ('How does Leo say his first year as Head of Asia felt?', ['like five years', 'like a holiday', 'like a month'], 0),
                ('How many people are in the team now?', ['twelve', 'twenty-two', 'fifty'], 1),
                ('What job does Ji-woo get?', ['Head of People', 'Marketing Manager for Japan', 'Head of Asia'], 1),
                ('Who offers Ji-woo the job?', ['Leo', 'Hana', 'Marina'], 2),
                ('Why is Leo still wearing the shirt?', ["It's his lucky shirt.", 'It was a present.', "It's comfortable."], 0)], one=(0, 1, 2, 3, 4)))]
    right = [ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='12.4', hs='u12a21', body=lrows_ex(("Leo thinks it's the best job he has ever had.", True), ['Hana has been building the team since June.', "Ji-woo's interview answer followed the STAR method.", 'Marina tells Ji-woo to delegate more.', "Ji-woo's interview was last week."])),
             ex(19, 'Complete what they say. Then check your answers in the audioscript on page 167.', 'i', 4, hs='u12a22', body=abc(["We've been working non-<b>stop</b> since the GoMart deal.", f"She's been&nbsp;{bl(22)} all week for the Japan launch.", f"She's been doing half of that job for&nbsp;{bl(18)} already.",
                f"I won't let you&nbsp;{bl(16)}.", f"If you'd asked for help last year, you&nbsp;{bl(20)} have been so tired.", f"If you hadn't hired Ji-woo, we wouldn't have&nbsp;{bl(18)} our Japan manager."], 1, nums(6))),
             ex(20, 'Discuss. Which character has changed most since Unit 1? And why? Where will they be in five years?', 'g', 5)]
    nxt = '<p><b>The end.</b> Thank you for following Leo, Hana and Ji-woo! Review 4 follows on page 140.</p>'
    end = box('tip', 'Next in Connected', nxt)   # the closing box sits under activity 17, so the right column fits
    return _lowph(UN.connected(136, 12, 'One year later', "A year has passed. Leo has been Head of Asia in Seoul since last June, and Hana has joined Verdeo as Head of People. Marina is visiting the Seoul office.",
        ('u12-connected', 'The Seoul team celebrating: Leo, Hana, Ji-woo and Marina', 'Photorealistic photo, cheerful celebration in a bright Seoul office: a Brazilian man in his thirties in a white shirt (Leo), a Korean woman in her thirties (Hana), a young Korean woman holding flowers and smiling (Ji-woo), and a Brazilian woman in her fifties with short grey hair (Marina) raising coffee cups in a toast, a diverse team in the background, 16:9'),
        left + ['<div style="height:2mm"></div>' + end], right, nxt).replace(end, '', 2).replace('<div style="height:2mm"></div>', '<div style="height:2mm"></div>' + end, 1))

T26 = table(['', 'One strength', 'One thing to improve'], [[EXL + '&nbsp; Ji&#8209;woo', 'a clear STAR answer with a result', 'ask the interviewers a question at the end'], ['My candidate', '', '']], 't mt wr keycol tall', ['28%', '36%', '36%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p138():
    left = [ex(24, 'Prepare. Candidates: prepare two STAR answers. Interviewers: prepare five questions and one follow-up.', 'i', 10, body=T24)]
    right = [ex(25, 'Interview for five minutes. Then change roles.', 'p', 10),
             ex(26, 'Feedback. Interviewers: write one strength and one thing to improve for your candidate. Then tell them – the way Leo did.', 'p', 5, body=T26)]
    return UN.task(138, 'The job interview', ('u12-task', 'A job interview with two interviewers and a confident candidate', 'Photorealistic wide banner photo, a confident young candidate in a job interview with two friendly interviewers at a round table in a bright modern office, the candidate gesturing while explaining, CV on the table, 5:1 panoramic'),
        '<b>Scenario</b> You are applying for an international job. The interview is today. <b>Your mission:</b> present your experience, answer with STAR stories, sound confident – and give the other candidate useful feedback.',
        [('Prepare', '10 min'), ('Interview 1', '5 min'), ('Interview 2', '5 min'), ('Feedback', '5 min')], left, right)

def p139():
    return UN.nutshell(139, [
        ('Leadership and careers', 'leadership style · delegate · empower · motivate · constructive feedback · promotion · relocate · mentor · work-life balance'),
        ('Giving feedback', "I'd like to give you some feedback on&nbsp;… · I was really impressed by&nbsp;… · One thing you could improve is&nbsp;…"),
        ('Receiving feedback', "Thanks, that's useful. · Could you give me an example?"),
        ('Interviews', "I've been working as&nbsp;… for&nbsp;… · My greatest strength is&nbsp;… · STAR: Situation, Task, Action, Result"),
        ('Cover letters', 'I am writing to apply for&nbsp;… · I would welcome the opportunity to&nbsp;…')],
        'Present Perfect Continuous · third conditional', [['PPC', "I<b>'ve been working</b> here for a year."], ['simple for results', "I<b>'ve written</b> three reports."],
        ['third conditional', "If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean."], ['short forms', "If I<b>'d known</b>, I<b>'d have called</b>."]],
        'for · since · How long&nbsp;…? · all day · lately',
        'Interactive exercises for this unit: career words, the Present Perfect Continuous, the third conditional and the final episode.',
        ['describe leadership styles.', 'give and receive constructive feedback.', 'talk about my experience with the Present Perfect Continuous.',
         'imagine a different past with the third conditional.', 'answer interview questions with the STAR method.', 'write a cover letter.'])

PAGES = [(n, pg(fn), lab) for n, fn, lab in [(130, p130, 'Opener'), (131, p131, 'Opener'), (132, p132, 'Vocabulary'), (133, p133, 'Grammar'), (134, p134, 'Reading'),
         (135, p135, 'Functional language & pronunciation'), (136, p137, 'Connected · Ep. 12'), (137, p136, 'Writing'), (138, p138, 'Real-world task'), (139, p139, 'In a nutshell')]]

import reviews as _rv
_rv.H.update(ex=ex, abc=abc, nums=nums, gx=gx, EXL=EXL, model=model)
PAGES = PAGES + [(n, pg(fn), lab) for n, fn, lab in _rv.pages(_rv.R4)]
