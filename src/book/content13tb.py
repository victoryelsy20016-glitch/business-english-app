"""Teacher's Book, Units 1–3: the photocopiables and the tests (the notes of these units are in teacher.js).
Same structure as PHOTOCOPIABLES and TEST in content4.py … content12.py; build_tb_extras.py makes the pages."""
from types import SimpleNamespace as _NS

def _role(name, job, text, goal):
    return f'<b>{name}</b><br><span class="sm">{job}</span><br>{text}<div class="ph"><b>Your goal:</b> {goal}</div>'

def _find(text, second='Follow-up'):
    return f'<b>Find someone who …</b><br>{text}<br><span class="sm">Name: ____________<br>{second}: ____________</span>'

def _card(name, text): return f'<b>{name}</b><br>{text}'

def _polite(text): return f'<b>{text}</b><br><span class="sm">Make it polite: ______________________</span><br>&nbsp;'

def _company(name, what, deps, now):
    return f'<b>{name}</b><br><span class="sm">{what}</span><br>Departments: {deps}<div class="ph"><b>Now:</b> {now}</div>'

# ───────────────────────── Unit 1 ─────────────────────────
PC1 = {
 'a': ('Photocopiable 1 · Real-world task (SB p. 16)', 'Role cards · The Networking Challenge', 'Photocopy and cut out. One card per student.',
   [_role('Aisha Bello', 'Sustainability Consultant · Lagos', 'You help companies reduce their carbon emissions.', 'find a partner in logistics or transport.'),
    _role('Omar Haddad', 'Logistics Manager · Dubai', 'You manage 300 trucks. Customers want greener transport.', 'find a sustainability expert.'),
    _role('Mateo García', 'Revenue Manager · hotel chain, Madrid', 'Your website is slow and confusing.', 'find a web designer.'),
    _role('Yuki Tanaka', 'Freelance UX Designer · Leipzig', 'You design easy-to-use apps, mostly for start-ups.', 'find clients in hospitality or HR.'),
    _role('Clara Novak', 'HR Business Partner · Prague', 'Your company is growing fast and needs a training app.', 'find an app designer.'),
    _role('Ravi Menon', 'Founder, fintech start-up · Singapore', 'You make fast, low-cost payment systems.', 'find clients in travel or transport.')],
   {'html': True, 'cols': 3}),
 'b': ('Photocopiable 2 · Fluency (after SB p. 11)', 'Find someone who …',
   'Walk around and ask questions: <i>Have you ever …? How long have you …? When did you …?</i> Write the name and one follow-up detail. Use the Present Perfect and Past Simple correctly!',
   [_find(t) for t in ('has changed jobs in the last two years.', 'has been to a conference abroad.', 'works in a team of more than ten people.',
                       'has a business card with them today.', 'uses LinkedIn every week.', 'has given a presentation in English.',
                       'started their current job less than a year ago.', 'would like to work in another country.', 'has worked in more than two industries.')],
   {'html': True, 'cols': 3}),
}

TEST1 = {
 'title': 'Professional Introductions & Networking',
 'A': ('Vocabulary', 'Complete the sentences with one word in each gap.', 8,
   ['My professional ___ is in engineering, but now I work in sales.', 'It takes time to build ___ with new clients.', "Thanks for the chat. I'll follow ___ with an email tomorrow.",
    'Before we left, we exchanged contact ___.', 'In my current ___, I manage a team of eight.', 'My main area of ___ is digital marketing.',
    'She has just taken ___ new responsibilities.', 'I met my business partner at a networking ___.'],
   'background · rapport · up · details · position (role) · expertise · on · event'),
 'B': ('Grammar', 'Complete with the Present Simple, Present Perfect or Past Simple.', 10,
   ['I ___ (work) for this company since 2020.', 'She ___ (join) the bank two years ago.', 'Every Monday, we ___ (have) a team meeting.', '___ you ever ___ (live) abroad?',
    'Before that, he ___ (study) law in Lima.', 'So far, we ___ (open) three new offices this year.', 'Our company ___ (make) software for hospitals.',
    'I ___ (not / meet) the new director yet.', 'They ___ (sign) the contract last month.', 'How long ___ you ___ (know) Maria?'],
   "have worked (have been working) · joined · have · Have … lived · studied · have opened · makes · haven't met · signed · have … known"),
 'C': ('Functional language', 'Complete the sentences with one word in each gap.', 6,
   ['Excuse me, do you ___ if I join you?', "I don't think we've ___. I'm Paula.", 'So, what ___ you to this conference?', 'Oh, really? That ___ be challenging.',
    "Anyway, I'll ___ you go. Enjoy the event!", "It's been a ___ meeting you."],
   'mind · met · brings · must · let · pleasure'),
 'D': ('Reading', 'Read SB p. 12 again. True (T) or false (F)?', 6,
   ["It was Priya's first international event.", 'Daniel works for a healthcare company.', 'Fatima overheard the conversation by accident.',
    'Fatima asked Priya to call her by her first name.', 'They exchanged business cards after the keynote.', 'Priya says she tried hard to sell her app.'],
   '1 T  2 F – a solar energy company  3 T  4 T  5 F – before it, when the bell rang  6 F – she asked questions and listened'),
 'E': ('Writing', 'Write a professional profile for an event app (100–130 words). Include: who you are, what you do now, your background, an achievement, your goals and an invitation to connect.', 10),
 'writing_crit': [('Content', 'All six parts included, relevant and clear', 3), ('Grammar', 'Correct use of Present Simple, Present Perfect and Past Simple', 3),
                  ('Vocabulary', 'Uses expressions from the unit (background, area of expertise, …)', 2), ('Organisation & register', 'Linking words; professional tone; 100–130 words', 2)],
 'grading_note': "Students who score below 24 should repeat the unit's exercises in the app and redo Photocopiable 2.",
 'model': "Hello, I'm Carlos Medina, a project coordinator based in Lima. I currently manage logistics projects for a food export company, and I lead a team of six. My background is in economics: I worked as an analyst for a bank for three years before I moved into logistics in 2021. Since then, I have reduced our delivery times by 20% and opened two new routes to Europe. I'm particularly interested in sustainable transport, and in the future I would like to manage international operations. I'm always happy to connect with people in logistics, trade or sustainability, so please feel free to get in touch.",
}

# ───────────────────────── Unit 2 ─────────────────────────
PC2 = {
 'a': ('Photocopiable 3 · Functional language (SB p. 23)', 'Request cards',
   'Cut out. Student A takes an A card and makes a polite request. Student B takes a B card and answers in that way. Then swap.',
   [_card('Card A1', 'Ask a colleague to cover your phone calls this afternoon.'), _card('Card A2', 'Ask a colleague for the Q2 sales figures by tomorrow morning.'),
    _card('Card A3', 'Ask a client to sign and return the contract this week.'), _card('Card A4', "Ask for your manager's permission to work from home on Friday."),
    _card('Card A5', 'Ask a supplier to deliver one week earlier.'), _card('Card A6', 'Ask a colleague to check your presentation slides.'),
    _card('Card B1', 'Say <b>yes</b> – but ask for one small thing in return.'), _card('Card B2', 'Say <b>no</b> politely and give a reason.'),
    _card('Card B3', 'Ask for <b>more time</b>.'), _card('Card B4', 'Say <b>yes</b> with a condition.'),
    _card('Card B5', 'Say <b>no</b> politely and offer an alternative.'), _card('Card B6', 'Ask for <b>more information</b> first.')],
   {'html': True, 'cols': 3}),
 'b': ('Photocopiable 4 · Grammar (after SB p. 21)', 'Make it polite!',
   'In pairs, take turns. Read a direct question or order; your partner makes it polite with <i>Could you tell me … · Do you know if … · Would you mind + -ing · I was wondering if …</i>. One point for each correct sentence.',
   [_polite(t) for t in ('Where is the printer?', 'Send me the report.', 'When does the train leave?', 'Is the meeting cancelled?', 'Help me with this email.',
                         'What time does the shop close?', 'Has Hana replied?', 'Wait five minutes.', 'How much does it cost?')],
   {'html': True, 'cols': 3, 'answers_title': 'Suggested answers',
    'answers': '<p>Could you tell me where the printer is? · Would you mind sending me the report? · Do you know when the train leaves? · Do you know if the meeting is cancelled? · '
               'I was wondering if you could help me with this email. · Could you tell me what time the shop closes? · Do you know if Hana has replied? · Would you mind waiting five minutes? · '
               'Could you tell me how much it costs? <span class="sm">Other polite forms are possible; check the word order.</span></p>'}),
}

TEST2 = {
 'title': 'Workplace Communication',
 'A': ('Vocabulary', 'Complete the sentences with one word in each gap.', 8,
   ["I've ___ the price list as a PDF.", "Please don't reply to ___ – just to me.", 'Could you copy Emma ___ on the email?', 'Can I get ___ to you on that tomorrow?',
    'Please keep me in the ___ about the launch.', "Let's touch ___ again next Friday.", 'Could we ___ a call for Monday?', "I'd like to ___ an issue with the delivery date."],
   'attached · all · in · back · loop · base · schedule · flag'),
 'B': ('Grammar', 'Make the questions and requests polite. Begin with the words given.', 10,
   ['Where is the station? Could you tell me …', 'Does Tom speak Korean? Do you know …', 'When does the meeting start? Do you know …', 'Send me the file. Would you mind …',
    'What time is it? Could you tell me …', 'Has the client paid? Do you know …', 'Help me with the slides. I was wondering …', 'Close the window. Would you mind …',
    'How much does it cost? Do you know …', 'Where did she go? Could you tell me …'],
   '… where the station is? · … if / whether Tom speaks Korean? · … when the meeting starts? · … sending me the file? · … what time it is? · … if / whether the client has paid? · '
   '… if you could help me with the slides. · … closing the window? · … how much it costs? · … where she went?'),
 'C': ('Functional language', 'Complete with one word in each gap.', 6,
   ['A: Would you mind waiting? – B: No, not at ___.', "I'm ___ I won't be able to come tomorrow.", 'Just ___: did you get my email?', "I'm writing to follow ___ on our call.",
    'I would be ___ if you could send it today.', 'Would it be ___ to send it on Monday?'],
   'all · afraid · checking · up · grateful · possible'),
 'D': ('Reading', 'Read SB p. 22 again. Which channel does the writer recommend? Write E (email), C (chat), P (phone or video call) or F (face to face).', 6,
   ['a decision about prices', 'a quick question about a meeting time', 'a sensitive or complex topic', 'giving difficult feedback', 'a message to someone in another time zone', 'celebrating success'],
   '1 E  2 C  3 P  4 F  5 E  6 F'),
 'E': ('Writing', 'Write a request email (80–120 words) to a supplier. You need a quote for 500 printed notebooks by next Friday. Include a subject line, context, the request, a deadline and a polite closing.', 10),
 'writing_crit': [('Content', 'Subject line, context, request, deadline, closing', 3), ('Polite language', 'Indirect questions / polite requests used correctly', 3),
                  ('Organisation', 'Short paragraphs; clear and easy to answer', 2), ('Register & accuracy', 'Neutral–formal tone; 80–120 words', 2)],
 'notes': {'B': 'Give the point only if the word order is correct.'},
 'model': "Subject: Quote for 500 printed notebooks – by Friday? Dear Mr Ortega, I am writing on behalf of Verdeo Snacks. We are organising a training day for our new staff and we would like to order 500 notebooks with our logo. I was wondering if you could send us a quote by next Friday. Could you also tell me how long delivery usually takes? If you need any more information, such as the size or the colours, please let me know. I look forward to hearing from you. Best regards, Ana Ribeiro",
}

# ───────────────────────── Unit 3 ─────────────────────────
PC3 = {
 'a': ('Photocopiable 5 · Real-world task (SB p. 36)', 'Company cards', 'For groups who prefer not to use a real company. Cut out one card per group.',
   [_company('GreenRide', 'electric scooter rentals · Lisbon · 85 employees', 'Operations, Marketing, Customer Service, IT', 'opening in Porto'),
    _company('Casa Clara', 'family hotel group · Valencia · 320 employees', 'Front Office, Housekeeping, Sales, HR', 'renovating two hotels'),
    _company('PixelPay', 'payment app start-up · Bogotá · 40 employees', 'Product, IT, Finance, Sales', 'launching in Chile'),
    _company('Nordic Bakes', 'organic bakery chain · Hamburg · 150 employees', 'Production, Logistics, Quality, Marketing', 'testing vegan cakes')],
   {'html': True, 'cols': 2}),
 'b': ('Photocopiable 6 · Grammar (after SB p. 31)', 'Usually or at the moment?',
   'Walk around and ask questions: <i>Do you usually …? Are you … at the moment?</i> Write the name and one detail. Use the Present Simple and Present Continuous correctly!',
   [_find(t, 'Detail') for t in ('is working on a new project this month.', 'usually starts work before 8 a.m.', 'is learning something new at the moment.',
                                 'often travels for work or study.', 'is reading a good book at the moment.', 'never checks emails at the weekend.',
                                 'is saving money for something.', 'works closely with another department.', 'is planning a trip this year.')],
   {'html': True, 'cols': 3}),
}

TEST3 = {
 'title': 'Company & Roles',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['I report ___ the Sales Director.', "She's in ___ of the marketing team.", 'Our head office is ___ in Madrid.', 'The IT team looks ___ our computers.',
    "He's responsible ___ recruitment.", 'We work closely ___ the logistics team.', 'Human ___ deals with training and pay.', 'Research and ___ creates new products.'],
   'to · charge · based · after · for · with · Resources · Development'),
 'B': ('Grammar', 'Complete with the Present Simple, the Present Continuous or the present passive.', 10,
   ['Our company ___ (make) furniture.', 'This month we ___ (work) on a new catalogue.', 'I ___ (not / know) the new manager.', 'Look! The visitors ___ (arrive) now.',
    'The products ___ (check) by the quality team.', 'She usually ___ (start) at nine.', 'We ___ (need) more staff.', 'The boxes ___ (deliver) every Monday.',
    'Currently, sales ___ (grow) in Asia.', 'Every bar ___ (taste) before it leaves.'],
   "makes · are working · don't know · are arriving · are checked · starts · need · are delivered · are growing · is tasted"),
 'C': ('Functional language', 'Complete the tour with one word in each gap.', 6,
   ['Welcome! Let me show you ___.', 'This ___, please.', 'On your ___ you can see our lab.', 'This is ___ we test new products.', "I'd like you to ___ Ana.", 'Do you have any ___?'],
   'around · way · left (right) · where · meet · questions'),
 'D': ('Reading', 'Read SB p. 32 again. True (T) or false (F)?', 6,
   ['The ingredients come from big international farms.', 'Nothing is used before it passes the tests.', 'Verdeo uses dates and agave syrup as sweeteners.',
    'The bars are baked at a high temperature.', 'Machines cut and pack the bars.', 'Verdeo products are already sold in Korea.'],
   '1 F – small family farms  2 T  3 T  4 F – at a low temperature  5 T  6 F – later this year'),
 'E': ('Writing', 'Write a company profile (100–130 words) for your company or an invented one: overview, history, products, people, current projects, values and contact.', 10),
 'writing_crit': [('Content', 'All six parts, clear and relevant', 3), ('Grammar', 'Present Simple, Continuous and passive used correctly', 3),
                  ('Vocabulary', 'Company and department vocabulary from the unit', 2), ('Organisation', 'Logical order; 100–130 words', 2)],
 'model': "GreenRide is a young mobility company based in Lisbon, Portugal. It was founded in 2020 by two engineering students. Today, we rent electric scooters and bikes through a simple app, and more than 30,000 trips are made with our vehicles every week. We have 85 employees, who are organised into four teams: Operations, Marketing, Customer Service and IT. Every scooter is checked each night by our Operations team. At the moment, we are opening a new base in Porto and we are testing a scooter with a longer battery. Our values are simple: clean cities, safe streets and friendly service. Want to join us? Write to hello@greenride.example.",
}

UNITS = {1: _NS(PHOTOCOPIABLES=PC1, TEST=TEST1), 2: _NS(PHOTOCOPIABLES=PC2, TEST=TEST2), 3: _NS(PHOTOCOPIABLES=PC3, TEST=TEST3)}
