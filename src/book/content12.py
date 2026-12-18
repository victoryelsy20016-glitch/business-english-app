"""Unit 12 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

TRACKS = [
 {'id': '12.1', 'title': 'My best boss', 'src': '', 'script':
  "SPEAKER 1: My best boss was a woman called Ruth. She never told me exactly what to do. She asked me what I thought, and then she let me decide. She made me feel trusted.\n"
  "SPEAKER 2: Mine was a hotel manager in Lisbon. He gave feedback every Friday – always one good thing and one thing to improve. I hated it at first, but I learned so much.\n"
  "SPEAKER 3: For me, it was my first manager. She encouraged me to apply for a job abroad. I was scared, but she kept saying, \"You're ready.\" She was right – and thanks to her, I'm working in Singapore today."},
 {'id': '12.2', 'title': 'Giving feedback', 'src': '', 'script':
  "LEO: Ji-woo, have you got ten minutes? I'd like to give you some feedback on the GoMart launch.\n"
  "JI-WOO: Sure. Should I be worried?\n"
  "LEO: Not at all. First, the store displays were excellent. GoMart said they were the best they'd seen this year. You've been managing fifty stores on your own – that's amazing.\n"
  "JI-WOO: Thank you!\n"
  "LEO: One thing you could improve is asking for help earlier. You've been working until midnight all week. Next time, tell me, and we'll find more people.\n"
  "JI-WOO: You're right. I didn't want to look like I couldn't do it.\n"
  "LEO: I understand. But asking for help isn't a weakness. So, what would you like to do next?\n"
  "JI-WOO: I'd love to manage a campaign on my own.\n"
  "LEO: Then let's make that your goal for next quarter."},
 {'id': '12.3', 'title': 'Sounding confident', 'src': '', 'script':
  "1 I'm very interested in this position. 2 I've been leading a team of twelve people. 3 My greatest strength is solving problems. 4 I'm ready to take on a new challenge. 5 I'd be happy to relocate.\n"
  "You hear each sentence twice (a and b). One version is unsure, with rising intonation; the other is confident, with a clear fall at the end."},
 {'id': '12.4', 'title': 'Connected · Ep. 12: One year later', 'src': '', 'script':
  "MARINA: So, Leo. One year as Head of Asia. How does it feel?\n"
  "LEO: Honestly? Like five years. We've been working non-stop since the GoMart deal. But it's the best job I've ever had.\n"
  "MARINA: The numbers agree with you. And the team?\n"
  "LEO: Twenty-two people now. Hana has been building the team since January. She's been interviewing all week for the Japan launch.\n"
  "HANA: And I've found our new Marketing Manager for Japan.\n"
  "MARINA: Really? Who?\n"
  "HANA: Someone you know. Ji-woo. Her interview yesterday was the best I've ever seen. I asked her to describe a difficult situation, and she talked about the wrong delivery: the situation, her task, what she did and the result. A perfect STAR answer.\n"
  "LEO: She's been doing half of that job for months already.\n"
  "MARINA: Then let's make it official. Ji-woo? Have you got a minute?\n"
  "JI-WOO: Yes? … Is something wrong?\n"
  "MARINA: The opposite. We'd like to offer you the Japan job.\n"
  "JI-WOO: Really? I … thank you! I won't let you down.\n"
  "MARINA: One piece of feedback before you start. Delegate more. If you'd asked for help last year, you wouldn't have been so tired.\n"
  "JI-WOO: Leo told me the same thing. I've been practising.\n"
  "MARINA: Good. You know, Leo, if you hadn't hired Ji-woo in Busan, we wouldn't have found our Japan manager.\n"
  "LEO: And if my suitcase hadn't gone to Tokyo, I wouldn't have bought this shirt.\n"
  "HANA: You're still wearing that shirt?\n"
  "LEO: It's my lucky shirt. And today, I think we all got lucky."},
]

def E(d, eg):
    d['eg'] = eg
    return d

EX = {
 'u12a1b': E(gap('1b · The profile', [('1. Based in: ___', ['seoul']),
   ('2. He has been working for Verdeo for ___ years.', ['5', 'five']), ('3. Team: ___ people', ['22', 'twenty-two'])], note='Use the profile on page 130.'),
   "What is Leo's job now? → <b>Head of Asia.</b>"),
 'u12L2a': E(quiz('2a · My best boss', [
   ('Speaker 2: When did the hotel manager give feedback?', ['once a year', 'never', 'every Friday'], 2),
   ('Speaker 2: How did the speaker feel at first?', ['She hated it.', 'She loved it.', "She didn't notice."], 0),
   ('Speaker 3: What did the first manager encourage her to do?', ['study a new language', 'apply for a job abroad', 'start her own company'], 1),
   ('Speaker 3: Where does she work today?', ['Lisbon', 'Seoul', 'Singapore'], 2)],
   note='Listen to three people talking about their best boss and choose the correct answer.', audio='12.1'),
   'Speaker 1: What did Ruth do? → <b>She let her decide.</b>'),
 'u12a3': E(gap('3 · Leadership and careers', [('1. promotion → ___', ['d']), ('2. empower → ___', ['b']), ('3. work-life balance → ___', ['f']), ('4. motivate → ___', ['c']),
   ('5. mentor → ___', ['a']), ('6. relocate → ___', ['h']), ('7. constructive → ___', ['g'])],
   note='a an experienced adviser · b give people freedom to decide · c make someone want to work hard · d a move to a more important job · e give part of your work to someone · f a healthy mix of work and private life · g helpful, with the aim of improving · h move to live and work in another place'),
   'delegate → <b>e</b> (give part of your work to someone)'),
 'u12a4': E(gap("4 · Ji-woo's goals", [('Learn to ___ – I can\'t do everything!', ['delegate']),
   ('Ask Leo to be my ___.', ['mentor']), ('Ask for ___ feedback every month.', ['constructive']),
   ('Be ready to ___ to Tokyo.', ['relocate']), ('Better work-life ___: no emails after 9 p.m.!', ['balance'])], note='Use words from the table on page 132.'),
   'Get a ___ to manager in the next year. → <b>promotion</b>'),
 'u12a6': E(quiz('6 · Present Perfect Continuous and third conditional', [
   ('We make the Present Perfect Continuous with … + -ing.', ['had been', 'have been'], 1),
   ('"If Leo hadn\'t gone to Busan, …" Leo … to Busan.', ["didn't go", 'went'], 1),
   ('After if in the third conditional, we use the …', ['Past Perfect', 'Past Simple'], 0),
   ('In the other part of the sentence, we use …', ['would + infinitive', 'would have + past participle'], 1)],
   note='Look at the sentences on page 133.'), '"I\'ve been working here for a year." I … here. → <b>still work</b>'),
 'u12a7': E(quiz('7 · Underline the correct option', [
   ('How long ___ working here?', ['are you', 'have you been'], 1),
   ("She's been ___ all morning.", ['interviewing', 'interviewed'], 0),
   ("I've ___ three reports today.", ['been writing', 'written'], 1),
   ("If I hadn't moved to Seoul, I ___ Korean.", ["wouldn't learn", "wouldn't have learned"], 1),
   ('If she ___ the job last year, she would have moved to Tokyo.', ['had taken', 'took'], 0),
   ("If I'd known about the job, I ___ for it.", ['would have applied', 'would apply'], 0)]), "I've ___ English for six years. → <b>been studying</b>"),
 'u12a9': E(gap('9 · What makes a good leader?', [('Culture → paragraph ___', ['d']), ('Feeling safe → paragraph ___', ['b']), ('Three things good leaders do → paragraph ___', ['c'])],
   note='Write the letter of the paragraph (A–D).'), 'Old ideas → paragraph <b>A</b>'),
 'u12a10': E(quiz('10 · What makes a good leader?', [
   ('In paragraph B, what was the most important factor in successful teams?', ['high salaries', 'psychological safety', 'long hours'], 1),
   ('In paragraph C, what does delegate mean?', ['doing everything yourself', 'giving feedback once a year', 'trusting people to do work their own way'], 2),
   ('In paragraph C, how often do good leaders give feedback?', ['regularly', 'once a year', 'only when there is a problem'], 0),
   ('In paragraph D, what do the best international leaders learn to do?', ['use one style everywhere', 'adapt', 'avoid feedback'], 1)]),
   'In paragraph A, what did people use to think about leaders? → <b>They were born, not made.</b>'),
 'u12a11': E(gap('11 · Words from the text', [('not worried about what others will think (B) → ___', ['safe']),
   ('develop, become better (C) → ___', ['grow']), ('change to suit a new situation (D) → ___', ['adapt'])]),
   'a reason that helps something happen (B) → <b>factor</b>'),
 'u12a12': E(gap('12 · Giving feedback', [('First, the store displays were ___.', ['excellent']),
   ("You've been ___ fifty stores on your own.", ['managing']), ('One thing you could ___ is asking for help earlier.', ['improve']),
   ("But asking for help isn't a ___.", ['weakness']), ("Then let's make that your ___ for next quarter.", ['goal'])], note='excellent · goal · feedback · weakness · managing · improve', audio='12.2'),
   "I'd like to give you some ___ on the GoMart launch. → <b>feedback</b>"),
 'u12L13': E(quiz('13 · Sounding confident', [
   ("1. I've been leading a team of twelve people.", ['a', 'b'], 1),
   ('2. My greatest strength is solving problems.', ['a', 'b'], 1), ("3. I'm ready to take on a new challenge.", ['a', 'b'], 0),
   ("4. I'd be happy to relocate.", ['a', 'b'], 1)],
   note='Listen. You hear each sentence twice (a and b). Which version sounds confident?', audio='12.3'), "I'm very interested in this position. → <b>a</b>"),
 'u12a16': E(quiz('21 · A cover letter', [
   ('Amber: “I am particularly good at solving problems under pressure …”', ['closing', 'experience', 'reason for writing', 'strengths and fit'], 3),
   ('Teal: “For the past year and a half, I have been working as …”', ['closing', 'experience', 'reason for writing', 'strengths and fit'], 1),
   ('Purple: “I would welcome the opportunity to discuss my application …”', ['closing', 'experience', 'reason for writing', 'strengths and fit'], 0)]),
   'Blue: “I am writing to apply for the position of …” → <b>reason for writing</b>'),
 'u12a20': E(quiz('17 · One year later', [
   ('Marina is unhappy with the numbers.', YN, 1), ('Hana has been interviewing for the Japan launch.', YN, 0),
   ('Ji-woo talked about the wrong delivery in her interview.', YN, 0), ('Ji-woo says no to the job.', YN, 1), ('Leo is wearing the shirt from Busan.', YN, 0)], audio='12.4'),
   'Leo has been Head of Asia for a year. → <b>Yes</b>'),
 'u12a21': E(quiz('18 · True or false?', [('Hana has been building the team since June.', TF, 1),
   ("Ji-woo's interview answer followed the STAR method.", TF, 0), ('Marina tells Ji-woo to delegate more.', TF, 0), ('Verdeo is launching in Japan because of Min-jun.', TF, 1)], audio='12.4'),
   'Leo thinks it is the best job he has ever had. → <b>True</b>'),
 'u12a22': E(gap('19 · What they say', [("She's been ___ all week for the Japan launch.", ['interviewing']),
   ("She's been doing half of that job for ___ already.", ['months']), ("I won't let you ___.", ['down']),
   ("If you'd asked for help last year, you ___ have been so tired.", ["wouldn't", 'would not']), ("If you hadn't hired Ji-woo, we wouldn't have ___ our Japan manager.", ['found'])]),
   "We've been working non-___ since the GoMart deal. → <b>stop</b>"),
 'u12can': cando('In a nutshell · Unit 12', ['describe leadership styles.', 'give and receive constructive feedback.', 'talk about my experience with the Present Perfect Continuous.',
   'imagine a different past with the third conditional.', 'answer interview questions with the STAR method.', 'write a cover letter.']),
}

OVERVIEW = {
 'lead': 'Students learn to describe leadership styles, give and receive feedback, set goals, talk about their experience with the Present Perfect Continuous, use the third conditional and answer interview questions with the STAR method.',
 'glance': [('Topic', 'Leadership, feedback and careers'),
   ('Vocabulary', 'Leadership and careers: delegate, empower, motivate, constructive feedback, promotion, relocate, mentor …'),
   ('Grammar', 'Present Perfect Continuous · third conditional (mixed conditionals as extension)'),
   ('Functional language', 'Giving and receiving feedback; job interviews'), ('Pronunciation', 'Sounding confident'),
   ('Reading', 'What makes a good leader?'),
   ('Listening', '12.1 My best boss · 12.2 Giving feedback · 12.3 Sounding confident · 12.4 Connected, Episode 12 · R4 Review 4'),
   ('Writing', 'A cover letter (150–180 words)'), ('Real-world task', 'The job interview'),
   ('CEFR (B1+)', 'Can give and respond to simple feedback politely; can talk about their experience and strengths in an interview; can write a short cover letter following a model.')],
 'plan': [('Lesson 1', 'Opener (pp. 130–131) · Vocabulary (p. 132) · Grammar (p. 133)'), ('Lesson 2', 'Reading (p. 134) · Functional language and pronunciation (p. 135) · Connected, Episode 12: activities 16–17 (p. 136)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 137) · Real-world task (p. 138) · In a nutshell (p. 139)')],
 'short': 'Set the reading (p. 134) and the cover letter (activity 23) as homework. Do the interviews in pairs at the same time.',
 'before': ['Find two or three real job adverts in English for your students\' fields.', 'Print Photocopiable 23 (interview cards) for the real-world task.', 'This is the last unit – plan a small celebration for the end of the course!'],
 'warmer': ('Warmer · My best boss', '<p>Students think of the best boss or teacher they have had. In pairs, they say three things that person did. Collect the ideas: they will be the start of the reading discussion.</p>'),
}

PAGES = {
 '130': {'title': 'Opener · What comes next?', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a mentor, a coaching conversation, feedback, a career talk. Ask: <i>Who helped you most in your career or studies?</i></p>"),
   it('1b', "Read Leo's profile", 'Individual · 3 min', 3, A('EX Head of Asia · 1 Seoul  2 five  3 22') + X('FOCUS', "<i>He has been working for Verdeo for five years</i> – point out the form; it comes back on p. 133.")),
   it('1c', 'Your career', 'Pairs · 4 min', 4, "<p>Students say where they would like to be in five years. Keep it light – some students may not want to share.</p>")]},
 '131': {'title': 'Opener · My best boss', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 12.1', 6, A('EX Ruth · let her decide · she felt trusted · 1 hotel manager in Lisbon · feedback every Friday · she hated it at first, then learned a lot  2 first manager · encouraged her to apply for a job abroad · now works in Singapore')),
   it('2b', 'Discuss', 'Pairs · 4 min', 4, "<p>Students rank the three bosses. Which style would work best for them?</p>")]},
 '132': {'title': 'Vocabulary · Leadership and careers', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Go through the table. Ask: <i>Which words describe a good leader? Which describe a career?</i></p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('EX e · 1 d  2 b  3 f  4 c  5 a  6 h  7 g')),
   it(4, "Ji-woo's goals", 'Individual · 5 min', 5, A('EX promotion · 1 delegate  2 mentor  3 constructive  4 relocate  5 balance')),
   it(5, 'Your goals', 'Individual → pairs · 5 min', 5, "<p>Students write three career goals with words from the table and share them.</p>"),
   bx('bc', 'Business culture · Feedback styles', "<p>Some cultures give direct negative feedback (<i>This is wrong.</i>); others soften it a lot (<i>Maybe we could look at this again?</i>). Some give positive feedback freely; others rarely. Discuss: <i>How do people give feedback in your country or company?</i></p>")]},
 '133': {'title': "Grammar · I've been working here for a year", 'items': [
   it(6, 'The rules', 'Individual → pairs · 6 min', 6, A('EX still work · 1 have been  2 went  3 Past Perfect  4 would have + past participle') + X('CONCEPT CHECK', "<i>If Leo hadn't gone to Busan, he wouldn't have met Yuna.</i> Did he go to Busan? (Yes.) Did he meet Yuna? (Yes.) Are we talking about the past, the present or the future? (The past – and we can't change it.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A("EX been studying · 1 have you been  2 interviewing  3 written  4 wouldn't have learned  5 had taken  6 would have applied") + X('WATCH OUT', "Item 3: we use the simple form for a number of finished things: <i>I've written three reports</i>, not <i>I've been writing three reports</i>.")),
   it(8, 'Your story', 'Pairs · 5 min', 5, "<p>Students talk about how long they have been doing things and imagine a different past: <i>If I hadn't studied …, I wouldn't have …</i></p>"),
   bx('ul', 'Third conditional', "<p>Both parts are in the past and both are imaginary. Draw a timeline: the real past above the line (<i>I moved. I learned Korean.</i>), the imaginary past below it (<i>If I hadn't moved, I wouldn't have learned Korean</i>). Drill the short forms: <i>If I'd known, I'd have called.</i></p><p><b>Extension · mixed conditionals.</b> With stronger groups, use the <b>Going further</b> note: a past condition with a present result (<i>If I hadn't moved, I wouldn't speak Korean now</i>). Mixed conditionals are not tested in the Unit 12 test or in Review 4.</p>")]},
 '134': {'title': 'Reading · What makes a good leader?', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Use the ideas from the warmer. Students predict what research says about good leaders.</p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('EX Old ideas A · 1 Culture D  2 Feeling safe B  3 Three things good leaders do C')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('EX They were born, not made. · 1 psychological safety  2 Delegating means trusting people to do work their own way.  3 regularly  4 adapt')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX factor · 1 safe  2 grow  3 adapt'))]},
 '135': {'title': 'Functional language · One thing you could improve is …', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through feedback and interview phrases. Introduce STAR: <b>S</b>ituation, <b>T</b>ask, <b>A</b>ction, <b>R</b>esult.</p>"),
   it(12, 'Giving feedback', 'Individual → pairs · 6 min · Audio 12.2', 6, A('EX feedback · 1 excellent  2 managing  3 improve  4 weakness  5 goal') + X('FOCUS', 'Ask: <i>How does Leo make the criticism easy to accept?</i> (He starts with a specific positive, then one point, then a goal.)')),
   it(13, 'Sounding confident', 'Individual · 4 min · Audio 12.3', 4, A('EX a · 1 b  2 b  3 a  4 b')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 12.3', 3, "<p>Students say the sentences in an unsure voice and then a confident voice. The partner gives feedback.</p>"),
   it(15, 'STAR answers', 'Pairs · 8 min', 8, "<p>Students prepare a STAR answer to one interview question and tell it in one minute.</p>")]},
 '136': {'title': 'Connected · Episode 12: One year later', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> After his presentation, Leo became Head of Asia and stayed in Seoul. Hana joined Verdeo as Head of People. Now it is one year later …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Students predict what has changed for each character.</p>"),
   it(17, 'One year later', 'Individual · 4 min · Audio 12.4', 4, A('EX ✓ · True: 2, 3, 5 · Not true: 1 (she is very happy), 4 (she accepts)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 12.4', 5, A('EX T · 1 F – since January  2 T  3 T  4 F – because of Ji-woo')),
   it(19, 'What they say', 'Individual · 4 min', 4, A("EX stop · 1 interviewing  2 months  3 down  4 wouldn't  5 found")),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Students say which character has changed most and why. Finish the story: <i>Where will they be in five years?</i></p>")]},
 '137': {'title': 'Writing · A cover letter', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Do employers read cover letters? What makes them stop reading?</i></p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('EX blue c (reason for writing) · 1 amber d (strengths and fit)  2 teal b (experience)  3 purple a (closing)')),
   it(22, 'Present Perfect Continuous', 'Pairs · 4 min', 4, A('<i>I have been working as Marketing Assistant · I have been managing our convenience store campaigns</i> – activities that started in the past and continue now.')),
   it(23, 'Write a cover letter', 'Individual · 15 min', 15, "<p>Students answer the job advert in 150–180 words.</p>" + X('MODEL ANSWER', "Dear Ms Tanaka, I am writing to apply for the position of Events Coordinator advertised on your website. For the past three years, I have been working as an assistant at a conference centre in Porto, where I have been organising events for up to 400 guests. Last year I managed a three-day trade fair on my own, and the client booked us again for this year. I am particularly good at solving problems under pressure, and I enjoy working with international teams in English and Spanish. I believe I would bring energy, organisation and a calm head to your team. I would welcome the opportunity to discuss my application at an interview. Thank you for your time. Yours sincerely, Inês Costa"))]},
 '138': {'title': 'Real-world task · The job interview', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Pairs: interviewer and candidate. Hand out the interview cards (Photocopiable 23).</p>"),
   it(24, 'Prepare', 'Individual · 10 min', 10, "<p>Candidates prepare STAR answers; interviewers prepare five questions and one difficult follow-up.</p>"),
   it(25, 'Interview', 'Pairs · 10 min', 10, "<p>Interviews last five minutes. Then students change roles.</p>" + X('MIXED ABILITY', 'Weaker students can use a STAR planning grid; stronger students get a surprise question.')),
   it(26, 'Feedback', 'Pairs · 5 min', 5, "<p>Interviewers give feedback: one strength and one thing to improve – the way Leo did.</p>")]},
 '139': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students give their partner feedback on the whole course: one strength, one thing to keep working on.</p><p><b>Self-assessment.</b> Students complete the table honestly. Celebrate the end of the book!</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 23</b> (interview cards) to repeat the task and <b>Photocopiable 24</b> (Third conditional match-up) for grammar practice. The Unit 12 test follows the photocopiables. Review 4 follows on pp. 140–143.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 23 · Real-world task (SB p. 138)', 'Interview cards', 'Cut out the cards. Each pair takes one job.',
   [('Job · Events Coordinator', 'International conference company. Organise events for 300+ guests. English + one other language.', 'I have been … for … · I am particularly good at …'),
    ('Job · Customer Success Manager', 'Software company. Look after 40 clients. Travel 30%.', 'In my last job, … · The result was …'),
    ('Job · Team Leader, Sales', 'Food company. Lead 8 people. Targets every quarter.', 'My leadership style is … · I give feedback …'),
    ('Interviewer questions', "Tell me about yourself. · Why this job? · A difficult situation (STAR)? · Strengths and weaknesses? · Five years from now?", 'Could you give me an example?')]),
 'b': ('Photocopiable 24 · Grammar (after SB p. 133)', 'Third conditional match-up', 'Cut up the cards. Students match the two halves.',
   [("If I hadn't moved to Seoul,", "I wouldn't have learned Korean."), ("If she had taken the job last year,", 'she would have moved to Tokyo.'), ("If I'd been more organised,", "I wouldn't have missed the deadline."),
    ("If we hadn't signed the GoMart deal,", "we wouldn't have hired 22 people."), ("If he hadn't loved his job,", 'he would have left years ago.'), ("If I hadn't studied English,", "I wouldn't have joined this class."),
    ("If you'd asked for help,", "you wouldn't have been so tired."), ("If I'd spoken Japanese,", "I would have applied for the job."), ("If they hadn't met in Busan,", "Ji-woo wouldn't have joined Verdeo."),
    ("If I'd been braver,", 'I would have asked for a promotion.')]),
}

TEST = {
 'title': 'Leadership & Career Development',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['A good manager knows how to ___ work to the team.', 'What ___ you at work?', 'Thank you for the ___ feedback.', 'She got a ___ after two years.',
    'Would you be willing to ___ to Tokyo?', 'My first boss was also my ___.', 'Good work-life ___ is important to me.', "I'm ready to take ___ a new challenge."],
   'delegate · motivates · constructive · promotion · relocate · mentor · balance · on'),
 'B': ('Grammar', 'Choose the correct form.', 10,
   ["I've (been working / working) here since May.", 'How long (have you been / are you) learning English?', "She's tired – she's (been running / run).", "I've (sent / been sending) four emails today.",
    "If I hadn't moved, I (wouldn't have / won't have) met her.", 'If he (had studied / studied) harder, he would have passed the exam.', "If I'd seen the advert, I (would have / will have) applied.",
    "We've (been waiting / waited) for an hour.", "If she hadn't missed the flight, she (would have / will have) arrived on time.", "They've (been building / built) the team since January."],
   "been working · have you been · been running · sent · wouldn't have · had studied · would have · been waiting · would have · been building"),
 'C': ('Functional language', 'Complete the feedback and interview phrases.', 6,
   ["I'd like to give you some ___ on the project.", 'One thing you could ___ is your timing.', 'Could you give me an ___?', 'My greatest ___ is solving problems.', 'Where do you see yourself in five ___?', "I'm very ___ in this position."],
   'feedback · improve · example · strength · years · interested'),
 'D': ('Reading', 'Read SB p. 134 again. True (T) or false (F)?', 6,
   ['Today, research says leaders are born, not made.', 'The best leaders are often good listeners.', 'Psychological safety means people are not afraid to make mistakes.',
    'Good leaders give feedback once a year.', 'Leadership styles are the same in every culture.', 'International leaders keep asking their teams what they need.'],
   '1 F  2 T  3 T  4 F – regularly  5 F  6 T'),
 'E': ('Writing', 'Write a cover letter (150–180 words) for a job you would like.', 10),
 'writing_crit': [('Content', 'Reason, experience, strengths, closing', 3), ('Language', 'Present Perfect (Continuous); formal style', 3), ('Vocabulary', 'Career vocabulary', 2), ('Organisation', 'Four clear parts', 2)],
 'model': "Dear Mr Hall, I am writing to apply for the position of Team Leader in your Sales department. For the past four years, I have been working as a sales consultant for a food company in Lyon, and for the last year I have been leading a team of five people. Last spring, our team increased sales by 18%, the best result in the company. I am particularly good at motivating people and giving clear, constructive feedback. I speak French and English fluently, and I would be happy to relocate. I believe I would bring energy and experience to your team. I would welcome the opportunity to discuss my application at an interview. Yours sincerely, Claire Martin",
}

# Review 4 follows this unit: its track, interactive exercises and Teacher's notes belong here (like Review 1 in Unit 3).
import reviews as _rv
TRACKS.append(_rv.R4["track"])
EX.update(_rv.app_ex(_rv.R4))
PAGES.update(_rv.tb_pages(_rv.R4))
