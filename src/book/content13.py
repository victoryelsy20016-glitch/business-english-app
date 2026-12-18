"""Units 1–3 and Review 1: corrections from the book review (A2–A15, T1, T3, P1, P5) applied to the app data.
The data itself lives in book.js / teacher.js (these units were first built by hand); every fix here is idempotent,
so integrate13.py can run any number of times."""
import re

# ---- audio scripts -------------------------------------------------------
TRACK_FIX = [
    ('SOFÍA:', 'SARA:'), ('Sofía', 'Sara'),                                                          # A4
    ("we're planning to launch in Asia next year", "we're planning to launch in Asia later this year"),  # T1
    ("I'll email you the container numbers tomorrow", "I'll email you the delivery dates tomorrow"),     # A14
    ("I'm Diego Alves, and I'm in logistics.", "I'm Diego Alves, and I'm the logistics manager."),        # A13
    ('SUpervisor · recepTIONist → reCEPtionist', 'SUpervisor · reCEPtionist'),                          # A9
    ('Monday the third of June', 'Monday the second of June'),                                         # A15
]

def fix_track(t):
    for a, b in TRACK_FIX:
        t['script'] = t['script'].replace(a, b)
    return t

# ---- interactive exercises ----------------------------------------------
NEWNUM = {  # P1: Connected now comes before Writing (Connected 16–20, Writing 21–23/24)
    'u1a21': 17, 'u1L22': 18, 'u1a23': 19, 'u1a16': 21,
    'u2a20': 17, 'u2L21': 18, 'u2a22': 19, 'u2a16': 21,
    'u3a20': 17, 'u3a21': 18, 'u3a22': 19, 'u3a16': 21}
SUMMARIES = ['Priya gives a talk at a conference and sells her app to a hospital.', 'A friendly chat in a coffee queue leads to a new business contract.',
             'Three people discuss the problems of hospital technology at the keynote.']

# ---- v297 · Unit 2 variety (9 which paragraph · 10 EX · 11 EX · 12 choose (a / b) · 17 tick · 18 summary with mistakes · 19 complete · 21 order) ----
def _gap(title, items, note=None, audio=None, eg=None):
    d = {'title': title, 'type': 'gap', 'items': [{'q': q, 'answer': a} for q, a in items]}
    if note: d['note'] = note
    if audio: d['audio'] = audio
    if eg: d['eg'] = eg
    return d
def _quiz(title, items, note=None, audio=None, eg=None):
    d = {'title': title, 'type': 'quiz', 'items': [{'q': q, 'options': o, 'answer': a} for q, o, a in items]}
    if note: d['note'] = note
    if audio: d['audio'] = audio
    if eg: d['eg'] = eg
    return d
_TF, _YN, _P = ['True', 'False'], ['Yes', 'No'], ' → paragraph ___'
V297 = {
 'u2a9': _gap('9 · Which paragraph?', [('… compares one call with a lot of emails?' + _P, ['4']), ('… mentions messages late in the evening?' + _P, ['3']),
   ('… gives the number of messages per day?' + _P, ['1']), ('… says when to stop writing emails?' + _P, ['2']), ('… mentions celebrating success?' + _P, ['5'])],
   note='Which paragraph (1–6) …? Write the number.', eg='… lists three questions to ask yourself? → paragraph <b>6</b>'),
 'u2a10': _quiz('10 · True or false?', [('Email is good for people in other time zones.', _TF, 0), ('Chat messages are easy to find later.', _TF, 1),
   ('The writer thinks difficult feedback should be given by email.', _TF, 1), ('After a call, it is a good idea to send a summary.', _TF, 0)],
   note='Read Text 2.1 again.', eg='Most communication problems are caused by grammar mistakes. → <b>False</b>'),
 'u2a11': _gap('11 · Find the words', [('at once, without waiting (paragraph 3) → ___', ['immediately']), ('when people understand something wrongly (paragraph 4) → ___', ['misunderstanding', 'a misunderstanding']),
   ('a written document you can check later (paragraph 6) → ___', ['record', 'a record', 'written record', 'a written record'])],
   note='Write the word from the text.', eg='a series of emails on one topic (paragraph 2) → <b>thread</b>'),
 'u2a12': _quiz('12 · A call from Nordhaven', [('EMMA: I was wondering ___ help me.', ['if you could', 'could you'], 0),
   ('EMMA: Could you tell me how many containers ___?', ['do you need', 'you need'], 1), ('EMMA: And do you know when ___ ready?', ['the goods will be', 'will the goods be'], 0),
   ("LEO: ___ I'm not sure yet.", ['I fear', "I'm afraid"], 1), ('LEO: Can I ___ to you on that?', ['come back', 'get back'], 1),
   ('EMMA: ___. Would you mind … me an email?', ['No problem', 'No worry'], 0), ('EMMA: Would you mind ___ me an email when you know?', ['sending', 'to send'], 0),
   ("LEO: ___. I'll do it by Friday.", ['Yes, I mind', 'Not at all'], 1)],
   note='Choose the correct expression in each line. Then listen and check.', audio='2.2', eg='LEO: Verdeo Snacks, Leo Martins ___. → <b>speaking</b>'),
 'u2a20': _quiz('17 · Episode 2: Is it true?', [("Hana hasn't read Leo's email yet.", _YN, 1), ("Verdeo's launch is in September.", _YN, 0),
   ('Hana wants a long, detailed job description.', _YN, 1), ('Tom apologises for interrupting.', _YN, 0), ('Tom has a question for Leo too.', _YN, 0)],
   note='Listen to the episode. Is it true? (In the book, tick the true sentences.)', audio='2.4', eg='It is evening in Seoul. → <b>Yes</b>'),
 'u2L21': _gap('18 · Correct the summary', [('The new marketing assistant will probably work "two" days a week in the office. → ___', ['three', 'three days']),
   ('The recruitment process usually lasts about "four" weeks. → ___', ['six', 'six weeks']),
   ('… he would like Hana to send him "a report". → ___', ['the link', 'a link', 'link', 'the link to the event', 'the link to the logistics event']),
   ('Leo promises to email Tom "the prices" tomorrow. → ___', ['the delivery dates', 'delivery dates', 'the dates']),
   ('… Hana tells Leo to check his "camera" next time. → ___', ['microphone', 'his microphone', 'mic', 'the microphone'])],
   note='Listen again. The summary has five mistakes. Write the correct words. Then do activity 19.', audio='2.4b', eg='… Leo says he can send it on "Friday". → <b>Wednesday</b>'),
 'u2a22': _gap('19 · What they say', [("You'd ___ a marketing assistant, right?", ['like']), ('Could you tell me how long the process usually ___?', ['takes']),
   ('Would Wednesday ___ OK?', ['be']), ('Can I get ___ to you on that?', ['back']), ("Let's touch ___ again next Friday?", ['base'])],
   note='Then check your answers in the audioscript on page 157.', eg='Thanks for ___ late, Hana. → <b>staying</b>'),
 'u2a16': _gap("21 · Leo's email in the right order", [('"If you need any more information …"' + _P, ['4']), ('"Thank you for your call yesterday …"' + _P, ['1']),
   ('"Ideally, candidates should speak Korean and English …"' + _P, ['3'])],
   note="The paragraphs of Leo's email on page 25 are in the wrong order. Number them 1–4.", eg='"As we discussed, we would like to hire …" → paragraph <b>2</b>'),
 'u2L13': _quiz('13–14 · Polite intonation', [('1. Would you mind waiting a moment?', ['a', 'b'], 0), ('2. Sorry, could you repeat that?', ['a', 'b'], 0), ('3. Thanks so much!', ['a', 'b'], 1),
   ('A friendly voice …', ['stays flat', 'goes up and down more', 'is very fast'], 1)], note='Listen. Which version sounds friendly?', audio='2.3', eg='Could you send me the file? → <b>b</b>'),
 'u3a21': _quiz('18 · True or false?', [('New flavours are tested by customers in the lab.', _TF, 1), ('The marketing team is designing the packaging for Korea.', _TF, 0),
   ('Hana wants to know about the company culture.', _TF, 0), ('Helena is waiting for them in the canteen.', _TF, 1)],
   note='Listen again. True or false? Then do activity 19.', audio='3.3b', eg='Verdeo moved into this building two years ago. → <b>True</b>'),
}

def fix_ex(E):
    u2old = 'eg' not in E.get('u2a20', {})          # Unit 2, p. 24 before EX
    u1old = 'eg' not in E.get('u1a1b', {})          # Unit 1 before the worked examples (EX) were added
    for k, n in NEWNUM.items():
        if k in E: E[k]['title'] = re.sub(r'^\d+', str(n), E[k]['title'])
    if u1old and 'u1a1b' in E:                                                                                  # A2
        E['u1a1b']['items'][2] = {'q': "3. … repeats people's names? ___", 'answer': ['kofi']}
    if u1old and 'u1a9' in E:                                                                                   # A3
        E['u1a9'].update({'note': 'Choose the best summary of Text 1.1.', 'items': [{'q': 'The best summary is …', 'options': SUMMARIES, 'answer': 1}]})
    if u1old and 'u1a12' in E:                                                                                  # A4
        for it in E['u1a12']['items']: it['q'] = it['q'].replace('Sofía', 'Sara')
    if u1old and 'u1a21' in E:                                                                                  # A5
        E['u1a21']['items'][0] = {'q': '1. Where did Hana and Tom meet?', 'options': ['in London', 'at the summit', 'in Seoul'], 'answer': 1}
    if u2old and 'u2a20' in E:                                                                                  # A7, A14
        E['u2a20']['items'][0] = {'q': '1. Leo thanks Hana for …', 'options': ['staying late', 'sending the link', 'reading his email'], 'answer': 0}
        E['u2a20']['items'][2]['options'] = ['a link', 'a job', 'the delivery dates']
    if 'u3a20' in E:                                                                                  # A12 · v297: EX and mixed order
        E['u3a20']['note'] = 'Number the places in the order they visit them (1 = first, 4 = last).'
        E['u3a20']['items'] = [{'q': 'the lab → ___', 'answer': ['2']}, {'q': 'the warehouse → ___', 'answer': ['4']}, {'q': 'the marketing area → ___', 'answer': ['1']}]
        E['u3a20']['eg'] = 'the canteen → <b>3</b>'
    if u2old and 'u2L21' in E:                                                                                  # P3: "Job" is already printed in the book
        E['u2L21']['items'] = [it for it in E['u2L21']['items'] if it['q'] != 'Job:']
    if u1old and 'u1can' in E:                                                                                  # P3: can-do at B1+
        for it in E['u1can']['items']: it['q'] = it['q'].replace('adapt my language to formal and semi-formal situations.', 'choose polite language for formal and informal situations.')
    if 'r1a4' in E and 'eg' not in E['r1a4']:                                                         # A15
        E['r1a4']['items'][0]['answer'] = ['monday 2 june', '2 june', 'monday the second of june', '2nd june', 'june 2', 'monday 2nd june', 'monday june 2']
    if 'r1a2' in E and 'eg' not in E['r1a2']:                                                         # R1 maquetación: worked example EX in book and app
        d = E['r1a2']; d['eg'] = d['items'][0]['q'] + ' → <b>Two containers of snack bars – around 38,000 boxes.</b>'; d['items'] = d['items'][1:]
    if 'r1a4' in E and 'eg' not in E['r1a4']:
        d = E['r1a4']; d['eg'] = 'Date: <b>Monday 2 June</b>'; d['items'] = d['items'][1:]
    if 'r1a5' in E and 'eg' not in E['r1a5']:
        d = E['r1a5']; d['eg'] = "I work here since 2019. → <b>I've worked here since 2019.</b>"; d['items'] = d['items'][1:]
        for n, it in enumerate(d['items'], 1): it['q'] = re.sub(r'^\d+\.', f'{n}.', it['q'])
    if u1old and 'u1a1b' in E:                                                                                  # bep-v233: new to the job
        E['u1a1b']['items'][1]['q'] = '2. … is new to the job? ___'
    if u1old and 'u1a3' in E:
        E['u1a3']['items'][3]['q'] = '4 make ___'
        E['u1a3']['items'][1]['answer'] = ['c', 'b']
    if u1old and 'u1a4' in E:
        it = E['u1a4']['items']
        it[0]['q'] = "1. I've worked in retail for ten years, but I'd like to change my ___ and become a nurse."
        it[1]['q'] = "2. I know a lot about data analysis – it's my main ___."
        it[3]['answer'] = ['build rapport', 'establish rapport']
    if u1old and 'u1a6' in E:
        E['u1a6']['items'][1]['q'] = 'Which sentences connect the past and the present?'
    if u1old and 'u1a7' in E:
        it = E['u1a7']['items']
        it[0]['q'] = '1. Daniel ___ (work) as a project manager for a solar energy company.'
        it[1]['q'] = '2. He ___ (study) engineering in Munich from 2009 to 2014.'
    if u1old and 'u1a11' in E:
        E['u1a11']['items'][0]['q'] = 'becoming full of people → filling ___'
    if u1old and 'u1a12' in E:
        it = E['u1a12']['items']
        if "that's fascinating" not in it[3]['answer']: it[3]['answer'] = it[3]['answer'] + ["that's fascinating"]
        if 'connect online' not in it[5]['answer']: it[5]['answer'] = it[5]['answer'] + ['connect online']
    if u1old and 'u1L22' in E:
        for x in E['u1L22']['items']: x['q'] = x['q'].replace('One extra detail', 'Extra detail')

    if u1old:                                                                                         # U1 revisión (v290): worked example EX in book and app
        def ren(items):
            for n, it in enumerate(items, 1): it['q'] = re.sub(r'^\d+[.)]?\s+', f'{n}. ', it['q'])
            return items
        def first(k, eg, renum=False):
            if k in E:
                d = E[k]; d['eg'] = eg; d['items'] = d['items'][1:]
                if renum: ren(d['items'])
        first('u1a1b', 'has changed careers? → <b>James</b>', True)
        first('u1a3', 'exchange → <b>g</b> (contact details)', True)
        first('u1a4', "I've worked in retail for ten years, but I'd like to change my ___ and become a nurse. → <b>career path</b>", True)
        first('u1a6', 'Which sentences describe a current job or a regular activity? → <b>a and b</b>')
        first('u1a7', 'Daniel ___ (work) as a project manager for a solar energy company. → <b>works</b>', True)
        first('u1a10', "Where is Daniel's company based? → <b>In Hamburg.</b>")
        first('u1a11', 'becoming full of people → <b>filling up</b>')
        first('u1a12', "S: Excuse me, I don't ___. Is this seat free? → <b>think we've met</b>")
        first('u1L14', 'Nice to meet you. → <b>meet</b>')
        first('u1L15', 'What brings you here? → <b>↘ down</b>')
        first('u1a21', 'Where did Hana and Tom meet? → <b>at the summit</b>', True)
        if 'u1a21' in E:   # answers are not always b
            it = E['u1a21']['items']
            it[0].update(options=['they met a few minutes ago', 'old colleagues', 'they are friends'], answer=0)
            it[1].update(options=['Hana has to make a call', 'Leo needs to leave', 'a session is starting'], answer=2)
        first('u1a23', 'Do you mind if I join you? → <b>✓ Yes, they use it</b>')
        first('u1a16', 'Blue: “Hello, I\'m Marta Ruiz, a learning and development coordinator based in Valencia …” → <b>name, role and location</b>')
        pass
    if u2old:                                                                                         # p. 24 (v290): EX in activities 17–19
        for k, eg in (('u2a20', 'Leo thanks Hana for … → <b>staying late</b>'), ('u2a22', 'Could you tell me how long the process usually takes? → <b>L</b>')):
            if k in E:
                d = E[k]; d['eg'] = eg; d['items'] = d['items'][1:]
                for n, it in enumerate(d['items'], 1): it['q'] = re.sub(r'^\d+[.)]?\s+', f'{n}. ', it['q'])
        if 'u2L21' in E: E['u2L21']['eg'] = 'Job → <b>marketing assistant</b>'
    if u1old:
        if 'u1L2a' in E:
            d = E['u1L2a']; d['eg'] = 'Rania · <b>accountant · engineering company · Cairo</b>'
            order = {'Mei': 0, 'David': 1, 'Lucas': 2}
            d['items'] = sorted([it for it in d['items'] if not it['q'].startswith('Rania')], key=lambda it: order.get(it['q'].split(' ')[0], 9))
        if 'u1L22' in E:
            d = E['u1L22']; d['eg'] = 'Leo · <b>marketing manager · food tech · launching in Asia</b>'
            d['items'] = [it for it in d['items'] if not it['q'].startswith('Leo')]
    E.update(V297)                                                                                    # v297: variety of formats in Unit 2 (and EX in U3 ex. 18)
    if 'u1a21' in E: E['u1a21']['note'] = 'Listen to the episode. Choose the correct answer: a, b or c.'
    return E

# ---- Teacher's notes -----------------------------------------------------
SWAP = {'1': (14, 15), '2': (24, 25), '3': (34, 35)}    # (Connected now, Writing now)
TB_FIX = [
    ('ANSWERS</b>1 Two containers of snack bars – around 38,000 boxes. \xa02 They are being packed. \xa03 How long the journey', 'ANSWERS</b>EX Two containers of snack bars – around 38,000 boxes. \xa01 They are being packed. \xa02 How long the journey'),
    ('customs documents. \xa04 Diego is working from', 'customs documents. \xa03 Diego is working from'),
    ('ANSWERS</b>Date: Monday 2 June · Start time', 'ANSWERS</b>EX Date: Monday 2 June · Start time'),
    ("1 I've worked / been working here since 2019. \xa02 … where the lab is? \xa03 She has worked / been working in Finance for six years. \xa04 … mind calling me back? \xa05 … are packed … \xa06 We need a new assistant. \xa07 … if / whether Tom speaks Portuguese? \xa08 … responsible for logistics. \xa09 What are you doing at the moment? – I'm writing a report. \xa010 What do you do?",
     "EX I've worked / been working here since 2019. \xa01 … where the lab is? \xa02 She has worked / been working in Finance for six years. \xa03 … mind calling me back? \xa04 … are packed … \xa05 We need a new assistant. \xa06 … if / whether Tom speaks Portuguese? \xa07 … responsible for logistics. \xa08 What are you doing at the moment? – I'm writing a report. \xa09 What do you do?"),
    ('1, 3, 10 → Unit 1 · 2, 4, 7 → Unit 2 · 5, 6, 8, 9 → Unit 3. Students who score below 7', 'EX, 2, 9 → Unit 1 · 1, 3, 6 → Unit 2 · 4, 5, 7, 8 → Unit 3. Students who score below 6'),
    ("ANSWERS</b>Rules: which language and which channels to use; when meetings take place (and who has to get up early); how quickly people should reply. \xa0Small things: two minutes of small talk at the start of a call, a photo of your city, a 'thank you' in your colleague's language.",
     'ANSWERS</b>EX São Paulo, Seoul and Rotterdam. \xa01 Which language and which channels to use; when meetings take place (and who has to get up early); how quickly people should reply. \xa02 A long misunderstanding. \xa03 Any two: two minutes of small talk at the start of a call; a photo of your city; a "thank you" in your colleague\'s language.'),
    ('1 g \xa02 c \xa03 e', '1 g \xa02 c (also b) \xa03 e'),
    ('(<i>worked, moved</i>)', '(<i>worked</i>)'),
    ('3 Sofia, Mark and Kofi all give tips', '3 Kofi'),
    ('<b>ANSWERS</b>1 a (Leo) \xa02 b', '<b>ANSWERS</b>1 b (at the summit) \xa02 b'),
    ('launching in Asia next year', 'launching in Asia later this year'),
    ('b A conversation that opened a door', 'b A friendly chat in a coffee queue leads to a new business contract.'),
    ('Choose the best title', 'Choose the best summary'),
    ('Leo is on mute (the red microphone). They will probably talk about recruiting a marketing assistant in Seoul.',
     'Leo is on mute (the red microphone), so he probably feels a bit embarrassed. They will probably talk about recruiting a marketing assistant in Seoul.'),
    ('1 b (hear Leo) \xa02 b (six weeks) \xa03 a (a link)', '1 a (staying late) \xa02 b (six weeks) \xa03 a (a link)'),
    ('Accept ideas: they are at Verdeo\'s office; Leo is probably welcoming them or showing them around.',
     'Accept all ideas, e.g. the offices, the factory, the lab, the people; questions about the team, the products and the company culture.'),
    ('1 reception \xa02 the marketing area \xa03 the lab \xa04 the canteen \xa05 the warehouse', '1 the marketing area \xa02 the lab \xa03 the canteen \xa04 the warehouse'),
    ('Date: Monday 3 June', 'Date: Monday 2 June'),
    ('blue c (overview) · teal d (history) · amber a (products and services) · purple f (people and structure) · red b (current projects) · grey e (values and contact)',
     'blue c (overview) · teal d (history) · amber a (products and services) · purple f (people and structure: five divisions) · red b (current projects) · grey e (values and contact)'),
    ('Sofía', 'Sara'),
    ('purple f · pink d · grey b', 'purple f · red d · grey b'),
    ('3.2 Word stress · 3.3 Connected, Episode 3</td>', '3.2 Word stress · 3.3 Connected, Episode 3 · R1 Review 1</td>'),
    ('Suggested lesson plan · about 4.5 hours</div>', 'Suggested lesson plan · 3 × 90 min</div>'),
    ('Suggested lesson plan · 3 lessons of 90 min</div>', 'Suggested lesson plan · 3 × 90 min</div>'),
]

PLAN_NOTE = 'Times in the notes are working time only (about 2.5 hours per unit). The plan leaves room for lead-ins, the audio, feedback and checking.'

# v297 · teacher's notes for the new formats: (unit, page, activity) → (title, meta or None, body)
def _A(t, extra=''): return f'<div class="ans"><b class="k">ANSWERS</b>{t}</div>' + extra
def _X(k, t): return f'<div class="xt"><b class="k">{k}</b>{t}</div>'
N = ' \xa0'
TB_SET = {
 ('2', '22', '9'): ('Which paragraph?', 'Individual · 4 min', _A(f'EX 6 · 1 4{N}2 3{N}3 1{N}4 2{N}5 5')),
 ('2', '22', '10'): ('True or false?', None, _A(f'EX F – they happen because the message travels through the wrong channel. · 1 T{N}2 F – important information gets lost in long chat histories.{N}3 F – face-to-face conversations are best for giving difficult feedback.{N}4 T')),
 ('2', '22', '11'): ('Find the words', None, _A(f'EX thread · 1 immediately{N}2 a misunderstanding{N}3 a (written) record', _X('DISCUSSION', "The writer's three questions: <i>How urgent? How complex? Do I need a written record?</i> Students test them on two of their own recent messages."))),
 ('2', '23', '12'): ('A call from Nordhaven', None, _A(f"EX speaking · 1 if you could{N}2 you need{N}3 the goods will be{N}4 I'm afraid{N}5 get back{N}6 No problem{N}7 sending{N}8 Not at all",
     _X('FOCUS', 'Items 1–3: indirect questions keep statement word order (<i>how many containers you need</i>). Item 8: <i>Not at all</i> = Yes, I\'ll do it. Why does Leo say <i>Please, call me Leo</i>? (He prefers first names – compare the Unit 1 Business culture box.)'))),
 ('2', '23', '13'): ('Polite intonation', None, _A(f'EX b · 1 a{N}2 a{N}3 b', _X('WHY IT MATTERS', 'A flat voice can sound bored or rude even when the words are polite. Exaggerate the friendly version first, then make it natural.'))),
 ('2', '24', '17'): ('Tick the true sentences', 'Individual · 4 min · Audio 2.4', _A(f'EX ✓ · 1 ✗ (she has read it){N}2 ✓{N}3 ✗ (nothing long, just the main responsibilities){N}4 ✓{N}5 ✓ (did Leo get his voicemail?)')),
 ('2', '24', '18'): ('Correct the summary', 'Individual · 5 min · Audio 2.4b', _A('EX Friday → Wednesday · two → three · four → six · a report → the link · the prices → the delivery dates · camera → microphone')),
 ('2', '24', '19'): ('What they say', 'Individual · 4 min', _A(f'EX staying · 1 like{N}2 takes{N}3 be{N}4 back{N}5 base', _X('FOCUS', 'Students mark the indirect question (2) and the request for more time (4).'))),
 ('2', '25', '21'): ('Number the paragraphs', 'Individual · 3 min', _A(f'EX 2 (request and deadline) · 1 4 (offer of help){N}2 1 (context){N}3 3 (details)',
     _X('FOCUS', 'Elicit the order of a request email: context → request and deadline → details → offer of help. The subject line, greeting and closing frame the email.'))),
 ('3', '34', '17'): ('Number the places', 'Individual · 4 min · Audio 3.3', _A(f'EX 3 · 1 2{N}2 4{N}3 1')),
 ('3', '34', '18'): ('True or false?', None, _A(f"EX T · 1 F – they are tested by Verdeo's own team.{N}2 T{N}3 T{N}4 F – she is waiting upstairs.")),
 ('3', '34', '19'): ('What Leo says', None, _A(f'EX show · 1 where{N}2 working{N}3 are tested{N}4 meet · charge')),
}

def fix_teach(T):
    for u, (conn, wri) in SWAP.items():
        pg = T[u]['pages']
        c_old, w_old = str(wri), str(conn)                  # before the swap Writing was on the first page, Connected on the second
        if 'Episode' in pg[c_old]['title'] and 'Episode' not in pg[w_old]['title']:   # not swapped yet
            pg[c_old], pg[w_old] = pg[w_old], pg[c_old]
            ren_c = {str(a): str(b) for a, b in zip(range(19 if u != '1' else 20, 25), range(16, 21))}
            ren_w = {str(a): str(b) for a, b in zip(range(16, 20), range(21, 25))}
            for it in pg[str(conn)]['items']:
                if str(it.get('n')) in ren_c: it['n'] = ren_c[str(it['n'])]
            for it in pg[str(wri)]['items']:
                if str(it.get('n')) in ren_w: it['n'] = ren_w[str(it['n'])]
            T[u]['pages'] = {k: pg[k] for k in sorted(pg, key=int)}
    for u in ('1', '2', '3'):                                 # P3: what the 90-minute lessons include
        ov = T[u]['overview']
        if 'plannote' not in ov:
            T[u]['overview'] = ov.replace('</tbody></table>\n<div class="box st">', '</tbody></table>\n<p class="plannote" style="font-size:.82em;color:#5d6b7e;margin:.5em 0">' + PLAN_NOTE + '</p>\n<div class="box st">', 1)
    import json
    for pgx in T['1']['pages'].values():
        for it in pgx['items']:
            if str(it.get('n')) == '15' and it.get('meta'): it['meta'] = re.sub(r'Audio 1\.3(?!b)', 'Audio 1.3b', it['meta'])
    for (u, pgn, n), (title, meta, body) in TB_SET.items():
        for it in T[u]['pages'][pgn]['items']:
            if str(it.get('n')) == n:
                it['title'] = title; it['body'] = body
                if meta: it['meta'] = meta; it['mins'] = int(re.search(r'(\d+) min', meta).group(1))
    s = json.dumps(T, ensure_ascii=False)
    for a, b in TB_FIX:
        s = s.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
    return json.loads(s)

PAGE_OF = {'1.1': 9, '1.2': 13, '1.3': 13, '1.4': 14, '2.1': 19, '2.2': 23, '2.3': 23, '2.4': 24, '3.1': 29, '3.2': 33, '3.3': 34, 'R1': 39}
