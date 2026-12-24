"""Back of the book for Units 6–12: grammar overview (pp. 147–150), wordlist for Units 1–12 (pp. 151–155) and audioscripts (pp. 161–167)."""
from kit import *
from extras import back_page, as_block, AS_CSS
import re, extras
extras.SPEAKER = re.compile(r'^([A-ZÁÉÍÓÚÃÇ][A-ZÁÉÍÓÚÃÇ0-9 \-]+):\s*(.*)$')   # also JI-WOO, SPEAKER 1
import content6, content7, content8, content9, content10, content11, content12, reviews

def g(title, rows, note, widths=('58%', '42%'), head=('Form', 'Use')):
    return box('gr', title, table(list(head), rows, 't', list(widths)) + f'<p class="sm" style="margin-top:2mm">{note}</p>')

def gpage(num, left, right):
    return back_page(num, 'G', 'grammar overview', 'Grammar overview', f'<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>')

def p147():
    l = g('6 · First conditional (p. 65)', [['<b>If</b> it <b>rains</b>, we<b>\'ll stay</b> inside.', 'real, possible future'], ['<b>Unless</b> we hurry, we\'ll be late.', 'unless = if not'],
          ['<b>When</b> I land, I\'ll call you.', 'when = I\'m sure it will happen']], 'if / when / unless + Present Simple – never <i>will</i> after <i>if</i>.')
    l += g('6 · Phrasal verbs for travel (p. 65)', [['pick <b>me</b> up · drop <b>it</b> off', 'separable: pronoun in the middle'], ['get on the plane · look around the city', 'not separable'],
           ['check in / out · set off · take off · get in', 'travel verbs']], 'Learn phrasal verbs with an example sentence, not alone.')
    r = g('7 · Polite language (p. 79)', [["<b>I'm afraid</b> there <b>seems to be</b> …", 'bad news, softly'], ['<b>Would you mind</b> + -ing?', 'polite request'],
          ['<b>Could you possibly</b> …? · <b>I was wondering if</b> …', 'very polite request']], 'In writing, direct requests can sound rude.')
    r += g('7 · Past Continuous and Past Simple (p. 79)', [['We <b>were loading</b> the truck …', 'background, longer action'], ['… <b>when</b> the system <b>crashed</b>.', 'short action that interrupts'],
           ['<b>While</b> I <b>was talking</b>, the line <b>went</b> dead.', 'while + Past Continuous']], 'State verbs (be, know, seem) are not usually continuous.')
    return gpage(147, l, r)

def p148():
    l = g('8 · Comparatives and superlatives (p. 89)', [['cheap<b>er</b> than · <b>more</b> expensive than', 'comparing two things'], ['<b>the</b> cheap<b>est</b> · <b>the most</b> popular', 'one of a group'],
          ['<b>much / far</b> better · <b>slightly</b> cheaper', 'big / small difference'], ['<b>by far</b> the best', 'superlative + by far']], 'good – better – the best · bad – worse – the worst · <i>much better</i>, not <i>very better</i>')
    l += g('8 · (not) as … as (p. 89)', [["It's <b>as</b> good <b>as</b> the original.", 'the same'], ["It <b>isn't as</b> cheap <b>as</b> …", 'less'], ["It's <b>nearly as</b> sweet <b>as</b> …", 'a small difference']], '<i>as … as</i>, never <i>as … than</i>.')
    r = g('9 · The past passive (p. 99)', [['The video <b>was posted</b> on Friday.', 'singular'], ['The bars <b>were made</b> in Brazil.', 'plural'], ['… <b>by</b> Minji', 'only if the person is important']],
          'was / were + past participle · the action is more important than who did it.')
    r += g('9 · Reported speech (p. 99)', [['"It\'s great." → She <b>said</b> it <b>was</b> great.', 'tense moves back'], ['He <b>told me</b> (that) …', 'tell + person'],
           ['They <b>said</b> they <b>would</b> order more.', 'will → would'], ['She <b>told us</b> she <b>couldn\'t</b> open it.', 'can → could']], 'is → was · will → would · saw / have seen → had seen · can → could')
    return gpage(148, l, r)

def p149():
    l = g('10 · First and second conditionals (p. 113)', [["<b>If</b> you <b>order</b> today, we<b>'ll</b> deliver.", 'first: real, likely'], ["<b>If</b> we <b>sold</b> cheaper, we<b>'d</b> lose money.", 'second: imaginary or softer'],
          ["<b>If</b> I <b>were</b> you, I<b>'d</b> …", 'advice'], ['<b>as long as · provided that · unless</b>', 'conditions']], 'No <i>would</i> after <i>if</i>: <i>If we sold</i>, not <i>If we would sell</i>.')
    r = g('11 · Describing trends (p. 123)', [['Sales <b>rose sharply</b>.', 'verb + adverb'], ['a <b>sharp rise</b> in sales', 'adjective + noun'],
          ['rise <b>by</b> 20% · rise <b>to</b> 80k · a rise <b>of</b> 20%', 'prepositions']], 'rise · fall · peak · level off · fluctuate · stand at')
    r += g('11 · Tenses for results (p. 123)', [['Last year sales <b>rose</b> by 20%.', 'Past Simple: finished time'], ['This year sales <b>have risen</b> by 30%.', 'Present Perfect: up to now']],
           'last year, in May, in Q1 → Past Simple · this year, since May, so far → Present Perfect')
    return gpage(149, l, r)

def p150():
    l = g('12 · Present Perfect Continuous (p. 133)', [["I<b>'ve been working</b> here for a year.", 'started in the past, continues now'], ['How long <b>have</b> you <b>been learning</b> English?', 'question'],
          ["I<b>'ve written</b> three reports today.", 'simple form for results and numbers']], 'have / has + been + -ing · for, since, all day, lately')
    r = g('12 · Third conditional (p. 133)', [["If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean.", 'imaginary past: I moved, and I learned it'],
          ["If I<b>'d known</b>, I<b>'d have called</b>.", "short forms: 'd = had / would"]], 'If + Past Perfect, would have + past participle · no <i>would</i> after <i>if</i>')
    r += box('tip', 'All the conditionals', '<p><b>Zero</b> (going further) If you heat water, it boils.<br><b>First</b> If it rains, we\'ll stay in.<br><b>Second</b> If I won, I\'d travel.<br><b>Third</b> If I\'d known, I\'d have called.<br><b>Mixed</b> (going further) If I hadn\'t moved, I wouldn\'t be here now.</p>')
    return gpage(150, l, r)

def tpage_map(u, first):
    return {f'{u}.1': first + 1, f'{u}.2': first + 5, f'{u}.3': first + 5, f'{u}.4': first + 6}

UNITS = [(6, 62, content6, reviews.R2), (7, 76, content7, None), (8, 86, content8, None), (9, 96, content9, reviews.R3),
         (10, 110, content10, None), (11, 120, content11, None), (12, 130, content12, reviews.R4)]

def as_page(num, u, first, content, R):
    tp = tpage_map(u, first)
    if R: tp[R['track']['id']] = R['p'] + 1
    b = ''.join(as_block(t, tp[t['id']]) for t in content.TRACKS)
    css = AS_CSS.replace('font-size:11px;line-height:1.46', 'font-size:10.2px;line-height:1.4')
    return back_page(num, 'A', 'audioscripts', 'Audioscripts', css + f'<div class="as">{b}</div>')

PAGES = [(147, p147, 'Grammar overview'), (148, p148, 'Grammar overview'), (149, p149, 'Grammar overview'), (150, p150, 'Grammar overview')]
for i, (u, first, c, R) in enumerate(UNITS):
    PAGES.append((161 + i, (lambda u=u, first=first, c=c, R=R, n=161 + i: as_page(n, u, first, c, R)), 'Audioscripts'))

# ---- Wordlist (pp. 151–155): every vocabulary card of the app, unit by unit ----
import json, os, html as _h
def _words():
    s = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'words.js'), encoding='utf-8').read()
    s = s[s.index('const WORDS'):]; s = s[s.index('['):s.rindex(']') + 1]
    s = re.sub(r'(\{|,)\s*(unit|cards|w|d|ex):', r'\1"\2":', s)
    return json.loads(s)
WL_TITLES = {1: 'Professional Introductions & Networking', 2: 'Workplace Communication', 3: 'Company & Roles', 4: 'Meetings',
             5: 'Phone & Video Calls', 6: 'Business Travel & Events', 7: 'Customer Service', 8: 'Products & Services',
             9: 'Marketing & Sales', 10: 'Negotiating', 11: 'Presentations', 12: 'Leadership & Career Development'}
WL_CSS = '''<style>.wl{columns:2;column-gap:7mm;column-fill:auto;height:252mm}
.wl h3{font:800 12.4px Montserrat;color:#16223c;border-bottom:1.2px solid #e8a038;padding-bottom:1.1mm;margin:0 0 1.6mm;break-after:avoid;line-height:1.3}
.wl h3 span{color:#1ea898;margin-right:1.5mm}.wl h3.cont{color:#5b6475;font-weight:700}
.wl p{font-size:9.7px;line-height:1.36;margin:0 0 1.05mm;padding-left:4.2mm;text-indent:-4.2mm;break-inside:avoid}
.wl p i{display:inline-block;width:2.6mm;height:2.6mm;border:1px solid #9aa3b2;border-radius:.6mm;margin-right:1.6mm;vertical-align:-.3mm;text-indent:0}
.wl p b{font-weight:700;color:#16223c}.wl .gap{height:2.6mm}
.wlnote{font-size:9.6px;color:#5b6475;margin:0 0 2.5mm}</style>'''
def _cost(c):   # rough height of one entry, in lines of a 85 mm column
    return 1 + (len(c['w']) + len(c['d']) + 6) // 62
def _wl_pages():
    items = []
    for d in _words():
        items.append(('h', d['unit'])); items += [('c', d['unit'], c) for c in d['cards']]
    pages, cur, used, cap = [], [], 0, 2 * 52     # the first page also has the title and the note
    for it in items:
        cost = 3 if it[0] == 'h' else _cost(it[2])
        if used + cost > cap and cur:
            pages.append(cur); cur, used, cap = [], 0, 2 * 55
            if it[0] == 'c': cur.append(('h', it[1], 'cont')); used += 3
        cur.append(it); used += cost
    pages.append(cur); return pages
def wl_page(num, items, first):
    out = []
    for it in items:
        if it[0] == 'h':
            cont = len(it) > 2
            out.append(f'<h3 class="{"cont" if cont else ""}"><span>Unit {it[1]}</span>{_h.escape(WL_TITLES[it[1]])}{" (continued)" if cont else ""}</h3>')
        else:
            c = it[2]; out.append(f'<p><i></i><b>{_h.escape(c["w"])}</b> – {_h.escape(c["d"])}</p>')
    note = ('<div class="kick">Wordlist</div><h1>Units 1–12</h1><p class="wlnote">The key words and expressions of every unit. Tick ✓ the words you know. '
            'Practise them all with the vocabulary cards in the app: you hear each word, see an example and review it at the right time.</p>') if first else ''
    st = ' style="height:218mm"' if first else ''
    return back_page(num, 'W', 'wordlist', 'Wordlist', WL_CSS + note + f'<div class="wl"{st}>{"".join(out)}</div>')
_WLP = _wl_pages()
for i, items in enumerate(_WLP):
    PAGES.append((151 + i, (lambda items=items, n=151 + i, f=(i == 0): wl_page(n, items, f)), 'Wordlist'))
PAGES.sort(key=lambda x: x[0])
WL_COUNT = len(_WLP)
