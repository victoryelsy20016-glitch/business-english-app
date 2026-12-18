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
    if 'u3a20' in E:                                                                                  # A12
        E['u3a20']['note'] = 'Read activities 18 and 19 first. Number the places in the order they visit them (1–4). Listen for their answers too.'
        E['u3a20']['items'] = [{'q': 'the marketing area → ___', 'answer': ['1']}, {'q': 'the lab → ___', 'answer': ['2']},
                               {'q': 'the canteen → ___', 'answer': ['3']}, {'q': 'the warehouse → ___', 'answer': ['4']}]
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
    s = json.dumps(T, ensure_ascii=False)
    for a, b in TB_FIX:
        s = s.replace(json.dumps(a, ensure_ascii=False)[1:-1], json.dumps(b, ensure_ascii=False)[1:-1])
    return json.loads(s)

PAGE_OF = {'1.1': 9, '1.2': 13, '1.3': 13, '1.4': 14, '2.1': 19, '2.2': 23, '2.3': 23, '2.4': 24, '3.1': 29, '3.2': 33, '3.3': 34, 'R1': 39}
