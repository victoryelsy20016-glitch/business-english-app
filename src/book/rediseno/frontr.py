"""REDISEÑO (prueba, sin publicar) · Páginas del principio (1-7): portada interior, créditos, cómo funciona el libro, el equipo y el índice.
Los textos salen de ../frontmatter.py. La p. 1 usa la propuesta de portada (portada.py): es PROVISIONAL hasta que Víctor decida la portada."""
import os, re, html
import r1kit, kit, frontmatter as fm
from r1kit import SI, HERE
F = lambda n: f'file://{HERE}/foto/{n}.jpg'
COL = {'open': '#8fb0de', 'voc': '#2b4c7e', 'gra': '#1e5cab', 'rea': '#e0a019', 'spk': '#dd6a2a', 'con': '#14233b', 'wri': '#1f86c9', 'tsk': '#b5332e', 'nut': '#5f6f86'}

def fpage(num, sec, label, h1, body, intro='', top=''):
    side = 'even' if num % 2 == 0 else 'odd'
    head = (f'<div class="sech"><span class="si">{SI[sec]}</span><span class="sl">{label}</span></div><h1>{h1}</h1><div class="h1r"></div>'
            + (f'<div class="intro">{intro}</div>' if intro else ''))
    return (f'<div class="page {side} p-con p-front" id="p{num}">{top}<div class="bd">{head}{body}</div>'
            f'<div class="ft"><div class="pn">{num}</div><div class="tx">Business English in Practice</div></div></div>')

def sub(t): return f'<div class="fsub">{t}</div>'

def p1():   # opción A de portadas3.py (Lisboa), PROVISIONAL
    import portadas3 as pt
    css = pt.CSS.split('*{box-sizing', 1)[1].split('.c{', 1)[1]
    return ('<div class="page odd p-front" id="p1"><style>@media all{.c{' + css.replace('font-family:SS', 'font-family:"Source Serif 4"').replace(' SS;', ' "Source Serif 4";').replace(' SS}', ' "Source Serif 4"}')
            + '}</style>' + pt.A + '<div class="bd"></div><div class="ft" style="display:none"></div></div>')

# ---------- p. 2
def p2():
    comp = [("Student's Book", 'print and digital edition, 12 units and 4 reviews'), ('Audio', 'all tracks in the app; the track number is next to each activity'),
            ('Interactive exercises', 'selected activities with instant feedback'), ('Connected', 'an audio series with one episode per unit')]
    cred = [('Author', 'Victor Boada'), ('Concept, editing and layout', 'Victor Boada'), ('Audio production', 'voices and sound design created with ElevenLabs'),
            ('Photos', 'generated with AI for this course'), ('Illustrations and icons', 'original artwork for this course')]
    dl = lambda rows: '<dl>' + ''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a, b in rows) + '</dl>'
    dig = (f'<div class="dig">{fm.qr_svg()}<div><div class="fk">Your digital book</div><p class="big">Scan the code or go to<br><b>business-english-app-movil.vercel.app</b></p>'
           '<p>Then tap ⋮ → <i>Install app</i> to add the book to your home screen.</p>'
           f'<p class="au"><b>Audio</b> Look for <span class="ach">{kit.ICONS["headph"]}1.2</span> next to an activity. Open the same page in the app and tap the speaker button to play the track.</p></div></div>')
    legal = re.search(r'<p style="margin-bottom:1\.6mm">1st.*?</p></div>', fm.p2(), re.S).group(0)[:-6]
    body = (f'{dig}<div class="cols"><div class="col">{sub("Components")}{dl(comp)}</div><div class="col">{sub("Credits")}{dl(cred)}</div></div><div class="legal">{legal}</div>')
    return fpage(2, 'nut', "Student's Book · B1+ Intermediate", 'Business English in Practice', body,
                 'A communicative, action-oriented course for adult professionals and university students who need English for work. Each unit follows real business situations – from a first handshake to a final negotiation.')

# ---------- p. 3
def p3():
    TEN = [('open', 'Opener'), ('open', 'Opener'), ('voc', 'Vocabulary'), ('gra', 'Grammar'), ('rea', 'Reading'), ('spk', 'Speaking'), ('con', 'Connected'), ('wri', 'Writing'), ('tsk', 'Task'), ('nut', 'Nutshell')]
    ten = '<div class="ten">' + ''.join(f'<div style="--c:{COL[k]}"><i></i><span class="ti">{SI[k] if k != "open" else i + 1}</span><b>{t}</b></div>' for i, (k, t) in enumerate(TEN)) + '</div>'
    parts = [('Opener', '2 pages', 'photos, short texts and the unit goals'), ('Lessons', '5 pages', 'vocabulary, grammar, reading, conversations, writing'), ('Connected', '1 page', 'the audio series with Leo, Hana and Tom'),
             ('Real-world task', '1 page', 'use everything in a work situation'), ('In a nutshell', '1 page', 'useful language, grammar and can-do check')]
    ten += '<div class="parts">' + ''.join(f'<div><b>{a}</b><em>{b}</em><p>{c}</p></div>' for a, b, c in parts) + '</div>'
    ten += '<p class="tabn">Each section has its own colour. The tab on the edge of the page shows the unit and the section.</p>'
    ic = lambda c, s: f'<span class="sq" style="background:{c}">{s}</span>'
    K = kit.ICONS; W = lambda k: K[k].replace('stroke-width="2"', 'stroke="#fff" stroke-width="2.2"')
    icons = [(f'<span class="ach">{K["headph"]}1.2</span>', 'Listen. The number is the audio track.'), (ic('#5f6f86', W('person')), 'Work on your own.'), (ic('#5f6f86', W('pairs')), 'Work with a partner.'),
             (ic('#5f6f86', W('groups')), 'Work in groups or as a class.'), (ic(COL['rea'], SI['rea']), 'Read a text.'), (ic(COL['wri'], SI['wri']), 'Write a text.'),
             (ic(COL['spk'], SI['spk']), 'Speak: role-plays and discussions.'), (ic('#14233b', W('phone')), 'Interactive version in the app.')]
    il = '<div class="icl">' + ''.join(f'<div><span class="ib">{a}</span>{b}</div>' for a, b in icons) + '</div>'
    act = (f'<div class="actk"><div><span class="ib"><span class="nn">4</span><b class="nb2">b</b></span>Activity number and step</div><div><span class="ib">{kit.meta("p", 5)}</span>How to work and suggested time</div></div>')
    B = r1kit.box
    left = sub('Icons') + il + sub('Activities') + act
    right = (sub('Boxes on the page') + B('gr', 'Grammar', '<p>Rules you discover from examples, with a summary in the box.</p>') + B('ul', 'Useful language', '<p>Expressions for each situation, from semi-formal to formal.</p>')
             + B('cul', 'Business culture', '<p>How business communication changes around the world.</p>') + B('str', 'Strategy', '<p>Tips to learn faster and communicate better.</p>'))
    foot = ('<div class="cols two"><div class="col"><b>Every three units</b><p>A four-page <b>Review</b> with a board game, extra skills practice, mediation tasks and Business culture.</p></div>'
            '<div class="col"><b>At the back of the book</b><p>Grammar overview · Wordlist by unit · Audioscripts</p></div></div>')
    return fpage(3, 'rea', 'Welcome', 'How this book works', sub('One unit = ten pages') + ten + f'<div class="cols">' + f'<div class="col">{left}</div><div class="col">{right}</div></div>' + foot,
                 'Twelve units take you through the most important situations of working life in English. Every unit has the same ten-page structure, so you always know where you are.')

# ---------- p. 4
def p4():
    src = fm.p4()
    cards = re.findall(r'<div style="font:800 17px Montserrat;color:#16223c">(.*?)</div><div [^>]*>(.*?)</div>\s*<div [^>]*>(.*?)</div><div [^>]*>(.*?)</div>', src, re.S)
    assert len(cards) == 4
    C = ''.join(f'<div class="tm"><img src="file://{kit.HERE}/img/fm-{k}.jpg"><div><div class="tn">{n}</div><div class="tr">{r}</div><p>{t}</p><div class="tq">{q}</div></div></div>'
                for k, (n, r, t, q) in zip(('leo', 'hana', 'tom', 'emma'), cards))
    top = '<div class="tri">' + ''.join(f'<div><img src="{F(f)}" style="object-position:{p}"><span>{c}</span></div>' for f, p, c in
                                        (('u11-saopaulo', '40% 62%', 'São Paulo'), ('u5-rotterdam', '50% 50%', 'Rotterdam'), ('u12-seul', '50% 60%', 'Seoul'))) + '</div>'
    intro = re.search(r'<div class="intro">(.*?)</div>', src, re.S).group(1)
    return fpage(4, 'con', 'Connected · The audio series', 'Meet the team', C, intro, top)

# ---------- pp. 5-7
PH = {1: ('tranvia', '50% 70%'), 2: ('u2-paulista', '50% 60%'), 3: ('u3-patio', '50% 90%'), 4: ('u4-reunion', '50% 80%'), 5: ('u5-rotterdam', '50% 50%'), 6: ('u6-gamcheon', '60% 90%'), 7: ('u7-santos', '50% 80%'),
      8: ('u8-tienda', '50% 60%'), 9: ('u9-han', '50% 60%'), 10: ('u10-mesa', '50% 70%'), 11: ('u11-saopaulo', '45% 70%'), 12: ('u12-terraza', '50% 75%')}
def entry(e):
    if e[0] == 'R':
        _, r, us, pg, cul = e
        return f'<div class="rv"><b>Review {r} · Units {us}</b><span>review game · skills practice · mediation · Business culture: {cul}</span><em>{pg}</em></div>'
    u, title, pg, goals, rows = e; f, pos = PH[u]
    tr = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in zip(fm.LABELS, rows))
    return (f'<div class="ue"><div class="uh"><b>{u}</b><span>{title}</span><em>{pg}</em></div><div class="ug"><div><p>{goals}</p><div class="ur">{tr}</div></div><img src="{F(f)}" style="object-position:{pos}"></div></div>')
def cpage(num, es, h1, back=False):
    b = ''.join(map(entry, es))
    if back: b += '<div class="rv bk"><b>At the back</b><span>Grammar overview <em>144</em></span><span>Wordlist <em>151</em></span><span>Audioscripts <em>156</em></span></div>'
    return fpage(num, 'nut', 'Contents', h1, b)
U = fm.UNITS
def p5(): return cpage(5, U[0:5], "What's in the book")
def p6(): return cpage(6, U[5:10], 'Units 5–8')
def p7(): return cpage(7, U[10:], 'Units 9–12', True)

r1kit.CSS += f"""
.p-front .bd{{padding-bottom:0}}.p-front .intro{{margin-bottom:4.6mm}}
.cv{{position:absolute;inset:0;background:#14233b;color:#fff;overflow:hidden}}.cv>*{{position:absolute}}
.cv img{{left:0;top:0;width:210mm;height:232mm;object-fit:cover;object-position:50% 0}}
.cv .sh{{left:0;top:0;width:210mm;height:92mm;background:linear-gradient(rgba(10,18,32,.55),rgba(10,18,32,.32) 55%,rgba(10,18,32,0))}}
.cv .ct{{left:15mm;top:16mm;font:600 76px/.98 "Source Serif 4";letter-spacing:-.018em;white-space:nowrap}}
.cv .lv{{left:14mm;top:236mm;font:600 158px/1 "Source Serif 4";letter-spacing:-.04em}}
.cv .r{{right:16mm;text-align:right;white-space:nowrap}}.cv .r1{{top:244mm;font:600 26px/1.1 "Source Serif 4";color:#a9c4ea}}.cv .r2{{top:254mm;font:500 15px/1.2 Inter}}.cv .r3{{top:272mm;font:600 16.5px/1.2 Inter}}
.fsub{{font:600 17px/1.2 "Source Serif 4",serif;color:var(--ink);margin:0 0 2.4mm;display:flex;align-items:center;gap:3mm}}.fsub::after{{content:"";flex:1;height:1px;background:#c3cedc}}
.p-front .ach{{display:inline-flex;align-items:center;gap:.8mm;padding:.2mm 1.6mm .2mm 1mm;border-radius:1.2mm;background:#ffe9b0;color:#8a5a00;font:800 10.4px/1.6 Inter;vertical-align:-.4mm}}.p-front .ach svg{{width:3.8mm;height:3.8mm}}
.dig{{display:flex;gap:9mm;align-items:center;background:#14233b;color:#fff;border-radius:2mm;padding:8mm 9mm;margin:3mm 0 9mm}}.dig>div:first-child{{flex:none;width:47mm!important;height:47mm!important;margin:0!important}}
.dig p{{font-size:12.4px;line-height:1.5;color:#d5dfec;margin-top:2.4mm}}.dig .big{{font-size:15px;color:#fff}}.dig .fk{{font:600 24px/1.1 "Source Serif 4"}}.dig .au{{border-top:1px solid rgba(255,255,255,.25);padding-top:2.6mm;margin-top:3.2mm}}.dig .au>b{{color:#fff;margin-right:1mm}}
.p-front dl{{margin:0}}.p-front dl>div{{padding:2.3mm 0;border-bottom:1px solid #dbe2ea}}.p-front dt{{font:700 12.6px/1.4 Inter;color:var(--ink)}}.p-front dd{{margin:.4mm 0 0;font-size:12.4px;line-height:1.45;color:#46546a}}
.legal{{position:absolute;left:0;right:0;top:222mm;font-size:10px;line-height:1.5;color:#5d6b7e}}
.ten{{display:grid;grid-template-columns:repeat(10,1fr);gap:1.6mm}}.ten>div{{position:relative;height:24mm;border:1px solid #c3cedc;border-radius:1.2mm;overflow:hidden;background:#fff}}
.ten i{{position:absolute;left:0;right:0;top:0;height:3mm;background:var(--c)}}.ten .ti{{position:absolute;left:50%;top:6.4mm;width:7.6mm;height:7.6mm;margin-left:-3.8mm;border-radius:1.6mm;background:var(--c);color:#fff;font:800 13px/7.6mm Inter;text-align:center;display:flex;align-items:center;justify-content:center}}
.ten .ti svg,.sq svg{{width:4.8mm!important;height:4.8mm!important;stroke:#fff;fill:none;stroke-width:2;stroke-linecap:round;stroke-linejoin:round;color:#fff}}.ten b{{position:absolute;left:0;right:0;bottom:2.4mm;text-align:center;font:700 9.4px/1 Inter;color:var(--ink)}}
.parts{{display:grid;grid-template-columns:repeat(5,1fr);gap:4mm;margin:3.6mm 0 2.6mm;font-size:11.4px;line-height:1.4}}.parts b{{font:700 12.6px Inter;color:var(--ink)}}.parts em{{font-style:normal;color:#687488;font-size:10.4px;display:block;margin:.3mm 0 .6mm}}
.tabn{{font-size:12px;color:var(--ink);margin-bottom:6mm}}
.icl>div,.actk>div{{display:flex;align-items:center;gap:3mm;font-size:12.6px;margin-bottom:2.1mm}}.ib{{flex:0 0 15mm;display:flex;align-items:center;gap:1.6mm}}.actk .ib{{flex-basis:25mm}}.icl{{margin-bottom:5mm}}
.sq{{width:7mm;height:7mm;border-radius:1.5mm;display:flex;align-items:center;justify-content:center}}
.nn{{width:6.4mm;height:6.4mm;border-radius:1.3mm;background:#14233b;color:#fff;font:800 12.4px/6.4mm Inter;text-align:center}}.nb2{{font:800 13px Inter;color:var(--ink)}}
#p3 .bx{{margin-bottom:3mm;font-size:12.4px;padding-top:3mm!important;padding-bottom:2.8mm!important}}#p3 .bx.ul{{padding:0!important}}#p3 .fly{{margin-bottom:0}}
.two{{margin-top:6mm;padding-top:4mm;border-top:1px solid #c3cedc;font-size:12.4px;line-height:1.5}}.two .col>b{{font:600 16px "Source Serif 4",serif;color:var(--ink)}}
.tri{{position:absolute;left:0;top:0;width:210mm;height:62mm;display:flex;gap:1mm;background:#fff}}.tri>div{{flex:1;position:relative;overflow:hidden}}.tri img{{width:100%;height:100%;object-fit:cover;display:block}}
.tri span{{position:absolute;left:4mm;bottom:3mm;color:#fff;font:600 13px Inter;text-shadow:0 0 1.4mm rgba(6,14,28,.95),0 0 .5mm rgba(6,14,28,.9)}}
#p4 .bd{{top:68mm}}
.tm{{display:flex;gap:7mm;align-items:center;padding:4.6mm 0;border-top:1px solid #d5dde7}}.intro+.tm{{border-top:none;padding-top:1mm}}.tm img{{flex:none;width:33mm;height:33mm;border-radius:50%;object-fit:cover;clip-path:circle(47%)}}
.tn{{font:600 21px/1.1 "Source Serif 4",serif;color:var(--ink)}}.tr{{font:600 11.4px Inter;color:#1e5cab;margin:1mm 0 1.6mm}}.tm p{{font-size:12.8px;line-height:1.5}}.tq{{font:italic 400 15px "Source Serif 4",serif;color:#46546a;margin-top:1.4mm}}
.ue{{margin-bottom:4.4mm}}.uh{{display:flex;align-items:center;gap:3mm;margin-bottom:2mm}}.uh b{{flex:none;width:8mm;height:8mm;border-radius:1.6mm;background:#14233b;color:#fff;font:800 14.6px/8mm Inter;text-align:center}}
.uh span{{flex:1;font:600 19px/1.1 "Source Serif 4",serif;color:var(--ink)}}.uh em,.rv em{{font:800 14px Inter;color:#1e5cab}}
.ug{{display:flex;gap:7mm}}.ug>div{{flex:1}}.ug>img{{flex:none;width:46mm;height:34mm;object-fit:cover;border-radius:1.6mm}}.ug p{{font-size:11.2px;line-height:1.42;color:#46546a;margin-bottom:1.6mm}}
.ur>div{{display:flex;font-size:11.2px;line-height:1.46}}.ur b{{flex:0 0 30mm;color:var(--ink)}}
.rv{{display:flex;align-items:center;gap:4mm;background:#e8f0fa;border-radius:1.6mm;padding:2mm 3.4mm;margin:0 0 4.8mm;font-size:11.4px}}.rv b{{color:var(--ink);white-space:nowrap}}.rv span{{flex:1}}#p7 .ue{{margin-bottom:3.1mm}}#p7 .rv{{margin-bottom:3.5mm;padding-top:1.7mm;padding-bottom:1.7mm}}#p7 .uh{{margin-bottom:1.6mm}}
.p-front p,.p-front .intro,.p-front dd{{text-wrap:pretty}}#p3 .bx.cul{{margin-bottom:0}}#p3 .fly{{margin-top:6mm!important}}
.rv.bk{{background:#fff5da;margin:0}}.rv.bk em{{margin-left:1.6mm}}
"""
PAGES = [(1, p1, 'Cover'), (2, p2, 'Credits & digital book'), (3, p3, 'How this book works'), (4, p4, 'Meet the team'), (5, p5, 'Contents'), (6, p6, 'Contents'), (7, p7, 'Contents')]
