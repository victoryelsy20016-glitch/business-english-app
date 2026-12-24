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
  "LEO: Better than we expected. Three videos were posted in four weeks. They were watched 1.8 million times.\n"
  "MARINA: And sales?\n"
  "LEO: Sales went up by 65%. Almost two thirds of customers said they had seen the bars on Minji's channel.\n"
  "MARINA: Any negative comments?\n"
  "LEO: Some told us it was a bit expensive, and one customer said she couldn't find the bars in convenience stores."},
 {'id': '9.3', 'title': 'Numbers and percentages', 'src': '', 'script':
  
  "EX 1.8 million – one point eight million\n"
  "1 9.4% – nine point four per cent\n"
  "2 65% – sixty-five per cent\n"
  "3 12,500 – twelve thousand five hundred\n"
  "4 two thirds\n"
  "5 5:1 – five to one"},
 {'id': '9.4', 'title': 'Connected · Ep. 9: Going viral', 'src': '', 'script':
  
  "JI-WOO: Leo! Leo, look at this!\n"
  "LEO: What is it?\n"
  "JI-WOO: Minji's latest video. It was posted on Friday night – she's eating a yuzu bar on the subway and laughing. It's been watched eight hundred thousand times. Eight hundred thousand!\n"
  "LEO: In two days? That's amazing.\n"
  "JI-WOO: And look at the comments. Hundreds of people said they wanted to buy the bars. And Yuna called this morning. She said the bars had sold out in eleven stores.\n"
  "LEO: Sold out? So we need more stock – fast. … Wait, my phone.\n"
  "[Leo answers his phone]\n"
  "LEO: Hello, Leo Martins.\n"
  "MS HAN: Mr Martins, this is Seo-yeon Han from GoMart. I'm the director of new products.\n"
  "LEO: Ms Han, good morning.\n"
  "MS HAN: My daughter showed me a video yesterday. A woman eating a snack bar on the subway. My team told me it was your product.\n"
  "LEO: That's right. It was made in Brazil, but the flavours were created here in Seoul, together with Korean customers.\n"
  "MS HAN: GoMart has four thousand convenience stores. Can you come and tell me your story on Wednesday? Ten minutes.\n"
  "LEO: We'd be delighted. Thank you.\n"
  "[Leo ends the call]\n"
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
 'u9a3': E(gap('3 · Word families', [('1. market · ___ · marketer', ['marketing']), ('2. ___ · sale · seller', ['sell']), ('3. influence · influence · ___', ['influencer']),
   ('4. consume · ___ · consumer', ['consumption']), ('5. invest · investment · ___', ['investor'])],
   note='Verb · noun (thing) · noun (person). Complete the word families.'), 'advertise · advertisement · <b>advertiser</b>'),
 'u9a4': E(gap("4 · Ji-woo's post", [('Our t___ market: young office workers in Seoul.', ['target']), ("We're giving out 5,000 free s___ at subway stations.", ['samples']),
   ('… to build brand a___ fast.', ['awareness']), ('Please share this post – w___ of mouth is everything!', ['word']), ("Last month's posts had great e___: 9% likes, comments and shares.", ['engagement'])],
   note='The first letter of each word is given. Write the whole word.'), 'Our summer c___ starts today! → <b>campaign</b>'),
 'u9a6': E(quiz('6 · The passive and reported speech', [
   ('We use the passive when the ___ is more important.', ['person', 'action'], 1),
   ('In reported speech, "will" usually becomes ___.', ['would', 'was'], 0),
   ('"I saw the video." → He said he ___ the video.', ['saw', 'had seen'], 1),
   ('After "tell", we need ___.', ['no person', 'a person'], 1),
   ('We use ___ without a person after it.', ['said', 'told'], 0)],
   note='Look at the table on page 99.'), 'We make the past passive with ___ + past participle. → <b>was or were</b>'),
 'u9a7': E(gap('7 · Rewrite the sentences', [('"I love the yuzu bar," she said. → She said she ___ the yuzu bar.', ['loved']),
   ('The team gave out 5,000 samples. → 5,000 samples ___.', ['were given out', 'were given']), ('"I can\'t find the bars," he told me. → He told me he ___ the bars.', ["couldn't find", 'could not find']),
   ('Leo sent the report to Marina. → The report ___ to Marina.', ['was sent']), ('"I saw it on her channel," he said. → He said he ___ it on her channel.', ['had seen', 'saw']),
   ('A journalist saw the post. → The post ___ by a journalist.', ['was seen'])], note='Use the past passive or reported speech.'),
   'Minji posted three videos. → Three videos <b>were posted</b>.'),
 'u9a9': E(gap('9 · The summary', [('It sent free ___ to office managers in Europe.', ['samples']), ('… each with a card from the ___.', ['farmer']),
   ('Many managers posted ___ of the cards online.', ['photos']), ('Customers said they loved the ___.', ['story']), ('The campaign showed that ___ is not everything.', ['reach'])],
   note='Complete the summary with one word from the text on page 100.'), 'A small tea company from Kenya had a tiny marketing <b>budget</b>.'),
 'u9a10': E(gap('10 · The small campaign that went big', [('In paragraph C, who explained why the campaign worked? ___', ['the marketing director', 'marketing director', 'the director']),
   ('In paragraph B, what did the journalist ask? ___', ['if she could visit the farm', 'to visit the farm', 'could she visit the farm', 'if she could visit']),
   ('In paragraph D, what can money often not buy? ___', ['word of mouth']), ('In paragraph B, how many managers ordered tea in the first month? ___', ['forty', '40'])],
   note='Write no more than five words.'), 'In paragraph A, where were the office managers? → <b>In Berlin and Amsterdam.</b>'),
 'u9a11': E(gap('11 · Words from the text', [('a person who writes for newspapers (B) → ___', ['journalist']), ('written by hand (A) → ___', ['handwritten']), ('was better than (B) → ___', ['exceeded'])]),
   'very small (A) → <b>tiny</b>'),
 'u9a12': E(gap('12 · Reporting results', [("LEO: Some told us it was a bit expensive, and one customer said she couldn't find the bars … → ___", ['6']),
   ('MARINA: So, Leo, how did the influencer test go? → ___', ['1']), ("LEO: Sales went up by 65%. Almost two thirds of customers said they had seen the bars … → ___", ['4']),
   ('MARINA: Any negative comments? → ___', ['5']), ('LEO: Better than we expected. Three videos were posted in four weeks. … → ___', ['2'])],
   note='Number the lines of the conversation in the correct order (1 = first, 6 = last). Then listen and check.', audio='9.2'), 'MARINA: And sales? → <b>3</b>'),
 'u9L13': E(gap('13 · Numbers and percentages', [('1. ___', ['9.4%', '9.4 %', '9.4 percent', '9.4 per cent', 'nine point four percent']), ('2. ___', ['65%', '65 %', '65 percent', '65 per cent', 'sixty-five percent']),
   ('3. ___', ['12,500', '12500', '12 500', '12.500', 'twelve thousand five hundred']), ('4. ___', ['2/3', 'two thirds', 'two-thirds']), ('5. ___', ['5:1', '5 to 1', 'five to one'])],
   note='Listen and write the numbers you hear.', audio='9.3'), '<b>1.8 million</b>'),
 'u9a16': E(quiz("21 · Ji-woo's draft", [
   ('"We gave out 5,000 bars at three stations."', ['5,000 bars were given out at three stations.', '5,000 bars gave out at three stations.', 'We were giving loads of bars at three stations.'], 0),
   ('"Loads more people bought them – sales up 20%!"', ['Sales were up loads, about 20%.', 'Sales rose by 20%.', 'People bought a lot more bars!'], 1),
   ('"People said: \'The bar is too small.\'"', ['Customers said me the bar is too small.', 'People told the bar was too small.', 'Customers told us that the bar was too small.'], 2),
   ('"Let\'s do it again at more stations!"', ['We recommend repeating the event at more stations.', "Let's repeat it at more stations.", 'We recommend to repeat the event.'], 0)],
   note='Choose the sentence in the style of the report on page 103. In the book, you write it yourself.'),
   '"We wanted office workers to know our bars." → <b>The aim of the event was to build brand awareness among office workers.</b>'),
 'u9a20': E(gap("17 · Ji-woo's notes", [('Views in two days: ___ million', ['3', 'three']), ('Sold out in ___ stores', ['11', 'eleven']),
   ('Ms Han, director of new ___', ['products']), ('___ convenience stores', ['4,000', '4000', 'four thousand', '4.000']), ('Meeting on ___ – ten minutes', ['wednesday'])],
   note='Listen to the episode and complete the notes.', audio='9.4'), 'Minji is eating a yuzu bar on the <b>subway</b>.'),
 'u9a21': E(quiz('18 · Tick the true sentences', [('The video was posted on Monday.', YN, 1), ('Customers say the bars taste like home.', YN, 0),
   ('Leo says Korean customers helped with the flavours.', YN, 0), ('Ms Han asked for a long presentation.', YN, 1), ('Leo already knows Ms Han.', YN, 1)],
   note='Is it true? Then do activity 19.', audio='9.4'), "Ms Han's daughter showed her the video. → <b>Yes</b>"),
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
   it(3, 'Word families', 'Individual · 4 min', 4, A('EX advertiser · 1 marketing  2 sell  3 influencer  4 consumption  5 investor') + X('PRONUNCIATION', 'Drill the stress shift: <i>adVERtise – adVERtisement</i> (UK) · <i>conSUME – conSUMPtion</i>.')),
   it(4, "Ji-woo's post", 'Individual · 5 min', 5, A('EX campaign · 1 target  2 samples  3 awareness  4 word  5 engagement') + X('TIP', 'Each dash is one missing letter. Weaker students can look at the table on the left.')),
   it(5, 'A campaign you liked', 'Pairs · 5 min', 5, "<p>Students describe a campaign using five words from the table.</p>"),
   bx('bc', 'Business culture · Advertising across cultures', "<p>Humour, family, success, tradition – what works in one country can fail in another. Some famous brands changed their names or slogans because of translation problems. Ask: <i>What kind of advert would NOT work in your country? And why?</i></p>")]},
 '99': {'title': 'Grammar · It was posted … She said …', 'items': [
   it(6, 'The passive and reported speech', 'Individual → pairs · 6 min', 6, A('EX was or were · 1 action  2 would  3 had seen  4 a person  5 said') + X('CONCEPT CHECK', '<i>The bars were made in Brazil.</i> Who made them? (We don\'t say – the bars are more important.) <i>She told me …</i> – what comes after <i>told</i>? (a person)')),
   it(7, 'Rewrite the sentences', 'Individual · 5 min', 5, A('EX were posted · 1 loved  2 were given out  3 couldn\'t find  4 was sent  5 had seen  6 was seen') + X('WATCH OUT', 'No person after <i>say</i>: <i>She said (that) …</i>, not <i>She said me …</i>. Always a person after <i>tell</i>: <i>She told me (that) …</i>')),
   it(8, 'Report it', 'Pairs · 5 min', 5, "<p>Students report the four quotes on the page. Model: <i>One customer said it was really tasty.</i> Key: 1 One customer said the box was hard to open. 2 One customer said she would buy it again if there was a discount. 3 One customer said he/she hadn't known it was Brazilian.</p>"),
   bx('ul', 'Say or tell?', "<p><b>say</b> (something): <i>She said (that) …</i> · <b>tell</b> + person: <i>She told <u>me</u> (that) …</i> </p><p>This unit only practises reported <b>statements</b> with <i>say</i> and <i>tell</i>. Students will meet reported questions in the reading on p. 100 (<i>asked if she could visit</i>); explain them if students ask, but do not test them.</p>")]},
 '100': {'title': 'Reading · The small campaign that went big', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Can a small company with no money compete with big brands? How?</i></p>"),
   it(9, 'Complete the summary', 'Individual · 4 min', 4, A('EX budget · 1 samples  2 farmer  3 photos  4 story  5 reach')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('EX In Berlin and Amsterdam. · 1 the marketing director  2 if she could visit the farm  3 word of mouth  4 forty') + X('TIP', 'Answer 2 is reported speech: point it out before the grammar review.')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX tiny · 1 journalist  2 handwritten  3 exceeded') + X('GRAMMAR LINK', 'Students find two past passives (<i>were seen</i>, <i>was asked</i>) and three examples of reported speech in the text.'))]},
 '101': {'title': 'Functional language · The figures show that …', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask: <i>Which phrases describe results? Which start a pitch?</i></p>"),
   it(12, 'Order the conversation', 'Individual → pairs · 6 min · Audio 9.2', 6, A('EX And sales? 3 · 1 So, Leo, how did …  2 Better than we expected …  4 Sales went up …  5 Any negative comments?  6 Some told us …') + X('TIP', 'Students look for links between the lines: a question and its answer, <i>And sales?</i> after the views. Then they read the conversation in pairs.')),
   it(13, 'Numbers and percentages', 'Individual · 4 min · Audio 9.3', 4, A('EX 1.8 million · 1 9.4%  2 65%  3 12,500  4 2/3 (two thirds)  5 5:1') + X('WATCH OUT', 'No <i>-s</i>: <i>two million</i>, <i>five thousand</i>, <i>percent</i>. Decimals with <i>point</i>, not <i>comma</i>.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 9.3', 3, "<p>Student A writes six numbers; Student B says them. Then swap.</p>"),
   it(15, 'Report results', 'Pairs · 8 min', 8, "<p>Students use the data card to report a campaign in one minute, with the passive, two numbers and one customer comment.</p>")]},
 '102': {'title': 'Connected · Episode 9: Going viral', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Mr Park put the bars in twenty Hanbit stores for three months. Verdeo paid the influencer Minji to post three videos …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: they are excited, looking at a phone – maybe good news about the video.</p>"),
   it(17, "Ji-woo's notes", 'Individual · 4 min · Audio 9.4', 4, A('EX subway · 1 three  2 eleven  3 products  4 4,000  5 Wednesday')),
   it(18, 'Tick the true sentences', 'Individual · 5 min · Audio 9.4', 5, A('Ticked: EX, 2, 3 · Not ticked: 1 (Friday night), 4 (ten minutes), 5 (her daughter showed her the video)')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX was · 1 wanted  2 had  3 told  4 created  5 hear')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: people remember stories, not facts; a story shows who you are. Students suggest the first sentence of Leo's pitch.</p>")]},
 '103': {'title': 'Writing · A campaign report', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Who reads reports? What do busy managers want to see first?</i> (results and recommendations)</p>"),
   it(21, "Ji-woo's draft", 'Individual · 4 min', 4, A('EX The aim of the event was to build brand awareness among office workers. · 1 5,000 bars were given out at three stations.  2 Sales rose by 20%.  3 Customers told us (that) the bar was too small.  4 We recommend repeating the event at more stations.') + X('FOCUS', 'Elicit what changed: passive, figures, reported speech, <i>recommend + -ing</i>, no informal words like <i>loads</i>.')),
   it(22, 'Report language', 'Pairs · 4 min', 4, A('EX were posted (model) · were given out · were watched')),
   it(23, 'Write a report', 'Individual · 15 min', 15, "<p>Students write about 150 words from the notes. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (5 parts) · Language (passive, reported speech, numbers) · Organisation (headings) · Style (short, factual). Mark out of 5 each.') + X('MODEL ANSWER', "Aim: to make the new cold brew coffee known to students in Lisbon. What we did: 3,000 free samples were given out at two universities in May, and a short video was posted on social media. Results: the video was watched 240,000 times, and sales in the 30 test cafés rose by 38%. Feedback: many students said they loved the taste, but some told us the can was too big. One café owner said he wanted two deliveries a week. Recommendations: we recommend a smaller can and a second campaign in September, when the new students arrive."))]},
 '104': {'title': 'Real-world task · The 60-second pitch', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario. Students work alone or in pairs. Hand out the pitch cards (Photocopiable 17).</p>"),
   it(24, 'Prepare', 'Individual · 10 min', 10, "<p>Students prepare a hook, a short customer story, two figures and a clear next step.</p>"),
   it(25, 'Pitch', 'Groups · 10 min', 10, "<p>In groups of four, each student pitches in 60 seconds. The others are the buyers and must say yes or no.</p>" + X('MIXED ABILITY', 'Weaker students can read from cue cards; stronger students take one question after the pitch.')),
   it(26, 'Feedback', 'Groups · 5 min', 5, "<p>For each pitch, students write one strength and one thing to improve, then choose the best pitch and say why. Collect the most useful tips on the board.</p>")]},
 '105': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students report three things their partner said in the lesson today.</p><p><b>Self-assessment.</b> Students complete the table honestly. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 17</b> (pitch cards) to repeat the task and <b>Photocopiable 18</b> (Reported speech match-up) for grammar practice. The Unit 9 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 17 · Real-world task (SB p. 104)', 'Pitch cards', 'Cut out the cards. Each student pitches one product in 60 seconds.',
   [('FreshDesk plants', 'Office plants delivered and looked after every month. 120 companies, 98% stay after year 1.', 'Imagine if … · One customer told us …'),
    ('LinguaLunch', 'Language lessons in the lunch break, online, 30 minutes. 4,000 users, +40% in 6 months.', 'The figures show that … · Last year, …'),
    ('ReCup', 'Reusable coffee cups for offices. 1.2 million paper cups saved last year.', 'Our story started when …'),
    ('Buyer card', 'Listen. Ask one question. Say yes or no – and why.', "What I liked was … · I'm not sure about …")]),
 'b': ('Photocopiable 18 · Grammar (after SB p. 99)', 'Reported speech match-up', 'Cut up the cards. Students match the direct speech with the reported version.',
   [('"It\'s too expensive."', 'She said it was too expensive.'),
    ('"We\'ll order more."', 'They said they would order more.'),
    ('"I\'ve tried it."', 'He said he had tried it.'),
    ('"We sell online."', 'She told us they sold online.'),
    ('"It\'s made in Brazil."', 'He said it was made in Brazil.'),
    ('"I\'ll send you the figures."', 'She told me she would send me the figures.'),
    ('"I saw the video."', 'He said he had seen the video.'),
    ('"We\'re launching in May."', 'They said they were launching in May.'),
    ('"I can\'t open the box."', "She said she couldn't open the box."),
    ('"We love the story."', 'They told us they loved the story.')]),
}

TEST = {
 'title': 'Marketing & Sales',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Our target ___ is young professionals.',
    'The ads increased brand ___.',
    'The video had a ___ of two million people.',
    'Engagement means likes, comments and ___.',
    'Most customers came by word of ___.',
    'The fair gave us 60 new ___.',
    'We gave out 5,000 free ___.',
    'The return on ___ was five to one.'],
   'market · awareness · reach · shares · mouth · leads · samples · investment'),
 'B': ('Grammar', 'Underline the correct option in each sentence.', 10,
   ['The campaign (was launched / launched) in May.',
    'The samples (gave out / were given out) at subway stations.',
    'She (said / told) me it was great.',
    'He (said / told) that he loved it.',
    'They told us they (sell / sold) the bars online.',
    'She said she (had seen / has seen) it before.',
    'The video (was watched / watched) a million times.',
    'He told (to me / me) that he would call.',
    "She said she (can't / couldn't) open the box.",
    'They said they (would / will) order more.'],
   "was launched · were given out · told · said · sold · had seen · was watched · me · couldn't · would"),
 'C': ('Functional language', 'Complete the expressions.', 6,
   ['The ___ show that sales doubled.',
    'Good news: sales went ___ by 20%.',
    'Customers ___ us that the box was too big.',
    '___ if every office had …',
    'Let me tell you a ___.',
    'Our results ___ our expectations.'],
   'figures · up · told · Imagine · story · exceeded (beat)'),
 'D': ('Reading', 'Read SB p. 100 again. True (T) or false (F)?', 6,
   ['The tea company had a big budget.',
    'Samples were sent to 200 office managers.',
    'Each box had a printed card.',
    'A journalist wanted to visit the farm.',
    'Customers said they loved the story.',
    'The ROI was more than twelve to one.'],
   '1 F – tiny  2 T  3 F – handwritten  4 T  5 T  6 T'),
 'E': ('Writing', 'Write a short campaign report (80–100 words): aim, what was done, results, what customers said, recommendations.', 10),
 'writing_crit': [('Content', 'All five parts', 3), ('Language', 'Passive, reported speech, numbers', 3), ('Vocabulary', 'Marketing vocabulary', 2), ('Organisation', 'Clear headings; 80–100 words', 2)],
 'model': 'Aim: to increase brand awareness of our new juice among young families. What we did: 10,000 samples were given out in 20 supermarkets in April, and two short videos were posted by a family influencer. Results: the videos were watched 800,000 times and sales rose by 27% in the test stores. Feedback: many parents said their children loved the taste, but some told us the bottle was difficult to open. One shop manager said she wanted a family pack. Recommendations: we recommend a new cap, a family pack and a second campaign before the summer holidays.',
}

# Review 3 follows this unit: its track, interactive exercises and Teacher's notes belong here (like Review 1 in Unit 3).
import reviews as _rv
TRACKS.append(_rv.R3["track"])
EX.update(_rv.app_ex(_rv.R3))
PAGES.update(_rv.tb_pages(_rv.R3))
