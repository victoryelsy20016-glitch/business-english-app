"""Back of the book for Units 1–3: grammar overview (pp. 144–145) and audioscripts (pp. 156–158).
The audioscripts are read from book.js (with the corrections of content13.py), so they always match the app."""
import os, json, re
from kit import *
from extras import back_page, as_block, as_blocks, AS_CSS
import extras, content13
extras.SPEAKER = re.compile(r'^([A-ZÁÉÍÓÚÃÇ][A-ZÁÉÍÓÚÃÇ0-9 \-]+):\s*(.*)$')

ROOT = os.path.dirname(os.path.dirname(HERE))

def g(title, rows, note, widths=('34%', '66%'), head=None):
    return box('gr', title, table(list(head) if head else [], rows, 't keycol', list(widths)) + f'<p class="sm" style="margin-top:2mm">{note}</p>')

def p144():
    l = g('1 · Present Simple – your job and routines (p. 11)', [['I / you / we / they', '<b>work</b> in sales.'], ['he / she / it', '<b>manages</b> a team.'], ['questions', 'Do you <b>work</b> …? · What <b>does</b> she <b>do</b>?']],
          'usually · every week · currently (with jobs: <i>I currently work as …</i>)')
    l += g('1 · Present Perfect – experience up to now (p. 11)', [['+', "I<b>'ve worked</b> here for six years."], ['–', "She <b>hasn't finished</b> her degree yet."], ['?', '<b>Have</b> you ever <b>given</b> a presentation?']],
           'for + period (for six years) · since + point in time (since 2019) · so far · ever · never · yet', ('14%', '86%'))
    l += box('gr', '1 · Past Simple – finished career events (p. 11)', '<p>I <b>joined</b> the company <b>in 2019</b>. Before that, I <b>studied</b> business.<br>When did you <b>start</b> your job?</p><p class="sm">Use the Past Simple with a finished time: in 2019, two years ago, last month, before that.</p>')
    l += box('tip', 'Present Perfect or Past Simple?', "<div class=\"errs\"><span>I<b>'ve worked</b> in sales for five years.</span><span>→ I still work in sales.</span><span>I <b>worked</b> in sales for five years.</span><span>→ I don't work in sales now.</span></div>")
    r = box('gr', '2 · Indirect questions (p. 21)', table(['Direct', 'Indirect'], [['Where <b>is</b> the office?', 'Could you tell me where the office <b>is</b>?'], ['When <b>does</b> it <b>start</b>?', 'Do you know when it <b>starts</b>?'],
                                                                        ['<b>Is</b> Hana free?', 'Do you know <b>if</b> Hana <b>is</b> free?']], 't', ['38%', '62%'])
            + '<p class="sm" style="margin-top:2mm">Statement word order · no <i>do / does / did</i> · <i>if</i> or <i>whether</i> for yes/no questions</p>')
    r += g('2 · Polite requests (p. 21)', [['Can you …?', 'neutral, colleagues'], ['Could you …?', 'polite, all situations'], ['Would you mind + <b>-ing</b>?', 'very polite'],
                                         ['I was wondering if you could …', 'very polite, indirect'], ['I would be grateful if you could …', 'formal, emails']],
           '<i>Would you mind …?</i> → <b>Not at all.</b> = Yes, I\'ll do it.', ('60%', '40%'))
    body = (f'<div class="kick">Grammar overview</div><h1>Units 1–3</h1><div class="intro">A summary of the grammar in each unit, with extra examples. The page numbers show where you can find the lesson.</div>'
            f'<div class="cols"><div class="col">{l}</div><div class="col">{r}</div></div>')
    return back_page(144, 'G', 'grammar overview', 'Grammar overview', body)

def p145():
    l = box('gr', '3 · Present Simple or Present Continuous? (p. 31)', table(['Present Simple', 'Present Continuous'], [
            ['routines, facts, permanent situations', 'now, temporary situations, current projects, trends'], ['She <b>works</b> in HR.', "She<b>'s working</b> on a new project."],
            ['We <b>make</b> snacks.', 'Sales <b>are growing</b> this year.']], 't', ['48%', '52%'])
            + '<p class="sm" style="margin-top:2mm">usually · every day · always ↔ now · at the moment · currently · this month</p>')
    l += box('tip', 'State verbs', '<p>Verbs for thoughts, feelings and possession are not usually continuous: <i>know, need, want, like, belong, own, depend, mean, understand</i>.<br><i>I <b>need</b> the report now.</i> (not <i>I\'m needing</i>)</p>')
    r = g('3 · The passive – present (p. 32)', [['+', 'The bars <b>are packed</b> by machines.'], ['–', "Sugar <b>isn't added</b>."], ['?', 'Where <b>are</b> the ingredients <b>bought</b>?']],
          'am / is / are + past participle · use <i>by</i> to say who does the action', ('14%', '86%'))
    r += box('tip', 'Active or passive?', '<p>Active: <i>Machines <b>pack</b> the bars.</i> → the focus is on the machines.<br>Passive: <i>The bars <b>are packed</b> by machines.</i> → the focus is on the bars and the process.</p>')
    return back_page(145, 'G', 'grammar overview', 'Grammar overview', f'<div class="cols"><div class="col">{l}</div><div class="col">{r}</div></div>')

def tracks():
    s = open(os.path.join(ROOT, 'book.js'), encoding='utf-8').read()
    B = json.loads(s.split('const BOOK = ', 1)[1].strip().rstrip(';'))
    return {u: [content13.fix_track(dict(t)) for t in B['units'][u - 1]['tracks']] for u in (1, 2, 3)}

def as_html(ts):
    return as_blocks(ts, lambda t: content13.PAGE_OF.get(t['id'], content13.PAGE_OF.get(t['id'].rstrip('b'))))   # 1.3b → page of 1.3

def p156():
    b = as_html(tracks()[1])
    css = AS_CSS.replace('height:256mm', 'height:236mm')
    return back_page(156, 'A', 'audioscripts', 'Audioscripts', f'<div class="kick">Audioscripts</div><h1>Units 1–3</h1>' + css + f'<div class="as">{b}</div>')

def p157():
    return back_page(157, 'A', 'audioscripts', 'Audioscripts', AS_CSS + f'<div class="as">{as_html(tracks()[2])}</div>')

def p158():
    return back_page(158, 'A', 'audioscripts', 'Audioscripts', AS_CSS + f'<div class="as">{as_html(tracks()[3])}</div>')

PAGES = [(144, p144, 'Grammar overview'), (145, p145, 'Grammar overview'), (156, p156, 'Audioscripts'), (157, p157, 'Audioscripts'), (158, p158, 'Audioscripts')]
