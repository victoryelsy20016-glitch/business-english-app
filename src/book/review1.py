"""Review 1 · Units 1–3 (pp. 38–41), rebuilt in HTML so the pages stay sharp at any zoom.
Same look as Reviews 2–4 (reviews.py): game · skills · mediation · culture."""
import re
from kit import *
from ukit import mail
from reviews import rpage, game_page

R1 = {'r': 1, 'units': '1–3', 'p': 38, 'game_title': 'Up the career ladder', 'winner': 'The first player to reach FINISH is the new CEO!',
      'board': [('START', 'st'), ('Introduce yourself in 30 seconds.', ''), ('Name five departments.', ''), ('Make it polite: <i>Send me the file.</i>', ''),
                ('Coffee break! Miss a turn.', 'am'), ('What are you working on at the moment?', ''), ('Say three things you have done this year.', ''),
                ('Start a conversation with a stranger at a conference.', ''), ('Promotion! Go forward 2.', 'te'), ('Explain what HR does.', ''),
                ('Make it indirect: <i>Where is the meeting?</i>', ''), ('Describe a process with 3 passive sentences.', ''), ('Leave a voicemail for a client.', ''),
                ("You're on mute! Go back 2.", 're'), ('End a conversation politely.', ''), ('Who do you report to? Who reports to you?', ''), ('Say no politely to a request.', ''),
                ('Describe your company in 3 sentences.', ''), ("Ask about someone's job: 3 questions.", ''), ('Show us around your workplace.', ''), ("FINISH · You're the CEO!", 'st')],
      'strat': ('Strategy · Learn from mistakes', 'When someone makes a mistake in the game, write the correct sentence on a card. At the end, read all the cards together. Mistakes we notice are mistakes we remember.')}

def p38():
    return game_page(R1)

_ex = ex
def ex(*a, **k):
    h = _ex(*a, **k)
    m = re.search(r'<div class="hp">(.*?)</div>', h)
    if m:   # audio chip inline, so every number sits on the same left edge (book criterion)
        h = h.replace(m.group(0), '', 1).replace('<div class="q">', '<div class="q"><span class="ach">' + m.group(1) + '</span>', 1)
    return h

R1_CSS = """<style>
.ex.au{margin-left:0}
.ex .q .ach{display:inline-flex;align-items:center;gap:.8mm;vertical-align:.2mm;margin-right:1.8mm;padding:.1mm 1.6mm .1mm 1mm;border-radius:1.2mm;background:#fdf1dc;color:#c0812a;font:800 9.4px/1.5 Montserrat}
.ex .q .ach svg{width:3.6mm;height:3.6mm;display:inline-block;margin:0}
table.t.wr th+th{border-left-color:rgba(255,255,255,.55)}
</style>"""

def p39():
    email = mail('<b>From:</b> Diego Alves &nbsp; <b>To:</b> Tom Clarke<br><b>Subject:</b> First shipment to Busan – a few questions', [
        'Dear Tom,', 'It was great to meet you in São Paulo last week. As promised, here are the details of our first order: two containers of snack bars, around 38,000 boxes in total. The goods are being packed now and should be ready on 1 October.',
        'I was wondering if you could help me with three things. Could you tell me how long the journey to Busan usually takes? Do you know if the containers need to be refrigerated? And would you mind sending me a list of the customs documents we need?',
        "I'm working from our second warehouse this week, so the best way to reach me is by email.", 'Best regards,<br>Diego Alves · Logistics Manager · Verdeo Snacks'])
    left = (ex(2, "Reading. Read Diego's email. Answer the questions.", 'i', 6, hs='r1a2', body='<div style="margin-top:2mm">' + email + '</div>' + ol(['What is in the first order?', 'What is happening to the goods at the moment?',
                                                                                                                       'What three things does Diego want to know?', 'Why should Tom email and not call?'], 'li tight'))
            + ex(3, 'Writing. You are Tom. Reply to Diego (80–100 words). Answer his questions and ask one question of your own.', 'i', 12,
                 body='<p style="font-size:11.2px;color:#5d6b7e">Journey: about 35 days · No refrigeration needed below 25 °C · List of documents: attached</p><div class="lines"><div></div><div></div><div></div></div>'))
    checks = ['I work here since 2019.', 'Could you tell me where is the lab?', 'She is working in Finance for six years.', 'Would you mind to call me back?', 'The bars are pack by machines.',
              'We are needing a new assistant.', 'Do you know does Tom speak Portuguese?', 'Diego is responsible of logistics.', 'What do you do at the moment? – I write a report.',
              'Nice to meet you. – Nice to meet you, too. What is your work?']
    right = (ex(4, 'Listening. Helena from HR leaves a voicemail for a new employee. Complete the notes.', 'i', 5, audio='R1', hs='r1a4',
                body=table(['Induction day', 'Notes'], [[a, ''] for a in ['Date', 'Start time', 'Go to', 'Bring', 'First meeting with']], 't wr mt keycol', ['40%', '60%']))
             + ex(5, 'Language check. Correct the mistake in each sentence.', 'i', 8, hs='r1a5', body=ol(checks, 'li tight') + '<p style="font-size:11.2px;color:#5d6b7e">Score: ___ / 10</p>'))
    body = f'''{R1_CSS}<div class="kick">Review 1 · Skills practice</div><h1>Listening, reading, writing</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return rpage(39, 1, '1–3', 'skills practice', body)

def p40():
    policy = ('All visitors are required to register at reception upon arrival and must present valid photo identification. Visitor badges must be worn visibly at all times while on company premises. '
              'For reasons of food safety, access to production areas is restricted to visitors accompanied by an authorised member of staff; protective clothing (coats, hairnets and overshoes) will be provided and must be worn. '
              'Photography is not permitted in production or laboratory areas without prior written consent from the Quality Department. Visitors are kindly requested to return badges to reception upon departure.')
    left = (ex(6, 'Tom is visiting Verdeo tomorrow. Read the visitor policy. Then write him a short, friendly chat message (40–60 words) with the four most important points.', 'i', 10,
               body=f'<div class="text" style="margin-top:2mm;font-size:11.6px;line-height:1.55"><div class="tk">Verdeo Snacks · Visitor policy (extract)</div><p style="margin-top:1.4mm">{policy}</p></div>'
                    '<div class="doc" style="margin-top:3mm"><div class="db" style="padding:2.4mm 3.4mm"><b>You</b> Hi Tom! Quick info for tomorrow: …</div></div><div class="lines"><div></div><div></div></div>')
            + box('str', 'Strategy · Simplify', "<p>Change formal words into everyday words: <i>upon arrival → when you arrive, is not permitted → you can't, is required to → you need to</i>. Use short sentences and leave out details the reader doesn't need.</p>"))
    data = [('Production', 92), ('Logistics', 38), ('Sales', 34), ('Marketing', 22), ('Finance &amp; IT', 18), ('HR', 12), ('Quality &amp; R&amp;D', 24)]
    chart = ('<div style="background:#f4f6f9;border-radius:2mm;padding:3mm 3.4mm;margin-top:2.4mm;font-size:11px">' + ''.join(
        f'<div style="display:flex;align-items:center;gap:2mm;margin-bottom:1.1mm"><div style="flex:0 0 22mm;text-align:right">{d}</div><div style="height:3.6mm;width:{n / 92 * 50:.1f}mm;background:#1ea898;border-radius:.6mm"></div><b>{n}</b></div>' for d, n in data)
        + '<div style="text-align:center;color:#7b8796;margin-top:1.4mm">Verdeo Snacks · employees by department (total 240)</div></div>')
    right = (ex(7, "A new colleague from Korea asks: 'How big are the teams at Verdeo?' Look at the chart and explain the main points in four sentences.", 'ip', 6, body=chart + '<div class="model">Most people work in production – about …</div>')
             + box('ul', 'Useful language · Mediating', '<p><b>Summarising</b> Basically, … · The main point is … · In short, …<br><b>Simplifying</b> In other words, … · What it means is … · So for you, this means …<br><b>Comparing</b> Most / About half / Only a few … · The biggest team is … · … is twice as big as …<br><b>Checking</b> Does that make sense? · Is that clear?</p>')
             + ex(8, 'Work in groups of three. Student A explains something from Units 1–3 (e.g. indirect questions, the passive, a company tour). Student B listens and explains it again to Student C in their own words. Student C checks with the book.', 'g', 8))
    body = f'''<div class="kick">Review 1 · Mediation</div><h1>Explain it simply</h1>
<div class="intro">Mediation means helping other people understand something: you take information from a text, a chart or a conversation and pass it on in a clear, simple way.</div>
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return rpage(40, 1, '1–3', 'mediation', body)

def p41():
    text = ('<div class="text"><div class="tk">Business culture</div><h3>The global office</h3>'
            '<p>Ten years ago, most people worked with colleagues in the same building. Today, a team meeting at Verdeo might include Leo in São Paulo, Hana in Seoul and Tom in Rotterdam – three cities, three time zones and three very different working cultures.</p>'
            "<p>Global teams are creative and flexible, but they need clear rules. Successful teams agree on a few simple things: which language and which channels to use, when meetings take place (and who has to get up early), and how quickly people should reply. They also learn to explain more and assume less. A short 'Just to check – do you mean …?' can prevent a long misunderstanding.</p>"
            "<p>Finally, global teams make time for people, not just tasks. Two minutes of small talk at the start of a video call, a photo of the city outside your window, or a 'thank you' in your colleague's language: these small things build trust across thousands of kilometres.</p></div>")
    left = (text + '<div style="height:4mm"></div>'
            + ex(9, 'Read the text. What three rules do successful global teams agree on? What small things build trust?', 'i', 5)
            + box('ul', 'Useful language · Checking understanding', "<p>Just to check – do you mean …? · So, if I understand correctly, … · Sorry, could you explain what you mean by …? · Let me say that in a different way. · Shall I send a short summary after the call?</p>"))
    right = (ex(10, 'How global is your office (or university)? Tick (✓) the sentences that are true for you. Compare with a partner.', 'ip', 4, body=ol([f'{B("s")} {s}' for s in [
                'My team works in more than one country.', "I write emails to people whose first language isn't English.", 'I have meetings with people in other time zones.',
                "I know how to say 'thank you' in three languages.", 'I check that people have understood me.']], 'li tight'))
             + ex(11, "In groups, write five 'golden rules' for an international team. Present them to the class and vote for the best three.", 'g', 10, body='<div class="lines"><div></div><div></div><div></div></div>')
             + box('tip', 'My progress · Units 1–3', "<p>Look back at the <i>In a nutshell</i> pages (17, 27, 37). Which can-do statements are now 'Confidently'? Choose one goal for the next three units.</p><div class=\"lines\"><div></div></div>"))
    body = f'''<div class="kick">Review 1 · Business culture</div><h1>The global office</h1>
{photo('r1-culture', 'A hybrid meeting with colleagues in the room and on screen', '', 'round', 'height:49mm;margin-bottom:4mm')}
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return rpage(41, 1, '1–3', 'business culture', body)

PAGES = [(38, p38, 'Review 1 · Game'), (39, p39, 'Review 1 · Skills'), (40, p40, 'Review 1 · Mediation'), (41, p41, 'Review 1 · Culture')]
