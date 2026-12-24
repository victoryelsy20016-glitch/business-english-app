"""Unit 4 · app data: tracks, interactive exercises and teacher's notes."""

def gap(title, items, note=None, audio=None):
    d = {'title': title, 'type': 'gap', 'items': [{'q': q, 'answer': a} for q, a in items]}
    if note: d['note'] = note
    if audio: d['audio'] = audio
    return d

def quiz(title, items, note=None, audio=None):
    d = {'title': title, 'type': 'quiz', 'items': [{'q': q, 'options': o, 'answer': a} for q, o, a in items]}
    if note: d['note'] = note
    if audio: d['audio'] = audio
    return d

def cando(title, items):
    return {'title': title, 'note': 'How well can you do these things now? Tap one answer for each.', 'type': 'cando', 'items': [{'q': 'I can ' + q} for q in items]}

TF = ['True', 'False']
YN = ['Yes, they decide this', 'No']

TRACKS = [
 {'id': '4.1', 'title': 'Meetings at Verdeo', 'src': '', 'script':
  
  "ANA: I'm Ana, from Production. Every morning at seven we have a stand-up meeting on the factory floor – ten minutes, no chairs. It works well, but the problem is the noise from the machines. Sometimes the people at the back can't hear a thing.\n"
  "LEO: Hi, Leo here. In Marketing we have a team meeting every Friday morning. Twelve people, one hour. The problem is that the same three people talk all the time – and we never reach a decision!\n"
  "RAFAEL: Rafael, from Finance. Once a month I organise the budget review with all the department heads. It's important, but it always runs over time. Last month it took nearly three hours, because people didn't read the figures before the meeting.\n"
  "HELENA: I'm Helena, from HR. We have a lot of hybrid meetings now – every week, I'd say – with some people in the room and some people at home. The biggest problem is the sound. The people at home often can't hear the people in the room."},
 {'id': '4.2', 'title': "Leo's team meeting", 'src': '', 'script':
  "LEO: So, the packaging for Korea. What do you think, Bia?\n"
  "BIA: I think we should use green. It's our brand colour and –\n"
  "CAIO: Sorry. Can I just come in here? In Korea, green is everywhere on snacks.\n"
  "BIA: Could I just finish? Green shows that the bars are plant-based.\n"
  "CAIO: I see what you mean, but we need to stand out on the shelf.\n"
  "LEO: That's a good point. Why don't we test two designs with Korean customers?\n"
  "BIA: OK. So, to sum up: two designs, one online test, then we decide."},
 {'id': '4.3', 'title': 'Stress for contrast', 'src': '', 'script':
  
  "EX A: Is the launch in September? B: No, it's in NOVEMBER.\n"
  "1 A: So we need two influencers? B: No, we need THREE.\n"
  "2 A: Is Marina taking the minutes? B: No, RAFAEL is taking them.\n"
  "3 A: Should we test it in Seoul? B: No, we should test it ONLINE."},
 {'id': '4.4', 'title': 'Connected · Ep. 4: Any other business?', 'src': '', 'script':
  "MARINA: Good morning, everyone. Let's get started – we've got a lot to cover. Rafael is taking the minutes, and Hana is joining us from Seoul. Can you hear us, Hana?\n"
  "HANA: Loud and clear. Good evening from Seoul!\n"
  "MARINA: Great. First point: the launch. Leo, what do you think?\n"
  "LEO: Well, I think we should launch in all of Korea in September. The market is ready, and –\n"
  "RAFAEL: Sorry to interrupt, but that's a lot of money. The budget isn't enough for the whole country.\n"
  "LEO: I see what you mean, but if we wait, our competitors might get there first.\n"
  "MARINA: Hmm. I don't think we should rush. How about launching in Seoul first, in November? Then we can see how it goes.\n"
  "LEO: OK … Seoul in November. That could work.\n"
  "MARINA: Good. Second point: influencers. Rafael?\n"
  "RAFAEL: Leo wants three influencers. In my opinion, we should start with one. We don't know yet if it works in Korea.\n"
  "LEO: Could I just add something? One influencer for one month is fine – as a test.\n"
  "MARINA: Perfect. One influencer, one month, then we decide. Hana, the recruitment update?\n"
  "HANA: Yes. I've started the search for the marketing assistant. Good candidates take time in Seoul, so I'd like to do the interviews in October. Leo, could you join them?\n"
  "LEO: Absolutely.\n"
  "MARINA: Great. So, to sum up: we launch in Seoul in November, we test one influencer, and Hana does the interviews in October. Action points: Leo, the influencer proposal by Friday. Rafael, a new budget by Wednesday. Hana, the interviews. Is there any other business?\n"
  "LEO: Er, yes, actually. There's a big food trade fair in Busan in October. I think I should go. We could meet distributors and –\n"
  "MARINA: Busan? … Write me a one-page proposal. If the numbers work, you can go.\n"
  "LEO: Thank you!\n"
  "MARINA: Right, that's it. Thanks, everyone – and we finished on time!"},
]

EX = {
 'u4a1b': gap('1b · The agenda', [('1. The meeting is on ___ 13 May.', ['tuesday']), ('2. It lasts ___ hour(s).', ['one', '1', 'an']),
   ('3. ___ is chairing the meeting.', ['marina', 'marina lopes']), ('4. ___ is taking the minutes.', ['rafael', 'rafael costa']),
   ('5. AOB means ___.', ['any other business'])], note='Use the agenda on page 42.'),
 'u4L2a': quiz('2a · Meetings at Verdeo', [
   ("Ana's stand-up meetings are …", ['every morning at seven', 'every Friday', 'once a month'], 0),
   ("What is the problem in Ana's meetings?", ['People arrive late.', 'The noise from the machines.', 'They are too long.'], 1),
   ("Why did Rafael's last budget review take nearly three hours?", ['The CEO was late.', 'The internet stopped working.', "People didn't read the figures before the meeting."], 2),
   ("In Helena's hybrid meetings, the problem is …", ['the sound', 'the agenda', 'the room'], 0),
   ("How many people are in Leo's Friday meeting?", ['three', 'twelve', 'twenty-two'], 1),
   ("What is the problem in Leo's meeting?", ['It starts too early.', 'Nobody comes.', 'The same people talk and they never reach a decision.'], 2)],
   note='Listen to the four people and choose the correct answer.', audio='4.1'),
 'u4a3': gap('3 · Meeting collocations', [('1. chair → ___', ['a meeting', 'g']), ('2. take → ___', ['the minutes', 'c']), ('3. reach → ___', ['an agreement', 'e']),
   ('4. raise → ___', ['an issue', 'b']), ('5. run → ___', ['over time', 'h']), ('6. meet → ___', ['a deadline', 'a']),
   ('7. stick to → ___', ['the agenda', 'd']), ('8. follow up on → ___', ['the action points', 'action points', 'f'])],
   note='a deadline · an issue · the minutes · the agenda · an agreement · the action points · a meeting · over time'),
 'u4a4': gap("4 · Rafael's message", [('Our meeting yesterday ___ over time again.', ['ran']), ("We didn't ___ a decision on the budget.", ['reach', 'make']),
   ('Marina wants to ___ it until next week.', ['postpone', 'put off']), ('I took the ___ – they\'re in the shared folder.', ['minutes']),
   ('Please read your ___ points before Friday.', ['action']), ("Next time, let's ___ to the agenda!", ['stick'])]),
 'u4a6': quiz('6 · Opinions and suggestions', [
   ('Which modal shows a strong opinion or something necessary?', ['must', 'might', 'could'], 0),
   ('Which modals show that something is possible but not certain?', ['should and must', 'might and could', "Why don't we"], 1),
   ('Which form is followed by -ing?', ['Shall we', 'How about', "Why don't we"], 1),
   ('Which form of the verb follows should, must, might and could?', ['the infinitive with to', 'the -ing form', 'the infinitive without to'], 2)],
   note='Look at the sentences from Verdeo meetings on page 45.'),
 'u4a7': quiz('7 · Modals for opinions and suggestions', [
   ('We ___ send the agenda the day before.', ['should', 'should to'], 0),
   ('___ start with the budget?', ["Why don't we", "Why we don't"], 0),
   ('How about ___ the meeting to Thursday?', ['to move', 'moving'], 1),
   ("The launch ___ be in September, but we aren't sure yet.", ['might', 'must'], 0),
   ("We ___ decide today – there's no hurry.", ["mustn't", "don't have to"], 1),
   ('___ I take the minutes today?', ['Shall', 'Will'], 0),
   ('I think we ___ try a 15-minute stand-up instead.', ['could', 'can to'], 0)]),
 'u4a9': gap('9 · Fewer, shorter, better', [('The problem → paragraph ___', ['a']), ('No agenda, no meeting → paragraph ___', ['b']), ('Keep it short → paragraph ___', ['c']),
   ('Everyone speaks → paragraph ___', ['d']), ('Always end with tasks → paragraph ___', ['e'])], note='Write the letter of the paragraph (A–E).'),
 'u4a10': quiz('10 · How Verdeo fixed its meetings', [
   ("What was the problem with Verdeo's meetings a year ago?", ['There were too few meetings.', 'They started late, ran over time and ended without a decision.', 'Nobody came to them.'], 1),
   ('What can people do if there is no agenda?', ['decline the invitation', 'chair the meeting', 'write the agenda themselves'], 0),
   ('Why do production teams stand up?', ['There are no chairs in the factory.', "It's healthy.", "Nobody wants to talk for too long."], 2),
   ('Why does the most senior person speak last?', ["Junior staff won't share their ideas if the CEO has already decided.", 'The CEO is always late.', 'It is a rule in Brazil.'], 0),
   ('What has changed since the experiment?', ['There are no long meetings now.', 'Meeting time is down by 40% and decisions happen faster.', 'All meetings are online.'], 1)]),
 'u4a11': gap('11 · Words from the text', [('say no to an invitation → ___', ['decline']), ('a period of time in a plan or calendar → ___', ['slot', 'a slot']),
   ('the right to give your opinion → ___', ['a voice', 'voice']), ('have value; be useful → be ___', ['worth it'])]),
 'u4a12': gap("12 · Leo's team meeting", [('So, the packaging for Korea. ___, Bia?', ['what do you think']), ('Sorry. ___? In Korea, green is everywhere on snacks.', ['can i just come in here']),
   ('___? Green shows that the bars are plant-based.', ['could i just finish']), ('___, but we need to stand out on the shelf.', ['i see what you mean']),
   ("___. Why don't we test two designs?", ["that's a good point", 'that is a good point']), ('OK. So, ___: two designs, one online test, then we decide.', ['to sum up'])],
   note="I see what you mean · Can I just come in here · What do you think · Could I just finish · That's a good point · to sum up", audio='4.2'),
 'u4L13': quiz('13 · Stress for contrast', [
   ("Is the launch in September? – No, it's in November.", ["it's", 'November', 'in'], 1),
   ('So we need two influencers? – No, we need three.', ['need', 'we', 'three'], 2),
   ('Is Marina taking the minutes? – No, Rafael is taking them.', ['Rafael', 'taking', 'them'], 0),
   ('Should we test it in Seoul? – No, we should test it online.', ['should', 'test', 'online'], 2)],
   note='Listen. Which word is stressed in each answer?', audio='4.3'),
 'u4a16': quiz("21 · Rafael's follow-up email", [
   ('Blue: “Hi everyone, thanks for a really useful meeting …”', ['decisions', 'next meeting', 'closing', 'greeting and purpose', 'who does what, when'], 3),
   ('Teal: “We agreed to launch in Seoul first …”', ['decisions', 'next meeting', 'closing', 'greeting and purpose', 'who does what, when'], 0),
   ('Amber: “Action points · Leo: send the influencer proposal …”', ['decisions', 'next meeting', 'closing', 'greeting and purpose', 'who does what, when'], 4),
   ('Purple: “Our next meeting is on Tuesday 20 May …”', ['decisions', 'next meeting', 'closing', 'greeting and purpose', 'who does what, when'], 1),
   ('Grey: “Please let me know if I\'ve missed anything …”', ['decisions', 'next meeting', 'closing', 'greeting and purpose', 'who does what, when'], 2)]),
 'u4a20': quiz('17 · What do they decide?', [
   ('to launch in all of Korea in September', YN, 1), ('to launch in Seoul first, in November', YN, 0), ('to test one influencer for a month', YN, 0),
   ('to stop the TV campaign in Brazil', YN, 1), ('to interview candidates in October', YN, 0), ('to hire two marketing assistants', YN, 1)], audio='4.4'),
 'u4a21': quiz('18 · True or false?', [('Marina says yes to the Busan trip at once.', TF, 1), ('The meeting finishes on time.', TF, 0),
   ('Rafael wants to start with one influencer.', TF, 0), ('Marina speaks first on every point.', TF, 1),
   ('Leo wants to go to a trade fair in Busan.', TF, 0)], audio='4.4'),
 'u4a22': gap('19 · What they say', [("Let's ___ started. We've got a lot to cover.", ['get']), ('Leo, what do you ___?', ['think']),
   ("Sorry to ___, but that's a lot of money.", ['interrupt']), ('I see what you ___, but …', ['mean']), ('So, to ___ up: …', ['sum']),
   ('Is there any other ___?', ['business'])]),
 'u4can': cando('In a nutshell · Unit 4', ['prepare and understand a meeting agenda.', 'ask for and give opinions in a meeting.', 'agree and disagree politely.',
   'interrupt and deal with interruptions.', 'make suggestions with modals and other forms.', 'summarise decisions and write action points.']),
}

def A(t): return f'<div class="ans"><b class="k">ANSWERS</b>{t}</div>'
def X(k, t): return f'<div class="xt"><b class="k">{k}</b>{t}</div>'
def it(n, title, meta, mins, body): return {'n': str(n), 'title': title, 'meta': meta, 'mins': mins, 'body': body}
def bx(kind, title, body): return {'box': kind, 'title': title, 'body': body}

OVERVIEW = {
 'lead': 'Students learn to prepare and follow a meeting agenda, ask for and give opinions, agree and disagree politely, interrupt, make suggestions with modals and summarise decisions as action points.',
 'glance': [('Topic', 'Meetings: agendas, discussions, decisions and follow-up'),
   ('Vocabulary', 'Meetings and decisions: chair a meeting, take the minutes, reach a decision, run over time, AOB …'),
   ('Grammar', "Modals for opinions and suggestions: should, must, might, could; Why don't we …? How about + -ing?"),
   ('Functional language', 'Asking for and giving opinions; agreeing and disagreeing politely; interrupting; summarising'),
   ('Pronunciation', 'Stress for contrast'), ('Reading', 'Fewer, shorter, better: how Verdeo fixed its meetings'),
   ('Listening', "4.1 Meetings at Verdeo · 4.2 Leo's team meeting · 4.3 Stress for contrast · 4.4 Connected, Episode 4"),
   ('Writing', 'A follow-up email with decisions and action points (80–120 words)'), ('Real-world task', 'The 15-minute meeting – role-play a meeting and agree on action points'),
   ('CEFR (B1+)', 'Can take part in a meeting on a familiar topic, giving opinions with short reasons; can interrupt, agree and disagree politely; can note decisions and action points.')],
 'plan': [('Lesson 1', 'Opener (pp. 42–43) · Vocabulary (p. 44) · Grammar (p. 45)'), ('Lesson 2', 'Reading (p. 46) · Functional language and pronunciation (p. 47) · Connected, Episode 4: activities 16–17 (p. 48)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 49) · Real-world task (p. 50) · In a nutshell (p. 51)')],
 'short': 'Set the reading (p. 46) and the follow-up email (activity 23) as homework. Do the real-world task with one situation for the whole class.',
 'before': ['Bring a real agenda from your school or company (or use the one on p. 42).', 'Print Photocopiable 7 (role cards) for the real-world task.', 'Have a timer ready: the meeting on p. 50 must finish after 15 minutes!'],
 'warmer': ('Warmer · Meeting bingo', '<p>Students write five words they connect with meetings (<i>boring, coffee, agenda, late, laptop …</i>). Read out a short description of your worst meeting ever. Students tick their words when they hear them. First to tick all five shouts <i>Bingo!</i></p>'),
}

PAGES = {
 '42': {'title': "Opener · Let's get started", 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a planning meeting, a team meeting, a meeting with the boss. Then pairs count their meetings in a typical week. Ask: <i>Who has the most meetings? Are they all necessary?</i></p>"),
   it('1b', 'Read the agenda', 'Individual · 3 min', 3, A('1 Tuesday 13 May, from 9.30 to 10.30 – one hour.  2 Marina Lopes is chairing; Rafael Costa is taking the minutes.  3 In Room 3 and online – some people join online (Hana is in Seoul).  4 Any other business.') + X('FOCUS', 'Pre-teach <i>chair</i> (verb) and <i>minutes</i> (notes of a meeting). Both come back on p. 44.')),
   it('1c', 'Useful or a waste of time?', 'Pairs · 4 min', 4, "<p>Students give one example of each. Collect ideas on the board in two columns. Keep them for activity 8 (p. 45).</p>" + X('SUPPORT', 'Board frame: <i>… meetings are useful because … · … meetings are a waste of time because …</i>')),
   bx('bc', 'Teaching tip · The Verdeo story', "<p>Episode 4 (p. 48) is the meeting on this agenda. Ask students to remember the four points – they will hear how the meeting goes.</p>")]},
 '43': {'title': 'Opener · Meetings at Verdeo', 'items': [
   it('2a', 'Listen and complete the table', 'Individual · 6 min · Audio 4.1', 6, "<p>Students look at pictures A–D first and predict the problems. Play the audio once, then again for checking.</p>" + A('<b>A Ana</b> stand-up meeting · every morning (at seven) · noise from the machines<br><b>B Rafael</b> budget review · once a month · runs over time (nearly 3 hours)<br><b>C Helena</b> hybrid meetings · every week · bad sound (people at home can\'t hear)<br><b>D Leo</b> team meeting · every Friday · the same people talk; no decision')),
   it('2b', 'Your meetings', 'Pairs · 4 min', 4, "<p>Pairs choose one problem and suggest a solution. Accept all ideas – students will learn better ways to make suggestions on p. 45.</p>"),
   bx('st', 'Audioscript 4.1', "<p><b>Ana</b> Every morning at seven we have a stand-up meeting on the factory floor … the problem is the noise from the machines. <b>Rafael</b> Once a month I organise the budget review … it always runs over time. <b>Helena</b> We have a lot of hybrid meetings now – every week … The biggest problem is the sound. <b>Leo</b> We have a team meeting every Friday morning. Twelve people, one hour … the same three people talk all the time.</p>")]},
 '44': {'title': 'Vocabulary · Meetings and decisions', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Read the expressions aloud. Ask students which ones they use in their own language at work. Point out the noun <i>minutes</i> (always plural) and the pronunciation of <i>agenda</i> /əˈdʒendə/.</p>"),
   it(3, 'Make collocations', 'Individual · 4 min', 4, A('1 g  2 c  3 e  4 b  5 h  6 a  7 d  8 f') + X('EXTENSION', 'Students cover the right column and test a partner: <i>take …? – the minutes!</i>')),
   it(4, "Rafael's message", 'Individual · 5 min', 5, A('1 ran  2 reach (make)  3 postpone / put off  4 minutes  5 action  6 stick') + X('WATCH OUT', '<i>run over time</i> – past form <i>ran</i>. <i>put off</i> is separable: <i>put it off</i>.')),
   it(5, 'Make it personal', 'Pairs · 5 min', 5, "<p>Students talk about a real meeting. The partner must ask one follow-up question. Monitor for the collocations.</p>"),
   bx('bc', 'Business culture · Who speaks first?', "<p>Discuss the questions as a class. In hierarchical cultures, juniors often wait for the senior person; in flatter cultures, everyone may speak at once. Neither is wrong – the important thing is to notice and adapt. Link to paragraph D of the reading on p. 46.</p>")]},
 '45': {'title': 'Grammar · What should we do?', 'items': [
   it(6, 'Opinions and suggestions', 'Individual → pairs · 6 min', 6, "<p>Students read the sentences and answer in pairs. Then they read <b>Check the rules</b>.</p>" + A('1 must  2 might, could (and may)  3 How about (also What about)  4 the infinitive without <i>to</i>') + X('CONCEPT CHECK', "<i>We mustn't decide today.</i> Can we decide today? (No!) <i>We don't have to decide today.</i> Can we? (Yes, but it isn't necessary.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A("1 should  2 Why don't we  3 moving  4 might  5 don't have to  6 Shall  7 could") + X('WATCH OUT', "Item 6: <i>Shall I …?</i> is an offer; <i>Will I …?</i> is not used for offers. Item 7: <i>can</i> has no <i>to</i> after it.")),
   it(8, 'Better meetings', 'Pairs · 5 min', 5, "<p>Use the ideas from activity 1c. Students make three suggestions, each with a different form. The partner reacts: <i>Good idea! / I'm not sure about that.</i></p>"),
   bx('ul', 'Softening', "<p>Drill the softeners in the box with a friendly intonation. At B1+, students often sound too direct with <i>must</i> and <i>should</i> – remind them that <i>Maybe we could …</i> is often more effective in a meeting.</p>")]},
 '46': {'title': 'Reading · Fewer, shorter, better', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>How many hours a week do you spend in meetings? How many are productive?</i> Students read the title and predict three rules.</p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('The problem A · No agenda, no meeting B · Keep it short C · Everyone speaks D · Always end with tasks E')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A("1 They started late, ran over time and ended without a decision.  2 They can decline the invitation.  3 Nobody sits down, so nobody wants to talk for too long.  4 Junior staff won't share their ideas if the CEO has already decided.  5 Meeting time is down by 40% and decisions happen faster.")),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('1 decline  2 slot  3 a voice  4 (be) worth it') + X('DISCUSSION', 'Use <b>Over to you</b>. Students vote on the best rule for their own workplace or school.'))]},
 '47': {'title': 'Functional language · Can I just come in here?', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask: <i>Which expressions are the most polite? Which would you use with your boss?</i> Drill the interrupting phrases with a rising, friendly tone.</p>"),
   it(12, "Leo's team meeting", 'Individual → pairs · 6 min · Audio 4.2', 6, A("1 What do you think  2 Can I just come in here  3 Could I just finish  4 I see what you mean  5 That's a good point  6 to sum up") + X('FOCUS', 'Ask: <i>How does Leo stop the disagreement?</i> (He makes a suggestion: <i>Why don\'t we …?</i>)')),
   it(13, 'Stress for contrast', 'Individual · 4 min · Audio 4.3', 4, A('1 November  2 three  3 Rafael  4 online') + X('TIP', 'Students tap the table on the stressed word. Then they correct false statements about the class: <i>Is Ana from Brazil? – No, she\'s from CHILE.</i>')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 4.3', 3, "<p>Pairs write two new mini-dialogues about their company or city and perform them.</p>"),
   it(15, 'Role-play', 'Groups · 8 min', 8, "<p>Groups of three. Remind the chair to ask everyone and to summarise at the end. Monitor and note good phrases for feedback.</p>" + X('MIXED ABILITY', 'Weaker students can keep the Useful language table open; stronger students close the book.')),
   bx('ul', 'Strategy · Listening for action points', "<p>Play the end of Episode 4 later and ask students to write who, what and when. This prepares the writing on p. 49.</p>")]},
 '48': {'title': 'Connected · Episode 4: Any other business?', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Leo works in Marketing at Verdeo Snacks in São Paulo. Hana (HR consultant, Seoul) is helping him to hire an assistant for the Korea launch. In this episode, Leo has his first big meeting with the CEO.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: Leo looks a little nervous – it is his first big meeting with the CEO. Students predict one thing Leo says.</p>"),
   it(17, 'What do they decide?', 'Individual · 4 min · Audio 4.4', 4, A('to launch in Seoul first, in November · to test one influencer for a month · to interview candidates in October')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 4.4', 5, A('1 F – she asks for a one-page proposal first.  2 T  3 T  4 F – she asks Leo and Rafael first.  5 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('1 get  2 think  3 interrupt  4 mean  5 sum  6 business')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: Marina is a good chair because she sticks to the agenda, asks everyone, makes suggestions, summarises and finishes on time.</p>")]},
 '49': {'title': 'Writing · A follow-up email', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Who usually writes the minutes in your meetings? Does anyone read them?</i></p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('blue d · teal a · amber e · purple b · grey c')),
   it(22, 'Decisions and action points', 'Pairs · 4 min', 4, A('Decisions: <i>We agreed to …, We decided to …</i> – Past Simple, because the decisions are finished. Action points: name + verb + deadline (<i>Leo: send … by Friday</i>).')),
   it(23, 'Write a follow-up email', 'Individual · 15 min', 15, "<p>Students use the sticky note. They write 80–120 words in five parts. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (decisions + 2 action points + next meeting) · Language (agreed / decided; deadlines) · Organisation (5 parts) · Register (friendly, professional). Mark out of 5 each.') + X('MODEL ANSWER', "Hi all, thanks for a quick and useful meeting today. We decided not to do the weekend trip because it's too expensive. Instead, we agreed to do a cooking class on 28 June. Action points: Sara – book the venue by Friday. Tom – ask everyone about dietary needs by Wednesday. Our next meeting is on 10 June at 2 p.m. Let me know if I've missed anything. Best, …"))]},
 '50': {'title': 'Real-world task · The 15-minute meeting', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario together. Put students in groups of four. If you have extra students, make them observers for activity 27.</p>"),
   it(24, 'Prepare', 'Groups · 7 min', 7, "<p>Each group chooses a situation and writes an agenda with three points + AOB. Check that the points are clear and short.</p>"),
   it(25, 'Roles', 'Groups · 5 min', 5, "<p>Hand out the role cards (Photocopiable 7) or let students choose. Each student prepares two opinions and one suggestion.</p>" + X('MIXED ABILITY', 'Give the chair role to a confident student; the minute-taker role suits quieter students.')),
   it(26, 'Hold the meeting', 'Groups · 15 min', 15, "<p>Set a visible timer. Stop all meetings after 15 minutes – even if they haven't finished. The minute-taker reads the action points.</p>"),
   it(27, 'Feedback', 'Groups · 5 min', 5, "<p>Observers or another group give stars. Finish with whole-class feedback on good language and common errors.</p>")]},
 '51': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> In pairs, one student says a function (<i>interrupting</i>); the partner gives two expressions.</p><p><b>Grammar.</b> Students write one sentence for each row of the grammar box about their school or company.</p><p><b>Self-assessment.</b> Students complete the table honestly. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 7</b> (meeting role cards) to repeat the real-world task and <b>Photocopiable 8</b> (Suggestion dominoes) for grammar practice. The <b>Unit 4 test</b> is on page T59; the answer key is on page T60.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 7 · Real-world task (SB p. 50)', 'Meeting role cards', 'Cut out one card for each student in the group.',
   [('Chair', 'Start on time. Read the agenda. Ask everyone for their opinion. Stop long speeches politely. Summarise and finish after 15 minutes.', "Let's get started. · What do you think, …? · So, to sum up, …"),
    ('Minute-taker', 'Write the decisions and the action points (who, what, when). Read them at the end. Give one opinion on point 2.', 'So, we agreed to … · … will … by …'),
    ('Enthusiast', 'You love new ideas. Make at least three suggestions. Interrupt a little too often – but politely!', "Can I just come in here? · Why don't we …? · How about …?"),
    ('Sceptic', 'You worry about money and time. Disagree politely at least twice. In the end, accept one idea.', "I see what you mean, but … · I'm not sure about that.")]),
 'b': ('Photocopiable 8 · Grammar (after SB p. 45)', 'Suggestion match-up', 'Cut up the cards. Students match the two halves to make correct suggestions and opinions. The first pair to finish reads them aloud.',
   [("Why don't we", 'start the meeting on time?'),
    ('How about', 'sending the agenda the day before?'),
    ('We should', 'invite the IT team too.'),
    ('Shall we', 'take a short break?'),
    ('We could', 'try a stand-up meeting.'),
    ("We don't have to", 'decide today.'),
    ('The budget might', 'not be enough.'),
    ("Let's", 'go over the action points.'),
    ('What about', 'asking Hana?'),
    ('We must', 'finish the packaging by June.')],
   {'note': 'Other combinations are possible: accept any that is correct and makes sense.'}),
}

TEST = {
 'title': 'Meetings',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Who is going to ___ the meeting?',
    'Can you ___ the minutes today?',
    'We need to ___ to the agenda.',
    'The meeting ___ over time again.',
    "We didn't ___ a decision.",
    "Let's ___ off the meeting until Monday.",
    'Please follow ___ on your action points.',
    'AOB means any other ___.'],
   'chair · take · stick · ran · reach (make) · put · up · business'),
 'B': ('Grammar', 'Underline the correct option in each sentence.', 10,
   ['We should (send / to send) the report today.',
    "(Why we don't / Why don't we) ask Hana?",
    'How about (to meet / meeting) on Friday?',
    'It (might / must) rain – take an umbrella, just in case.',
    "You (mustn't / don't have to) come – it's optional.",
    '(Will / Shall) I open the window?',
    'We (could / should to) try a new tool.',
    "I don't think we (must / should) spend more.",
    'What about (starting / start) at nine?',
    "(Let's / Let us to) take a break."],
   "send · Why don't we · meeting · might · don't have to · Shall · could · should · starting · Let's"),
 'C': ('Functional language', 'Complete the meeting expressions.', 6,
   ['What do you ___ about the plan?',
    'Sorry to ___, but …',
    'Could I just ___?',
    'I see what you ___, but …',
    'So, to sum ___ …',
    "That's a good ___."],
   'think · interrupt · finish · mean · up · point'),
 'D': ('Reading', 'Read SB p. 46 again. True (T) or false (F)?', 6,
   ['A year ago, managers spent about 15 hours a week in meetings.',
    'Now the agenda is sent on the same day.',
    'The standard meeting is now 25 minutes.',
    'The most senior person speaks last.',
    'The minutes go out the next day.',
    'Verdeo has no long meetings now.'],
   '1 T  2 F – the day before  3 T  4 T  5 F – the same day  6 F – there are still a few'),
 'E': ('Writing', 'Write a follow-up email (80–120 words) after a meeting about a new office coffee machine: two decisions, two action points and the next meeting.', 10),
 'writing_crit': [('Content', 'Decisions, 2 action points, next meeting', 3), ('Language', 'agreed / decided; who, what, when', 3), ('Vocabulary', 'Meeting vocabulary from the unit', 2), ('Organisation', 'Clear parts; 80–120 words', 2)],
 'model': "Hi all, thanks for a quick meeting this morning. Here is a short summary. We agreed to buy a new coffee machine for the second floor, and we decided to choose a model with plant-based milk. Action points: Ana – compare three models and send the prices by Wednesday. Diego – ask the cleaning team about the best place by Friday. Our next meeting is on Monday 2 June at 10.00, when we will make the final decision. Let me know if I've missed anything. Best, Rafael",
}

EX['u4a20']['note'] = 'Read activities 18 and 19 first. Listen for their answers too.'
EX['u4a21']['note'] = 'Then do activity 19.'
