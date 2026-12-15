"""Unit 9 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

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
  "1 1.8 million – one point eight million\n2 9.4% – nine point four percent\n3 65% – sixty-five percent\n4 12,500 – twelve thousand five hundred\n5 two thirds\n6 0.5% – nought point five percent (zero point five percent)\n7 5:1 – five to one\n8 2027 – twenty twenty-seven"},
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
 'u9a1b': gap('1b · The campaign dashboard', [('1. The campaign ran for ___ weeks.', ['4', 'four']), ('2. The videos were watched ___ million times.', ['1.8', '1,8']),
   ('3. Sales went up by ___%.', ['65']), ('4. The budget was $___.', ['12,500', '12500', '12.500'])], note='Use the dashboard on page 96.'),
 'u9L2a': quiz('2a · What customers said', [
   ('Why did customer 1 buy a bar?', ['She saw it on Minji\'s channel.', 'It was on special offer.', 'A friend recommended it.'], 0),
   ("What is customer 2's problem?", ['The price.', 'The box is hard to open.', 'The taste.'], 1),
   ('When will customer 3 buy it again?', ['next week', 'if there is a discount', 'never'], 1),
   ('What surprised customer 4?', ['It is Brazilian.', 'It is vegan.', 'It is new.'], 0),
   ('What does customer 5 want?', ['a bigger bar', 'the bars in convenience stores', 'more flavours'], 1)],
   note='Listen to five customers and choose the correct answer.', audio='9.1'),
 'u9a3': gap('3 · Marketing and sales', [('1. target market → ___', ['d']), ('2. brand awareness → ___', ['a']), ('3. reach → ___', ['g']), ('4. engagement → ___', ['b']),
   ('5. conversion rate → ___', ['h']), ('6. word of mouth → ___', ['c']), ('7. lead → ___', ['f']), ('8. return on investment → ___', ['e'])],
   note='a how many people know a brand · b likes, comments and shares · c people telling friends about a product · d the people you want to sell to · e what you earn compared with what you spend · f a possible customer · g how many people see a post · h the percentage of people who buy'),
 'u9a4': gap("4 · Ji-woo's post", [('Our summer ___ starts today!', ['campaign']), ('Our ___ market: young office workers in Seoul.', ['target']),
   ('We\'re giving out 5,000 free ___ in the subway.', ['samples']), ('We want to build brand ___ fast.', ['awareness']),
   ('Please share this post – ___ of mouth is everything!', ['word']), ('Last month\'s posts had great ___: 9% likes and comments.', ['engagement'])]),
 'u9a6': quiz('6 · The passive and reported speech', [
   ('"Three videos were posted." Do we know who posted them?', ['Yes, it\'s important.', 'No, or it isn\'t important.'], 1),
   ('How do we make the past passive?', ['was / were + past participle', 'had + past participle', 'did + infinitive'], 0),
   ('"It\'s tasty." → She said it ___ tasty.', ['is', 'was'], 1),
   ('Which is correct?', ['He told that the box was hard to open.', 'He said that the box was hard to open.'], 1)],
   note='Look at the sentences on page 99.'),
 'u9a7': quiz('7 · Choose the correct form', [
   ('The campaign ___ by our Seoul team in March.', ['was launched', 'launched'], 0),
   ('The bars ___ in Brazil.', ['were made', 'made'], 0),
   ('She ___ me that she loved the yuzu bar.', ['told', 'said'], 0),
   ('He said he ___ the video the day before.', ['had seen', 'has seen'], 0),
   ('They told us they ___ order more.', ['would', 'will'], 0),
   ('One customer ___ the box was hard to open.', ['said', 'told'], 0),
   ('The results ___ to the board last week.', ['were presented', 'are presented'], 0)]),
 'u9a9': gap('9 · The small campaign that went big', [('The idea → paragraph ___', ['a']), ('The results → paragraph ___', ['b']), ('The secret → paragraph ___', ['c']), ('The lesson → paragraph ___', ['d'])],
   note='Write the letter of the paragraph (A–D).'),
 'u9a10': quiz('10 · The small campaign that went big', [
   ('Why didn\'t the company buy ads?', ['It had a tiny budget.', 'Ads are illegal in Kenya.', 'It didn\'t want publicity.'], 0),
   ('What was in each box?', ['a discount code', 'a handwritten card from the farmer', 'a free cup'], 1),
   ('How many office managers ordered tea in the first month?', ['200', '40', '12'], 1),
   ('What did the journalist ask?', ['if she could visit the farm', 'for a free sample', 'for an interview in Berlin'], 0),
   ('What did customers say they loved?', ['the price', 'the story', 'the packaging'], 1)]),
 'u9a11': gap('11 · Words from the text', [('very small → ___', ['tiny']), ('written by hand → ___', ['handwritten']),
   ('was better than → ___ (every expectation)', ['exceeded']), ('a person who writes for newspapers → ___', ['journalist'])]),
 'u9a12': gap('12 · Reporting results', [('Three videos ___ posted in four weeks.', ['were']), ('They were ___ 1.8 million times.', ['watched']),
   ('Sales went ___ by 65%.', ['up']), ('Almost two thirds ___ they had seen the bars on Minji\'s channel.', ['said']),
   ('Some ___ us it was a bit expensive.', ['told']), ('One customer said she ___ find the bars in convenience stores.', ["couldn't", 'couldn’t', 'couldnt', 'could not'])],
   note="were · watched · up · said · told · couldn't", audio='9.2'),
 'u9L13': quiz('13 · Numbers and percentages', [
   ('1.8 million', ['one point eight million', 'one comma eight million'], 0), ('9.4%', ['nine point four percent', 'nine point four percents'], 0),
   ('12,500', ['twelve thousand five hundred', 'twelve thousands five hundreds'], 0), ('2/3', ['two thirds', 'two three'], 0)],
   note='Listen. How do we say these numbers?', audio='9.3'),
 'u9a16': quiz('21 · A campaign report', [
   ('Blue: “The aim of the campaign was to …”', ['aim', 'what we did', 'results', 'customer feedback', 'recommendations'], 0),
   ('Teal: “Three videos were posted by …”', ['aim', 'what we did', 'results', 'customer feedback', 'recommendations'], 1),
   ('Amber: “Sales in the test stores rose by 65% …”', ['aim', 'what we did', 'results', 'customer feedback', 'recommendations'], 2),
   ('Purple: “Customers told us that the box was …”', ['aim', 'what we did', 'results', 'customer feedback', 'recommendations'], 3),
   ('Grey: “We recommend redesigning the box and …”', ['aim', 'what we did', 'results', 'customer feedback', 'recommendations'], 4)]),
 'u9a20': quiz('17 · Going viral', [
   ("Minji's video was posted on Friday.", YN, 0), ('It was watched three million times in a week.', YN, 1), ('The bars sold out in eleven stores.', YN, 0),
   ('Ms Han saw the video herself on TV.', YN, 1), ('GoMart has 4,000 stores.', YN, 0), ('Leo will meet Ms Han on Wednesday.', YN, 0)], audio='9.4'),
 'u9a21': quiz('18 · True or false?', [("In the video, Minji is eating a bar on the subway.", TF, 0), ('Minji is laughing in the video.', TF, 0),
   ('Ms Han is the director for new products.', TF, 0), ('Ms Han asked for a long presentation.', TF, 1), ('Customers say the bars taste like home.', TF, 0)], audio='9.4'),
 'u9a22': gap('19 · What they say', [('It ___ posted on Friday night.', ['was']), ('Hundreds of people said they ___ to buy the bars.', ['wanted']),
   ('She said the bars ___ sold out in eleven stores.', ['had']), ('My team ___ me it was your product.', ['told']),
   ('The flavours were ___ here in Seoul.', ['created']), ('She said she wanted to ___ our story.', ['hear'])]),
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
   it('1b', 'Read the dashboard', 'Individual · 3 min', 3, A('1 four  2 1.8  3 65  4 12,500') + X('FOCUS', 'Pre-teach <i>reach</i> and <i>engagement</i> (p. 98). Practise saying the numbers aloud – it prepares activity 13.')),
   it('1c', 'Your opinion', 'Pairs · 4 min', 4, "<p>Students say which is better: ads, influencers or word of mouth. Keep their ideas for the reading.</p>")]},
 '97': {'title': 'Opener · What did customers say?', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 9.1', 6, A('1 saw it on Minji\'s channel · tasty  2 yuzu favourite · box hard to open  3 a bit expensive · will buy with a discount  4 thought it was Korean  5 wants it in convenience stores')),
   it('2b', 'What should Verdeo do?', 'Pairs · 4 min', 4, "<p>Pairs choose the two most useful comments and suggest actions. Keep the ideas for the campaign report on p. 103.</p>")]},
 '98': {'title': 'Vocabulary · Marketing and sales', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Go through the table. Ask: <i>Which words are about social media? Which are about money?</i> Check the stress: <i>enGAGEment, conVERsion, AWAREness</i>.</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('1 d  2 a  3 g  4 b  5 h  6 c  7 f  8 e')),
   it(4, "Ji-woo's post", 'Individual · 5 min', 5, A('1 campaign  2 target  3 samples  4 awareness  5 word  6 engagement')),
   it(5, 'A campaign you liked', 'Pairs · 5 min', 5, "<p>Students describe a campaign using five words from the table.</p>"),
   bx('bc', 'Business culture · Advertising across cultures', "<p>Humour, family, success, tradition – what works in one country can fail in another. Some famous brands changed their names or slogans because of translation problems. Ask: <i>What kind of advert would NOT work in your country? Why?</i></p>")]},
 '99': {'title': 'Grammar · It was posted … She said …', 'items': [
   it(6, 'The passive and reported speech', 'Individual → pairs · 6 min', 6, A('1 No, or it isn\'t important.  2 was / were + past participle  3 was  4 He said that …') + X('CONCEPT CHECK', '<i>The bars were made in Brazil.</i> Who made them? (We don\'t say – the bars are more important.) <i>She told me …</i> – what comes after <i>told</i>? (a person)')),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A('1 was launched  2 were made  3 told  4 had seen  5 would  6 said  7 were presented') + X('WATCH OUT', 'No person after <i>say</i>: <i>She said (that) …</i>, not <i>She said me …</i>. Always a person after <i>tell</i>: <i>She told me (that) …</i>')),
   it(8, 'Report it', 'Pairs · 5 min', 5, "<p>Students report the comments from 9.1: <i>One customer said she had seen it on Minji's channel.</i></p>"),
   bx('ul', 'Say or tell?', "<p><b>say</b> (something): <i>She said (that) …</i> · <b>tell</b> + person: <i>She told <u>me</u> (that) …</i> </p><p>This unit only practises reported <b>statements</b> with <i>say</i> and <i>tell</i>. Students will meet reported questions in the reading on p. 100 (<i>asked if she could visit</i>); explain them if students ask, but do not test them.</p>")]},
 '100': {'title': 'Reading · The small campaign that went big', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Can a small company with no money compete with big brands? How?</i></p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('The idea A · The results B · The secret C · The lesson D')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('1 It had a tiny budget.  2 a handwritten card from the farmer  3 40  4 if she could visit the farm  5 the story')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('1 tiny  2 handwritten  3 exceeded  4 journalist') + X('GRAMMAR LINK', 'Students find four past passives and three examples of reported speech in the text.'))]},
 '101': {'title': 'Functional language · The figures show that …', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask: <i>Which phrases describe results? Which start a pitch?</i></p>"),
   it(12, 'Reporting results', 'Individual → pairs · 6 min · Audio 9.2', 6, A("1 were  2 watched  3 up  4 said  5 told  6 couldn't")),
   it(13, 'Numbers and percentages', 'Individual · 4 min · Audio 9.3', 4, A('1 one point eight million  2 nine point four percent  3 twelve thousand five hundred  4 two thirds') + X('WATCH OUT', 'No <i>-s</i>: <i>two million</i>, <i>five thousand</i>, <i>percent</i>. Decimals with <i>point</i>, not <i>comma</i>.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 9.3', 3, "<p>Student A writes six numbers; Student B says them. Then swap.</p>"),
   it(15, 'Report results', 'Pairs · 8 min', 8, "<p>Students use the data card to report a campaign in one minute, with the passive, two numbers and one customer comment.</p>")]},
 '102': {'title': 'Connected · Episode 9: Going viral', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Mr Park put the bars in twenty Hanbit stores for three months. Verdeo paid the influencer Minji to post three videos …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: they are excited, looking at a phone – maybe good news about the video.</p>"),
   it(17, 'Going viral', 'Individual · 4 min · Audio 9.4', 4, A('Yes: 1, 3, 5, 6 · No: 2 (in two days), 4 (her daughter showed her)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 9.4', 5, A('1 T  2 T  3 T  4 F – ten minutes  5 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('1 was  2 wanted  3 had  4 told  5 created  6 hear')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: people remember stories, not facts; a story shows who you are. Students suggest the first sentence of Leo's pitch.</p>")]},
 '103': {'title': 'Writing · A campaign report', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Who reads reports? What do busy managers want to see first?</i> (results and recommendations)</p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('blue aim · teal what we did · amber results · purple customer feedback · grey recommendations')),
   it(22, 'Report language', 'Pairs · 4 min', 4, A('Passive: were posted, were watched, was spent. Reported speech: customers told us that …, many said they had …')),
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
