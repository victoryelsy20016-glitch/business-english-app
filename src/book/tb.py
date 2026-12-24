"""Teacher's Book pages (PDF) for a unit: overview, notes for each SB page, photocopiables, test and key."""
import html, os, re
from kit import CSS, ICONS, box, table

TCSS = CSS + r"""
.tb .bd{top:19mm}
.sbt{display:flex;align-items:center;gap:3mm;margin:0 0 4mm}
.sbt .pg{background:#1ea898;color:#fff;font:800 10.4px Montserrat;border-radius:1.4mm;padding:1.2mm 2.4mm}
.sbt h2{font:800 20px Montserrat;color:#16223c}
.thumb{float:left;width:82mm;margin:0 6mm 3mm 0;text-align:center;font-size:10px;color:#7b8796}
.thumb img{width:100%;display:block;border:1px solid #e3e6ea;box-shadow:0 1mm 3mm rgba(0,0,0,.12);margin-bottom:1.4mm}
.ti{margin:0 0 3.2mm;overflow:hidden}
.ti .th{display:flex;align-items:baseline;gap:2mm;margin-bottom:1mm}
.ti .tn{flex:0 0 auto;min-width:6mm;height:6mm;border-radius:3mm;background:#2a6fd6;color:#fff;font:800 10.4px/6mm Montserrat;text-align:center;padding:0 1.2mm;align-self:center}
.ti .tt{font:700 13px Montserrat;color:#16223c;flex:1}
.ti .tm{font-size:10px;color:#7b8796;white-space:nowrap}
.ti p{font-size:11.6px;line-height:1.55;margin:0 0 1.4mm}
.ans{background:#fffbf3;border-left:1mm solid #e8a038;padding:1.8mm 2.6mm;font-size:11.4px;line-height:1.55;margin:1.4mm 0}
.xt{background:#edf4fe;padding:1.8mm 2.6mm;font-size:11.2px;line-height:1.5;margin:1.4mm 0;border-radius:1mm}
.k{font:800 9.4px Montserrat;letter-spacing:.2em;margin-right:1.6mm}
.ans .k{color:#b9761f}.xt .k{color:#2a6fd6}
.tbx{clear:both;border-radius:2.4mm;padding:3mm 3.6mm;margin:3mm 0;font-size:11.6px;line-height:1.55}
.tbx .bh{font:800 10.6px Montserrat;letter-spacing:.18em;text-transform:uppercase;margin-bottom:1.4mm}
.tbx.bc{background:#13223a;color:#eef2f6}.tbx.bc .bh{color:#f0b65c}
.tbx.st{background:#edf4fe}.tbx.st .bh{color:#2a6fd6}
.tbx.ul{background:#f1faf8;border:1.2px solid #1ea898}.tbx.ul .bh{color:#13806f}
.tbx.tip{background:#f4f6f9}
.ov h1{margin-bottom:1.4mm}.ov .lead{font-size:12.2px;color:#4d5a6b;margin-bottom:3.6mm;line-height:1.55}
.pcs{display:grid;gap:0;border:1.2px dashed #8a95a3;margin:2.4mm 0 3mm}
.pcs>div{border:1.2px dashed #8a95a3;padding:3mm 3.4mm;font-size:11.4px;line-height:1.5}
.pcs b{font:700 12.4px Montserrat}
.pcs .ph{color:#2a6fd6;margin-top:1mm;font-size:10.8px}
.sec{display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.4px solid #16223c;margin:4mm 0 1.4mm;padding-bottom:.6mm}
.sec b{font:700 14px Montserrat}.sec span{font:700 12px Montserrat;color:#5d6b7e}
.ins{font-size:10.6px;color:#5d6b7e;margin-bottom:1.6mm}
.tq{display:grid;grid-template-columns:1fr 1fr;gap:.8mm 7mm;font-size:11.6px;line-height:1.5}
.tq>div{display:flex;gap:1mm}.tq .qn{flex:0 0 5.4mm}
.pcs .sm{font-size:10.4px;color:#5d6b7e}.box p.sm{font-size:10.6px;color:#5d6b7e}
.nm{display:flex;gap:6mm;font-size:11px;margin:1mm 0 2mm}.nm div{border-bottom:1px solid #9aa5b1;flex:1;padding-bottom:1mm}
.kb{border-radius:2.4mm;padding:3mm 3.6mm;margin:0 0 3mm;font-size:11.6px;line-height:1.55}
"""

def tpage(num_label, unit_no, side, body, extra_cls=''):
    return (f'<div class="page tb {side} {extra_cls}"><div class="hd"><div class="nb">T</div><div class="ln"></div><div class="lb">Teacher\'s notes</div></div>'
            f'<div class="bd">{body}</div><div class="ft"><div class="pn">{num_label}</div><div class="tx">Business English in Practice · Teacher\'s Book · Unit {unit_no}</div></div></div>')

def overview_html(u, title, ov):
    glance = ''.join(f'<tr><td>{a}</td><td>{html.escape(b)}</td></tr>' for a, b in ov['glance'])
    plan = ''.join(f'<tr><td>{a}</td><td>{b}</td><td>90 min</td></tr>' for a, b in ov['plan'])
    before = ''.join(f'<li>{b}</li>' for b in ov['before'])
    wt, wb = ov['warmer']
    return (f'<div class="kicker">Unit {u} · Overview</div><h2 class="title">{html.escape(title)}</h2>\n<p class="lead">{ov["lead"]}</p>\n'
            f'<table class="t ovt"><colgroup></colgroup><thead><tr><th>Unit at a glance</th><th></th></tr></thead><tbody>{glance}</tbody></table>\n'
            f'<div class="cols">\n<div class="col">\n<div class="kicker" style="color:#2a6fd6">Suggested lesson plan · 3 × 90 min</div>\n'
            f'<table class="t plan"><colgroup><col style="width:17%"/><col style="width:63%"/><col style="width:20%"/></colgroup><thead><tr><th></th><th>Content</th><th>Time</th></tr></thead><tbody>{plan}</tbody></table>\n<p class="plannote" style="font-size:.82em;color:#5d6b7e;margin:.5em 0">Times in the notes are working time only (about 2.5 hours per unit). The plan leaves room for lead-ins, the audio, feedback and checking.</p>\n'
            f'<div class="box st"><div class="bh">Shorter course?</div><p>{ov["short"]}</p></div>\n</div>\n<div class="col">\n'
            f'<div class="box tip"><div class="bh">Before you start</div><ul style="margin:0;padding-left:4mm">{before}</ul></div>\n'
            f'<div class="box ul"><div class="bh">{wt}</div>{wb}</div>\n</div>\n</div>')

def overview_page(u, title, ov, tnum):
    glance = ''.join(f'<tr><td class="k" style="width:30%">{a}</td><td>{html.escape(b)}</td></tr>' for a, b in ov['glance'])
    plan = table(['', 'Content', 'Time'], [[f'<b>{a}</b>', b, '90 min'] for a, b in ov['plan']], 't', ['17%', '63%', '20%'])
    before = '<ul style="padding-left:4.4mm">' + ''.join(f'<li>{b}</li>' for b in ov['before']) + '</ul>'
    wt, wb = ov['warmer']
    body = (f'<div class="ov"><div class="kick">Unit {u} · Overview</div><h1>{html.escape(title)}</h1><div class="lead">{ov["lead"]}</div>'
            f'<table class="t"><tr><th colspan="2">Unit at a glance</th></tr>{glance}</table><div style="height:4mm"></div>'
            f'<div class="cols"><div class="col"><div class="kick" style="color:#2a6fd6;margin-bottom:1.6mm">Suggested lesson plan · 3 × 90 min</div>{plan}<p style="font-size:8.2px;color:#5d6b7e;margin:1.2mm 0 0">Times in the notes are working time only (about 2.5 hours per unit). The plan leaves room for lead-ins, the audio, feedback and checking.</p><div style="height:2.4mm"></div>'
            f'{box("str", "Shorter course?", "<p>" + ov["short"] + "</p>")}</div>'
            f'<div class="col">{box("tip", "Before you start", before)}{box("ul", wt, wb)}</div></div></div>')
    return tpage(tnum, u, 'odd', body)

def notes_page(u, sbnum, data, img, tnum, side):
    items = ''
    boxes = ''
    for i in data['items']:
        if 'box' in i:
            boxes += f'<div class="tbx {i["box"]}"><div class="bh">{html.escape(i["title"])}</div>{i["body"]}</div>'
        elif not i['title']:
            items += f'<div class="ti">{i["body"]}</div>'
        else:
            items += (f'<div class="ti"><div class="th"><span class="tn">{i["n"]}</span><span class="tt">{html.escape(i["title"])}</span>'
                      f'<span class="tm">{html.escape(i["meta"])}</span></div>{i["body"]}</div>')
    body = (f'<div class="sbt"><span class="pg">SB p. {sbnum}</span><h2>{html.escape(data["title"])}</h2></div>'
            f'<div class="thumb"><img src="file://{img}">Student\'s Book page {sbnum}</div>{items}{boxes}')
    return tpage(tnum, u, side, body)

def pc_no(sec):
    m = re.match(r'Photocopiable (\d+)', sec[0]); return m.group(1) if m else ''

def pc_answers(pcs):
    """Answer boxes for the photocopiables that have one right answer: (title, html). They go on the test's answer-key page."""
    out = []
    for key in ('a', 'b'):
        sec = pcs[key]; opts = sec[4] if len(sec) > 4 else {}
        if opts.get('answers'):
            out.append((f'Photocopiable {pc_no(sec)} · {opts.get("answers_title", "Answers")}', opts['answers']))
        elif 'match-up' in sec[1].lower():
            pairs = ' · '.join(html.escape(a + (' → ' if a[-1:] in '.?!"' else ' ') + b) for a, b in sec[3])
            note = f' <span class="sm">{html.escape(opts["note"])}</span>' if opts.get('note') else ''
            out.append((f'Photocopiable {pc_no(sec)} · Answers', f'<p>{pairs}{note}</p>'))
    return out

def photocopiable_page(u, pcs, tnum, side, key_page=None):
    """pcs['a'], pcs['b'] = (kicker, title, instruction, cards[, options]). Cards are (title, text[, phrases]) tuples;
    with options {'html': True} they are ready-made HTML cells. Other options: 'cols' (default 2), and for the answer key
    'answers' (HTML), 'answers_title', 'note'. A title with "match-up" makes two-halves cards, printed out of order."""
    out = ''
    for key in ('a', 'b'):
        sec = pcs[key]; kick, title, ins, cards = sec[:4]; opts = sec[4] if len(sec) > 4 else {}
        cols = opts.get('cols', 2); cells = ''
        if opts.get('html'):
            cells = ''.join(f'<div>{c}</div>' for c in cards); cards = []
        elif 'match-up' in title.lower():
            rights = [c[1] for c in cards]; rights = rights[3:] + rights[:3]
            cells = ''.join(f'<div><b>{html.escape(c[0])}</b></div><div>{html.escape(r)}</div>' for c, r in zip(cards, rights))
            cards = []
        for c in cards:
            if len(c) == 3:
                cells += f'<div><b>{html.escape(c[0])}</b><br>{html.escape(c[1])}<div class="ph">{html.escape(c[2])}</div></div>'
            else:
                cells += f'<div><b>{html.escape(c[0])}</b> {html.escape(c[1])}</div>' if len(c[0]) < 20 and not c[1][:1].islower() else f'<div><b>{html.escape(c[0])}</b> … {html.escape(c[1])}</div>'
        out += (f'<div class="kick">{html.escape(kick)}</div><h1 style="font-size:24px">{html.escape(title)}</h1><div class="ins">{ins if opts.get("html") else html.escape(ins)} ✂</div>'
                f'<div class="pcs" style="grid-template-columns:repeat({cols},1fr)">{cells}</div>')
    ans = f' · Answers: page {key_page}' if key_page and pc_answers(pcs) else ''
    out += f'<div style="font-size:10px;color:#7b8796">© Business English in Practice · This page may be photocopied for use in class.{ans}</div>'
    return tpage(tnum, u, side, out)

def words(model):
    """Words in a model answer, without the "(84 words)" note at the end."""
    return len(re.sub(r'\s*\(\d+ words\)\s*$', '', model).replace(' – ', ' ').split())

def test_pages(u, t, tnums, sides, pcs=None):
    """t['A'..'D'] = (name, instruction, points, items, key); the key of A–C is 'x · y · z', the key of D is free text.
    Optional: t['notes'] = {'B': 'a line under that key'}, t['grading_note'], and pcs (the unit's photocopiables) for their answers."""
    def sec(letter):
        name, ins, pts, items, _ = t[letter]
        half = (len(items) + 1) // 2   # the items run down the two columns
        ordered = [items[i // 2 + (half if i % 2 else 0)] if (i // 2 + (half if i % 2 else 0)) < len(items) else None for i in range(half * 2)]
        q = ''.join(f'<div><span class="qn">{items.index(x) + 1}.</span><span>{html.escape(x).replace("___", "_____")}</span></div>' if x else '<div></div>' for x in ordered)
        return f'<div class="sec"><b>{letter} {name}</b><span>__ / {pts}</span></div><div class="ins">{html.escape(ins)}</div><div class="tq">{q}</div>'
    notes = t.get('notes', {})
    def note(l): return f'<p class="sm" style="margin-top:1.2mm">{html.escape(notes[l])}</p>' if l in notes else ''
    name, ins, pts = t['E']
    body = (f'<div class="kick">Unit {u} test · 40 points · 30 minutes</div><h1 style="font-size:26px;margin-bottom:1mm">{html.escape(t["title"])}</h1>'
            f'<div class="nm"><div>Name:</div><div>Date:</div><div style="flex:0 0 40mm">Score: &nbsp;&nbsp; / 40</div></div>'
            + ''.join(sec(l) for l in 'ABCD') +
            f'<div class="sec"><b>E {name}</b><span>__ / {pts}</span></div><div class="ins">{html.escape(ins)}</div><div class="lines"><div></div><div></div><div></div><div></div><div></div><div></div></div>')
    p1 = tpage(tnums[0], u, sides[0], body)
    keys = ''.join(box('gr', f'{l} {t[l][0]} · 1 point each', '<p>' + ' &nbsp;'.join(f'<b>{i + 1}</b> {html.escape(a.strip())}' for i, a in enumerate(t[l][4].split(' · '))) + '</p>' + note(l)) for l in 'ABC')
    dkey = ' &nbsp;'.join(re.sub(r'^(\d+) ', r'<b>\1</b> ', html.escape(x.strip())) for x in re.split(r' {2,}', t['D'][4]))
    keys += box('gr', f'D {t["D"][0]} · 1 point each', f'<p>{dkey}</p>' + note('D'))
    for title, body_html in (pc_answers(pcs) if pcs else []):
        keys += box('tip', title, body_html.replace('<p>', '<p style="font-size:11.2px">'))
    crit = table([], [[f'<b>{a}</b>', b, str(c)] for a, b, c in t['writing_crit']], 't', ['26%', '62%', '12%'])
    grading = ('<p>36–40 Excellent · 30–35 Very good · 24–29 Good · 20–23 Pass · below 20 Needs more practice.</p>'
               '<p class="sm" style="margin-top:1.2mm">In sections A and C, also accept any other answer that is correct and natural in the sentence.</p>'
               + (f'<p style="margin-top:1.2mm">{html.escape(t["grading_note"])}</p>' if t.get('grading_note') else ''))
    model = re.sub(r'\s*\(\d+ words\)\s*$', '', t['model'])
    right = (box('ul', 'E Writing · 10 points', crit) + box('str', 'Grading', grading)
             + box('tip', 'Model answer · Writing', f'<p style="font-size:11.2px">{html.escape(model)} <i>({words(model)} words)</i></p>'))
    body2 = (f'<div class="kick">Unit {u} test · Answer key and marking guide</div><h1 style="font-size:26px">Answer key</h1>'
             f'<div class="cols"><div class="col">{keys}</div><div class="col">{right}</div></div>')
    return [p1, tpage(tnums[1], u, sides[1], body2)]

def extras(u, content, first_t):
    """The unit's last three Teacher's Book pages: photocopiables, test, answer key. first_t = T number of the photocopiables."""
    t = first_t; side = lambda n: 'even' if n % 2 == 0 else 'odd'
    return ([photocopiable_page(u, content.PHOTOCOPIABLES, f'T{t}', side(t), f'T{t + 2}')]
            + test_pages(u, content.TEST, [f'T{t + 1}', f'T{t + 2}'], [side(t + 1), side(t + 2)], content.PHOTOCOPIABLES))

def build(u, title, content, sb_imgs, first_t):
    """Returns the HTML of the unit's Teacher's Book pages (overview, notes, photocopiables, test, key); T numbers start at first_t."""
    pages = []
    t = first_t
    pages.append(overview_page(u, title, content.OVERVIEW, f'T{t}')); t += 1
    for sb in sorted(content.PAGES, key=int):
        side = 'even' if t % 2 == 0 else 'odd'
        pages.append(notes_page(u, sb, content.PAGES[sb], sb_imgs[sb], f'T{t}', side)); t += 1
    return pages + extras(u, content, t)

def tdoc(pages):
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{TCSS}</style></head><body>{"".join(pages)}</body></html>'
