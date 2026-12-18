from ukit import *
from tfkit import lrows


UN = Unit(9, 'Marketing & Sales', 96)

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



def ops(L):
    return [re.sub(r'\(([^()]* / [^()]*)\)', lambda m: '(' + m.group(1).replace(' / ', '&nbsp;/&nbsp;') + ')', t) for t in L]

def heads(h):
    return '<div class="abc" style="grid-template-columns:1fr;gap:1.6mm;margin-top:2.4mm">' + ''.join(
        f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 5mm;text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{a if i == 0 else ""}</span><span>{t}</span></div>' for i, (t, a) in enumerate(h)) + '</div>'

def p96():
    card = ('<div class="wk">Campaign dashboard · Korea</div><div style="font:700 13.4px Montserrat;margin-bottom:1.4mm">Influencer test · Minji × Verdeo</div>'
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 3mm;font-size:11.4px">'
            '<div><b style="font:800 17px Montserrat;color:#2a6fd6">4</b> weeks</div><div><b style="font:800 17px Montserrat;color:#2a6fd6">3</b> videos</div>'
            '<div><b style="font:800 17px Montserrat;color:#1ea898">1.8M</b> views</div><div><b style="font:800 17px Montserrat;color:#1ea898">9.4%</b> engagement</div>'
            '<div><b style="font:800 17px Montserrat;color:#e8a038">+65%</b> sales</div><div><b style="font:800 17px Montserrat;color:#e8a038">$12,500</b> budget</div></div>')
    return UN.opener1(96, ['describing a campaign', 'talking about results', 'reporting what customers said', 'pitching a product'],
        'Marketing & Sales', 'Spread the<br>word',
        ('u9-hero', 'A young Korean influencer filming a video with a snack bar', 'Photorealistic editorial photo, a cheerful young Korean woman influencer filming herself with a smartphone on a small tripod in a bright Seoul café, holding a snack bar in a yellow paper pack and laughing, ring light, plants, candid, 3:2', 'center 35%'),
        card, [
        ex(1, 'Look at the photo. What is the woman doing? Have you ever bought something because of a post?', 'p', 3, sub='a'),
        ex(1, 'Read the dashboard. Then answer the questions.', 'i', 3, sub='b', hs='u9a1b', body=abc(['How long did the campaign run? <b>Four weeks.</b>', 'How many times were the videos watched?', 'By how much did sales go up?', 'What was the budget?'], 1, nums(4))),
        ex(1, 'Which works best for you: adverts, influencers or recommendations from friends? And why?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:76mm')

def p97():
    collage = f'''<div class="frame" style="left:15mm;top:22mm;width:180mm;height:72mm">{photo('u9-store', 'Shoppers at a Seoul store shelf with Verdeo bars and a survey', 'Photorealistic photo, inside a Seoul supermarket, a young Korean woman with a tablet asking shoppers questions next to a shelf of snack bars in colourful paper packs, three customers of different ages smiling and talking, bright light, wide 5:2')}<div class="cap"><b>Ji-woo Park</b> · customer survey, Hanbit test stores</div></div>
<div class="wcard" style="left:22mm;top:101mm;width:52mm;transform:rotate(-2deg)"><b>1</b> "I saw it on Minji's channel …"</div>
<div class="wcard" style="left:80mm;top:104mm;width:52mm;transform:rotate(1.5deg)"><b>2</b> "Yuzu is my favourite …"</div>
<div class="wcard" style="left:138mm;top:101mm;width:52mm;transform:rotate(-1deg)"><b>3</b> "A bit …"</div>
<div class="wcard" style="left:44mm;top:130mm;width:56mm;transform:rotate(1deg)"><b>4</b> "Brazilian? …"</div>
<div class="wcard" style="left:108mm;top:132mm;width:62mm;transform:rotate(-1.5deg)"><b>5</b> "Do you sell it …?"</div>'''
    notes = abc(["Customer 1 saw the bars on <b>Minji's</b> channel.", f"Customer 2's favourite flavour is&nbsp;{bl(22)}.", f'Customer 2 says the box is hard to&nbsp;{bl(22)}.', f'Customer 3 says the bars are a bit&nbsp;{bl(22)}.',
                 f"Customer 4 didn't know the bars were&nbsp;{bl(22)}.", f'Customer 5 wants to buy the bars in&nbsp;{bl(22)} stores.'], 1, nums(6))
    return UN.opener2(97, collage, [
        lex(ex(2, 'Listen to five customers. Complete the notes.', 'i', 6, sub='a', audio='9.1', body=notes), 'u9L2a'),
        ex(2, 'Which two comments are the most useful for Verdeo? What should the company do about them?', 'p', 4, sub='b')])

def p98():
    rows = [('campaign', 'a series of planned activities to promote or sell something'), ('target market', 'the people you want to sell to'), ('brand awareness', 'how many people know a brand'),
            ('launch a campaign', 'start a campaign'), ('influencer', 'a person with many online followers who promotes products'), ('reach', 'how many people see an ad or a post'),
            ('engagement', 'likes, comments and shares'), ('conversion rate', 'the percentage of people who buy'), ('free sample', 'a small amount of a product that people can try for free'),
            ('word of mouth', 'people telling friends about a product'), ('lead', 'a person or company that might buy'), ('return on investment (ROI)', 'what you earn compared with what you spend')]
    right = [ex(3, 'Match the words 1–7 with the definitions a–h.', 'i', 4, hs='u9a3', body=mrows([('target market', 'b'), ('brand awareness', 'e'), ('reach', 'c'), ('engagement', 'g'), ('conversion rate', 'f'), ('word of mouth', 'h'), ('lead', 'd'), ('ROI', 'a')],
                ['what you earn compared with what you spend', 'the people you want to sell to', 'how many people see an ad or a post', 'a person or company that might buy', 'how many people know a brand', 'the percentage of people who buy', 'likes, comments and shares', 'people telling friends about a product'])),
             ex(4, "Complete Ji-woo's post with words from the table on the left.", 'i', 5, hs='u9a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Ji-woo Park</b> · Verdeo Korea · team chat</div><div class="db">Our summer&nbsp;{gx("campaign", 17)} starts today! 🎉 Our&nbsp;{gp(1, 14)} market: young office workers in Seoul. We\'re giving out 5,000 free&nbsp;{gp(2, 14)} at subway stations to build brand&nbsp;{gp(3, 17)} fast. Please share this post –&nbsp;{gp(4, 12)} of mouth is everything! PS: last month\'s posts had great&nbsp;{gp(5, 17)}: 9% likes, comments and shares.</div></div>'),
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
        ex(7, 'Underline the correct option in each sentence.', 'i', 5, hs='u9a7', body=abc(ops(['The campaign (<b><u>was launched</u></b> / launched) by our Seoul team in March.', 'The bars (made / were made) in Brazil.', 'She (told / said) me that she loved the yuzu bar.',
            'He said he (has seen / had seen) the video the day before.', 'They told us they (will / would) order more.', 'One customer (said / told) the box was hard to open.', 'The results (were presented / are presented) to the board last week.']), 1, nums(7)) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')]
    right = [box('gr', 'Check the rules', "<p><b>Past passive</b><br>was / were + past participle<br>We use it when the action is more important than the person who did it: <i>The video <b>was posted</b> on Friday.</i><br>Add <i><b>by</b> Minji</i> only if it is important.</p><hr><p><b>Reported speech</b><br>the tense usually moves back:<br>is → was · will → would · saw → had seen · can → could</p><hr><p><b>say</b> (that) …<br><i>She <b>said</b> (that) it was good.</i><br><b>tell</b> + person (that) …<br><i>She <b>told me</b> (that) it was good.</i><br>Pronouns change too: <i>\"<b>I</b> love it.\"</i> → <i>She said <b>she</b> loved it.</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">He told that it was good.</span><span class="ok">He said that it was good.</span><span class="x">She said she will order more.</span><span class="ok">She said she would order more.</span><span class="x">The bars made in Brazil.</span><span class="ok">The bars were made in Brazil.</span><span class="x">She said me …</span><span class="ok">She told me …</span></div>'),
             ex(8, 'Report what the four customers said.', 'p', 5, body=abc(['"It\'s really tasty." <b>One customer said it was really tasty.</b>', f'"The box is hard to open."<div>{bl(54)}</div>', f'"I\'ll buy it again if there\'s a discount."<div>{bl(54)}</div>', f'"I didn\'t know it was Brazilian."<div>{bl(54)}</div>'], 1, nums(4)))]
    return UN.two(99, 'the passive (past) · reported speech', 'Language focus · Grammar', 'It was posted … She said …', left, right)

def p100():
    text = UN.reading_text('Text 9.1 · From a business magazine', 'The small campaign that went big', [
        "When a small tea company in Kenya wanted to sell in Europe, it had a tiny marketing budget. So instead of buying ads, the team sent free samples to two hundred office managers in Berlin and Amsterdam. Each box contained a handwritten card from the farmer who grew the tea.",
        "The results exceeded all expectations. Forty office managers ordered tea for their teams in the first month. Many of them posted photos of the cards online, and the posts were seen by half a million people. A food journalist saw one, called the company and asked if she could visit the farm.",
        "When the marketing director was asked what made the campaign work, she said it wasn't the tea. \"People told us they loved the story,\" she explained. \"They said they felt they knew the farmer.\" The return on investment was more than twelve to one.",
        "The lesson? Reach is not everything. A small campaign with a real story can create something that money often can't buy: word of mouth."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u9a9', body=heads([('The results', 'B'), ('The lesson', 'D'), ('The idea', 'A'), ('The secret', 'C')]))]
    right = [photo('u9-reading', 'A tea farmer in Kenya writing a card next to tea boxes', 'Photorealistic photo, smiling Kenyan tea farmer in his fifties writing a card by hand at a wooden table on a green tea plantation, small tea boxes with simple labels next to him, soft morning light, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u9a10', body=abc(["In paragraph A, why didn't the company buy ads? <b>It had a tiny marketing budget.</b>", 'In paragraph B, what did the journalist ask?', 'In paragraph C, what did customers say they loved?', 'In paragraph A, what was in each box?', 'In paragraph B, how many office managers ordered tea in the first month?'], 1, nums(5))),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u9a11', body=abc(['very small (A) <b>tiny</b>', 'a person who writes for newspapers (B)', 'written by hand (A)', 'was better than (B)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Find two examples of the past passive and three of reported speech in the text. Then tell a partner about a small brand with a big story.</p>')]
    return UN.two(100, 'describing a campaign', 'Reading', 'Small budget, big story', left, right)

def p101():
    ul = table(['', 'Useful expressions'], [
        ['Describing a campaign', 'The aim was to … · We targeted … · Three videos were posted …'],
        ['Results', 'The figures show that … · Sales went up / rose by 65%. · It exceeded our expectations.'],
        ['What people said', 'Customers told us that … · Many said they had … · One customer said she couldn\'t …'],
        ['Starting a pitch', 'Imagine if … · Let me tell you a story. · Last year, …'],
        ['Proof', 'In our test, … · 40% of buyers came back. · One customer told us …'],
        ['Closing', 'So what we\'re proposing is … · Can we start with …? · What would it take for you to say yes?']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo reports the results to Marina. Complete the conversation with the words in the box. Then listen and check.', 'ip', 6, audio='9.2', hs='u9a12', body='<div class="wbox">up · couldn\'t · told · <s>were</s> · said · watched</div>' + dlgs([
        ('MARINA', 'So, Leo, how did the influencer test go?'), ('LEO', f'Better than we expected. Three videos&nbsp;{gx("were", 14)} posted in four weeks. They were&nbsp;{gp(1, 16)} 1.8 million times.'), ('MARINA', 'And sales?'),
        ('LEO', f'Sales went&nbsp;{gp(2, 12)} by 65%. Almost two thirds of customers&nbsp;{gp(3, 14)} they had seen the bars on Minji\'s channel.'),
        ('MARINA', 'Any negative comments?'), ('LEO', f'Some&nbsp;{gp(4, 14)} us it was a bit expensive, and one customer said she&nbsp;{gp(5, 16)} find the bars in convenience stores.')], '15mm')),
        box('str', 'Strategy · Storytelling in sales', '<p>Facts tell, stories sell. Start with a person and a problem (<i>Every morning, Mina has no time for breakfast …</i>), show how your product helps, then add one or two figures as proof. End with a clear next step.</p>')]
    right = [lex(ex(13, 'Numbers and percentages. Listen and underline the number you hear.', 'i', 4, audio='9.3', body=abc(ops(['(<b><u>1.8 million</u></b> / 1.08 million)', '(9.14% / 9.4%)', '(65% / 56%)', '(12,500 / 12,050)', '(3/2 / 2/3)', '(1:5 / 5:1)']), 1, nums(6)) + '<p style="font-size:11.2px;color:#5d6b7e">No -s: <i>two million, five thousand, ten percent</i>. Decimals: <i>point</i>.</p>'), 'u9L13'),
             ex(14, 'Listen again and repeat. Then write six numbers for your partner to say.', 'p', 3, audio='9.3'),
             ex(15, 'Report a campaign in one minute. Use the passive, two numbers and one thing a customer said.', 'p', 8, body='<div class="wbox" style="font-size:12px">Summer sale · 2,000 posters · 4 weeks · visits +32% · "Great prices!" · "The website is slow."</div>' + model('Two thousand posters were put up over four weeks. One customer said the prices were great.'))]
    return UN.two(101, 'talking about results', 'Functional language · Pronunciation', 'The figures show that …', left, right,
                  top=box('ul', 'Useful language · Results and pitching', ul, style='padding-bottom:2mm'), lw='50%')

_c9 = [('#dceefc', 'blue', 'd'), ('#d9f3ec', 'teal', 'c'), ('#fdeacc', 'amber', 'a'), ('#ece4fb', 'purple', 'e'), ('#e7eaef', 'grey', 'b')]
B21 = '<div class="ckey" style="grid-template-columns:repeat(2,1fr)">' + ''.join(f'<div style="grid-template-columns:5mm 7mm 4mm auto"><span class="{"exl" if i == 0 else ""}" style="text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{l if i == 0 else ""}</span><span class="sw" style="background:{c}"></span><span>{n}</span></div>' for i, (c, n, l) in enumerate(_c9)) + '</div>' + abc(['results', 'recommendations', 'what we did', 'aim', 'customer feedback'], 2).replace('repeat(2,1fr)', '1fr 1fr;margin-top:2.6mm', 1)

def p102():
    m = mail('<b>Report</b> · Influencer test, Seoul · <b>To</b> Marina Lopes · <b>From</b> Leo Martins', [
        '<span class="hl1"><b>Aim</b> The aim of the campaign was to build brand awareness among young office workers in Seoul.</span>',
        '<span class="hl2"><b>What we did</b> Three videos were posted by the influencer Minji over four weeks, and 5,000 samples were given out at subway stations.</span>',
        '<span class="hl3"><b>Results</b> Sales in the twenty test stores rose by 65%, and the videos were watched 1.8 million times. ROI: nearly 5:1.</span>',
        '<span class="hl4"><b>Feedback</b> Customers told us that the box was hard to open. Many said they had discovered us on Minji\'s channel.</span>',
        '<span class="hl6"><b>Recommendations</b> We recommend redesigning the box and talking to convenience store chains.</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Cold brew coffee · Lisbon<br>– aim: students know it<br>– May: 3,000 samples, 2 unis + video<br>– video 240k views, sales +38%<br>– "love the taste" / "can is too big"<br>– café: "deliver twice a week?"</div>'
    left = [m, '<div style="height:3.5mm"></div>', ex(21, 'Match each colour in the report above with a part <span style="white-space:nowrap">(a–e)</span>.', 'i', 3, hs='u9a16', body=B21),
            ex(22, 'Underline two more examples of the past passive in the report above.', 'p', 4, body=model('Three videos <u>were posted</u> by the influencer Minji over four weeks.'))]
    right = [box('ul', 'Useful phrases', "<p><b>Aim</b> The aim of the campaign was to …<br><b>What we did</b> … were given out / posted / sent …<br><b>Results</b> Sales rose / fell by … · … was / were seen by …<br><b>Feedback</b> Customers told us that … · Many said (that) … · Some told us they couldn't …<br><b>Recommendations</b> We recommend +&nbsp;‑ing … · We suggest …</p>"),
             box('str', 'Strategy · Headings and numbers', '<p>Busy managers scan reports. Use short headings, put the most important number in the first line of each part, and keep opinions for the recommendations.</p>'),
             ex(23, 'Read the notes. Write a campaign report (about 150 words). Use the five parts of the report on the left.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(103, 'describing results', 'Writing', 'A campaign report', left, right, intro='A short report tells busy readers what you did, what happened and what to do next – in under a minute.')

def p103():
    cb = lambda n, t, on=False: f'<div><span class="ol">{n}</span><span style="display:flex;gap:2mm"><span class="cbx">{"✓" if on else ""}</span><span>{t}</span></span></div>'
    left = [ex(16, 'Look at the photo. Why are Ji-woo and Leo so excited?', 'p', 3),
            ex(17, 'Listen to the episode and tick (✓) the true sentences.', 'i', 4, audio='9.4', hs='u9a20', body='<div class="abc" style="grid-template-columns:1fr;margin-top:1.6mm">' + ''.join(cb(n, t, n == EX) for n, t in zip(nums(6), ["Minji's video was posted on Friday.", 'Ms Han found the video herself.', 'GoMart has 4,000 stores.', 'Leo will meet Ms Han on Wednesday.', 'The video got three million views in a week.', 'The bars sold out in eleven stores.'])) + '</div>'),
            ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='9.4', hs='u9a21', body=lrows_ex(('In the video, Minji is eating a bar on the subway.', True), ['Customers say the bars taste like home.', 'Ms Han asked for a long presentation.', 'Leo already knows Ms Han.', 'Ms Han is the director of new products.']))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 164.', 'i', 4, hs='u9a22', body=abc(["It <b>was</b> posted on Friday night.", f'Hundreds of people said they&nbsp;{bl(20)} to buy the bars.', f'She said the bars&nbsp;{bl(14)} sold out in eleven stores.',
                f'My team&nbsp;{bl(16)} me it was your product.', f'The flavours were&nbsp;{bl(20)} here in Seoul.', f'She said she wanted to&nbsp;{bl(16)} our story.'], 1, nums(6))),
             ex(20, "Discuss. Why does Ms Han want a story, not a product presentation? Write the first sentence of Leo's pitch.", 'g', 5)]
    return UN.connected(102, 9, 'Going viral', "The bars are in twenty Hanbit stores, and the influencer test with Minji is almost finished. It's Monday morning at the small Verdeo office in Seoul. Ji-woo has news.",
        ('u9-connected', 'Ji-woo excitedly showing Leo a viral video on her phone', 'Photorealistic photo, small bright startup office in Seoul, a young Korean woman (Ji-woo) excitedly showing her phone to a Brazilian man in his early thirties (Leo) who looks amazed, a laptop on the desk with a social media page full of comments, boxes of snack bars in yellow packs, morning light, 16:9'),
        left, right, '<p>Episode 10: <i>Final offer</i> – Leo and Rafael negotiate with GoMart. Can they reach a deal?</p>')

T24 = table(['Part', 'Your notes'], [[EXL + '&nbsp; Hook · Imagine if …', 'Imagine if you never had to skip breakfast again.'], ['Story · a customer and a problem', ''], ['Proof · two figures', ''], ['Next step', '']], 't mt wr', ['38%', '62%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p104():
    left = [ex(24, 'Prepare a 60-second pitch for a product (your own idea or a card from your teacher).', 'i', 10, body=T24)]
    right = [ex(25, 'Pitch in groups of four. The others are buyers: after each pitch they say yes or no – and why.', 'g', 10),
             ex(26, 'Feedback. Give stars and choose the best pitch.', 'g', 5, body=stars(['A strong hook', 'A short, clear story', 'Numbers said correctly', 'What customers said (reported speech)', 'A clear next step']))]
    return UN.task(104, 'The 60-second pitch', ('u9-task', 'A young woman pitching to two buyers in a lift', 'Photorealistic wide banner photo, a confident young professional woman talking enthusiastically to two senior business people in a modern glass elevator, holding a tablet, city view behind, candid, 5:1 panoramic'),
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

PAGES = [(n, pg(fn), lab) for n, fn, lab in [(96, p96, 'Opener'), (97, p97, 'Opener'), (98, p98, 'Vocabulary'), (99, p99, 'Grammar'), (100, p100, 'Reading'),
         (101, p101, 'Functional language & pronunciation'), (102, p103, 'Connected · Ep. 9'), (103, p102, 'Writing'), (104, p104, 'Real-world task'), (105, p105, 'In a nutshell')]]

import reviews as _rv
_rv.H.update(ex=ex, abc=abc, nums=nums, gx=gx, EXL=EXL, model=model)
PAGES = PAGES + [(n, pg(fn), lab) for n, fn, lab in _rv.pages(_rv.R3)]
