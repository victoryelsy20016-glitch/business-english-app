from ukit import *
from tfkit import lrows


UN = Unit(8, 'Products & Services', 86)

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
def lrow(i, ans, t, w='5mm'):
    """Answer box first (EX filled in), then the text; the rest numbered from 1."""
    return f'<div style="align-items:center;gap:2mm"><span class="{"exl" if i == 0 else ""}" style="flex:0 0 {w};text-align:right">{"EX" if i == 0 else f"{i}."}</span><span class="lbox{" x" if i == 0 else ""}">{ans if i == 0 else ""}</span><span>{t}</span></div>'
def lbox_list(rows, gap='1.6mm'):
    return f'<div class="abc" style="grid-template-columns:1fr;gap:{gap};margin-top:2.4mm">' + ''.join(lrow(i, a, t) for i, (t, a) in enumerate(rows)) + '</div>'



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


def ops(L):
    return [re.sub(r'\(([^()]* / [^()]*)\)', lambda m: '(' + m.group(1).replace(' / ', '&nbsp;/&nbsp;') + ')', t) for t in L]

def p86():
    card = card_doc('Product card · Verdeo Korea', 'The Korean range', [
        '<b>Flavours</b> sesame & honey · yuzu · black rice', '<b>Size</b> 40 g bar · 10 g protein · no added sugar', '<b>Shelf life</b> 9 months',
        '<b>Packaging</b> recyclable paper, resealable', '<b>Price point</b> under ₩2,000'])
    return UN.opener1(86, ['describing products', 'comparing options', 'explaining features and benefits', 'giving a product demo'],
        'Products & Services', 'Made for<br>you',
        ('u8-hero', 'Snack bars in colourful packs on a modern store shelf', 'Photorealistic editorial photo, modern Korean convenience store shelf with neat rows of healthy snack bars in colourful recyclable paper packs (green, yellow, purple), a young shopper picking one up and reading the label, bright clean light, shallow depth of field, 3:2', 'center 45%'),
        card, [
        ex(1, 'Look at the photo. What do you look at first when you buy a snack?', 'p', 3, sub='a'),
        ex(1, 'Read the product card. Then answer the questions.', 'i', 3, sub='b', hs='u8a1b', body=abc(['How many flavours are there? <b>Three.</b>', 'How much does each bar weigh?', 'What is the shelf life?', 'What is the packaging made of?'], 1, nums(4))),
        ex(1, 'Describe a product you love. Why is it better than the others?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:78mm')

T2A = table(['Product', 'Compared with …', 'Comparison', 'Benefit'], [[EXL + '&nbsp; A Chair', 'the old model', 'slightly more expensive', 'you can sit well all day'], ['B Cloud plan', 'the big names', '', ''], ['C Headphones', 'the basic ones', '', '']],
            't mt wr', ['19%', '21%', '30%', '30%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p87():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u8-chair', 'A modern ergonomic office chair', 'Photorealistic product photo, modern ergonomic office chair in dark grey with adjustable arms and headrest, in a bright minimalist office, soft natural light, 4:3')}<div class="cap"><b>A</b> · The ErgoMax chair</div></div>
<div class="tag" style="left:104mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:106mm;top:37mm;width:89mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">CloudPlus · Plans</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div>Basic · 1 TB · €4.99 / month</div><div><b>Plus · 2 TB · €4.99 / month</b> ★ best value</div><div>Pro · 5 TB · €11.99 / month</div>
  <div style="color:#5d6b7e;margin-top:1mm">Bank-level security · all devices</div></div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u8-headphones', 'A woman working with noise-cancelling headphones on a plane', 'Photorealistic photo, young businesswoman working on a laptop on a plane wearing large noise-cancelling headphones, calm and focused, window light, 4:3')}<div class="cap"><b>C</b> · QuietPro headphones</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Feature → <b>so / which means</b><br>→ benefit!<br>light → you can take it<br>everywhere ✓</div>'''
    return UN.opener2(87, collage, [
        lex(ex(2, 'Listen to three product descriptions. Complete the table below.', 'i', 6, sub='a', audio='8.1', body=T2A), 'u8L2a'),
        ex(2, 'Which product would you buy? And why?', 'p', 4, sub='b')])

# ex 3 · nouns and adjectives (the EX row is done; the words in the box are mixed)
B3 = ('<div class="wbox">compact · <s>feature</s> · shelf life · eco-friendly · range · <s>durable</s> · benefit · lightweight · ingredients · user-friendly</div>'
      + table(['Nouns · <i>a / the …</i>', "Adjectives · <i>It's …</i>"], [[EXL + '&nbsp; feature', 'durable'], ['', ''], ['', ''], ['', ''], ['', '']], 't mt wr free', ['50%', '50%'])
      .replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1))

def p88():
    rows = [('feature', 'something a product has or does'), ('benefit', 'how a feature helps the customer'), ('ingredients', 'the things a food is made from'), ('shelf life', 'how long a product can be kept before it goes bad'),
            ('price point', 'the price at which a product is sold'), ('range', 'a set of similar products from one company'), ('value for money', 'good quality for the price'),
            ('durable', 'strong and able to last a long time'), ('user-friendly', 'easy to use'), ('eco-friendly', 'not harmful to the environment'), ('lightweight · compact', 'not heavy · small and easy to carry'),
            ('unique selling point (USP)', 'the feature that makes a product different from others')]
    right = [ex(3, 'Write the words in the box in the correct column of the table below.', 'i', 4, hs='u8a3', body=B3),
             ex(4, 'Complete the online review with words from the table on the left.', 'i', 5, hs='u8a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>★★★★★</b> Anna, Lisbon · <i>Urban backpack</i></div><div class="db">It\'s the most&nbsp;{gx("durable", 17)} bag I\'ve ever had – it\'s ten years old! The zips are very&nbsp;{gp(1, 17)} – even my mum can use them. Great value for&nbsp;{gp(2, 14)} at only €35. My favourite&nbsp;{gp(3, 14)} is the hidden pocket, and the biggest&nbsp;{gp(4, 14)} is that I never lose my keys now. It\'s also&nbsp;{gp(5, 17)}: it\'s made from recycled bottles.</div></div>'),
             ex(5, 'Describe an object without saying its name. Use three words from the table on the left. Your partner guesses what it is.', 'p', 5)]
    return UN.vocab(88, 'product features', 'What makes it special?', rows,
        ('Quality and price', 'In some markets, a high price means high quality, and customers don\'t trust cheap products. In others, value for money is everything. Some customers pay more for a famous brand; others prefer local products. What do people in your country pay more for?'), right)

# ex 7 · one mistake in each sentence (none of them is in the "Common errors" box)
_err = [('This bar is <s>more healthy</s> than a chocolate bar.', 'healthier'), ('The new model is by far cheaper than the Pro.', None),
        ("It's the popularest flavour in Korea.", None), ("This plan is slightly more cheaper than last year's.", None),
        ('Our delivery is faster that theirs.', None), ("It's the lighter bag we've ever made.", None), ("The basic model isn't as fast like the Pro.", None)]
def _erow(i, t, a):
    ans = f'<b>{a}</b>' if i == 0 else bl(34)
    return f'<div><span class="ol{" exl" if i == 0 else ""}" style="padding-top:.5mm">{"EX" if i == 0 else f"{i}."}</span><span>{t}<br>→&nbsp;{ans}</span></div>'
B7 = '<div class="abc" style="grid-template-columns:1fr;gap:1.2mm;margin-top:2mm">' + ''.join(_erow(i, t, a) for i, (t, a) in enumerate(_err)) + '</div>'

def p89():
    left = [ex(6, 'Read the sentences in the table below. Then underline the correct option in each rule.', 'ip', 6, hs='u8a6', body=table(['Comparatives and superlatives', '(not) as … as'], [
        ['The new bar is <b>much healthier than</b> a chocolate bar.', "It's <b>as good as</b> the original."],
        ["It's <b>slightly more expensive</b>, but <b>far better</b>.", "It's <b>nearly as sweet as</b> the old one."],
        ["It's <b>by far the best-selling</b> flavour.", "The basic model <b>isn't as fast as</b> the Pro."],
        ['This is <b>the lightest</b> bag we\'ve ever made.', "It's <b>not quite as cheap as</b> theirs."]], 't mt') +
        abc(ops(['Short adjectives form the comparative with (<b><u>‑er</u></b> / more).', 'Long adjectives form the comparative with (‑er / more).', 'We form the superlative of a short adjective with (the most / the + ‑est).',
             '(Much / Slightly) shows a big difference.', "<i>It isn't as sweet as the original</i> means it is (sweeter / less sweet).", 'The superlative of <i>good</i> is (the best / the most good).']), 1, nums(6))),
        ex(7, 'Each sentence has one mistake. Find it and correct it.', 'i', 5, hs='u8a7', body=B7 + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')]
    right = [box('gr', 'Check the rules', "<p><b>Comparatives</b><br>short adjectives: <i>cheap<b>er</b>, light<b>er</b>, bigg<b>er</b>, heal<b>thier</b></i><br>long adjectives: <i><b>more</b> expensive</i></p><hr><p><b>Superlatives</b><br><i><b>the</b> cheap<b>est</b>, <b>the most</b> popular</i><br>irregular: <i>good – better – the best · bad – worse – the worst · far – further – the furthest</i></p><hr><p><b>Modifiers</b><br>big difference: <i><b>much / far / a lot</b> better</i><br>small difference: <i><b>slightly / a bit / a little</b> cheaper</i><br>superlatives: <i><b>by far / easily</b> the best</i></p><hr><p><b>(not) as … as</b><br><i>It's <b>as</b> good <b>as</b> … · It <b>isn't as</b> cheap <b>as</b> …</i><br><i>nearly as / not quite as</i> = a small difference</p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">It\'s very cheaper.</span><span class="ok">It\'s much cheaper.</span><span class="x">more cheap than</span><span class="ok">cheaper than</span><span class="x">as good than</span><span class="ok">as good as</span><span class="x">the most good</span><span class="ok">the best</span></div>'),
             ex(8, 'Compare the three phones. Write five sentences with <i>much, slightly, by far</i> and <i>(not) as … as</i>.', 'p', 5, body=table(['', 'X1', 'X2', 'Pro'], [['Price', '€299', '€449', '€999'], ['Battery', '20 h', '22 h', '30 h'], ['Camera', '★★', '★★★', '★★★★★'], ['Weight', '160 g', '170 g', '210 g']], 't mt') + model('The X1 is <b>much</b> cheaper than the Pro.'))]
    return UN.two(89, 'comparatives and superlatives · (not) as … as', 'Language focus · Grammar', 'Much better, slightly cheaper', left, right)

# ex 9 · which paragraph? (the answers are mixed; one paragraph is used twice)
B9 = lbox_list([('… gives two phrases you can use to explain a benefit?', 'C'), ('… mentions how long people watch a demo?', None), ('… uses a famous example from a professor?', None),
                ('… compares two sellers talking about the same feature?', None), ('… says you should not show every feature?', None)])

def p90():
    text = UN.reading_text('Text 8.1 · From a sales training blog', "Don't sell the drill – sell the hole", [
        "A famous marketing professor once said that people don't want a drill. They want a hole in the wall – or rather, a picture on the wall. In other words, customers don't buy features. They buy what those features do for them.",
        "Imagine two sellers. The first says: \"This laptop has 32 gigabytes of memory.\" The second says: \"You can have twenty programs open and it never slows down.\" They are talking about the same feature, but only the second seller is speaking the customer's language – the language of benefits.",
        "The best product demos follow three steps. First, find out what the customer needs. Second, show only the two or three features that answer that need – not all twenty. Third, translate each feature into a benefit with a simple phrase such as \"which means that …\" or \"so you can …\".",
        "And keep it short. In one study of online product demos, viewers stopped watching after an average of two and a half minutes. If they haven't seen a clear benefit by then, you have probably lost them – however good your product is."])
    left = [text, '<div style="height:3.4mm"></div>' + ex(9, 'Read the text. Which paragraph (A–D) …', 'i', 4, hs='u8a9', body=B9)]
    right = [photo('u8-reading', 'A salesperson showing a laptop to a customer in a store', 'Photorealistic photo, friendly young salesperson showing a thin laptop to an interested middle-aged customer in a modern electronics store, both smiling, pointing at the screen, bright light, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Read the text again. True or false?', 'i', 5, hs='u8a10', body=lrows_ex(('The two sellers talk about different features.', False), [
                 'The second seller speaks the customer\'s language.', 'A good demo shows every feature.', 'The professor says customers want the drill.',
                 'First, find out what the customer needs.', 'You should show a clear benefit early.'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u8a11', body=abc(['a tool for making holes (A) <b>drill</b>', 'people who watch something (D)', 'gets slower (B)', 'change into other words (C)'], 1, nums(4))),
             box('tip', 'Over to you', '<p>Choose a product you sell, use or know well. Translate three of its features into benefits: <i>It has …, which means you can …</i></p>')]
    return UN.two(90, 'explaining features and benefits', 'Reading', 'Sell the hole', left, right)

def p91():
    ul = table(['', 'Useful expressions'], [
        ['Starting a demo', 'Let me show you how it works. · I\'d like to show you our new …'],
        ['Features', 'It has … · It comes with … · It\'s made of / from …'],
        ['Features → benefits', '…, which means (that) … · …, so you can … · What this means for you is …'],
        ['Comparing', "It's much lighter than … · It's just as … as … · It's by far the …"],
        ['Checking interest', 'Is this something you could use? · How does that sound?'],
        ['Handling questions', "That's a good question. · Let me show you. · I'll find out and get back to you."]], 't keycol', ['27%', '73%'])
    ph = ['your stores waste less food', 'a bit smaller', '<s>because Korean customers told us they prefer that</s>', 'we can keep the price under two thousand won', "That's much longer than", 'a smaller bar is the perfect snack']
    left = [ex(12, 'Ji-woo presents the new flavours to Yuna. Complete the conversation with the phrases from the box. Then listen and check.', 'ip', 6, audio='8.2', hs='u8a12', body='<div class="wbox" style="line-height:1.7">' + ' · '.join(f'<span style="white-space:nowrap">{x}</span>' for x in ph) + '</div>' + dlgs([
        ('JI-WOO', 'So, Yuna, these are our three Korean flavours: sesame and honey, yuzu, and black rice.'), ('YUNA', 'Interesting. How are they different from the bars you sell in Brazil?'),
        ('JI-WOO', f"They're less sweet, {EX} <b>because Korean customers told us they prefer that</b>. And the bars are&nbsp;{gp(1, 20)} – forty&nbsp;grams instead of&nbsp;fifty."), ('YUNA', 'Why smaller?'),
        ('JI-WOO', f'People here eat them between meals, so&nbsp;{gp(2, 40)}. It also means&nbsp;{gp(3, 44)}.'),
        ('YUNA', "That's important for us. And the shelf life?"), ('JI-WOO', f"Nine months. {gp(4, 30)} most fresh snacks, so&nbsp;{gp(5, 38)}.")], '14mm')),
        box('str', 'Strategy · Features vs benefits', '<p>A <b>feature</b> is a fact about the product (<i>40 grams</i>). A <b>benefit</b> is what it means for the customer (<i>the perfect size between meals</i>). Customers remember benefits – so always answer the question <i>So what?</i></p>')]
    right = [lex(ex(13, 'Stress in compound nouns. Listen and underline the stressed word in each compound noun.', 'i', 4, audio='8.3', body=abc(['<b><u>shelf</u></b> life', 'price point', 'snack bar', 'trade fair', 'customer service', 'sales team'], 1, nums(6)) + '<p style="font-size:11.2px;color:#5d6b7e">In most compound nouns, the first word is stressed: <i>SHELF life</i>.</p>'), 'u8L13'),
             ex(14, 'Listen again and repeat. Then make sentences with three compound nouns from the unit.', 'p', 3, audio='8.3'),
             ex(15, 'Mini-demo. Choose an object from your bag. Present it in one minute: two features, two benefits and one comparison.', 'p', 8, body=model('This pen has a soft grip, which means you can write for hours. It\'s much cheaper than …'))]
    return UN.two(91, 'giving a product demo', 'Functional language · Pronunciation', 'What this means for you is …', left, right,
                  top=box('ul', 'Useful language · Giving a product demo', ul, style='padding-bottom:2mm'), lw='50%')

B21 = '<div class="wbox">' + ' · '.join(w.replace(' ', '&nbsp;') for w in ['the resealable paper pack', 'Try all three flavours', '<s>a light, fresh snack</s>', 'With 10 g of protein', 'less sweet than', 'The 40 g size']) + '</div>'

def p92():
    m = mail('<b>Hanbit Foods online shop</b> · Product page', [
        f'Meet the Verdeo Yuzu Bar –&nbsp;{gx("a light, fresh snack", 36)} made for busy days in Seoul.',
        f'{gp(1, 34)} and no added sugar, it keeps you going between meals.&nbsp;{gp(2, 28)} fits in any pocket, and&nbsp;{gp(3, 40)} means you can eat half now and half later.',
        f"It's&nbsp;{gp(4, 26)} most snack bars, but just as tasty – and it's much better for you than a chocolate bar.",
        f'{gp(5, 38)} – now in Hanbit stores and online.'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.6px;margin:2.4mm 0 4mm;width:96%">AirLite backpack<br>– 900 g (most laptop bags 1.5 kg)<br>– padded pocket for a 16-inch laptop<br>– waterproof, recycled bottles<br>– 5-year guarantee · €79</div>'
    left = [m, '<div style="height:3.5mm"></div>', ex(21, 'Complete the product page above with the phrases in the box.', 'i', 3, hs='u8a16', body=B21),
            ex(22, 'Underline two more phrases in the product page above that turn a feature into a benefit.', 'p', 4, body=model('… and no added sugar, it <u>keeps you going between meals</u>.'))]
    right = [box('ul', 'Useful phrases', "<p><b>Introducing</b> Meet the … · Introducing … – the perfect … for …<br><b>Features → benefits</b> With …, it … · …, which means … · …, so you can …<br><b>Comparing</b> It's much … than … · It's just as … as … · It's by far the …<br><b>Call to action</b> Try it now. · Order today and get … · Now available in …</p>"),
             box('str', 'Strategy · Write for scanners', '<p>Online, people scan before they read. Start with the name and the main benefit, use short sentences, write numbers as figures (<i>10 g, 5 years</i>) and finish with one clear call to action.</p>'),
             ex(23, 'Read the notes. Write a product description (100–120 words). Follow the product page on the left: name, features and benefits, a comparison and a call to action.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(93, 'describing products', 'Writing', 'A product description', left, right, intro='A good product description tells customers three things quickly: what it is, why it\'s better and what to do next.')

# ex 17 · who says it? (not in the order of the episode)
B17 = lbox_list([('"He\'s … not easy to impress."', 'Y'), ('"Recyclable paper, and the pack closes again."', None), ('"Every company says \'healthy\'."', None),
                 ('"Then let\'s keep it simple."', None), ('"Five stores isn\'t enough, Yuna."', None), ('"Yes, Mr Park."', None), ('"You won\'t regret it."', None)], '1.2mm')

def _lowph(h): return h.replace('height:66mm;margin-bottom:4.4mm', 'height:50mm;margin-bottom:4mm', 1)

def p93():
    left = [ex(16, 'Look at the photo. Who do you think the older man is? How does Ji-woo feel?', 'p', 3),
            ex(17, 'Listen to the episode. Who says it? Write Y (Yuna), L (Leo), J&nbsp;(Ji-woo) or P&nbsp;(Mr&nbsp;Park).', 'i', 4, audio='8.4', hs='u8a20', body=B17),
            ex(18, 'Listen again. True or false? Then do activity 19.', 'i', 5, audio='8.4', hs='u8a21', body=lrows_ex(('Mr Park has thirty minutes.', False), ['Mr Park likes people who admit mistakes.', 'Yuna is not at the meeting.', 'Hanbit already sells the bars in twenty stores.', 'Ji-woo starts the presentation.']))]
    right = [ex(19, 'Complete what they say. Then check your answers in the audioscript on page 163.', 'i', 4, hs='u8a22', body=abc(["It's <b>fresher</b> than I expected.", f'What this&nbsp;{bl(20)} for your customers is a healthy snack.', f'Our bar is&nbsp;{bl(22)} cheaper than the imported brands.',
                f"… but it's just as&nbsp;{bl(18)}.", f"It's the&nbsp;{bl(18)} one made for this market.", f'Leave me a&nbsp;{bl(18)}.'], 1, nums(6))),
             ex(20, 'Discuss. Why do you think Mr Park says yes? Would you have said yes? Explain why / why not.', 'g', 5)]
    return _lowph(UN.connected(92, 8, 'The taste test', "The Korean bars arrived on time, and Leo has moved to Seoul for six months to lead the launch. Yuna's five test stores are selling well, and she wants a bigger order. Now Leo and Ji-woo are at Hanbit Foods' head office. Yuna has invited someone important.",
        ('u8-connected', 'Ji-woo presenting snack bars to a serious older Korean man and Yuna', 'Photorealistic photo, meeting room at a Korean food company head office, a confident young Korean woman (Ji-woo) presenting snack bars on a plate, a serious Korean man in his sixties in a dark suit (Mr Park) tasting one with a thoughtful face, a Korean woman in her thirties (Yuna) and a Brazilian man in his early thirties (Leo) watching, natural light, 16:9'),
        left, right, '<p>Episode 9: <i>Going viral</i> – an influencer posts a video about Verdeo, and suddenly everybody wants the bars.</p>'))

T24 = table(['', 'Feature', '→ which means / so you can …'], [[EXL, 'it has 10 g of protein', 'which means you can stay full between meals'], ['1', '', ''], ['2', '', ''], ['3', '', '']], 't mt wr', ['11%', '37%', '52%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

T26 = table(['Group · product', 'Votes', 'Best benefit you heard'], [[EXL + '&nbsp; SmartBottle', '3', 'it reminds you to drink, so you never feel tired'], ['', '', ''], ['', '', ''], ['', '', '']], 't mt wr', ['30%', '14%', '56%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)

def p94():
    left = [ex(24, 'Prepare. Choose a product. Write three features and a benefit for each. Then write one comparison with a competitor.', 'g', 10, body=T24 + f'<p style="margin-top:3mm;font-size:12.4px"><b>Comparison</b>&nbsp;&nbsp;<i>It\'s much … than …</i></p><div style="margin-top:5mm">{bl(78)}</div>')]
    right = [ex(25, 'Present your demo in two minutes. A "tough buyer" from another group asks two questions.', 'g', 12),
             ex(26, "Vote. You are the retail chain's buyers. Vote for one demo – not your own – and write the best benefit you heard. Then compare the results. Which product wins? And why?", 'g', 5, body=T26)]
    return UN.task(94, 'The two-minute demo', ('u8-task', 'A young team presenting a product to buyers at a table', 'Photorealistic wide banner photo, three young entrepreneurs presenting a small product prototype to two buyers across a table, one holding the product up, the buyers taking notes, bright modern office, candid, 5:1 panoramic'),
        '<b>Scenario</b> A big retail chain is looking for new products. You have two minutes with their buyer. <b>Your mission:</b> show the product, turn features into benefits, compare it with the competition and answer tough questions.',
        [('Prepare', '10 min'), ('Demo', '2 min each'), ('Questions', '2 min'), ('Vote', '5 min')], left, right)

def p95():
    return UN.nutshell(95, [
        ('Product features', 'feature · benefit · shelf life · price point · range · value for money · durable · user-friendly · eco-friendly'),
        ('Giving a demo', 'Let me show you how it works. · It comes with … · It\'s made of …'),
        ('Features → benefits', '…, which means … · …, so you can … · What this means for you is …'),
        ('Comparing', "It's much lighter than … · It's just as good as … · It's by far the best …"),
        ('Questions', "That's a good question. · I'll find out and get back to you.")],
        'Comparatives and superlatives', [['comparative', 'cheap<b>er</b> than · <b>more</b> expensive than'], ['superlative', '<b>the</b> cheap<b>est</b> · <b>the most</b> popular'],
        ['modifiers', '<b>much / far</b> better · <b>slightly</b> cheaper · <b>by far</b> the best'], ['(not) as … as', '<b>as</b> good <b>as</b> · <b>not as</b> cheap <b>as</b>']],
        'no <i>very</i> with comparatives · good – better – the best',
        'Interactive exercises for this unit: product words, comparatives, the sales blog and Episode 8.',
        ['describe a product and its features.', 'compare products with comparatives, superlatives and (not) as … as.', 'show big and small differences with much, slightly and by far.',
         'turn features into benefits for the customer.', 'give a short product demo and answer questions.', 'write a clear product description.'])

PAGES = [(n, pg(fn), lab) for n, fn, lab in [(86, p86, 'Opener'), (87, p87, 'Opener'), (88, p88, 'Vocabulary'), (89, p89, 'Grammar'), (90, p90, 'Reading'),
         (91, p91, 'Functional language & pronunciation'), (92, p93, 'Connected · Ep. 8'), (93, p92, 'Writing'), (94, p94, 'Real-world task'), (95, p95, 'In a nutshell')]]
