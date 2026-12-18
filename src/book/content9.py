"""Unit 9 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

def E(d, eg):
    d['eg'] = eg
    return d

TRACKS = [
 {'id': '9.1', 'title': 'What customers said', 'src': '', 'script':
  "JI-WOO: We asked fifty customers in the test stores about the bars. Here are some of the comments.\n"
  "CUSTOMER 1: I bought one because I saw it on Minji's channel. It's really tasty.\n"
  "CUSTOMER 2: The yuzu one is my favourite. But the box is hard to open.\n"
  "CUSTOMER 3: It's a bit expensive. I'll buy it again if there's a discount.\n"
  "CUSTOMER 4: I didn't know it was Brazilian! I thought it was a Korean brand.\n"
  "CUSTOMER 5: Do you sell it in convenience stores? I'd buy one every day on my way to work."},
 {'id': '9.2', 'title': 'Reporting results', 'src': '', 'script':
  "MARINA: So, Leo, how did the influencer test go?\n"
  "LEO: Better than we expected. Three videos were posted in four weeks. They were watched 1.8 million times, and the engagement rate was 9.4%.\n"
  "MARINA: And sales?\n"
  "LEO: Sales in the twenty test stores went up by 65% in the first month. Ji-woo spoke to fifty customers, and almost two thirds said they had seen the bars on Minji's channel.\n"
  "MARINA: Any negative comments?\n"
  "LEO: A few people said the box was hard to open, and some told us it was a bit expensive. One customer said she couldn't find the bars in convenience stores.\n"
  "MARINA: Convenience stores. Interesting. And the return on investment?\n"
  "LEO: Nearly five to one. We spent 12,500 dollars and sold about 60,000 dollars' worth of bars."},
 {'id': '9.3', 'title': 'Numbers and percentages', 'src': '', 'script':
  "1 1.8 million – one point eight million\n2 9.4% – nine point four percent\n3 65% – sixty-five percent\n4 12,500 – twelve thousand five hundred\n5 two thirds\n6 5:1 – five to one"},
 {'id': '9.4', 'title': 'Connected · Ep. 9: Going viral', 'src': '', 'script':
  "JI-WOO: Leo! Leo, look at this!\n"
  "LEO: What is it?\n"
  "JI-WOO: Minji's last video. It was posted on Friday night – she's eating a yuzu bar on the subway and laughing. It's been watched three million times. Three million!\n"
  "LEO: In two days? That's amazing.\n"
  "JI-WOO: And look at the comments. Hundreds of people said they wanted to buy the bars. And Yuna called this morning. She said the bars had sold out in eleven stores.\n"
  "LEO: Sold out? So we need more stock – fast. … Wait, my phone.\n[Leo answers his phone]\nLEO: Hello, Leo Martins.\n"
  "MS HAN: Mr Martins, this is Han Seo-yeon from GoMart. I'm the director for new products.\n"
  "LEO: Ms Han, good morning.\n"
  "MS HAN: My daughter showed me a video yesterday. A woman eating a snack bar on the subway. My team told me it was your product.\n"
  "LEO: That's right. It was made in Brazil, but the flavours were created here in Seoul, with Korean customers.\n"
  "MS HAN: GoMart has four thousand convenience stores. Can you come and tell me your story on Wednesday? Ten minutes.\n"
  "LEO: We'd be delighted. Thank you.\n[Leo ends the call]\n"
  "JI-WOO: GoMart? Four thousand stores?\n"
  "LEO: She said she wanted to hear our story. Not the product – the story. Ji-woo, what do customers say when they try the bars?\n"
  "JI-WOO: They say it tastes like home – but healthier.\n"
  "LEO: Then that's how we start."},
]

EX = {
 'u9a1b': E(gap('1b · The campaign dashboard', [('1. The videos were watched ___ million times.', ['1.8', '1,8']), ('2. Sales went up by ___%.', ['65']), ('3. The budget was $___.', ['12,500', '12500', '12.500'])], note='Use the dashboard on page 96.'), 'How long did the campaign run? → <b>Four weeks.</b>'),
 'u9L2a': E(gap('2a · What customers said', [("1. Customer 2's favourite flavour is ___.", ['yuzu']), ('2. Customer 2 says the box is hard to ___.', ['open']), ('3. Customer 3 says the bars are a bit ___.', ['expensive']),
   ("4. Customer 4 didn't know the bars were ___.", ['brazilian', 'from brazil', 'made in brazil']), ('5. Customer 5 wants to buy the bars in ___ stores.', ['convenience'])],
   note='Listen to five customers and complete the notes.', audio='9.1'), 'Customer 1 saw the bars on <b>Minji\'s</b> channel.'),
 'u9a3': E(gap('3 · Marketing and sales', [('1. brand awareness → ___', ['e']), ('2. reach → ___', ['c']), ('3. engagement → ___', ['g']), ('4. conversion rate → ___', ['f']),
   ('5. word of mouth → ___', ['h']), ('6. lead → ___', ['d']), ('7. return on investment → ___', ['a'])],
   note='a what you earn compared with what you spend · b the people you want to sell to · c how many people see an ad or a post · d a person or company that might buy · e how many people know a brand · f the percentage of people who buy · g likes, comments and shares · h people telling friends about a product'),
   'target market → <b>b</b> (the people you want to sell to)'),
 'u9a4': E(gap("4 · Ji-woo's post", [('Our ___ market: young office workers in Seoul.', ['target']), ('We\'re giving out 5,000 free ___ in the subway.', ['samples']),
   ('We want to build brand ___ fast.', ['awareness']), ('Please share this post – ___ of mouth is everything!', ['word']), ('Last month\'s posts had great ___: 9% likes and comments.', ['engagement'])]),
   'Our summer ___ starts today! → <b>campaign</b>'),
 'u9a6': E(quiz('6 · The passive and reported speech', [
   ('We use the passive when the ___ is more important.', ['person', 'action'], 1),
   ('In reported speech, "will" usually becomes ___.', ['would', 'was'], 0),
   ('"I saw the video." → He said he ___ the video.', ['saw', 'had seen'], 1),
   ('After "tell", we need ___.', ['no person', 'a person'], 1),
   ('We use ___ without a person after it.', ['said', 'told'], 0)],
   note='Look at the table on page 99.'), 'We make the past passive with ___ + past participle. → <b>was or were</b>'),
 'u9a7': E(quiz('7 · Choose the correct form', [
   ('The bars ___ in Brazil.', ['made', 'were made'], 1),
   ('She ___ me that she loved the yuzu bar.', ['told', 'said'], 0),
   ('He said he ___ the video the day before.', ['has seen', 'had seen'], 1),
   ('They told us they ___ order more.', ['will', 'would'], 1),
   ('One customer ___ the box was hard to open.', ['said', 'told'], 0),
   ('The results ___ to the board last week.', ['were presented', 'are presented'], 0)]), 'The campaign ___ by our Seoul team in March. → <b>was launched</b>'),
 'u9a9': E(gap('9 · The small campaign that went big', [('The lesson → paragraph ___', ['d']), ('The idea → paragraph ___', ['a']), ('The secret → paragraph ___', ['c'])],
   note='Write the letter of the paragraph (A–D).'), 'The results → paragraph <b>B</b>'),
 'u9a10': E(quiz('10 · The small campaign that went big', [
   ('In paragraph B, what did the journalist ask?', ['for a free sample', 'if she could visit the farm', 'for an interview in Berlin'], 1),
   ('In paragraph C, what did customers say they loved?', ['the story', 'the price', 'the packaging'], 0),
   ('In paragraph A, what was in each box?', ['a discount code', 'a free cup', 'a handwritten card from the farmer'], 2),
   ('In paragraph B, how many office managers ordered tea in the first month?', ['200', '40', '12'], 1)]),
   'In paragraph A, why didn\'t the company buy ads? → <b>It had a tiny marketing budget.</b>'),
 'u9a11': E(gap('11 · Words from the text', [('a person who writes for newspapers (B) → ___', ['journalist']), ('written by hand (A) → ___', ['handwritten']), ('was better than (B) → ___', ['exceeded'])]),
   'very small (A) → <b>tiny</b>'),
 'u9a12': E(gap('12 · Reporting results', [('They were ___ 1.8 million times.', ['watched']), ('Sales went ___ by 65%.', ['up']), ('Almost two thirds of customers ___ they had seen the bars on Minji\'s channel.', ['said']),
   ('Some ___ us it was a bit expensive.', ['told']), ('One customer said she ___ find the bars in convenience stores.', ["couldn't", 'couldn’t', 'couldnt', 'could not'])],
   note="up · couldn't · told · said · watched", audio='9.2'), 'Three videos ___ posted in four weeks. → <b>were</b>'),
 'u9L13': E(quiz('13 · Numbers and percentages', [
   ('Which number do you hear? (1)', ['9.14%', '9.4%'], 1), ('Which number do you hear? (2)', ['65%', '56%'], 0), ('Which number do you hear? (3)', ['12,500', '12,050'], 0),
   ('Which number do you hear? (4)', ['3/2', '2/3'], 1), ('Which number do you hear? (5)', ['1:5', '5:1'], 1)],
   note='Listen and choose the number you hear.', audio='9.3'), '<b>1.8 million</b> (not 1.08 million)'),
 'u9a16': E(gap('21 · A campaign report', [('teal → ___', ['c']), ('amber → ___', ['a']), ('purple → ___', ['e']), ('grey → ___', ['b'])],
   note='a results · b recommendations · c what we did · d aim · e customer feedback'), 'blue → <b>d</b> (aim)'),
 'u9a20': E(quiz('17 · Going viral', [
   ('Ms Han saw the video herself on TV.', YN, 1), ('GoMart has 4,000 stores.', YN, 0), ('Leo will meet Ms Han on Wednesday.', YN, 0),
   ('It was watched three million times in a week.', YN, 1), ('The bars sold out in eleven stores.', YN, 0)], audio='9.4'), "Minji's video was posted on Friday. → <b>Yes</b>"),
 'u9a21': E(quiz('18 · True or false?', [('Customers say the bars taste like home.', TF, 0), ('Ms Han asked for a long presentation.', TF, 1), ('Leo knows Ms Han already.', TF, 1),
   ('Ms Han is the director for new products.', TF, 0)], audio='9.4'), 'In the video, Minji is eating a bar on the subway. → <b>True</b>'),
 'u9a22': E(gap('19 · What they say', [('Hundreds of people said they ___ to buy the bars.', ['wanted']), ('She said the bars ___ sold out in eleven stores.', ['had']), ('My team ___ me it was your product.', ['told']),
   ('The flavours were ___ here in Seoul.', ['created', 'developed', 'made', 'designed']), ('She said she wanted to ___ our story.', ['hear'])]), 'It ___ posted on Friday night. → <b>was</b>'),
 'u9can': cando('In a nutshell · Unit 9', ['describe a marketing campaign and its aims.', 'talk about results with numbers and percentages.', 'use the past passive to describe what was done.',
   'report what customers and colleagues said.', 'tell a story to make a sales pitch.', 'write a short campaign report.']),
}

OVERVIEW = {
 'lead': 'Students learn to describe a marketing campaign, talk about results with numbers and percentages, use the past passive, report what customers said and tell a story in a sales pitch.',
 'glance': [('Topic', 'Marketing campaigns, social media and sales pitches'),
   ('Vocabulary', 'Marketing and sales · social media: target market, brand awareness, reach, engagement, conversion rate, word of mouth …'),
   ('Grammar', 'The past passive (was / were + past participle) · reported speech (say / tell + statements)'),
   ('Functional language', 'Describing results; giving a short sales pitch'), ('Pronunciation', 'Numbers and percentages'),
   ('Reading', 'The small campaign that went big'),
   ('Listening', '9.1 What customers said · 9.2 Reporting results · 9.3 Numbers and percentages · 9.4 Connected, Episode 9 · R3 Review 3'),
   ('Writing', 'A short campaign report (about 150 words)'), ('Real-world task', 'The 60-second pitch'),
   ('CEFR (B1+)', 'Can report simple results and pass on what other people said; can give a short, prepared presentation of a product.')],
 'plan': [('Lesson 1', 'Opener (pp. 96–97) · Vocabulary (p. 98) · Grammar (p. 99)'), ('Lesson 2', 'Reading (p. 100) · Functional language and pronunciation (p. 101) · Connected, Episode 9: activities 16–17 (p. 102)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 103) · Real-world task (p. 104) · In a nutshell (p. 105)')],
 'short': 'Set the reading (p. 100) and the campaign report (activity 23) as homework. In the task, give students one product to pitch.',
 'before': ['Find a short, famous advert from your students\' country to discuss.', 'Print Photocopiable 17 (pitch cards) for the real-world task.', 'Prepare a few real figures from a company or your school for number practice.'],
 'warmer': ('Warmer · The advert I remember', '<p>Students describe an advert they still remember – from TV, social media or the street. Why do they remember it? Was it the story, the music, a person, a joke? Collect ideas: most good adverts tell a story.</p>'),
}

PAGES = {
 '96': {'title': 'Opener · Spread the word', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: an influencer, filming, a phone, followers, a post. Ask: <i>Do you follow any influencers? Have you ever bought something because of a post?</i></p>"),
   it('1b', 'Read the dashboard', 'Individual · 3 min', 3, A('EX four weeks · 1 1.8  2 65  3 12,500') + X('FOCUS', 'Pre-teach <i>reach</i> and <i>engagement</i> (p. 98). Practise saying the numbers aloud – it prepares activity 13.')),
   it('1c', 'Your opinion', 'Pairs · 4 min', 4, "<p>Students say which is better: ads, influencers or word of mouth. Keep their ideas for the reading.</p>")]},
 '97': {'title': 'Opener · What did customers say?', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 9.1', 6, A('EX Minji\'s · 1 yuzu  2 open  3 expensive  4 Brazilian  5 convenience')),
   it('2b', 'What should Verdeo do?', 'Pairs · 4 min', 4, "<p>Pairs choose the two most useful comments and suggest actions. Keep the ideas for the campaign report on p. 103.</p>")]},
 '98': {'title': 'Vocabulary · Marketing and sales', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Go through the table. Ask: <i>Which words are about social media? Which are about money?</i> Check the stress: <i>enGAGEment, conVERsion, AWAREness</i>.</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('EX target market b · 1 e  2 c  3 g  4 f  5 h  6 d  7 a')),
   it(4, "Ji-woo's post", 'Individual · 5 min', 5, A('EX campaign · 1 target  2 samples  3 awareness  4 word  5 engagement')),
   it(5, 'A campaign you liked', 'Pairs · 5 min', 5, "<p>Students describe a campaign using five words from the table.</p>"),
   bx('bc', 'Business culture · Advertising across cultures', "<p>Humour, family, success, tradition – what works in one country can fail in another. Some famous brands changed their names or slogans because of translation problems. Ask: <i>What kind of advert would NOT work in your country? And why?</i></p>")]},
 '99': {'title': 'Grammar · It was posted … She said …', 'items': [
   it(6, 'The passive and reported speech', 'Individual → pairs · 6 min', 6, A('EX was or were · 1 action  2 would  3 had seen  4 a person  5 said') + X('CONCEPT CHECK', '<i>The bars were made in Brazil.</i> Who made them? (We don\'t say – the bars are more important.) <i>She told me …</i> – what comes after <i>told</i>? (a person)')),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A('EX was launched · 1 were made  2 told  3 had seen  4 would  5 said  6 were presented') + X('WATCH OUT', 'No person after <i>say</i>: <i>She said (that) …</i>, not <i>She said me …</i>. Always a person after <i>tell</i>: <i>She told me (that) …</i>')),
   it(8, 'Report it', 'Pairs · 5 min', 5, "<p>Students report the four quotes on the page. Model: <i>One customer said it was really tasty.</i> Key: 1 One customer said the box was hard to open. 2 One customer said she would buy it again if there was a discount. 3 One customer said he/she hadn't known it was Brazilian.</p>"),
   bx('ul', 'Say or tell?', "<p><b>say</b> (something): <i>She said (that) …</i> · <b>tell</b> + person: <i>She told <u>me</u> (that) …</i> </p><p>This unit only practises reported <b>statements</b> with <i>say</i> and <i>tell</i>. Students will meet reported questions in the reading on p. 100 (<i>asked if she could visit</i>); explain them if students ask, but do not test them.</p>")]},
 '100': {'title': 'Reading · The small campaign that went big', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Can a small company with no money compete with big brands? How?</i></p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('EX The results B · 1 The lesson D  2 The idea A  3 The secret C')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('EX It had a tiny marketing budget. · 1 if she could visit the farm  2 the story  3 a handwritten card from the farmer  4 40')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX tiny · 1 journalist  2 handwritten  3 exceeded') + X('GRAMMAR LINK', 'Students find two past passives (<i>were seen</i>, <i>was asked</i>) and three examples of reported speech in the text.'))]},
 '101': {'title': 'Functional language · The figures show that …', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask: <i>Which phrases describe results? Which start a pitch?</i></p>"),
   it(12, 'Reporting results', 'Individual → pairs · 6 min · Audio 9.2', 6, A("EX were · 1 watched  2 up  3 said  4 told  5 couldn't")),
   it(13, 'Numbers and percentages', 'Individual · 4 min · Audio 9.3', 4, A('EX 1.8 million · 1 9.4%  2 65%  3 12,500  4 2/3  5 5:1') + X('WATCH OUT', 'No <i>-s</i>: <i>two million</i>, <i>five thousand</i>, <i>percent</i>. Decimals with <i>point</i>, not <i>comma</i>.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 9.3', 3, "<p>Student A writes six numbers; Student B says them. Then swap.</p>"),
   it(15, 'Report results', 'Pairs · 8 min', 8, "<p>Students use the data card to report a campaign in one minute, with the passive, two numbers and one customer comment.</p>")]},
 '102': {'title': 'Connected · Episode 9: Going viral', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Mr Park put the bars in twenty Hanbit stores for three months. Verdeo paid the influencer Minji to post three videos …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: they are excited, looking at a phone – maybe good news about the video.</p>"),
   it(17, 'Going viral', 'Individual · 4 min · Audio 9.4', 4, A('EX ✓ · Yes: 2, 3, 5 · No: 1 (her daughter showed her), 4 (in two days)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 9.4', 5, A('EX T · 1 T  2 F – ten minutes  3 F  4 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX was · 1 wanted  2 had  3 told  4 created  5 hear')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: people remember stories, not facts; a story shows who you are. Students suggest the first sentence of Leo's pitch.</p>")]},
 '103': {'title': 'Writing · A campaign report', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Who reads reports? What do busy managers want to see first?</i> (results and recommendations)</p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('EX blue d · teal c · amber a · purple e · grey b')),
   it(22, 'Report language', 'Pairs · 4 min', 4, A('EX were posted (model) · were given out · were watched')),
   it(23, 'Write a report', 'Individual · 15 min', 15, "<p>Students write about 150 words from the notes. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (5 parts) · Language (passive, reported speech, numbers) · Organisation (headings) · Style (short, factual). Mark out of 5 each.') + X('MODEL ANSWER', "Aim: to make the new cold brew coffee known to students in Lisbon. What we did: 3,000 free samples were given out at two universities in May, and a short video was posted on social media. Results: the video was watched 240,000 times, and sales in the 30 test cafés rose by 38%. Feedback: many students said they loved the taste, but some told us the can was too big. One café owner said he wanted two deliveries a week. Recommendations: we recommend a smaller can and a second campaign in September, when the new students arrive."))]},
 '104': {'title': 'Real-world task · The 60-second pitch', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario. Students work alone or in pairs. Hand out the pitch cards (Photocopiable 17).</p>"),
   it(24, 'Prepare', 'Individual · 10 min', 10, "<p>Students prepare a hook, a short customer story, two figures and a clear next step.</p>"),
   it(25, 'Pitch', 'Groups · 10 min', 10, "<p>In groups of four, each student pitches in 60 seconds. The others are the buyers and must say yes or no.</p>" + X('MIXED ABILITY', 'Weaker students can read from cue cards; stronger students take one question after the pitch.')),
   it(26, 'Feedback', 'Groups · 5 min', 5, "<p>Groups give stars and choose the best pitch for the class.</p>")]},
 '105': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students report three things their partner said in the lesson today.</p><p><b>Self-assessment.</b> Students complete the table honestly. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 17</b> (pitch cards) to repeat the task and <b>Photocopiable 18</b> (Reported speech match-up) for grammar practice. The Unit 9 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 17 · Real-world task (SB p. 104)', 'Pitch cards', 'Cut out the cards. Each student pitches one product in 60 seconds.',
   [('FreshDesk plants', 'Office plants delivered and looked after every month. 120 companies, 98% stay after year 1.', 'Imagine if … · One customer told us …'),
    ('LinguaLunch', 'Language lessons in the lunch break, online, 30 minutes. 4,000 users, +40% in 6 months.', 'The figures show that … · Last year, …'),
    ('ReCup', 'Reusable coffee cups for offices. 1.2 million paper cups saved in 2025.', 'Our story started when …'),
    ('Buyer card', 'Listen. Ask one question. Say yes or no – and why.', "What I liked was … · I'm not sure about …")]),
 'b': ('Photocopiable 18 · Grammar (after SB p. 99)', 'Reported speech match-up', 'Cut up the cards. Students match the direct speech with the reported version.',
   [('"It\'s too expensive."', 'She said it was too expensive.'), ('"We\'ll order more."', 'They said they would order more.'), ('"I\'ve tried it."', 'He said he had tried it.'),
    ('"We sell online."', 'She told us they sold online.'), ('"It\'s made in Brazil."', 'He said it was made in Brazil.'), ('"I\'ll send you the figures."', 'She told me she would send me the figures.'),
    ('"I saw the video."', 'He said he had seen the video.'), ('"We\'re launching in May."', 'They said they were launching in May.'),
    ('"I can\'t open the box."', 'She said she couldn\'t open the box.'), ('"We love the story."', 'They told us they loved the story.')]),
}

TEST = {
 'title': 'Marketing & Sales',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Our target ___ is young professionals.', 'The ads increased brand ___.', 'The video had a ___ of two million people.', 'Engagement means likes, comments and ___.',
    'Most customers came by word of ___.', 'The fair gave us 60 new ___.', 'We gave out 5,000 free ___.', 'The return on ___ was five to one.'],
   'market · awareness · reach · shares · mouth · leads · samples · investment'),
 'B': ('Grammar', 'Choose the correct form.', 10,
   ['The campaign (was launched / launched) in May.', 'The bars (were sold / sold) out in two days.', 'She (said / told) me it was great.', 'He (said / told) that he loved it.',
    'They told us they (sold / sell) the bars online.', 'She said she (had seen / has seen) it before.', 'The video (was watched / watched) a million times.', 'He told (me / to me) that he would call.',
    "She said she (couldn't / can't) open the box.", 'They said they (would / will) order more.'],
   "was launched · were sold · told · said · sold · had seen · was watched · me · couldn't · would"),
 'C': ('Functional language', 'Complete the expressions.', 6,
   ['The ___ show that sales doubled.', 'Sales went ___ by 20%.', 'Customers ___ us that the box was too big.', '___ if every office had …', 'Let me tell you a ___.', "Our results ___ our expectations."],
   'figures · up · told · Imagine · story · exceeded'),
 'D': ('Reading', 'Read SB p. 100 again. True (T) or false (F)?', 6,
   ['The tea company had a big budget.', 'Samples were sent to 200 office managers.', 'Each box had a printed card.',
    'A journalist wanted to visit the farm.', 'Customers said they loved the story.', 'The ROI was more than twelve to one.'],
   '1 F – tiny  2 T  3 F – handwritten  4 T  5 T  6 T'),
 'E': ('Writing', 'Write a short campaign report (about 150 words): aim, what was done, results, what customers said, recommendations.', 10),
 'writing_crit': [('Content', 'All five parts', 3), ('Language', 'Passive, reported speech, numbers', 3), ('Vocabulary', 'Marketing vocabulary', 2), ('Organisation', 'Clear headings; about 150 words', 2)],
 'model': "Aim: to increase brand awareness of our new juice among young families. What we did: 10,000 samples were given out in 20 supermarkets in April, and two short videos were posted by a family influencer. Results: the videos were watched 800,000 times and sales rose by 27% in the test stores. Feedback: many parents said their children loved the taste, but some told us the bottle was difficult to open. One shop manager said she wanted a family pack. Recommendations: we recommend a new cap, a family pack and a second campaign before the summer holidays.",
}

# Review 3 follows this unit: its track, interactive exercises and Teacher's notes belong here (like Review 1 in Unit 3).
import reviews as _rv
TRACKS.append(_rv.R3["track"])
EX.update(_rv.app_ex(_rv.R3))
PAGES.update(_rv.tb_pages(_rv.R3))
