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
                ('Make it indirect: <i>Where is the meeting?</i>', ''), ('Use three passive sentences to describe a process.', ''), ('Leave a voicemail for a client.', ''),
                ("You're on mute! Go back 2.", 're'), ('End a conversation politely.', ''), ('Who do you report to? Who reports to you?', ''), ('Say no politely to a request.', ''),
                ('Describe your company in three sentences.', ''), ("Ask someone about their job: three questions.", ''), ('Show us around your workplace.', ''), ("FINISH · You're the CEO!", 'st')],
      'strat': ('Strategy · Learn from mistakes', 'When someone makes a mistake in the game, write the correct sentence on a card. At the end, read all the cards together. Mistakes we notice are mistakes we remember.')}

def p38():
    return game_page(R1)

from unit10 import ex, abc, nums, EXL, model, pg, LOCAL_CSS
R1_CSS = ''

def p39():
    email = mail('<b>From:</b> Diego Alves &nbsp; <b>To:</b> Tom Clarke<br><b>Subject:</b> First shipment to Busan – a few questions', [
        'Dear Tom,', 'It was great to meet you in São Paulo last week. As promised, here are the details of our first order: two containers of snack bars, around 38,000 boxes in total. The goods are being packed now and should be ready on 1 October.',
        'I was wondering if you could help me with three things. Could you tell me how long the journey to Busan usually takes? Do you know if the containers need to be refrigerated? And would you mind sending me a list of the customs documents we need?',
        "I'm working from our second warehouse this week, so the best way to reach me is by email.", 'Best regards,<br>Diego Alves · Logistics Manager · Verdeo Snacks'])
    ri = ['What is in the first order? <b>Two containers of snack bars – around 38,000 boxes.</b>', 'What is happening to the goods at the moment?',
          'What three things does Diego want to know?', 'Why should Tom email and not call?']
    left = (ex(2, "Read Diego's email. Then answer the questions.", 'i', 6, hs='r1a2', body='<div style="margin-top:2mm">' + email + '</div>' + abc(ri, 1, nums(len(ri))))
            + ex(3, 'You are Tom. Write a reply to Diego (80–100 words). Answer his questions and ask one of your own.', 'i', 12,
                 body='<p style="font-size:11.2px;color:#5d6b7e;margin-top:1.6mm">Journey: about 35 days · No refrigeration needed below 25&nbsp;°C · List of documents: attached</p><div class="lines">' + '<div></div>' * 7 + '</div>'))
    checks = ["I work here since 2019. → <b>I've worked here since 2019.</b>", 'Could you tell me where is the lab?', 'She is working in Finance for six years.', 'Would you mind to call me back?', 'The bars are pack by machines.',
              'We are needing a new assistant.', 'Do you know does Tom speak Portuguese?', 'Diego is responsible of logistics.', 'What do you do at the moment? – I\'m writing a report.',
              'Nice to meet you. – Nice to meet you, too. What is your work?']
    rows = [[EXL + '&nbsp; Date', 'Monday 2 June']] + [[a, ''] for a in ['Start time', 'Go to', 'Bring', 'First meeting with']]
    tb = table(['Induction day', 'Notes'], rows, 't wr mt keycol', ['42%', '58%']).replace('<tr><td class=k>' + EXL, '<tr class="exr"><td class=k>' + EXL, 1)
    right = (ex(4, "Listen to Helena's voicemail for a new employee. Complete the notes.", 'i', 5, audio='R1', hs='r1a4', body=tb)
             + ex(5, 'Correct the mistake in each sentence.', 'i', 8, hs='r1a5', body=abc(checks, 1, nums(len(checks))) + '<p style="font-size:11.2px;color:#5d6b7e;margin-top:2mm">Score: ___ / 9</p>'))
    body = f'''{R1_CSS}<div class="kick">Review 1 · Skills practice</div><h1>Listening, reading, writing</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return rpage(39, 1, '1–3', 'skills practice', body)

def p40():
    policy = ('All visitors are required to register at reception upon arrival and must present valid photo identification. Visitor badges must be worn visibly at all times while on company premises. '
              'For reasons of food safety, access to production areas is restricted to visitors accompanied by an authorised member of staff; protective clothing (coats, hairnets and overshoes) will be provided and must be worn. '
              'Photography is not permitted in production or laboratory areas without prior written consent from the Quality Department. Visitors are kindly requested to return badges to reception upon departure.')
    left = (ex(6, 'Tom is visiting Verdeo tomorrow. Read the visitor policy. Then write him a short, friendly chat message (40–60 words) covering the four most important points.', 'i', 10,
               body=f'<div class="text" style="margin-top:2mm;font-size:11.6px;line-height:1.55"><div class="tk">Verdeo Snacks · Visitor policy (extract)</div><p style="margin-top:1.4mm">{policy}</p></div>'
                    '<div class="doc" style="margin-top:3mm"><div class="db" style="padding:2.4mm 3.4mm"><b>You</b> Hi Tom! Quick info for tomorrow: …</div></div><div class="lines"><div></div><div></div><div></div><div></div></div>')
            + box('str', 'Strategy · Simplify', "<p>Change formal words into everyday words: <i>upon arrival → when you arrive, is not permitted → you can't, is required to → you need to</i>. Use short sentences and leave out details the reader doesn't need.</p>"))
    data = [('Production', 92), ('Logistics', 38), ('Sales', 34), ('Quality &amp; R&amp;D', 24), ('Marketing', 22), ('Finance &amp; IT', 18), ('HR', 12)]
    chart = ('<div style="background:#f4f6f9;border-radius:2mm;padding:3mm 3.4mm;margin-top:2.4mm;font-size:11px">' + ''.join(
        f'<div style="display:flex;align-items:center;gap:2mm;margin-bottom:1.1mm"><div style="flex:0 0 22mm;text-align:right">{d}</div><div style="height:3.6mm;width:{n / 92 * 50:.1f}mm;background:#1ea898;border-radius:.6mm"></div><b>{n}</b></div>' for d, n in data)
        + '<div style="text-align:center;color:#7b8796;margin-top:1.4mm">Verdeo Snacks · employees by department (total&nbsp;240)</div></div>')
    right = (ex(7, "A new colleague from Korea asks: \"How big are the teams at Verdeo?\" Look at the chart and explain the main points in four sentences.", 'ip', 6, body=chart + model('Most people work in production – about …'))
             + box('ul', 'Useful language · Mediating', '<p><b>Summarising</b> Basically, … · The main point is … · In short, …<br><b>Simplifying</b> In other words, … · What it means is … · So for you, this means …<br><b>Comparing</b> Most / About half / Only a few … · The biggest team is … · … is twice as big as …<br><b>Checking</b> Does that make sense? · Is that clear?</p>')
             + ex(8, 'Work in groups of three. Student A explains something from Units 1–3 (e.g. indirect questions, the passive, a company tour). Student B listens and explains it again to Student C in their own words. Student C checks with the book.', 'g', 8))
    body = f'''<div class="kick">Review 1 · Mediation</div><h1>Explain it simply</h1>
<div class="intro">Mediation means helping other people understand something: you take information from a text, a chart or a conversation and pass it on in a clear, simple way.</div>
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return rpage(40, 1, '1–3', 'mediation', body)

def p41():
    text = ('<div class="text"><div class="tk">Business culture</div><h3>The global office</h3>'
            '<p><b>A</b>&nbsp; Ten years ago, most people worked with colleagues in the same building. Today, a team meeting at Verdeo might include Leo in São Paulo, Hana in Seoul and Tom in Rotterdam – three cities, three time zones and three very different working cultures.</p>'
            "<p><b>B</b>&nbsp; Global teams are creative and flexible, but they need clear rules. Successful teams agree on a few simple things: which language and which channels to use, when meetings take place (and who has to get up early), and how quickly people should reply. They also learn to explain more and assume less. A short \"Just to check – do you mean …?\" can prevent a long misunderstanding.</p>"
            "<p><b>C</b>&nbsp; Finally, global teams make time for people, not just tasks. Two minutes of small talk at the start of a video call, a photo of the city outside your window, or a \"thank you\" in your colleague's language: these small things build trust across thousands of kilometres.</p></div>")
    q9 = ['In paragraph A, which three cities are mentioned? Write the cities. <b>São Paulo, Seoul and Rotterdam.</b>', 'In paragraph B, what three things do successful teams agree on? Write three short answers.',
          'In paragraph B, what can a short \"Just to check\" question prevent? Write one short answer.', 'In paragraph C, what small things build trust? Write two examples.']
    left = (text + '<div style="height:4mm"></div>'
            + ex(9, 'Read the text. Then answer the questions.', 'i', 5, body=abc(q9, 1, nums(len(q9)))))
    t10 = ['I have video calls with colleagues every week.', 'My team works in more than one country.', "I write emails to people whose first language isn't English.", 'I have meetings with people in other time zones.',
           'I know how to say \"thank you\" in three languages.', 'I check that people have understood me.']
    right = (ex(10, 'How global is your office (or university)? Tick (✓) the sentences that are true for you. Then compare with a partner.', 'ip', 4,
                body=abc([('<span class="cbx">✓</span>' if i == 0 else '<span class="cbx"></span>') + t for i, t in enumerate(t10)], 1, nums(len(t10))))
             + ex(11, "In groups, write five \"golden rules\" for an international team. Present them to the class and vote for the best three.", 'g', 10, body='<div class="lines"><div></div><div></div></div>')
             + box('ul', 'Useful language', "<p>Just to check – do you mean …? · So, if I understand correctly, … · Sorry, could you explain what you mean by …? · Let me say that in a different way. · Shall I send a short summary after the call?</p>")
             + box('tip', 'My progress · Units 1–3', "<p>Look back at the <i>In a nutshell</i> pages (17, 27, 37). Which can-do statements are now \"Confidently\"? Choose one goal for the next three units.</p><div class=\"lines\"><div></div></div>"))
    body = f'''<div class="kick">Review 1 · Business culture</div><h1>The global office</h1>
{photo('r1-culture', 'A hybrid meeting with colleagues in the room and on screen', '', 'round', 'height:27mm;margin-bottom:4mm')}
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return rpage(41, 1, '1–3', 'business culture', body)

PAGES = [(38, p38, 'Review 1 · Game'), (39, pg(p39), 'Review 1 · Skills'), (40, pg(p40), 'Review 1 · Mediation'), (41, pg(p41), 'Review 1 · Culture')]
