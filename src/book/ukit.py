"""Page templates for Units 6–12 and Reviews 2–4: the same look as Units 4–5 (kit.py), filled with data."""
from kit import *

class Unit:
    def __init__(self, u, title, first):
        self.u, self.title, self.first = u, title, first
    def P(self, num, label, body, dark=False):
        return page(num, self.u, self.title, label, body, dark)

    # p1 · dark opener with hero photo and a document card on top
    def opener1(self, num, goals, kicker, title_html, hero, card, acts, card_style='left:19mm;top:63mm;width:74mm'):
        body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="optags">{' <b>|</b> '.join(goals)}</div>
<div class="opbig">{self.u}</div>
<div class="opk">UNIT {self.u} · {kicker.upper()}</div>
<div class="opt">{title_html}</div>
<div class="frame" style="left:15mm;right:15mm;top:59mm;height:103mm">{photo(*hero[:3], pos=hero[3] if len(hero) > 3 else 'center')}</div>
<div class="wcard" style="{card_style}">{card}</div>
<div class="lower">{''.join(acts)}</div>'''
        return self.P(num, '', body, dark=True)

    # p2 · dark opener with a collage (free html) and activities below
    def opener2(self, num, collage, acts):
        body = f'''<div class="dark"></div><div class="cbar"></div>{collage}<div class="lower">{''.join(acts)}</div>'''
        return self.P(num, '', body, dark=True)

    def vocab(self, num, label, h1, rows, culture, right, head=('Expression', 'Meaning'), lw='48%', extra=''):
        tr = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
        left = f'''<table class="t"><colgroup><col style="width:46%"><col></colgroup><tr><th>{head[0]}</th><th>{head[1]}</th></tr>{tr}</table>
<div style="height:4mm"></div>{box('cul', 'Business culture · ' + culture[0], '<p>' + culture[1] + '</p>')}{('<div style="height:4mm"></div>' + extra) if extra else ''}'''
        body = f'''<div class="kick">Vocabulary</div><h1>{h1}</h1>
<div class="cols"><div class="col" style="flex:0 0 {lw}">{left}</div><div class="col">{''.join(right)}</div></div>'''
        return self.P(num, label, body)

    def two(self, num, label, kick, h1, left, right, intro='', top='', lw='53.5%'):
        it = f'<div class="intro">{intro}</div>' if intro else ''
        body = f'''<div class="kick">{kick}</div><h1>{h1}</h1>{it}{top}
<div class="cols"><div class="col" style="flex:0 0 {lw}">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
        return self.P(num, label, body)

    def reading_text(self, tk, title, paras, letters=True):
        ps = ''.join(f'<p>{f"<span class=pl>{chr(65 + i)}</span>" if letters else ""}{p}</p>' for i, p in enumerate(paras))
        return f'<div class="text"><div class="tk">{tk}</div><h3>{title}</h3>{ps}</div>'

    def connected(self, num, ep, title, intro, ph, left, right, nxt):
        body = f'''<span class="conn"><span class="ci">{ICONS["link"]}</span>CONNECTED · Episode {ep}</span>
<h1 style="margin-top:3mm">{title}</h1>
<div class="intro">{intro}</div>
{photo(ph[0], ph[1], ph[2], 'round', 'height:66mm;margin-bottom:4.4mm', pos=ph[3] if len(ph) > 3 else 'center 30%')}
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}{box('tip', 'Next in Connected', nxt)}</div></div>'''
        return self.P(num, f'Connected · Episode {ep}', body)

    def task(self, num, h1, ph, scen, steps, left, right):
        st = ''.join(f'<div>{i + 1}. {a}<small>{b}</small></div>' for i, (a, b) in enumerate(steps))
        body = f'''<div class="kick amber">Real-world task</div><h1>{h1}</h1>
{photo(ph[0], ph[1], ph[2], 'round', 'height:34mm')}
<div class="scen">{scen}</div>
<div class="steps">{st}</div>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
        return self.P(num, 'real-world task', body)

    def nutshell(self, num, sections, gr_title, gr_rows, gr_note, app, cans):
        nut = '<div class="nut">' + ''.join(f'<h4>{h}</h4><p>{p}</p>' for h, p in sections) + '</div>'
        gr = box('gr', gr_title, table([], gr_rows, 't keycol', ['30%', '70%']) + f'<p class="sm" style="margin-top:2mm">{gr_note}</p>')
        ap = box('app', 'In the app', f'<p>{app}</p>')
        rows = ''.join(f'<tr><td>{c}</td><td class="o"><span></span></td><td class="o"><span></span></td><td class="o"><span></span></td></tr>' for c in cans)
        body = f'''<div class="kick">In a nutshell</div><h1>Useful language and grammar</h1>
<div class="cols"><div class="col">{nut}</div><div class="col">{gr}{ap}</div></div>
<div class="kick" style="color:#2a6fd6;margin:1mm 0 2mm">How well can you do these things now?</div>
<table class="t cando" data-ex="u{self.u}can"><tr><th>I can …</th><th style="text-align:center">Not yet</th><th style="text-align:center">With help</th><th style="text-align:center;width:24mm">Confidently</th></tr>{rows}</table>
<div class="refl"><div>The most useful thing I learned:<div class="lines"><div></div><div></div></div></div><div>Where I will use it this month:<div class="lines"><div></div><div></div></div></div></div>'''
        return self.P(num, 'in a nutshell', body)

# small helpers used by the unit files
def tf(items):
    return ol(items) if items else ''

def opts(pairs, cols=2):
    return f'<div style="display:grid;grid-template-columns:repeat({cols},1fr);gap:.6mm 5mm;margin-top:2mm;font-size:12.8px">' + ''.join(f'<div>{p}</div>' for p in pairs) + '</div>'

def ticks(items):
    return '<div style="font-size:12.8px;line-height:1.75;margin-top:1.6mm">' + '<br>'.join('☐ ' + i for i in items) + '</div>'

def dialogue(lines, size='12.4px'):
    return f'<div style="font-size:{size};line-height:1.58">' + '<br>'.join(f'<b>{a}</b> {b}' for a, b in lines) + '</div>'

def match(left, right, paren=False):
    q = ')' if paren else ''
    return ('<div style="display:flex;gap:6mm;margin-top:2mm;font-size:13px;line-height:1.75"><div>' + '<br>'.join(f'{i + 1}{q} {x}' for i, x in enumerate(left)) +
            '</div><div>' + '<br>'.join(f'{chr(97 + i)}{q} {x}' for i, x in enumerate(right)) + '</div></div>')

def mail(head, paras):
    return f'<div class="doc"><div class="dh">{head}</div><div class="db">' + ''.join(f'<p class="m">{p}</p>' for p in paras) + '</div></div>'

def card_doc(kicker, title, lines, sub=''):
    s = f'<div style="color:#5d6b7e;font-size:11.2px;margin-bottom:1.6mm">{sub}</div>' if sub else ''
    return f'<div class="wk">{kicker}</div><div style="font:700 13.4px Montserrat;margin-bottom:1mm">{title}</div>{s}' + ''.join(f'<div>{l}</div>' for l in lines)

def stars(criteria):
    rows = ''.join(f'<tr><td>{c}</td><td></td><td></td><td></td></tr>' for c in criteria)
    return f'<table class="t mt"><colgroup><col style="width:52%"><col><col><col></colgroup><tr><th>Criteria</th><th style="text-align:center">★</th><th style="text-align:center">★★</th><th style="text-align:center">★★★</th></tr>{rows}</table>'

def lex(html_ex, lid):
    """Mark an activity as a listening exercise in the app (adds data-lex)."""
    return html_ex.replace('class="ex au', f'data-lex="{lid}" class="ex au', 1)
