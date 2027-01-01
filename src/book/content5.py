"""Unit 5 · app data: tracks, interactive exercises and teacher's notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

TRACKS = [
 {'id': '5.1', 'title': 'Four short calls', 'src': '', 'script':
  "CALL 1\nHANA: Leo, your screen has frozen. … Leo?\nLEO: … Can you hear me now?\nHANA: Yes, but the picture is very bad.\nLEO: Let me switch off my camera. Is that better?\nHANA: Much better, thanks.\n"
  "CALL 2\nVOICEMAIL: You've reached Leo Martins at Verdeo Snacks. Please leave a message after the tone.\nEMMA: Hi Leo, it's Emma Visser from Nordhaven again. I've tried to call you three times. Could you call me back, please? It's about the shipping dates. Thanks.\n"
  "CALL 3\nSARA: Hello? Sorry, I can't hear you very well – I'm in a café.\nCLIENT: I said, can we meet on Thursday?\nSARA: Sorry, it's really noisy here. Can I call you back in five minutes?\nCLIENT: Sure, no problem.\n"
  "CALL 4\nLEO: Hi Tom! Is this a good time?\nTOM: Leo! It's half past eight in the evening here.\nLEO: Oh no, I'm so sorry – I forgot the time difference.\nTOM: Don't worry. Let's talk tomorrow morning, my time."},
 {'id': '5.2', 'title': 'A message for Leo', 'src': 'audio/5.2.mp3?v=a69b1aff', 'script':
  "RECEPTIONIST: Verdeo Snacks, good morning. How can I help you?\nEMMA: Good morning. Could I speak to Leo Martins, please?\nRECEPTIONIST: I'm afraid he's in a meeting. Can I take a message?\n"
  "EMMA: Yes, please. This is Emma Visser from Nordhaven Shipping.\nRECEPTIONIST: Could you spell your surname, please?\nEMMA: Sure. V-I-S-S-E-R. V for Victor.\nRECEPTIONIST: Thank you. And your number?\n"
  "EMMA: It's plus three one, one oh, five five five, oh one six two.\nRECEPTIONIST: Sorry, did you say oh one six two?\nEMMA: That's right. It's about the shipment to Busan. The ship now leaves on the fourteenth of October, not the fifteenth. So the containers have to be at the port by the eleventh.\n"
  "RECEPTIONIST: By the eleventh of October. OK.\nEMMA: And could he call me back today, before four p.m. Rotterdam time?\nRECEPTIONIST: Before four in Rotterdam – so that's eleven a.m. here. I'll give him the message.\nEMMA: Thanks so much. Bye."},
 {'id': '5.3', 'title': 'Numbers, dates and spelling', 'src': 'audio/5.3.mp3?v=3750b1d6', 'script':
  
  "EX thirty · 1 fifteen · 2 the twenty-third · 3 V-I-S-S-E-R · 4 oh one six two · 5 J\n"
  "/eɪ/ A H J K · /iː/ B C D E G P T V · /e/ F L M N S X Z · /aɪ/ I Y · /əʊ/ O · /uː/ Q U W · /ɑː/ R"},
 {'id': '5.4', 'title': 'Connected · Ep. 5: Can we move the call?', 'src': 'audio/5.4.mp3?v=5abd7b71', 'script':
  "HANA: Leo? Hi! … Leo, you're breaking up. Can you hear me?\nLEO: Hana? Sorry – is that better? I'm at home, and the Wi-Fi is terrible today.\nHANA: Better. Oh – now your screen has frozen.\n"
  "LEO: Hang on, I'll switch off my camera. … OK?\nHANA: Yes, I can hear you now.\nLEO: Great. Listen, Hana, I'm really sorry, but I'm afraid I can't make Thursday. Marina has moved the launch meeting to Thursday evening.\n"
  "HANA: Oh no. The candidates are all ready.\nLEO: I know. I'm flying to Busan on Friday night, so … would Monday work for you instead? We could meet them in person, in Busan. You're coming to the trade fair, right?\n"
  "HANA: Yes, I'm taking the train down on Sunday. In person is a great idea. Let me check … Monday the thirteenth. What time?\nLEO: How about ten?\nHANA: Sorry, did you say nine or ten?\n"
  "LEO: Ten. Ten a.m. The fair opens at nine, so ten is better.\nHANA: Ten a.m., Monday the thirteenth, at the fair. Perfect. I'll invite Ji-woo Park and Min-jun Lee.\nLEO: Could you spell that, please? The first name.\n"
  "HANA: Ji-woo: J-I, hyphen, W-O-O. Park: P-A-R-K.\nLEO: Got it. And where are you staying?\nHANA: At the Haeundae Grand. And you?\nLEO: The Haeundae Bay Hotel. B-A-Y.\n"
  "HANA: Oh, they're very close. … Leo, your battery icon is red.\nLEO: Oh no – it's going to die! OK, I'll send you the details by email. Bye, Hana!\n"
  "HANA: Bye! And Leo – do you know your way around Busan?\nLEO: Don't worry, I'm going to download a map. What could possibly go wrong?"},
]

LET = ['/eɪ/ (A, H …)', '/iː/ (B, D …)', '/e/ (F, L …)', '/aɪ/ (I)', '/əʊ/ (O)', '/uː/ (Q, U …)', '/ɑː/ (R)']

EX = {
 'u5a1b': gap("1b · Leo's week", [("Leo's call with Hana is at ___ in Seoul.", ['8 pm', '8 p.m.', '20.00', '2000', '20:00', '8pm', 'eight', '8']),
   ('The face-to-face meeting is with ___.', ['marina', 'marina lopes']), ('Leo has moved the ___ call.', ['supplier']), ('It is now on Friday at ___.', ['9', '9.00', '9:00', '900', 'nine']),
   ('On Friday night Leo is flying to ___.', ['busan', 'korea'])], note="Use Leo's calendar on page 52."),
 'u5L2a': quiz('2a · Four short calls', [
   ('Call 1: What does Leo do when his screen freezes?', ['He calls back later.', 'He switches off his camera.', 'He sends an email.'], 1),
   ('Call 2: Why does Emma leave a message?', ['Leo doesn\'t answer the phone.', 'The line is bad.', 'She has the wrong number.'], 0),
   ('Call 2: What is Emma calling about?', ['an invoice', 'the shipping dates', 'a job interview'], 1),
   ("Call 3: What is Sara's problem?", ['Her battery is low.', 'There is a lot of background noise.', 'She is on mute.'], 1),
   ('Call 3: What does Sara do?', ['She calls back in five minutes.', 'She sends a text.', 'She goes outside.'], 0),
   ('Call 4: What is the problem?', ['Tom is on holiday.', 'Leo forgot the time difference.', 'Tom is in a meeting.'], 1)], audio='5.1'),
 'u5a3': quiz('3 · Bring forward, put back or call off?', [
   ("The call was at 3 p.m. Now it's at 1 p.m. We've ___.", ['brought it forward', 'put it back'], 0),
   ("The meeting was on Monday. Now it's on Thursday. They've ___.", ['put it back', 'called it off'], 0),
   ("There's no meeting this week. They've ___.", ['called it off', 'brought it forward'], 0),
   ("Can we ___ the call by an hour? I'm stuck in traffic.", ['bring forward', 'put back'], 1),
   ('Marina has to leave at three. Can we ___ the meeting to two?', ['bring forward', 'put back'], 0)]),
 'u5a4': gap('4 · A phone call', [('Could you put me ___ to Tom Clarke, please?', ['through']), ('Hold ___, please.', ['on']), ('Can he call you ___?', ['back']),
   ("After that, I'm afraid I can't ___ him in.", ['fit']), ("Sorry, you're breaking ___.", ['up'])]),
 'u5a6': quiz('6 · Future forms', [
   ('Which sentences are about arrangements with a fixed time?', ['a and b', 'c and d', 'e and f'], 0),
   ('Which sentence is a plan that Leo made earlier?', ['b', 'c', 'e'], 1),
   ('Which sentence is a decision at the moment of speaking?', ['a', 'd', 'e'], 2),
   ('Which prediction is based on what Leo can see now?', ['d (going to)', 'f (will)'], 0)], note="Look at the sentences from Leo's calls on page 55."),
 'u5a7': quiz('7 · Future forms', [
   ("The line is terrible. – OK, ___ you on your mobile.", ["I'll call", "I'm calling"], 0),
   ("___ Tom at the port at ten tomorrow. It's all arranged.", ["I'm meeting", "I'll meet"], 0),
   ('Look at the queue! We ___ miss the train.', ["are going to", 'will'], 0),
   ("I can't find the link. – Don't worry, ___ it again.", ["I'll send", "I'm sending"], 0),
   ("We've decided: we ___ hire two assistants next year.", ["are going to", 'will'], 0),
   ('___ anything on Friday evening?', ['Are you doing', 'Will you do'], 0),
   ("I'm sure Hana ___ the candidates.", ['will like', 'is liking'], 0)]),
 'u5a9': gap('9 · Which tip?', [('A colleague in Singapore is always tired in your 9 a.m. meetings. → ___', ['a']),
   ('You only want to tell the team that the report is ready. → ___', ['c']), ('A customer thinks the price is €15, not €50. → ___', ['e']),
   ('Half the team arrives an hour late for a call. → ___', ['b']), ('A new colleague feels shy on camera. → ___', ['d'])], note='Write the letter of the tip (A–E).'),
 'u5a10': quiz('10 · True or false?', [('The team has offices in three countries.', TF, 0), ('Nordhaven always has meetings at the same time.', TF, 1),
   ('Calls are best for discussions and decisions.', TF, 0), ('Cameras must be on for the whole meeting.', TF, 1)]),
 'u5a11': gap('11 · Words from the text', [('the difficult or unpleasant part → the ___', ['pain']), ('filmed and saved to watch later → ___', ['recorded']),
   ('turn off → switch ___', ['off', 'them off']), ('a phone connection → a ___', ['line'])]),
 'u5a12': gap('12 · Message for Leo', [('Caller: Emma ___', ['visser']), ('Phone: +31 10 555 ___', ['0162']), ('The ship leaves on ___ October.', ['14', '14th', 'the 14th', 'fourteenth']),
   ('Containers at the port by: ___', ['11 october', '11th october', 'the 11th', '11', '11th', 'the eleventh', 'october 11']),
   ('Call back before: ___ São Paulo time', ['11 am', '11 a.m.', '11am', '11', '11.00', '11:00', 'eleven'])], audio='5.2'),
 'u5L13': quiz('13 · What do you hear?', [('1', ['13', '30'], 1), ('2', ['15', '50'], 0), ('3', ['the 3rd', 'the 23rd'], 1), ('4', ['VISSER', 'BISSER'], 0),
   ('5', ['0162', '0612'], 0), ('6', ['G', 'J'], 1)], note='Listen and choose what you hear.', audio='5.3'),
 'u5a14': quiz('14 · Letter sounds', [(f'Which group is “{l}” in?', LET, g) for l, g in
   [('A', 0), ('B', 1), ('F', 2), ('I', 3), ('J', 0), ('E', 1), ('M', 2), ('O', 4), ('Q', 5), ('R', 6), ('G', 1), ('X', 2), ('W', 5), ('Y', 3)]], audio='5.3'),
 'u5a16': quiz("21 · Leo's email", [
   ("Blue: “I'm really sorry, but I'm afraid I can't do the interviews …”", ['suggesting new times', 'thanks and closing', 'apologising and giving a reason', 'asking for confirmation'], 2),
   ('Teal: “Would Friday work for you instead? …”', ['suggesting new times', 'thanks and closing', 'apologising and giving a reason', 'asking for confirmation'], 0),
   ('Amber: “Could you let me know which option is better for you? …”', ['suggesting new times', 'thanks and closing', 'apologising and giving a reason', 'asking for confirmation'], 3),
   ('Purple: “Sorry again, and thanks for being so flexible!”', ['suggesting new times', 'thanks and closing', 'apologising and giving a reason', 'asking for confirmation'], 1)]),
 'u5a20': quiz('17 · Which problems do they have?', [("Leo's screen freezes.", ['Yes', 'No'], 0), ("Hana can't hear Leo – he's breaking up.", ['Yes', 'No'], 0),
   ("There's a lot of background noise.", ['Yes', 'No'], 1), ("Leo's battery is going to die.", ['Yes', 'No'], 0), ('Tom joins the call by mistake.', ['Yes', 'No'], 1)], audio='5.4'),
 'u5a21': gap("18 · Hana's notes", [('New day: ___ the 13th', ['monday']), ('Place: ___, at the trade fair', ['busan']), ('Time: ___ a.m.', ['10', 'ten']),
   ('Candidates: Ji-woo ___ and Min-jun Lee', ['park']), ("Leo's hotel: Haeundae ___ Hotel", ['bay'])], audio='5.4'),
 'u5a22': gap('19 · What they say', [("Leo? You're ___ up. Can you hear me?", ['breaking']), ("I'm afraid I can't ___ Thursday.", ['make']),
   ('Would Monday ___ for you instead?', ['work']), ('Sorry, did you ___ nine or ten?', ['say']), ('Could you ___ that, please?', ['spell']),
   ("I'll ___ you the details by email.", ['send'])]),
 'u5can': cando('In a nutshell · Unit 5', ['arrange, move and cancel calls and meetings.', 'deal with technical problems on a call.', 'check and clarify numbers, dates and spelling.',
   'take and leave a phone message.', 'use future forms for plans, arrangements and decisions.', 'write a polite email to move an appointment.']),
}

OVERVIEW = {
 'lead': 'Students learn to arrange and change appointments, deal with technical problems on calls, check and clarify numbers, dates and spelling, leave and take messages and use future forms.',
 'glance': [('Topic', 'Phone and video calls; scheduling across time zones'),
   ('Vocabulary', 'Calls and scheduling: bring forward, put back, call off, fit someone in, put someone through, break up, freeze …'),
   ('Grammar', 'Future forms: Present Continuous for arrangements, going to for plans and evidence, will for decisions, offers and predictions'),
   ('Functional language', 'Answering, asking for someone, taking and leaving messages, technical problems, checking and clarifying'),
   ('Pronunciation', 'Numbers, dates and spelling; the alphabet in sound groups'), ('Reading', 'Three time zones, one team – the Nordhaven newsletter'),
   ('Listening', '5.1 Four short calls · 5.2 A message for Leo · 5.3 Numbers and spelling · 5.4 Connected, Episode 5'),
   ('Writing', 'An email to move an appointment (70–100 words)'), ('Real-world task', 'One call, three time zones – find a slot and confirm it'),
   ('CEFR (B1+)', 'Can handle routine phone and video calls; can check, repeat and confirm details; can arrange and rearrange appointments politely.')],
 'plan': [('Lesson 1', 'Opener (pp. 52–53) · Vocabulary (p. 54) · Grammar (p. 55)'), ('Lesson 2', 'Reading (p. 56) · Functional language and pronunciation (p. 57) · Connected, Episode 5: activities 16–17 (p. 58)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 59) · Real-world task (p. 60) · In a nutshell (p. 61)')],
 'short': 'Set the reading (p. 56) and the email (activity 23) as homework. In the real-world task, skip the problem card (activity 26).',
 'before': ['Check the time difference between your city and two others (São Paulo, Rotterdam, Seoul on p. 60).', 'Print Photocopiable 9 (message pads) and cut up the problem cards on Photocopiable 10.', 'If possible, let students make real calls from different rooms – or sit back to back.'],
 'warmer': ('Warmer · Back to back', '<p>Two students sit back to back. Student A reads a phone number, an email address and a date; Student B writes them down and reads them back. Then swap. Ask: <i>Why is this harder than face to face?</i></p>'),
}

PAGES = {
 '52': {'title': 'Opener · Can you hear me?', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a video call, a headset, working from the office. Pairs discuss what they prefer and why. Collect advantages of each on the board.</p>"),
   it('1b', "Leo's calendar", 'Individual · 3 min', 3, A("1 At 20.00 (8 p.m.) Seoul time.  2 The launch meeting with Marina on Wednesday.  3 The supplier call – it's now on Friday at 9.00.  4 He's flying to Busan.") + X('FOCUS', "Point out <i>He's flying</i> – Present Continuous for an arrangement. Future forms are on p. 55.")),
   it('1c', 'Your week', 'Pairs · 4 min', 4, "<p>Accept all future forms at this stage. Note errors to use on p. 55.</p>"),
   bx('bc', 'Teaching tip · Time zones', "<p>Draw a simple line on the board: São Paulo 9.00 → Rotterdam 14.00 → Seoul 21.00. Add your city. Students will need this in the real-world task.</p>")]},
 '53': {'title': 'Opener · Four short calls', 'items': [
   it('2a', 'Listen and match', 'Individual · 6 min · Audio 5.1', 6, "<p>Students look at A–D and predict the problem in each picture. Play the calls once to match, then again for the details.</p>" + A('<b>1</b> A · the video freezes · Leo switches off his camera<br><b>2</b> B · Leo doesn\'t answer · Emma leaves a message<br><b>3</b> C · background noise in a café · Sara calls back in five minutes<br><b>4</b> D · Leo forgot the time difference (8.30 p.m. for Tom) · they talk tomorrow morning')),
   it('2b', 'Your call problems', 'Pairs · 4 min', 4, "<p>Pairs list three problems and one solution for each. Share the best solutions with the class.</p>")]},
 '54': {'title': 'Vocabulary · Calls and scheduling', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Draw a timeline with today's call at 3 p.m. Move it to 1 p.m. (<i>bring forward</i>), to 5 p.m. (<i>put back</i>) and cross it out (<i>call off</i>).</p>"),
   it(3, 'Bring forward, put back or call off?', 'Individual · 4 min', 4, A('1 brought it forward  2 put it back  3 called it off  4 put back  5 bring forward') + X('WATCH OUT', 'These phrasal verbs are separable: <i>put the meeting back / put it back</i> (not <i>put back it</i>).')),
   it(4, 'Complete the call', 'Individual · 5 min', 5, A('1 through  2 on  3 back  4 fit  5 up')),
   it(5, 'Make it personal', 'Pairs · 5 min', 5, "<p>Monitor for the new phrasal verbs. Ask two pairs to share a funny or annoying story.</p>"),
   bx('bc', 'Business culture · Punctuality and time', "<p>Ask students how many minutes late is acceptable for: a job interview, a team meeting, a video call, a dinner at a friend's house. Compare answers in multinational classes – they often differ a lot.</p>")]},
 '55': {'title': 'Grammar · What are you doing on Friday?', 'items': [
   it(6, 'Future forms', 'Individual → pairs · 6 min', 6, "<p>Students answer in pairs, then read <b>Check the rules</b>.</p>" + A('1 a and b  2 c  3 e  4 d (<i>going to</i>) – Leo can see the evidence now (2% battery). Sentence f (<i>will</i>) is also a prediction, but it is only his opinion.') + X('CONCEPT CHECK', "<i>I'm meeting Tom at ten.</i> Does Tom know? (Yes – it's arranged.) <i>I'm going to call Tom.</i> Does Tom know? (Maybe not – it's my plan.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A("1 I'll call  2 I'm meeting  3 are going to  4 I'll send  5 are going to  6 Are you doing  7 will like") + X('WATCH OUT', 'Many learners use the Present Simple for decisions: <i>I call you back</i>. Correct it every time in this unit!')),
   it(8, 'Find a time', 'Pairs · 5 min', 5, "<p>Students use their real diaries or phones. They must agree a time and say it back: <i>So that's Tuesday at four.</i></p>"),
   bx('ul', 'Contractions', "<p>Drill <i>I'll /aɪl/, we'll, she's going to /ˈɡəʊɪŋ tə/</i>. Weak <i>to</i> /tə/ makes speech sound natural.</p>")]},
 '56': {'title': 'Reading · Three time zones, one team', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What time is it now in Tokyo? In New York?</i> Students guess, then check on their phones.</p>"),
   it(9, 'Which tip?', 'Individual · 4 min', 4, A('1 A  2 C  3 E  4 B  5 D')),
   it(10, 'True or false?', 'Individual · 4 min', 4, A('1 T (the Netherlands, Singapore, Brazil)  2 F – they change the time every month.  3 T  4 F – only for the first five minutes.')),
   it(11, 'Find the words', 'Individual · 3 min', 3, A('1 the pain  2 recorded  3 switch off  4 line') + X('DISCUSSION', 'Use <b>Over to you</b>. Students choose the tip they will use this week.'))]},
 '57': {'title': 'Functional language · Sorry, could you repeat that?', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Students sort the expressions into <i>caller</i> and <i>person who answers</i>. Drill <i>I'm afraid she's not available</i> with polite intonation.</p>"),
   it(12, 'Message for Leo', 'Individual · 5 min · Audio 5.2', 5, A('1 Visser  2 0162  3 14 (the 14th)  4 11 October  5 11 a.m.') + X('FOCUS', 'Ask: <i>How does the receptionist check the number?</i> (<i>Sorry, did you say …?</i>) and the spelling (<i>Could you spell …?</i>).')),
   it(13, 'Numbers, dates and spelling', 'Individual · 4 min · Audio 5.3', 4, A('1 30  2 15  3 the 23rd  4 VISSER  5 0162  6 J') + X('TIP', "<i>-teen</i> numbers are stressed at the end (fifTEEN); <i>-ty</i> numbers at the start (FIFty). In British English, 0 in phone numbers is often <i>oh</i>.")),
   it(14, 'Letter groups', 'Individual · 4 min · Audio 5.3', 4, A('/eɪ/ A H J K · /iː/ B C D E G P T V · /e/ F L M N S X Z · /aɪ/ I Y · /əʊ/ O · /uː/ Q U W · /ɑː/ R') + X('WATCH OUT', 'Spanish and Portuguese speakers often confuse E /iː/ and I /aɪ/, and G /dʒiː/ and J /dʒeɪ/.')),
   it(15, 'Role-play', 'Pairs · 6 min', 6, "<p>Students sit back to back. Student B uses a message pad (Photocopiable 9). Check that B reads the message back at the end.</p>"),
   bx('ul', 'Strategy · Asking for clarification', "<p>Teach a spelling alphabet for difficult letters: <i>B for Bravo, V for Victor, M for Mike, N for November</i>.</p>")]},
 '58': {'title': 'Connected · Episode 5: Can we move the call?', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Marina said yes to Busan! Leo is going to the trade fair. But Marina has also moved the launch meeting – and it clashes with the job interviews Hana organised.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: a bad connection; Leo needs to change a time. Write students' ideas on the board.</p>"),
   it(17, 'Which problems?', 'Individual · 4 min · Audio 5.4', 4, A("Leo's screen freezes ✓ · he's breaking up ✓ · his battery is going to die ✓ (no background noise; Tom doesn't join)")),
   it(18, "Hana's notes", 'Individual · 5 min · Audio 5.4', 5, A('1 Monday  2 Busan  3 10  4 Park  5 Bay')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('1 breaking  2 make  3 work  4 say  5 spell  6 send')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Groups list two advantages of each. Ask: <i>Have you ever had a job interview on video? How did it go?</i></p>")]},
 '59': {'title': 'Writing · Can we move our call?', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What do you write when you need to change a meeting? Do you call or email?</i></p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('blue c · teal a · amber d · purple b')),
   it(22, 'Times and future forms', 'Pairs · 4 min', 4, A("He gives both times: <i>8.00–10.00 São Paulo time (20.00–22.00 in Seoul)</i>. Future forms: <i>it's going to finish very late</i> (prediction from evidence); <i>I'll send a new invite</i> (promise).")),
   it(23, 'Write an email', 'Individual · 12 min', 12, "<p>Students choose situation A or B and write 70–100 words. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (apology + reason + two options + confirmation) · Language (future forms, polite phrases) · Time zones clear · Organisation. Mark out of 5 each.') + X('MODEL ANSWER (A)', "Dear Ms Taylor, I'm really sorry, but I'm afraid I can't make our call on Thursday at 10.00. I'm flying to Lisbon that day for a conference. Would Wednesday at the same time work for you instead? Alternatively, I could do Friday at 15.00 your time (16.00 for me). Could you let me know which is better? I'll send a new invitation as soon as you confirm. Thanks for your understanding. Best regards, …"))]},
 '60': {'title': 'Real-world task · One call, three time zones', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Groups of three. Each student looks only at one card. Write on the board: <b>São Paulo UTC−3 · Rotterdam UTC+2 · Seoul UTC+9</b>.</p>"),
   it(24, 'Your diary', 'Groups · 3 min', 3, "<p>Students change their free times to UTC first (a good maths warm-up!).</p>"),
   it(25, 'Call and find a slot', 'Groups · 10 min', 10, "<p>Students 'call' each other (back to back or on their phones). They must check every time.</p>" + A('The only slot for all three: <b>Tuesday 7.00–8.30 São Paulo</b> = 12.00–13.30 Rotterdam = 19.00–20.30 Seoul. A 45-minute call fits from 7.00 to 7.45 (or up to 7.45–8.30).')),
   it(26, 'Problem!', 'Groups · 5 min', 5, "<p>Give one student a problem card (Photocopiable 10), e.g. <i>Hana: a new meeting on Tuesday until 19.30 Seoul time.</i> The group moves the call (7.30–8.15 São Paulo still works).</p>"),
   it(27, 'Confirm and feedback', 'Groups · 7 min', 7, "<p>Each group writes a short chat message with all three times. Check the times as a class.</p>")]},
 '61': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students cover the left column and act out a 30-second phone call using as many expressions as possible.</p><p><b>Grammar.</b> Students write three sentences about next weekend: one arrangement, one plan, one prediction.</p><p><b>Self-assessment.</b> Students complete the table. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 9</b> (message pads) for more phone practice and <b>Photocopiable 10</b> (problem cards) to repeat the real-world task. The <b>Unit 5 test</b> is on page T73; the answer key is on page T74.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 9 · Functional language (SB p. 57)', 'Phone messages', 'Student A reads a situation card; Student B answers the phone and completes a message pad. Then swap.',
   [('Situation 1', 'You are Carla Nwosu from GreenRide. Call Mr Hansen about invoice 4471. Your number: +44 20 7946 0158. Call back before 3 p.m.', 'Message pad: Caller · Company · Number · About · Call back'),
    ('Situation 2', 'You are Pieter Quist from Nordic Bakes. Call Ms Okafor: the delivery is on the 13th, not the 30th. Spell your surname!', 'Message pad: Caller · Company · Number · About · Call back'),
    ('Situation 3', "You are Yuki Jervis from PixelPay. Call the IT manager: you need to move Thursday's demo to Friday at 10.", 'Message pad: Caller · Company · Number · About · Call back'),
    ('Situation 4', 'You are Ahmed Vázquez from Casa Clara. Call Ms Lima: please send the contract to ahmed.v@casaclara.example.', 'Message pad: Caller · Company · Number · About · Call back')]),
 'b': ('Photocopiable 10 · Real-world task (SB p. 60)', 'Problem cards', 'Give one card to one student in each group after they have agreed a time (activity 26).',
   [('Leo', 'Marina wants to see you at 7.00 on Tuesday. You can join the call from 7.30.'),
    ('Tom', 'Your train is late on Tuesday. You can join from 12.30 Rotterdam time.'),
    ('Hana', 'You have a new meeting on Tuesday until 19.30 Seoul time.'),
    ('Leo', 'Your internet is down at home on Tuesday morning. You can join from your phone only – no screen sharing.'),
    ('Tom', 'You have to leave at 13.15 Rotterdam time on Tuesday.'),
    ('Hana', 'Your boss asks you to call a candidate at 20.00 Seoul time on Tuesday.')]),
}

TEST = {
 'title': 'Phone & Video Calls',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Can we bring the meeting ___ to 9 a.m.?',
    'They called ___ the conference because of the strike.',
    "Hold ___, please. I'll put you through.",
    'Could you put me ___ to the sales manager?',
    "Sorry, you're breaking ___. Can you repeat that?",
    "I'm busy, but I can ___ you in at four.",
    'Your screen has ___. Can you restart the video?',
    "I'll call you ___ in ten minutes."],
   'forward · off · on · through · up · fit · frozen · back'),
 'B': ('Grammar', 'Underline the correct option in each sentence.', 10,
   ["(I meet / I'm meeting) the director at 3 p.m. today.",
    "It's very cold. – (I'll close / I'm closing) the window.",
    "Look at the sky! (It's going to / It will) rain.",
    "We've decided. (We will / We're going to) open an office in Lima.",
    '(Will / Shall) I send you the slides?',
    'I think the meeting (will be / is being) short.',
    'What (are you doing / do you do) tomorrow evening?',
    "I promise (I'm going to / I'll) call you back.",
    'Are you going (come / to come) to the fair?',
    'Will you (join / to join) the call tomorrow?'],
   "I'm meeting · I'll close · It's going to · We're going to · Shall · will be · are you doing · I'll · to come · join"),
 'C': ('Functional language', 'Complete the phone expressions.', 6,
   ['Can I ___ a message?',
    'Could you ___ that, please? Is it B or V?',
    'Sorry, did you ___ 15 or 50?',
    "I think you're ___ mute.",
    'Could you ask her to call me ___?',
    'Thanks for ___.'],
   'take · spell · say · on · back · calling'),
 'D': ('Reading', 'Read SB p. 56 again. True (T) or false (F)?', 6,
   ["Nordhaven's customer team works in three cities.",
    'Some people always have calls at 7 a.m.',
    'Emma suggests writing the time zone.',
    'Short updates are better in writing.',
    'Cameras are off for the first five minutes.',
    "Emma's team sends a short summary after every call."],
   '1 T  2 F – the time changes every month  3 T  4 T  5 F – on for the first five minutes  6 T'),
 'E': ('Writing', "You have a video call with a colleague in Seoul on Friday at 9.00 (your time), but you have a doctor's appointment. Write an email (70–100 words) to move the call.", 10),
 'writing_crit': [('Content', 'Apology, reason, two options, confirmation', 3), ('Language', 'Future forms and polite phrases', 3), ('Time zones', 'Times clear for both people', 2), ('Organisation', 'Clear parts; 70–100 words', 2)],
 'model': "Hi Hana, I'm really sorry, but I'm afraid I can't make our call on Friday at 9.00. I've got a doctor's appointment that morning. Would Thursday at the same time work for you instead? That's 21.00 in Seoul, I think. Alternatively, I could do Monday at 8.00 my time (20.00 for you). Could you let me know which option is better? I'll send a new invitation as soon as you confirm. Thanks for being so flexible! Best, Leo",
}

EX['u5a20']['note'] = 'Read activities 18 and 19 first. Listen for their answers too.'
EX['u5a21']['note'] = 'Then do activity 19.'
