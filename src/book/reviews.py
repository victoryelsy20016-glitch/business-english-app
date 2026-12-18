"""Reviews 2–4 (four pages each, like Review 1): review game · skills · mediation · culture.
Each review also gives its audio track, interactive exercises and Teacher's notes to the unit it follows."""
import html
from kit import *
from ukit import opts, mail
from content4 import gap, quiz, A, X, it, bx

H = {}   # a unit file may inject abc, nums, gx, EXL, model, ex: then the review follows the correction model (worked examples EX)

def E(d, eg):
    d['eg'] = eg
    return d

def rpage(num, r, units, label, body):
    side = 'even' if num % 2 == 0 else 'odd'
    return (f'<div class="page {side}"><div class="hd"><div class="nb">R{r}</div><div class="ln"></div><div class="lb">{label}</div></div>'
            f'<div class="bd">{body}</div><div class="ft"><div class="pn">{num}</div><div class="tx">Business English in Practice · Review {r} · Units {units}</div></div></div>')

BOARD_CSS = '''<style>.board{background:#eef4fb;border-radius:3mm;padding:3mm;display:grid;grid-template-columns:repeat(7,1fr);gap:2mm;margin:3mm 0 5mm}
.sq{position:relative;background:#fff;border:1.2px solid #d5dce5;border-radius:2mm;height:29mm;padding:5mm 2.2mm 2mm;font-size:11.2px;line-height:1.38}
.sq .no{position:absolute;right:1.8mm;top:1.2mm;font:700 9.6px Montserrat;color:#8a95a3}
.sq.st{background:#13223a;color:#fff;border-color:#13223a}.sq.am{background:#e8a038;color:#fff;border-color:#e8a038}.sq.te{background:#1ea898;color:#fff;border-color:#1ea898}.sq.re{background:#c0392b;color:#fff;border-color:#c0392b}
.sq.st .no,.sq.am .no,.sq.te .no,.sq.re .no{color:rgba(255,255,255,.75)}</style>'''

def board(squares):
    """21 squares 0–20, three rows of 7: left→right, right→left, left→right."""
    order = list(range(0, 7)) + list(range(13, 6, -1)) + list(range(14, 21))
    cells = ''
    for i in order:
        txt, kind = squares[i]
        cells += f'<div class="sq {kind}"><span class="no">{i}</span>{txt}</div>'
    return BOARD_CSS + f'<div class="board">{cells}</div>'

def game_page(R):
    how = box('tip', 'How to play', '<ol style="padding-left:4.6mm;font-size:12.4px;line-height:1.6"><li>Throw the dice and move your counter. The board goes left → right, then right → left, then left → right again.</li><li>Do the task on the square. The group decides if your answer is correct and clear.</li><li>Correct? Stay on the square. Not correct? Go back to where you were.</li><li>Coloured squares: follow the instructions.</li>' + f'<li>{R["winner"]}</li></ol>')
    right = (ex(1, 'After the game, write down three things your group found easy and one thing you want to practise more.', 'g', 5, body='<div class="lines" style="margin-top:3mm"><div></div><div></div><div></div></div>')
             + box('str', R['strat'][0], f'<p>{R["strat"][1]}</p>'))
    body = (f'<div class="kick">Review {R["r"]} · Units {R["units"]}</div><h1>{R["game_title"]}</h1><div class="intro">A board game to review Units {R["units"]}. Play in groups of three or four. You need a dice and a counter for each player.</div>'
            + board(R['board']) + f'<div class="cols"><div class="col">{how}</div><div class="col">{right}</div></div>')
    return rpage(R['p'], R['r'], R['units'], 'review game', body)

def skills_page(R):
    if R.get('eg_on') and H:
        exf, abc, nums, gx, EXL = H['ex'], H['abc'], H['nums'], H['gx'], H['EXL']
        ri = [f'{R["read_items"][0]} <b>{R["read_ex"]}</b>'] + R['read_items'][1:]
        rows = [[EXL + '&nbsp; ' + R['listen_rows'][0], R['listen_ex']]] + [[a, ''] for a in R['listen_rows'][1:]]
        tb = table(['', 'Notes'], rows, 't wr mt keycol', ['40%', '60%']).replace('<tr><td>' + EXL, '<tr class="exr"><td>' + EXL, 1)
        ck = [R['check'][0][0].replace('___', '<span class="blank f" style="width:14mm">' + R['check'][0][1][0] + '</span>')] + [t.replace('___', B()) for t, _ in R['check'][1:]]
        left = (exf(2, R['read_q'], 'i', 6, hs=f'r{R["r"]}a2', body=R['read_doc'] + abc(ri, 1, nums(len(ri))))
                + exf(3, R['read_talk'], 'p', 4))
        right = (exf(4, R['listen_q'], 'i', 6, audio=R['track']['id'], hs=f'r{R["r"]}a4', body=tb)
                 + exf(5, 'Language check. Complete the sentences with one word.', 'i', 6, hs=f'r{R["r"]}a5', body=abc(ck, 1, nums(len(ck)))))
    else:
        left = (ex(2, R['read_q'], 'i', 6, hs=f'r{R["r"]}a2', body=R['read_doc'] + ol(R['read_items']))
                + ex(3, R['read_talk'], 'p', 4))
        right = (ex(4, R['listen_q'], 'i', 6, audio=R['track']['id'], hs=f'r{R["r"]}a4', body=table(['', 'Notes'], [[a, ''] for a in R['listen_rows']], 't wr mt keycol', ['40%', '60%']))
                 + ex(5, 'Language check. Complete the sentences with one word.', 'i', 6, hs=f'r{R["r"]}a5', body=ol([s.replace('___', B()) for s, _ in R['check']])))
    body = (f'<div class="kick">Review {R["r"]} · Skills</div><h1>{R["skills_title"]}</h1>'
            f'<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>')
    return rpage(R['p'] + 1, R['r'], R['units'], 'skills practice', body)

DIV_CSS = '<style>table.t:not(.wr) td+td,table.t:not(.wr) th+th{border-left:1px solid #d5dde6}table.t:not(.wr) th+th{border-left-color:rgba(255,255,255,.55)}</style>'

def mediation_page(R):
    left = (ex(6, R['med1_q'], 'i', 10, body=f'<div class="text" style="margin-top:2mm;font-size:11.8px;line-height:1.55"><div class="tk">{R["med1_src"][0]}</div>{R["med1_src"][1]}</div>'
               f'<div class="doc" style="margin-top:3mm"><div class="db" style="padding:2.4mm 3.4mm"><b>You</b> {R["med1_start"]}</div></div><div class="lines"><div></div><div></div></div>')
            + box('str', 'Strategy · ' + R['med_strat'][0], f'<p>{R["med_strat"][1]}</p>'))
    right = (ex(7, R['med2_q'], 'ip', 6, body=R['med2_visual'] + (H['model'](R['med2_model']) if R.get('eg_on') and H else f'<div class="model">{R["med2_model"]}</div>'))
             + box('ul', 'Useful language · Mediating', '<p><b>Summarising</b> Basically, … · The main point is … · In short, …<br><b>Simplifying</b> In other words, … · What it means is … · So for you, this means …<br><b>Comparing</b> Most / About half / Only a few … · … is twice as … as …<br><b>Checking</b> Does that make sense? · Is that clear?</p>')
             + ex(8, R['med3_q'], 'g', 8))
    body = (DIV_CSS + f'<div class="kick">Review {R["r"]} · Mediation</div><h1>{R["med_title"]}</h1><div class="intro">Mediation means helping other people understand something: you take information from a text, a chart or a conversation and pass it on in a clear, simple way.</div>'
            f'<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>')
    return rpage(R['p'] + 2, R['r'], R['units'], 'mediation', body)

def culture_page(R):
    text = f'<div class="text"><div class="tk">{R["cul_tk"]}</div><h3>{R["cul_h"]}</h3>' + ''.join(f'<p>{p}</p>' for p in R['cul_text']) + '</div>'
    left = text + photo(R['cul_photo'][0], R['cul_photo'][1], R['cul_photo'][2], 'round', 'height:46mm;margin-top:4mm')
    if R.get('eg_on') and H:
        ci = [f'{R["cul_items"][0]} <b>{R["cul_ex"]}</b>'] + R['cul_items'][1:]
        q9 = H['ex'](9, R['cul_q1'], 'ip', 6, body=H['abc'](ci, 1, H['nums'](len(ci))))
    else:
        q9 = ex(9, R['cul_q1'], 'ip', 6, body=ol(R['cul_items']))
    right = (q9
             + ex(10, R['cul_q2'], 'g', 8)
             + box('cul', 'Business culture · ' + R['cul_box'][0], f'<p>{R["cul_box"][1]}</p>')
             + box('tip', 'My progress', f'<p>{R["progress"]}</p><div class="lines"><div></div><div></div></div>'))
    body = (f'<div class="kick">Review {R["r"]} · Business culture</div><h1>{R["cul_title"]}</h1>'
            f'<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>')
    return rpage(R['p'] + 3, R['r'], R['units'], 'business culture', body)

def pages(R):
    return [(R['p'], lambda: game_page(R), f'Review {R["r"]} · Game'), (R['p'] + 1, lambda: skills_page(R), f'Review {R["r"]} · Skills'),
            (R['p'] + 2, lambda: mediation_page(R), f'Review {R["r"]} · Mediation'), (R['p'] + 3, lambda: culture_page(R), f'Review {R["r"]} · Culture')]

def app_ex(R):
    r = R['r']
    if R.get('eg_on'):
        q0 = R['read_quiz'][0][0]
        g0 = f"{R['listen_rows'][0]}: <b>{R['listen_ex']}</b>"
        c0 = R['check'][0][0].replace('___', '<b>' + R['check'][0][1][0] + '</b>')
        return {
            f'r{r}a2': E(quiz(f'Review {r} · 2 · {R["read_title"]}', R['read_quiz'][1:], note=R.get('read_note')), f'{q0} → <b>{R["read_ex"]}</b>'),
            f'r{r}a4': E(gap(f'Review {r} · 4 · {R["listen_title"]}', R['listen_gap'][1:], note=R['listen_note'], audio=R['track']['id']), g0),
            f'r{r}a5': E(gap(f'Review {r} · 5 · Language check', R['check'][1:], note='Complete the sentences with one word.'), c0),
        }
    return {
        f'r{r}a2': quiz(f'Review {r} · 2 · {R["read_title"]}', R['read_quiz'], note=R.get('read_note')),
        f'r{r}a4': gap(f'Review {r} · 4 · {R["listen_title"]}', R['listen_gap'], note=R['listen_note'], audio=R['track']['id']),
        f'r{r}a5': gap(f'Review {r} · 5 · Language check', R['check'], note='Complete the sentences with one word.'),
    }

def tb_pages(R):
    r, p = R['r'], R['p']
    return {
        str(p): {'title': f'Review {r} · Game · {R["game_title"]}', 'items': [
            it('', '', '', 0, f"<p><b>Set up.</b> Groups of three or four, a dice and counters. Students play for about 20 minutes. Monitor and note good language and errors for feedback.</p>"),
            it(1, 'Reflect', 'Groups · 5 min', 5, '<p>Groups share their notes. Use the "easy / practise more" lists to plan revision.</p>'),
            bx('bc', 'Teaching tip', f'<p>{R["tb_game"]}</p>')]},
        str(p + 1): {'title': f'Review {r} · Skills', 'items': [
            it(2, R['read_title'], 'Individual · 6 min', 6, A(R['tb_read'])),
            it(3, 'Discuss', 'Pairs · 4 min', 4, '<p>Pairs answer in their own words. Encourage follow-up questions.</p>'),
            it(4, R['listen_title'], f'Individual · 6 min · Audio {R["track"]["id"]}', 6, A(R['tb_listen'])),
            it(5, 'Language check', 'Individual · 6 min', 6, A(('EX ' + R['check'][0][1][0] + ' · ' + '  '.join(f'{i} {a[0]}' for i, (_, a) in enumerate(R['check'][1:], 1))) if R.get('eg_on') else ' · '.join(f'{i + 1} {a[0]}' for i, (_, a) in enumerate(R['check'])))),
            bx('st', f'Audioscript {R["track"]["id"]}', f'<p>{html.escape(R["track"]["script"][:420])} …</p>')]},
        str(p + 2): {'title': f'Review {r} · Mediation · {R["med_title"]}', 'items': [
            it(6, 'Simplify a text', 'Individual · 10 min', 10, X('MODEL ANSWER', R['tb_med1'])),
            it(7, 'Explain a chart', 'Individual → pairs · 6 min', 6, X('MODEL ANSWER', R['tb_med2'])),
            it(8, 'Explain it again', 'Groups · 8 min', 8, '<p>Student A explains, Student B re-explains to C in simpler words, C checks with the book. Rotate roles.</p>')]},
        str(p + 3): {'title': f'Review {r} · Business culture · {R["cul_title"]}', 'items': [
            it(9, 'Read and answer', 'Individual → pairs · 6 min', 6, A(R['tb_cul'])),
            it(10, 'Discuss', 'Groups · 8 min', 8, '<p>Groups compare experiences and agree on three tips. Each group shares one tip with the class.</p>'),
            bx('st', 'My progress', '<p>Students write what they can do better now than at the start of the block, and one goal for the next units.</p>')]},
    }

# ===================== REVIEW 2 · Units 4–6 =====================
R2 = {
 'eg_on': True, 'read_ex': 'The venue was booked up on the 21st.', 'listen_ex': 'the rooftop at the Lotte Hotel in Myeongdong', 'cul_ex': '9&nbsp;p.m.',
 'r': 2, 'units': '4–6', 'p': 72,
 'game_title': 'Around the world in 20 squares', 'winner': 'The first player to reach FINISH wins a trip around the world!',
 'board': [('START', 'st'), ('Interrupt politely – twice.', ''), ('Name four points on an agenda.', ''), ('Make a suggestion with <i>How about …?</i>', ''),
           ('Coffee break! Miss a turn.', 'am'), ('Leave a voicemail for a client.', ''), ('Spell your name and email address.', ''),
           ('Move a meeting politely to another day.', ''), ('Upgrade to business class! Go forward 2.', 'te'), ('Finish: <i>If my flight is late, …</i>', ''),
           ('Recommend a restaurant in your city.', ''), ('Ask three small-talk questions.', ''), ('Use three travel phrasal verbs.', ''),
           ('Your screen froze! Go back 2.', 're'), ('Disagree politely with: <i>Meetings are a waste of time.</i>', ''), ('Summarise three action points.', ''),
           ('Describe a travel problem you had.', ''), ('What are you doing this weekend?', ''), ('Invite the group to an event.', ''), ('End a phone call politely.', ''),
           ('FINISH · Bon voyage!', 'st')],
 'strat': ('Strategy · Collect good phrases', 'When another player uses a phrase you like, write it down. At the end, each player chooses a favourite phrase and uses it in a new sentence.'),
 'skills_title': 'The launch party',
 'read_q': "Read Marina's email to the Seoul team. Then answer the questions.",
 'read_doc': mail('<b>From</b> Marina Lopes · <b>To</b> Seoul team · <b>Subject</b> Launch party – a few decisions', [
     'Hi all, thanks for a great planning call yesterday. A quick summary of what we agreed:',
     '• The party will be on <b>Friday 28 November</b>, not the 21st – the venue was booked up.<br>• We\'ll invite 120 guests, including 30 from abroad. Ji-woo will send the invitations by Friday.<br>• If the weather is good, drinks will be on the roof terrace.<br>• I\'m flying in on Wednesday, so I can meet Hanbit on Thursday.',
     "Let me know if I've missed anything. Marina"]),
 'read_items': ['Why did they move the date?', 'How many guests are coming from abroad?', 'What happens if the weather is good?', 'When is Marina meeting Hanbit?'],
 'read_talk': 'Have you ever helped organise an event? What went well – and what went wrong? And why?',
 'listen_q': 'Listen to Ji-woo\'s voicemail for Leo. Complete the notes.',
 'listen_rows': ['Venue', 'Date and time', 'Number of guests', 'Guest list needed by', 'Speaker at 7.30&nbsp;p.m.'],
 'check': [("We didn't ___ a decision – let's meet again on Monday.", ['reach']), ('Sorry, you\'re breaking ___. Can you hear me?', ['up']),
           ("If you book early, you'll ___ a better price.", ['get']), ("I'm ___ Tom at the airport at ten. It's all arranged.", ['meeting']),
           ('Can you pick me ___ at the station?', ['up']), ("Sorry, could I just come ___ here? I have a quick question.", ['in'])],
 'track': {'id': 'R2', 'title': "Review 2 · Ji-woo's voicemail", 'src': '', 'script':
   "JI-WOO: Hi Leo, it's Ji-woo. Just a quick update on the launch party. I've booked the venue – the rooftop at the Lotte Hotel in Myeongdong – for Friday the twenty-eighth, from seven to ten p.m. We're expecting about a hundred and twenty guests. The catering company needs the final guest list by Monday, so could you send me your names before the weekend? Oh, and our CEO, Marina Lopes, will say a few words at half past seven. Call me back when you can. Bye!"},
 'read_title': "Marina's email", 'read_quiz': [
   ('Why did they move the date?', ['The venue was booked up on the 21st.', 'Marina was busy.', 'The weather was bad.'], 0),
   ('How many guests are coming from abroad?', ['120', '21', '30'], 2),
   ('What happens if the weather is good?', ['The party will start earlier.', 'Drinks will be on the roof terrace.', 'They will invite more guests.'], 1),
   ('When is Marina meeting Hanbit?', ['on Thursday', 'on Wednesday', 'on Friday'], 0)], 'read_note': 'Read the email on page 73.',
 'listen_title': "Ji-woo's voicemail", 'listen_note': "Listen to Ji-woo's voicemail and complete the notes.",
 'listen_gap': [('Venue: ___', ['myeongdong']), ('Date: Friday the ___', ['28th', '28', 'twenty-eighth']),
   ('Guests: about ___', ['120', 'a hundred and twenty', 'one hundred and twenty']), ('Guest list needed by: ___', ['monday']), ('Speaker at 7.30 p.m.: ___', ['marina', 'marina lopes', 'the ceo'])],
 'med_title': 'Explain it simply',
 'med1_q': 'Leo has to change his hotel booking. Read the hotel\'s policy. Then write him a short, friendly chat message (40–60 words) covering the most important points.',
 'med1_src': ('Haeundae Bay Hotel · Cancellation policy (extract)', 'Reservations may be modified or cancelled free of charge up to 48 hours prior to the scheduled date of arrival. Cancellations received within 48 hours of arrival, or failure to arrive, will incur a charge equivalent to the first night of the stay. Modifications are subject to availability. Guests requiring early check-in (before 15.00) are advised to contact reception in advance; a supplementary fee may apply.'),
 'med1_start': 'Hi Leo! Quick info about the hotel: …',
 'med_strat': ('Simplify', 'Change formal words into everyday words: <i>prior to → before, incur a charge → you pay, are advised to → should</i>. Keep only what the reader needs.'),
 'med2_q': 'A new colleague in Rotterdam asks: "When can we all meet online?" Look at the table and explain the best time in four sentences.',
 'med2_visual': table(['', 'São Paulo', 'Rotterdam', 'Seoul'], [['Option A', '07.00', '11.00', '19.00'], ['Option B', '09.00', '13.00', '21.00'], ['Option C', '20.00', '00.00', '08.00']], 't mt'),
 'med2_model': 'Basically, option A is the best: it\'s early in São Paulo, but …',
 'med3_q': 'Work in groups of three. Student A explains something from Units 4–6 (e.g. future forms, the first conditional, an agenda). Student B explains it again to Student C in their own words. Student C checks with the book.',
 'cul_title': 'Working across time zones', 'cul_tk': 'From a business blog', 'cul_h': 'When your team never sleeps',
 'cul_text': ["For international teams, time zones can be the biggest challenge. When it's 9 a.m. in São Paulo, it's 1 p.m. in Rotterdam and 9 p.m. in Seoul. Somebody is always tired, hungry or about to go home.",
   "Successful teams share the pain: they rotate meeting times, so the same people don't always join at midnight. They record meetings for colleagues who can't attend, and they use written updates for anything that doesn't need a conversation.",
   "They also agree on \"quiet hours\" when nobody expects an answer. A message at 11 p.m. is fine – an angry follow-up at 11.05 is not."],
 'cul_photo': ('r2-culture', 'Three world clocks above a busy office', 'Photorealistic photo, three wall clocks labelled São Paulo, Rotterdam and Seoul above a modern open-plan office, a woman on a late-evening video call with colleagues in daylight on screen, warm lamp light, 3:2'),
 'cul_q1': 'Read the text. Then answer the questions.',
 'cul_items': ['What time is it in Seoul when it is 9&nbsp;a.m. in São&nbsp;Paulo?', 'Why do teams rotate meeting times?', 'What do they do for people who can\'t attend?', 'What are "quiet hours"?'],
 'cul_q2': 'Discuss. Do you work or study with people in other time zones? What rules would you suggest for your team?',
 'cul_box': ('Time and punctuality', 'Five minutes late can be normal in one culture and rude in another. Online, many international teams agree to start on time and finish early – it shows respect for everyone\'s day.'),
 'progress': 'What can you do better in English now than at the start of Unit 4? Write two things.',
 'tb_game': 'Before playing, revise the functions quickly on the board: interrupting, suggestions, future forms, small talk, the first conditional.',
 'tb_read': 'EX The venue was booked up on the 21st. · 1 30  2 Drinks will be on the roof terrace.  3 on Thursday',
 'tb_listen': 'EX Venue: the rooftop at the Lotte Hotel in Myeongdong · Date: Friday the 28th, 7–10 p.m. · Guests: about 120 · Guest list: by Monday · Speaker: Marina Lopes (the CEO)',
 'tb_med1': "Hi Leo! Quick info about the hotel: you can change or cancel for free until 48 hours before you arrive. After that, you pay one night. Changes depend on free rooms. If you want to check in before 3 p.m., call reception first – it may cost extra. Hope that helps!",
 'tb_med2': 'Basically, option A is the best. It\'s early in São Paulo – 7 a.m. – but it\'s 11 in Rotterdam and 7 p.m. in Seoul, so nobody works at midnight. Option C is bad for Rotterdam because it\'s midnight there. Does that make sense?',
 'tb_cul': 'EX 9 p.m. · 1 So the same people don\'t always join at midnight.  2 They record meetings and use written updates.  3 Times when nobody expects an answer',
}

# ===================== REVIEW 3 · Units 7–9 =====================
R3 = {
 'eg_on': True, 'read_ex': 'At the office, from a colleague.', 'listen_ex': 'two bars were broken', 'cul_ex': 'An upgrade.',
 'r': 3, 'units': '7–9', 'p': 106,
 'game_title': 'The customer is always right', 'winner': 'The first player to reach FINISH is Employee of the Month!',
 'board': [('START', 'st'), ('Apologise in three different ways.', ''), ('Name four problems with a product.', ''), ('Make it polite: <i>Send me the invoice.</i>', ''),
           ('Coffee break! Miss a turn.', 'am'), ('Compare two phones with <i>much</i> and <i>slightly</i>.', ''), ('Say: 1.8M · 9.4% · 12,500', ''),
           ('Explain: <i>While we were …, …</i>', ''), ('Five-star review! Go forward 2.', 'te'), ('Turn a feature into a benefit.', ''),
           ('Report: <i>"I love it," she said.</i>', ''), ('Describe your phone in three sentences.', ''), ('Use the past passive about your company.', ''),
           ('One-star review! Go back 2.', 're'), ('Offer a refund or a replacement.', ''), ('What is the best product you own? And why?', ''),
           ('Start a pitch with <i>Imagine if …</i>', ''), ('Use LAST for: <i>My order is late.</i>', ''), ('Say three things a customer told you.', ''), ('Tell a 30-second story about a product.', ''),
           ('FINISH · Employee of the Month!', 'st')],
 'strat': ('Strategy · Record yourself', 'Record one answer from the game on your phone. Listen and check: grammar, pronunciation and tone. Then record it again – you\'ll hear the difference!'),
 'skills_title': 'Happy customers',
 'read_q': 'Read the customer review. Then answer the questions.',
 'read_doc': mail('<b>★★★★☆</b> Jun, Seoul · <i>Verdeo Sesame & Honey Bar</i>', [
     "I was looking for a healthy snack for my office when a colleague gave me one of these. It's much less sweet than most bars and nearly as filling as a sandwich.",
     "My first box was damaged when it arrived, so I called customer service. The agent apologised, told me she would send a new box, and it was delivered the next day – with a free sample of the yuzu flavour! I'm docking one star because the pack is still hard to open."]),
 'read_items': ['Where did Jun first try the bar?', 'How is it different from most bars?', 'What was the problem with the first box?', "Why isn't the review five stars?"],
 'read_talk': 'Have you ever written an online review? Was it positive or negative? And why?',
 'listen_q': 'Listen to a customer call. Complete the notes.',
 'listen_rows': ['Problem', 'Best before date', 'Solution', 'Flavour chosen', 'Store'],
 'check': [("I'm afraid there ___ to be a problem with your order.", ['seems']), ('Would you mind ___ me the photos?', ['sending']),
           ("It's ___ far the best product on the market.", ['by']), ("It isn't as cheap ___ the basic model.", ['as']),
           ('The campaign was ___ in May.', ['launched']), ('She ___ me that she loved the new flavour.', ['told'])],
 'track': {'id': 'R3', 'title': 'Review 3 · A customer call', 'src': '', 'script':
   "AGENT: Good afternoon, Verdeo customer service. This is Sara. How can I help?\n"
   "CUSTOMER: Hello. I bought a box of your sesame bars at a Hanbit store yesterday, and two of the bars were broken.\n"
   "AGENT: I'm really sorry to hear that. Could you tell me the date on the box?\n"
   "CUSTOMER: Yes, it says best before the twelfth of June.\n"
   "AGENT: Thank you. I can send you two new boxes, any flavour you like, free of charge.\n"
   "CUSTOMER: Oh, that's very kind. Can I have the yuzu ones?\n"
   "AGENT: Of course. And would you mind telling me which store it was? We'd like to look into what happened.\n"
   "CUSTOMER: The Hanbit store near Gangnam Station.\n"
   "AGENT: Perfect. You'll receive the boxes within three days. Thank you for letting us know."},
 'read_title': "Jun's review", 'read_quiz': [
   ('Where did Jun first try the bar?', ['at the office, from a colleague', 'at a trade fair', 'in a supermarket'], 0),
   ('How is it different from most bars?', ['It is cheaper.', 'It is bigger.', 'It is much less sweet.'], 2),
   ('What was the problem with the first box?', ['It was late.', 'It was damaged.', 'It was the wrong flavour.'], 1),
   ("Why isn't the review five stars?", ['The pack is hard to open.', 'The agent was rude.', 'The price is high.'], 0)], 'read_note': 'Read the review on page 107.',
 'listen_title': 'A customer call', 'listen_note': 'Listen to the call and complete the notes.',
 'listen_gap': [('Problem: two bars were ___', ['broken']), ('Best before: the twelfth of ___', ['june']), ('Solution: two new ___, free of charge', ['boxes']),
   ('Flavour chosen: ___', ['yuzu']), ('Store: near ___ Station', ['gangnam'])],
 'med_title': 'Pass it on',
 'med1_q': "The product team asks: 'What do customers say about our packs?' Read the long review. Write a short summary for the team (40–60 words).",
 'med1_src': ('Online review (extract)', "Honestly, I really, really wanted to love these bars, and taste-wise I absolutely do – the black rice one is incredible – but every single time I try to open the pack at my desk I end up tearing the whole thing, crumbs everywhere, and my colleagues laugh at me. Also, it says 'resealable', but once it's torn it obviously doesn't close any more. Smaller issue: the text on the back is tiny. Please fix the pack and I'll buy a box every week!"),
 'med1_start': 'Hi team, a quick summary of the review: …',
 'med_strat': ('Find the main point', 'Long reviews mix feelings and facts. Underline the facts (what the problem is, what the customer wants), leave out the feelings, and start your summary with the most important point.'),
 'med2_q': 'Your manager asks: "Why do customers call us?" Look at the chart and explain the main points in four sentences.',
 'med2_visual': '<div style="font-size:12px;margin-top:2mm">' + ''.join(f'<div style="display:flex;align-items:center;gap:2mm;margin:1.2mm 0"><span style="width:30mm;text-align:right">{a}</span><span style="height:5mm;width:{w}mm;background:#1ea898;border-radius:1mm"></span><b>{n}%</b></div>' for a, w, n in [('Late delivery', 60, 38), ('Damaged product', 40, 24), ('Hard-to-open pack', 30, 18), ('Wrong product', 20, 12), ('Other', 13, 8)]) + '<div style="color:#7b8796;font-size:10.6px">Customer calls, last 3 months (total 1,250)</div></div>',
 'med2_model': 'Most calls – about four in ten – are about late deliveries …',
 'med3_q': 'Work in groups of three. Student A describes a product they love. Student B tells Student C what A said (reported speech). Student C asks A whether B reported it accurately.',
 'cul_title': 'Customers around the world', 'cul_tk': 'From a service training guide', 'cul_h': 'One complaint, three cultures',
 'cul_text': ["Imagine the same problem in three countries: a hotel guest's room isn't ready. In the USA, the guest may complain loudly and expect an upgrade. In Japan, the guest may say nothing – and never come back. In Brazil, the guest may joke with the receptionist and then expect a personal solution.",
   "Good service teams learn to read these signals. A quiet customer is not always a happy one. A friendly customer can still be very disappointed. And a direct customer is not necessarily rude – they may simply want the problem solved fast.",
   "The safest strategy everywhere? Listen carefully, apologise sincerely and ask what would make things right."],
 'cul_photo': ('r3-culture', 'A hotel receptionist helping an international guest', 'Photorealistic photo, friendly hotel receptionist helping a tired international guest with a suitcase at a modern hotel reception desk, both smiling, warm lobby light, 3:2'),
 'cul_q1': 'Read the text. Then answer the questions.',
 'cul_items': ['What might a guest in the USA expect?', "Why isn't a quiet customer always a happy one?", 'Is a direct customer always rude?', 'What is the safest strategy?'],
 'cul_q2': 'Discuss. How do customers complain in your country? What surprises visitors about service there?',
 'cul_box': ('Service expectations', 'In some countries, staff are expected to be very formal; in others, friendly and personal. Tipping, waiting times and "the customer is always right" all change from culture to culture.'),
 'progress': 'What can you do better in English now than at the start of Unit 7? Write two things.',
 'tb_game': 'Before playing, revise LAST, polite language, comparatives, the passive and reported speech with quick examples on the board.',
 'tb_read': 'EX at the office, from a colleague · 1 It is much less sweet.  2 It was damaged.  3 The pack is hard to open.',
 'tb_listen': 'Problem: two bars were broken · Best before: 12 June · Solution: two new boxes, free · Flavour: yuzu · Store: near Gangnam Station',
 'tb_med1': 'Hi team, a quick summary of the review: the customer loves the taste, especially black rice, but the pack is very hard to open – it tears and makes crumbs. After that it doesn\'t close again. The text on the back is also too small. If we fix the pack, she says she will buy a box every week.',
 'tb_med2': 'Most calls – about four in ten – are about late deliveries. About a quarter are about damaged products. Almost one in five calls is about the pack, which is hard to open. Only a few calls are about the wrong product.',
 'tb_cul': 'EX an upgrade · 1 They may never come back.  2 No – they may just want a fast solution.  3 Listen, apologise and ask what would make things right.',
}

# ===================== REVIEW 4 · Units 10–12 =====================
R4 = {
 'eg_on': True, 'read_ex': 'Japan.', 'listen_ex': 'Head of People', 'cul_ex': 'Employers want people who can use English with confidence.',
 'r': 4, 'units': '10–12', 'p': 140,
 'game_title': 'The final deal', 'winner': 'The first player to reach FINISH gets the job!',
 'board': [('START', 'st'), ('Make a proposal with <i>What if we …?</i>', ''), ('Give your bottom line for selling your car.', ''), ('Finish: <i>If I won a million euros, …</i>', ''),
           ('Coffee break! Miss a turn.', 'am'), ('Describe a graph: sales rose …', ''), ('Use three signposting phrases.', ''),
           ('Answer a tough question politely.', ''), ('Promotion! Go forward 2.', 'te'), ('What have you been doing lately?', ''),
           ('Give feedback: one strength, one thing to improve.', ''), ('Tell a STAR story about a problem you solved.', ''), ('Finish: <i>If I hadn\'t studied English, …</i>', ''),
           ('Deadlock! Go back 2.', 're'), ('Make a concession – but get something back.', ''), ('Describe your ideal boss.', ''),
           ('Where do you see yourself in five years?', ''), ('Close the deal and summarise it.', ''), ('Present your town in 30 seconds.', ''), ('Thank your team in one minute.', ''),
           ('FINISH · You got the job!', 'st')],
 'strat': ('Strategy · Keep going', 'You have finished the book – but not your English. Choose one thing from the game that was difficult and practise it for five minutes a day this month.'),
 'skills_title': 'A new job',
 'read_q': 'Read the job advert. Then answer the questions.',
 'read_doc': mail('<b>Verdeo Snacks · Seoul</b> · Job advert', [
     "<b>Marketing Manager, Japan launch</b> – Verdeo has been growing fast in Korea, and next year we're launching in Japan.",
     "You'll lead a team of four, work closely with our Head of Asia and present results to the board every quarter. You have at least one year's marketing experience in Asia, excellent English and you love working across cultures. Japanese is a plus, not a must.",
     "Apply by 31 May with your CV and a cover letter. Interviews will take place in Seoul in June."]),
 'read_items': ['Which country is Verdeo launching in next?', 'How big is the team?', 'Is Japanese necessary?', 'Where will the interviews take place?'],
 'read_talk': 'Would you like this job? Which parts would you find easy, and which would be difficult? And why?',
 'listen_q': "Listen to Hana's welcome talk to the Seoul team. Complete the notes.",
 'listen_rows': ["Hana's job", 'Team now', 'Team in December', 'Sales growth last year', 'New market this year'],
 'check': [("If you order 20,000 bars, we'll ___ you a discount.", ['give']), ('If I ___ you, I would accept the offer.', ['were']),
           ('Sales rose ___ 20% in March.', ['by']), ("Let's move ___ to the next slide.", ['on']),
           ("I've been ___ here for a year now.", ['working']), ("If I hadn't missed that flight, I ___ have met her.", ["wouldn't", 'would not'])],
 'track': {'id': 'R4', 'title': "Review 4 · Hana's welcome talk", 'src': '', 'script':
   "HANA: Good morning, everyone, and a special welcome to our six new colleagues, who start today. I'm Hana Kim, Head of People for Verdeo Asia, and I'd like to say a few words about our plans. First, our team. We're twenty-two people today, and we plan to be thirty by December. Second, our goals. Sales in Korea rose by more than a thousand percent last year. This year, we're opening in Japan. Finally, how we work. I hope everyone here feels free to ask questions and to disagree. And if you ever need feedback – or a map of Seoul – Leo is happy to help."},
 'read_title': 'The job advert', 'read_quiz': [
   ('Which country is Verdeo launching in next?', ['Korea', 'Japan', 'China'], 1),
   ('How big is the team?', ['twelve people', 'four people', 'twenty-two people'], 1),
   ('Is Japanese necessary?', ['No, it is a plus.', 'Yes, it is a must.'], 0),
   ('Where will the interviews take place?', ['online', 'in São Paulo', 'in Seoul'], 2)], 'read_note': 'Read the job advert on page 141.',
 'listen_title': "Hana's welcome talk", 'listen_note': "Listen to Hana's talk and complete the notes.",
 'listen_gap': [("Hana's job: Head of ___", ['people']), ('Team now: ___ people', ['22', 'twenty-two']), ('Team in December: ___', ['30', 'thirty']),
   ('Sales growth last year: more than ___%', ['1000', '1,000', 'a thousand', 'one thousand']), ('New market this year: ___', ['japan'])],
 'med_title': 'Make it clear',
 'med1_q': 'A new colleague asks about the GoMart contract. Read the extract. Write a short, friendly chat message (40–60 words) that explains it simply.',
 'med1_src': ('Supply agreement · Clause 7 (extract)', 'The Supplier shall grant the Buyer exclusive distribution rights within the convenience store channel in the Republic of Korea for a period of twelve (12) months from the Effective Date. In the event that Products remain unsold ninety (90) days following delivery, the Supplier undertakes to repurchase such Products at the original invoice price. Payment shall be effected within thirty (30) days of receipt of invoice.'),
 'med1_start': 'Hi! The GoMart contract in simple words: …',
 'med_strat': ('Explain, don\'t translate', 'With legal or technical texts, don\'t translate word by word. Ask: <i>What does this mean for my colleague?</i> Then say it with everyday words and examples.'),
 'med2_q': 'Your team asks: "How are we doing?" Look at the graph and describe the trend in four sentences.',
 'med2_visual': '<svg viewBox="0 0 300 120" style="width:100%;margin-top:2mm"><g stroke="#e3e7ee"><line x1="30" y1="10" x2="290" y2="10"/><line x1="30" y1="45" x2="290" y2="45"/><line x1="30" y1="80" x2="290" y2="80"/><line x1="30" y1="105" x2="290" y2="105"/></g><polyline fill="none" stroke="#1ea898" stroke-width="3" points="40,100 80,96 120,70 160,48 200,18 240,40 280,42"/><g font-size="9" fill="#5d6b7e" font-family="Inter"><text x="34" y="117">Dec</text><text x="74" y="117">Jan</text><text x="114" y="117">Feb</text><text x="154" y="117">Mar</text><text x="194" y="117">May</text><text x="234" y="117">Jul</text><text x="274" y="117">Aug</text><text x="2" y="14">90k</text><text x="2" y="49">60k</text><text x="2" y="84">30k</text></g></svg><div style="color:#7b8796;font-size:10.6px">Verdeo Korea · bars sold per month</div>',
 'med2_model': 'Sales started slowly in December, then rose sharply …',
 'med3_q': 'Work in groups of three. Student A explains a career plan for the next five years. Student B summarises it for Student C. Student C asks A one question.',
 'cul_title': 'Your career in English', 'cul_tk': 'From a careers magazine', 'cul_h': 'English opens doors – if you use it',
 'cul_text': ["For millions of professionals, English is the language of the next job: the international project, the trade fair, the video call with a client on the other side of the world.",
   "But a certificate alone is rarely enough. Employers look for people who can use English with confidence: lead a meeting, handle a complaint, present results and build relationships. Mistakes are normal – silence is the real problem.",
   "Experts give the same advice: use English every week, not just in class. Join an online community, volunteer for international projects, watch talks in English – and say yes when someone asks: 'Could you present this?'"],
 'cul_photo': ('r4-culture', 'A young professional presenting confidently to an international team', 'Photorealistic photo, a confident young professional woman presenting to a small international team in a modern meeting room, colleagues of different nationalities listening and smiling, a screen with a simple chart, natural light, 3:2'),
 'cul_q1': 'Read the text. Then answer the questions.',
 'cul_items': ['Why is a certificate alone rarely enough?', 'What do employers look for?', "What is 'the real problem'?", 'What do experts advise?'],
 'cul_q2': 'Discuss. How will you use English in the next year? Make a plan with three concrete steps.',
 'cul_box': ('Building your network', 'In many international companies, jobs are found through contacts. A short message after a conference, a thank-you after a project and a regular update to old colleagues keep your network alive.'),
 'progress': 'Look back at Unit 1. What can you do in English now that you couldn\'t do then? Write three things.',
 'tb_game': 'This is the last game of the book – make it a celebration. Revise the first, second and third conditionals, trends, signposting, feedback and the STAR method before you start. Accept any correct third conditional for <i>If I hadn\'t studied English, …</i> (<i>… I wouldn\'t have got this job</i>).',
 'tb_read': 'EX Japan · 1 four people  2 No, it is a plus.  3 in Seoul',
 'tb_listen': "EX Hana's job: Head of People · 1 Team now: 22  2 Team in December: 30  3 Sales growth last year: more than 1,000%  4 New market this year: Japan",
 'tb_med1': "Hi! The GoMart contract in simple words: only GoMart can sell our bars in convenience stores in Korea for 12 months. If bars are still unsold 90 days after delivery, we buy them back at the same price. GoMart pays us within 30 days of the invoice. Easy!",
 'tb_med2': 'Sales started slowly in December, then rose sharply from February and peaked in May at about 90,000 bars. In the summer they fell slightly and levelled off at around 65,000 a month. So the trend is very positive.',
 'tb_cul': "EX Employers want people who can use English with confidence. · 1 people who can lead meetings, handle complaints, present and build relationships  2 silence  3 use English every week, not just in class",
}
