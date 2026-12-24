"""Back of the book: grammar overview (p. 146) and audioscripts (pp. 159–160) for Units 4–5."""
import html, re
from kit import *
import content4, content5

BACK_CSS = '<style>table.t td+td,table.t th+th{border-left:1px solid #d5dde6}.wl p+h3{margin-top:3.2mm}</style>'

def nb(h):
    """No orphans: '…' sticks to the word before it, and the last word of a line of text stays with the one before."""
    h = h.replace(' …', '&nbsp;…')
    return re.sub(r' ([^ <>&]{1,14})(?=</(?:p|div)>)', r'&nbsp;\1', h)

def back_page(num, letter, label, footer, body):
    body = BACK_CSS + nb(body)
    side = 'even' if num % 2 == 0 else 'odd'
    return (f'<div class="page {side}"><div class="hd"><div class="nb">{letter}</div><div class="ln"></div><div class="lb">{label}</div></div>'
            f'<div class="bd" style="top:22.5mm">{body}</div><div class="ft"><div class="pn">{num}</div><div class="tx">Business English in Practice · {footer}</div></div></div>')

def p146():
    l = box('gr', '4 · Modals for opinions and suggestions (p. 45)', table(['Form', 'Use'], [
        ['We <b>should</b> wait. / We <b>shouldn\'t</b> wait.', 'opinion, advice'], ['We <b>must</b> finish by June.', 'strong opinion, necessary'],
        ['It <b>might / may / could</b> be too late.', 'possible, not certain'], ['We <b>could</b> ask Hana.', 'suggestion'],
        ['<b>Shall we</b> / <b>Let\'s</b> / <b>Why don\'t we</b> start?', 'suggestion + infinitive'], ['<b>How / What about</b> start<b>ing</b>?', 'suggestion + -ing']], 't', ['62%', '38%'])
        + '<p class="sm" style="margin-top:2mm">modal + infinitive without <i>to</i> · no <i>-s</i>: <i>she should</i> (not <i>shoulds</i>)</p>')
    l += box('tip', 'mustn\'t or don\'t have to?', '<p><i>You <b>mustn\'t</b> share the figures.</i> → Don\'t do it! It\'s not allowed.<br><i>You <b>don\'t have to</b> come.</i> → It isn\'t necessary, but you can.</p>')
    r = box('gr', '5 · Future forms (p. 55)', table(['Form', 'Use', 'Example'], [
        ['Present Continuous', 'arrangements', 'I<b>\'m meeting</b> Tom at ten.'], ['going to', 'plans, intentions', 'We<b>\'re going to</b> hire two people.'],
        ['going to', 'prediction from evidence', 'It<b>\'s going to</b> rain.'], ['will', 'decision now, offer, promise', 'I<b>\'ll</b> call you back.'],
        ['will', 'prediction, opinion', 'I think it <b>will</b> work.']], 't', ['31%', '33%', '36%'])
        + '<p class="sm" style="margin-top:2mm">Timetables can use the Present Simple: <i>The flight <b>leaves</b> at 23.40.</i></p>')
    r += box('tip', 'Questions about the future', '<p><i>What <b>are you doing</b> on Friday?</i> (arrangements)<br><i>What <b>are you going to</b> do about it?</i> (plans)<br><i><b>Will</b> you be at the fair?</i> · <i><b>Shall</b> I send the link?</i> (offer)</p>')
    body = f'<div class="cols"><div class="col">{l}</div><div class="col">{r}</div></div>'
    return back_page(146, 'G', 'grammar overview', 'Grammar overview', body)

SPEAKER = re.compile(r'^([A-ZÁÉÍÓÚÃÇ][A-ZÁÉÍÓÚÃÇ ]+):\s*(.*)$')

def script_html(t):
    out = []
    for line in t['script'].split('\n'):
        m = SPEAKER.match(line)
        if m:
            out.append(f'<p class="sl"><b>{m.group(1)}</b> {html.escape(m.group(2))}</p>')
        elif re.match(r'^CALL \d$', line):
            out.append(f'<p class="sc">{line.title()}</p>')
        else:
            out.append(f'<p class="sl">{html.escape(line)}</p>')
    return ''.join(out)

AS_CSS = '''<style>.as h3{font:800 13.6px Montserrat;color:#16223c;border-bottom:1.2px solid #e8a038;padding-bottom:1.4mm;margin:0 0 2mm;line-height:1.35}
.as .sl{font-size:11px;line-height:1.46;margin:0 0 1mm}.as .sl b{font:700 10.4px Montserrat;letter-spacing:.08em;color:#1ea898;margin-right:.8mm}
.as .sc{font:700 11px Montserrat;color:#2a6fd6;margin:2mm 0 1mm}.as .blk{margin-bottom:5mm}.as h3{break-after:avoid}.as{columns:2;column-gap:7mm;column-fill:auto;height:256mm}</style>'''

def as_block(t, page):
    title = t['title'].replace('Connected · Ep.', 'Connected · Episode')
    return f'<div class="blk"><h3>{t["id"]} · {html.escape(title)} (p. {page})</h3>{script_html(t)}</div>'

def as_blocks(ts, page_of):
    out, seen = [], {}
    for t in ts:
        first = seen.get(t['script'].strip())
        if first:
            title = t['title'].replace('Connected · Ep.', 'Connected · Episode')
            out.append(f'<div class="blk"><h3>{t["id"]} · {html.escape(title)} (p. {page_of(t)})</h3><p class="sl"><i>The same recording as {first} – listen again.</i></p></div>')
        else:
            seen[t['script'].strip()] = t['id']; out.append(as_block(t, page_of(t)))
    return ''.join(out)

TPAGE = {'4.1': 43, '4.2': 47, '4.3': 47, '4.4': 48, '5.1': 53, '5.2': 57, '5.3': 57, '5.4': 58}

def p159():
    b = ''.join(as_block(t, TPAGE[t['id']]) for t in content4.TRACKS)
    return back_page(159, 'A', 'audioscripts', 'Audioscripts', AS_CSS + f'<div class="as">{b}</div>')

def p160():
    b = ''.join(as_block(t, TPAGE[t['id']]) for t in content5.TRACKS)
    return back_page(160, 'A', 'audioscripts', 'Audioscripts', AS_CSS + f'<div class="as">{b}</div>')

PAGES = [(146, p146, 'Grammar overview'), (159, p159, 'Audioscripts'), (160, p160, 'Audioscripts')]
