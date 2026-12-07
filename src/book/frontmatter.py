"""Front of the book (pp. 1–7): cover, credits and digital book, how this book works, meet the team, contents.
Rebuilt in HTML so the pages stay sharp at any zoom."""
import os, re, ast
from kit import *
from qr_app import ROWS

ROOT = os.path.dirname(os.path.dirname(HERE))

def fpage(num, body, footer=True):
    side = 'even' if num % 2 == 0 else 'odd'
    ft = f'<div class="ft"><div class="pn">{num}</div><div class="tx">Business English in Practice</div></div>' if footer else ''
    return f'<div class="page {side}"><div class="bd" style="top:19mm">{body}</div>{ft}</div>'

def uimg(path):
    return 'file://' + os.path.join(ROOT, path)

# ---------- p. 1 · cover ----------
def p1():
    bg = 'pages/hd/welcome-bg-2560.webp' if os.path.exists(os.path.join(ROOT, 'pages/hd/welcome-bg-2560.webp')) else 'pages/welcome-bg.jpg'
    thumbs = ''.join(f'<div style="position:absolute;left:{x}mm;top:269.5mm;width:57.5mm;height:19mm;border-radius:1.6mm;overflow:hidden">{photo(s, "", "", style="width:100%;height:100%")}</div>'
                     for x, s in ((15.7, 'fm-thumb1'), (76.2, 'fm-thumb2'), (136.7, 'fm-thumb3')))
    body = f'''<div style="position:absolute;inset:0;background:#13213b"></div>
<img src="{uimg(bg)}" style="position:absolute;left:0;top:0;width:210mm;height:226mm;object-fit:cover;object-position:center top">
<div style="position:absolute;left:0;right:0;top:0;height:60mm;background:linear-gradient(180deg,rgba(19,33,59,.55),rgba(19,33,59,0))"></div>
<div style="position:absolute;left:16mm;top:11mm;font:800 39px/1.05 Montserrat;color:#fff;letter-spacing:-.005em">BUSINESS ENGLISH<br><span style="color:#e8a038">IN PRACTICE</span></div>
<div style="position:absolute;right:16mm;top:24mm;text-align:right"><div style="font:700 12px Montserrat;letter-spacing:.24em;color:#fff">STUDENT'S BOOK</div>
<div style="display:inline-block;margin-top:1.4mm;background:#1ea898;color:#fff;border-radius:4mm;padding:1mm 4mm;font:700 11.4px Montserrat;letter-spacing:.06em">B2 · UPPER-INTERMEDIATE</div></div>
<div style="position:absolute;left:0;right:0;top:226mm;height:2mm;background:linear-gradient(90deg,#e8a038 0 33.3%,#1ea898 33.3% 66.6%,#2a6fd6 66.6%)"></div>
<div style="position:absolute;left:16mm;top:232mm;font:700 24px/1.12 Montserrat;color:#fff">Professional Introductions<br>&amp; Networking</div>
<div style="position:absolute;left:16mm;top:250.6mm;font-size:11.6px;color:#c9d3df">Building professional relationships through effective communication.</div>
<div style="position:absolute;left:16mm;top:257.6mm;font:600 13px Montserrat;letter-spacing:.2em;color:#fff"><span style="display:inline-block;width:7mm;border-top:2px solid #e8a038;vertical-align:middle;margin-right:2.4mm"></span>VICTOR BOADA</div>
{thumbs}'''
    return f'<div class="page odd">{body}</div>'

# ---------- p. 2 · credits and digital book ----------
def qr_svg():
    n = len(ROWS); hole = range(15, 26)
    rects = ''.join(f'<rect x="{c}" y="{r}" width="1.02" height="1.02"/>' for r, row in enumerate(ROWS) for c, v in enumerate(row) if v == '1' and not (r in hole and c in hole))
    return (f'<div style="position:relative;width:38mm;height:38mm;margin:0 auto;background:#fff;border-radius:2.4mm;padding:2.6mm">'
            f'<svg viewBox="0 0 {n} {n}" style="width:100%;height:100%;display:block" shape-rendering="crispEdges"><g fill="#13223a">{rects}</g></svg>'
            f'<div style="position:absolute;left:50%;top:50%;width:9.4mm;height:9.4mm;transform:translate(-50%,-50%);background:#fff;border-radius:1.6mm;display:flex;align-items:center;justify-content:center">'
            f'<img src="{uimg("icons/logo-mark.png")}" style="width:8.4mm;height:8.4mm"></div></div>')

def p2():
    comp = box('tip', 'Components', '<ul style="padding-left:4.4mm;font-size:12px;line-height:1.5"><li><b>Student\'s Book</b> – print and digital edition, 12 units and 4 reviews</li>'
               '<li><b>Audio</b> – all tracks in the app; the track number is next to each activity</li><li><b>Interactive exercises</b> – selected activities with instant feedback</li>'
               '<li><b>Connected</b> – an audio series with one episode per unit</li></ul>',
               icon='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><path d="M3 5h7a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H3zM21 5h-7a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h7z"/></svg>')
    comp = comp.replace('<span class="ic">', '<span class="ic" style="background:#13223a">')
    cred = table([], [['Author', 'Victor Boada'], ['Concept, editing and layout', 'Victor Boada'], ['Audio production', 'voices and sound design created with ElevenLabs'],
                      ['Photos', 'generated with AI for this course'], ['Illustrations and icons', 'original artwork for this course']], 't keycol', ['42%', '58%'])
    cred = box('tip', 'Credits', cred, icon='<svg viewBox="0 0 24 24" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><circle cx="9" cy="8" r="3.2"/><circle cx="17" cy="9" r="2.6"/><path d="M3 20c.8-3.6 3.2-5.6 6-5.6s5.2 2 6 5.6M15 14.6c2.8-.4 5 1.4 6 5"/></svg>').replace('<span class="ic">', '<span class="ic" style="background:#13223a">')
    digital = (f'<div style="background:#13223a;border-radius:2.6mm;padding:4.4mm 4mm;color:#fff;text-align:center;margin-bottom:4mm">'
               f'<div style="font:700 10.4px Montserrat;letter-spacing:.24em;color:#f0b65c;margin-bottom:2.6mm">YOUR DIGITAL BOOK</div>{qr_svg()}'
               f'<div style="font-size:11.6px;margin-top:3mm">Scan the code or go to<br><b>business-english-app-movil.vercel.app</b></div>'
               f'<div style="font-size:10.4px;color:#b8c3d1;margin-top:1.6mm">Then tap ⋮ → <i>Install app</i> to add the book to your home screen.</div></div>')
    audio = box('tip', 'Audio', f'<p>Look for <span style="color:#e8a038;font:800 11px Montserrat">🎧 1.2</span> next to an activity. Open the same page in the app and tap the speaker button to play the track.</p>',
                icon=ICONS['headph'].replace('stroke="#e8a038"', 'stroke="#fff"')).replace('<span class="ic">', '<span class="ic" style="background:#13223a">')
    audio = audio.replace('🎧 ', ICONS['headph'].replace('<svg ', '<svg style="width:3.6mm;height:3.6mm;vertical-align:-.7mm" '))
    legal = ('<div style="position:absolute;left:0;right:0;top:243mm;font-size:9.8px;line-height:1.5;color:#5d6b7e">'
             '<p style="margin-bottom:1.6mm">1st edition 2026 · © 2026 Victor Boada. All rights reserved. No part of this book may be reproduced without the written permission of the author.</p>'
             '<p style="margin-bottom:1.6mm">The structure of this course was inspired by the organisation of modern communicative coursebooks. All texts, characters, illustrations, icons and page designs are original.</p>'
             '<p>The can-do statements in this book are informed by the B2 descriptors of the CEFR (Council of Europe, 2020) and are not official descriptors.</p></div>')
    body = f'''<div class="kick">Student's Book · B2 Upper-Intermediate</div><h1>Business English in Practice</h1>
<div class="intro" style="max-width:150mm">A communicative, action-oriented course for adult professionals and university students who need English for work. Each unit follows real business situations – from a first handshake to a final negotiation.</div>
<div class="cols" style="margin-top:14mm"><div class="col" style="flex:0 0 46%">{comp}{cred}</div><div class="col">{digital}{audio}</div></div>{legal}'''
    return fpage(2, body)

# ---------- p. 3 · how this book works ----------
SQ = lambda bg, svg: f'<span style="flex:0 0 7mm;height:7mm;border-radius:1.6mm;background:{bg};display:inline-flex;align-items:center;justify-content:center">{svg}</span>'
def wsvg(d):
    return f'<svg viewBox="0 0 24 24" style="width:4.4mm;height:4.4mm" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'

def p3():
    parts = [('Opener', '2 pages', 'photos, short texts and the unit goals', '#13223a'), ('Lessons', '5 pages', 'vocabulary, grammar, reading, conversations, writing', '#2a6fd6'),
             ('Connected', '1 page', 'the audio series with Leo, Hana and Tom', '#1ea898'), ('Real-world task', '1 page', 'use everything in a work situation', '#e8a038'),
             ('In a nutshell', '1 page', 'useful language, grammar and can-do check', '#5d6b7e')]
    unit = '<div style="display:flex;gap:3mm;align-items:flex-start;margin:2mm 0 7mm">' + ''.join(
        f'<div style="flex:1;background:{c};color:#fff;border-radius:2mm;padding:2.4mm 2.8mm;min-height:{22 if i != 1 else 30}mm"><div style="font:700 13px Montserrat">{t}</div>'
        f'<div style="font-size:10px;opacity:.8;margin:.6mm 0 1mm">{p}</div><div style="font-size:10.6px;line-height:1.35">{d}</div></div>' for i, (t, p, d, c) in enumerate(parts)) + '</div>'
    pers = lambda k: ICONS[k].replace('stroke-width="2"', 'stroke="#fff" stroke-width="2.2"').replace('<svg ', '<svg style="width:4.4mm;height:4.4mm" ')
    icons = [(SQ('#e8a038', ICONS['headph'].replace('stroke="#e8a038"', 'stroke="#fff"').replace('<svg ', '<svg style="width:4.4mm;height:4.4mm" ')), 'Listen. The number is the audio track.'),
             (SQ('#2a6fd6', pers('person')), 'Work on your own.'), (SQ('#2a6fd6', pers('pairs')), 'Work with a partner.'), (SQ('#2a6fd6', pers('groups')), 'Work in groups or as a class.'),
             (SQ('#1ea898', wsvg('<path d="M3 5h7a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H3zM21 5h-7a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h7z"/>')), 'Read a text.'),
             (SQ('#1ea898', wsvg('<path d="M4 20h4L19 9l-4-4L4 16z"/>')), 'Write a text.'),
             (SQ('#1ea898', wsvg('<rect x="2.5" y="4" width="13" height="9" rx="2"/><path d="M6 16l2-3M15.5 8h3a2 2 0 0 1 2 2v5a2 2 0 0 1-2 2h-1l-1.5 2.5L14 17h-3"/>')), 'Speak: role-plays and discussions.'),
             (SQ('#13223a', pers('phone')), 'Interactive version in the app.')]
    il = ''.join(f'<div style="display:flex;align-items:center;gap:3mm;margin-bottom:2.4mm;font-size:12.4px">{a}<span>{b}</span></div>' for a, b in icons)
    tick = wsvg('<path d="M5 12.5l4.5 4.5L19 7.5"/>'); book = wsvg('<path d="M3 5h7a2 2 0 0 1 2 2v12a2 2 0 0 0-2-2H3zM21 5h-7a2 2 0 0 0-2 2v12a2 2 0 0 1 2-2h7z"/>')
    left = (f'<div class="kick" style="color:#2a6fd6;margin-bottom:2.4mm">Icons</div>{il}'
            + box('tip', 'Every three units', '<p>A four-page <b>Review</b> with a board game, extra skills practice, mediation tasks and Business culture.</p>', icon=tick).replace('<span class="ic">', '<span class="ic" style="background:#13223a">')
            + box('tip', 'At the back of the book', '<p>Grammar overview · Audioscripts · Wordlist by unit · Classroom language</p>', icon=book).replace('<span class="ic">', '<span class="ic" style="background:#13223a">'))
    act = (f'<div style="background:#f4f6f9;border-radius:2.4mm;padding:3mm 3.6mm;font-size:11.6px"><div style="font:700 12px Montserrat;margin-bottom:2mm">Activities</div>'
           f'<div style="display:flex;align-items:center;gap:2.4mm;margin-bottom:1.6mm"><span style="width:6.1mm;height:6.1mm;border-radius:50%;background:#2a6fd6;color:#fff;font:800 12px/6.1mm Montserrat;text-align:center">4</span>'
           f'<b style="font:800 13px Montserrat;color:#2a6fd6">b</b><span style="margin-left:2mm">Activity number and step</span></div>'
           f'<div style="display:flex;align-items:center;gap:2.4mm">{meta("p", 5)}<span>How to work and suggested time</span></div></div>')
    right = (f'<div class="kick" style="color:#2a6fd6;margin-bottom:2.4mm">Boxes on the page</div>'
             + box('gr', 'Grammar', '<p>Rules you discover from examples, with a summary in the box.</p>') + box('ul', 'Useful language', '<p>Expressions for each situation, from semi-formal to formal.</p>')
             + box('str', 'Strategy', '<p>Tips to learn faster and communicate better.</p>') + box('cul', 'Business culture', '<p>How business communication changes around the world.</p>') + act)
    body = f'''<div class="kick">Welcome</div><h1>How this book works</h1>
<div class="intro">Twelve units take you through the most important situations of working life in English. Every unit has the same ten-page structure, so you always know where you are.</div>
<div class="kick" style="color:#2a6fd6">One unit = ten pages</div>{unit}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return fpage(3, body)

# ---------- p. 4 · meet the team ----------
def p4():
    team = [('fm-leo', 'Leo Martins', 'Marketing Manager · Verdeo Snacks · São Paulo, Brazil', 'Leo works for a young company that makes plant-based snacks. This year, Verdeo is launching in Asia – and Leo needs a team, a shipping partner and a lot of good English.', "'Our snacks are going to Asia – and so am I!'"),
            ('fm-hana', 'Hana Kim', 'Talent Consultant · Seoul, South Korea', 'Hana helps tech and food companies to recruit people from abroad. She is organised, direct and very good at asking questions. She loves hiking at the weekend.', "'Good communication is my job.'"),
            ('fm-tom', 'Tom Clarke', 'Finance Manager · Nordhaven Shipping · Rotterdam, the Netherlands', 'Tom is British but moved from London to Rotterdam four years ago. He makes international payments faster – and he always has a joke ready.', "'Numbers are easy. People are the interesting part.'"),
            ('fm-emma', 'Emma Visser', 'Sales Manager · Nordhaven Shipping · Rotterdam', "Tom's colleague. Emma prepares the shipping quote for Verdeo's first containers to Busan. Calm, precise and always on time.", "'Let's put that in writing.'")]
    cards = ''.join(f'''<div style="display:flex;gap:6mm;align-items:center;background:#f4f6f9;border-radius:3mm;padding:3.6mm 5mm;margin-bottom:4.4mm;min-height:40mm">
<div style="flex:0 0 31mm;height:31mm;border-radius:50%;overflow:hidden;border:1.4mm solid #fff;box-shadow:0 1mm 3mm rgba(0,0,0,.18)">{photo(s, n, '', style='width:100%;height:100%')}</div>
<div><div style="font:800 17px Montserrat;color:#16223c">{n}</div><div style="font:700 10.6px Montserrat;color:#1ea898;margin:.6mm 0 1.6mm">{r}</div>
<div style="font-size:12px;line-height:1.5">{t}</div><div style="font:500 13px 'Comic Relief',cursive;color:#2a6fd6;margin-top:1.6mm;font-style:italic">{q}</div></div></div>''' for s, n, r, t, q in team)
    body = f'''<div class="kick">Connected · The audio series</div><h1>Meet the team</h1>
<div class="intro">In every unit, one episode of <b>Connected</b> follows Leo, Hana and Tom for a year: from the evening they meet at a trade summit to the launch of Verdeo Snacks in Seoul. Listen in the app – each episode uses the language of its unit.</div>
<div style="margin-top:6mm">{cards}</div>'''
    return fpage(4, body)

# ---------- pp. 5–7 · contents ----------
def _icons():
    src2 = open(os.path.join(HERE, 'integrate2.py'), encoding='utf-8').read()
    ic = ast.literal_eval(re.search(r'ICONS = (\{.*?\})\n', src2, re.S).group(1))
    for u, d in re.findall(r"card\((\d+), '[^']*', ICON\('(.*?)'\)\)", open(os.path.join(HERE, 'integrate.py'), encoding='utf-8').read()): ic[int(u)] = d
    ic[1] = ic[10] = ('<path d="m11 17 2 2a1 1 0 1 0 3-3"/><path d="m14 14 2.5 2.5a1 1 0 1 0 3-3l-3.88-3.88a3 3 0 0 0-4.24 0l-.88.88a1 1 0 1 1-3-3l2.81-2.81a5.79 5.79 0 0 1 7.06-.87l.47.28a2 2 0 0 0 1.42.25L21 4"/>'
                      '<path d="m21 3 1 11h-2"/><path d="M3 3 2 14l6.5 6.5a1 1 0 1 0 3-3"/><path d="M3 4h8"/>')
    ic[2] = '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>'
    ic[3] = '<rect x="4" y="3" width="10" height="18" rx="1"/><path d="M14 9h5a1 1 0 0 1 1 1v11M7.5 7h3M7.5 11h3M7.5 15h3M2 21h20"/>'
    return ic

UNITS = [
 (1, 'Professional Introductions &amp; Networking', 8, 'introducing yourself · talking about your job · describing your experience · starting and ending conversations · writing a professional profile',
  ['jobs and careers · networking collocations', 'Present Simple, Present Perfect, Past Simple', 'sentence stress · question intonation', 'learning words in collocations', 'First names or surnames?', 'Ep. 1 · Do you mind if I join you?']),
 (2, 'Workplace Communication', 18, 'choosing the right channel · making polite requests · asking for information · writing a clear email · leaving and answering voicemails',
  ['emails, chats and calls', 'indirect questions · polite requests', 'polite intonation', 'choosing the right register', 'Direct or indirect?', "Ep. 2 · You're on mute!"]),
 (3, 'Company &amp; Roles', 28, 'describing a company · explaining departments and roles · talking about current projects · giving a company tour · describing processes',
  ['company structure · departments · job titles', 'Present Simple vs Present Continuous · the passive (present)', 'word stress in job titles', 'using an organigram', 'Hierarchy and titles', 'Ep. 3 · Welcome to Verdeo']),
 ('R', 1, '1–3', 38, 'the global office'),
 (4, 'Meetings', 42, 'preparing an agenda · giving and asking for opinions · agreeing and disagreeing politely · interrupting · summarising action points',
  ['meetings and decisions', 'modals for opinions and suggestions', 'stress for contrast', 'listening for action points', 'Who speaks first?', 'Ep. 4 · Any other business?']),
 (5, 'Phone &amp; Video Calls', 52, 'arranging and changing appointments · dealing with technical problems · checking and clarifying · leaving messages',
  ['calls and scheduling', 'future forms: will, going to, Present Continuous', 'numbers, dates and spelling', 'asking for clarification', 'Punctuality and time', 'Ep. 5 · Can we move the call?']),
 (6, 'Business Travel &amp; Events', 62, 'booking travel and hotels · dealing with travel problems · planning an event · small talk abroad · giving recommendations',
  ['travel, hotels and events', 'first conditional · phrasal verbs for travel', 'linking sounds', 'safe small-talk topics', 'Gifts and hospitality', 'Ep. 6 · Lost in Busan']),
 ('R', 2, '4–6', 72, 'working across time zones'),
 (7, 'Customer Service', 76, 'handling complaints · apologising and offering solutions · explaining what went wrong · replying to a complaint in writing',
  ['problems and solutions', 'polite language · Past Continuous and Past Simple', 'sounding sympathetic', 'the LAST method: Listen, Apologise, Solve, Thank', 'Complaining across cultures', 'Ep. 7 · The wrong delivery']),
 (8, 'Products &amp; Services', 86, 'describing products · comparing options · explaining features and benefits · giving a product demo',
  ['product features · descriptive adjectives', 'comparatives and superlatives · (not) as … as', 'stress in compound nouns', 'features vs benefits', 'Quality and price', 'Ep. 8 · The taste test']),
 (9, 'Marketing &amp; Sales', 96, 'describing a campaign · talking about results · reporting what customers said · pitching a product',
  ['marketing and sales · social media', 'the passive (past) · reported speech', 'numbers and percentages', 'storytelling in sales', 'Advertising across cultures', 'Ep. 9 · Going viral']),
 ('R', 3, '7–9', 106, 'customers around the world'),
 (10, 'Negotiating', 110, 'preparing a negotiation · making proposals · bargaining and conceding · dealing with conflict · closing a deal',
  ['negotiation', 'second conditional · first vs second conditional', 'tentative intonation', 'win-win negotiating', "When yes doesn't mean yes", 'Ep. 10 · Final offer']),
 (11, 'Presentations', 120, 'structuring a presentation · signposting · describing trends and graphs · handling questions · presenting online',
  ['trends and graphs', 'verbs and adverbs for trends · tenses for results', 'pausing and emphasis', 'the rule of three', 'Presentation styles', 'Ep. 11 · The launch pitch']),
 (12, 'Leadership &amp; Career Development', 130, 'describing leadership styles · giving feedback · setting goals · job interviews · planning your career',
  ['leadership and careers', 'Present Perfect Continuous · mixed conditionals', 'sounding confident', 'the STAR method for interviews', 'Feedback styles', 'Ep. 12 · One year later']),
 ('R', 4, '10–12', 140, 'your career in English'),
]
LABELS = ['Vocabulary', 'Grammar', 'Pronunciation', 'Strategy', 'Business culture', 'Connected']

def entry(e, ic):
    if e[0] == 'R':
        _, r, us, pg, cul = e
        return (f'<div style="display:flex;align-items:center;background:#fff4e3;border-left:1.2mm solid #e8a038;padding:1.8mm 3mm;margin:0 0 4.4mm;font-size:11.4px">'
                f'<b style="font-family:Montserrat;margin-right:3mm">Review {r} · Units {us}</b><span style="flex:1">review game · skills practice · mediation · Business culture: {cul}</span>'
                f'<b style="font-family:Montserrat;color:#c0812a">{pg}</b></div>')
    u, title, pg, goals, rows = e
    tr = ''.join(f'<tr><td style="font-weight:700;width:27mm;padding:.15mm 0">{a}</td><td style="padding:.15mm 0">{b}</td></tr>' for a, b in zip(LABELS, rows))
    icon = (f'<div style="position:absolute;right:0;top:10mm;width:21mm;height:21mm;border-radius:50%;background:linear-gradient(135deg,#1ea898,#2a6fd6);display:flex;align-items:center;justify-content:center">'
            f'<svg viewBox="0 0 24 24" style="width:10mm;height:10mm" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ic[u]}</svg></div>')
    return (f'<div style="position:relative;margin-bottom:4.6mm"><div style="display:flex;align-items:center;gap:3mm;border-bottom:1.4px solid #1ea898;padding-bottom:1mm">'
            f'<span style="width:9.6mm;height:7.6mm;background:#13223a;color:#fff;font:800 13px/7.6mm Montserrat;text-align:center">{u}</span>'
            f'<span style="flex:1;font:800 15.4px Montserrat;color:#16223c">{title}</span><b style="font:800 13px Montserrat;color:#1ea898">{pg}</b></div>'
            f'<div style="font-size:10.8px;color:#5d6b7e;margin:1.4mm 26mm 1mm 0;line-height:1.4">{goals}</div>'
            f'<table style="font-size:10.8px;line-height:1.38;border-collapse:collapse;max-width:150mm">{tr}</table>{icon}</div>')

def cpage(num, entries, first=False, back=False):
    ic = _icons()
    head = '<div class="kick">Contents</div>' + ("<h1>What's in the book</h1>" if first else '<div style="height:3mm"></div>')
    b = ''.join(entry(e, ic) for e in entries)
    if back:
        b += ('<div style="display:flex;gap:7mm;background:#f4f6f9;padding:2mm 3mm;font-size:11.4px"><b style="font-family:Montserrat">At the back</b>'
              '<span>Grammar overview 144</span><span>Wordlist 151</span><span>Audioscripts 156</span></div>')
    return fpage(num, head + b)

def p5(): return cpage(5, UNITS[0:5], first=True)
def p6(): return cpage(6, UNITS[5:10])
def p7(): return cpage(7, UNITS[10:], back=True)

PAGES = [(1, p1, 'Cover'), (2, p2, 'Credits & digital book'), (3, p3, 'How this book works'), (4, p4, 'Meet the team'),
         (5, p5, 'Contents'), (6, p6, 'Contents'), (7, p7, 'Contents')]
