"""Unit 11 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

TRACKS = [
 {'id': '11.1', 'title': 'Describing graphs', 'src': '', 'script':
  "SPEAKER 1: As you can see, the number of users rose steadily from January to June and peaked in July at 120,000.\n"
  "SPEAKER 2: Costs fluctuated during the first half of the year, but then they fell sharply in the third quarter.\n"
  "SPEAKER 3: Our market share stood at 2% last year. It has increased slightly to 2.5% this year and has now levelled off.\n"
  "SPEAKER 4: There was a dramatic increase in online orders in November, from 5,000 to almost 20,000."},
 {'id': '11.2', 'title': 'Signposting', 'src': '', 'script':
  "LEO: Good morning, everyone, and thanks for joining. Today I'd like to talk about our first six months in Korea. I've divided my presentation into three parts. First, I'll show you the sales figures. Then I'll talk about our partners, Hanbit and GoMart. Finally, I'll look at the plan for next year. Please feel free to ask questions at the end.\n"
  "LEO: So, let's start with sales. … That brings me to the end of the first part. Let's move on to our partners. … To sum up, then: strong sales, two good partners and a clear plan. Thank you. I'm happy to take any questions."},
 {'id': '11.3', 'title': 'Pausing and emphasis', 'src': '', 'script':
  "In our first six months | sales rose steadily | and in May | they reached | ninety-two THOUSAND bars. | That's a rise | of more than | a THOUSAND percent.\n"
  "Pause at each line. Stress the key word in each chunk."},
 {'id': '11.4', 'title': 'Connected · Ep. 11: The launch pitch', 'src': '', 'script':
  "MARINA: Leo, Seoul is on the line. Whenever you're ready.\n"
  "LEO: Thank you, Marina. Good evening from Seoul – and good morning, São Paulo. Let me share my screen. Can everyone see the first slide?\n"
  "RAFAEL: Yes, we can see it.\n"
  "LEO: Great. I'd like to tell you three things today: where we are, why it worked, and what's next. First, where we are. As you can see, sales started slowly in December, with only 8,000 bars. Then, after the influencer campaign, they rose dramatically. In May, with GoMart, they peaked at 92,000. That's a rise of more than a thousand percent in six months.\n"
  "MARINA: Impressive. And costs?\n"
  "LEO: I'm coming to that. Costs have risen too, but much more slowly. Our shipping costs have actually fallen slightly since we started tracking every container online.\n"
  "RAFAEL: Leo, can I ask the hard question?\n"
  "LEO: Of course, Rafael.\n"
  "RAFAEL: In May you had the GoMart launch and a big campaign. What happens in the summer, when there's no campaign? Won't sales fall?\n"
  "LEO: That's a good question. And you're right – we expect sales to fall slightly in July and August. Our forecast is around 70,000 a month. But look at this: 40% of our buyers are repeat customers, and that number has risen steadily every month. So the base is real.\n"
  "RAFAEL: Hm. 70,000 at a lower marketing cost … that's still profitable.\n"
  "LEO: Which brings me to my third point: what's next. Japan has the same trends as Korea, and three distributors have already contacted us. So I'd like to propose one thing: an Asia office here in Seoul, to launch in Japan next year.\n"
  "MARINA: Thank you, Leo. Very clear. Can you stay on the call for five minutes after this? Just you and me.\n"
  "LEO: Of course.\n[After the call, in the Seoul office]\n"
  "JI-WOO: Leo! You did it! Why does Marina want to talk to you alone?\n"
  "LEO: I have no idea, Ji-woo. No idea at all."},
]

EX = {
 'u11a1b': gap('1b · The slide', [('1. Sales in December: ___ bars.', ['8,000', '8000', '8.000']), ('2. The peak was in ___.', ['may']),
   ('3. Peak sales: ___ bars.', ['92,000', '92000', '92.000']), ('4. Repeat customers: ___%', ['40'])], note='Use the slide on page 120.'),
 'u11L2a': quiz('2a · Describing graphs', [
   ('Speaker 1: When did users peak?', ['in June', 'in July', 'in January'], 1),
   ('Speaker 2: What happened in the third quarter?', ['Costs fell sharply.', 'Costs rose sharply.', 'Costs fluctuated.'], 0),
   ('Speaker 3: What is the market share now?', ['2%', '2.5%', '3%'], 1),
   ('Speaker 4: How many online orders were there at the end of November?', ['5,000', 'about 15,000', 'almost 20,000'], 2)],
   note='Listen to four people describing graphs and choose the correct answer.', audio='11.1'),
 'u11a3': gap('3 · Trends', [('1. rise / increase → ___', ['c']), ('2. fall / decrease → ___', ['f']), ('3. peak → ___', ['a']), ('4. level off → ___', ['g']),
   ('5. fluctuate → ___', ['b']), ('6. dramatically → ___', ['h']), ('7. steadily → ___', ['d']), ('8. slightly → ___', ['e'])],
   note='a reach the highest point · b go up and down · c go up · d slowly and regularly · e a little · f go down · g stop changing · h very much and very fast'),
 'u11a4': gap('4 · Describe the graph', [('Sales ___ steadily from January to April.', ['rose', 'increased', 'grew']), ('They ___ in May at 90,000.', ['peaked']),
   ('In June they fell ___ – only 2%.', ['slightly']), ('Then they levelled ___ at about 88,000.', ['off']),
   ('Prices ___ a lot during the year: up, down, up.', ['fluctuated']), ('Online orders increased ___ – from 5,000 to 20,000.', ['dramatically', 'sharply'])]),
 'u11a6': quiz('6 · Trends and tenses for results', [
   ('"Sales rose sharply." Rose is a …', ['verb', 'noun'], 0), ('"There was a sharp rise in sales." Sharp is an …', ['adjective', 'adverb'], 0),
   ('Which tense do we use for a finished period (last year, in May)?', ['the Past Simple', 'the Present Perfect'], 0),
   ('Which tense do we use for a period that continues to now (this year, since May)?', ['the Past Simple', 'the Present Perfect'], 1)],
   note='Look at the sentences on page 123.'),
 'u11a7': quiz('7 · Choose the correct form', [
   ('Sales rose ___ in March.', ['sharply', 'sharp'], 0),
   ('There was a ___ fall in costs.', ['slight', 'slightly'], 0),
   ('Prices increased ___ 10%.', ['by', 'of'], 0),
   ('There was an increase ___ 10%.', ['of', 'by'], 0),
   ('Last year our market share ___ 2%.', ['was', 'has been'], 0),
   ('Since January, costs ___ steadily.', ['have risen', 'rose'], 0),
   ('Sales ___ to 92,000 in May.', ['rose', 'have risen'], 0)]),
 'u11a9': gap('9 · Death by PowerPoint', [('The problem → paragraph ___', ['a']), ('Structure and signposts → paragraph ___', ['b']), ('Simple slides → paragraph ___', ['c']), ('Online → paragraph ___', ['d'])],
   note='Write the letter of the paragraph (A–D).'),
 'u11a10': quiz('10 · Death by PowerPoint', [
   ('What is "death by PowerPoint"?', ['a speaker who reads lots of slides full of text', 'a broken projector', 'a presentation without slides'], 0),
   ('What is the simple structure?', ['tell them what you will say, say it, tell them what you said', 'start with a joke', 'show the data first'], 0),
   ('How many ideas per slide?', ['one', 'three', 'as many as possible'], 0),
   ('What should you do when you show a graph?', ['read every number', 'tell people what to look at', 'show it very quickly'], 1),
   ('Online, you should look at …', ['the screen', 'the camera', 'your notes'], 1)]),
 'u11a11': gap('11 · Words from the text', [('words that show where you are in a talk → ___', ['signposts']), ('the written text you read from → ___', ['script']),
   ('help, give strength to → ___', ['support']), ('get ready for → prepare ___', ['for'])]),
 'u11a12': gap('12 · Signposting', [("I've divided my presentation into three ___.", ['parts']), ("___, I'll show you the sales figures.", ['first']),
   ("___, I'll look at the plan for next year.", ['finally']), ("So, let's ___ with sales.", ['start']), ("Let's move ___ to our partners.", ['on']),
   ('To ___ up, then: strong sales, two good partners and a clear plan.', ['sum'])], note='parts · First · Finally · start · on · sum', audio='11.2'),
 'u11L13': quiz('13 · Pausing and emphasis', [
   ('Where does the speaker pause?', ['between chunks of meaning', 'after every word'], 0), ('Which word is stressed? "ninety-two THOUSAND bars"', ['ninety-two', 'thousand', 'bars'], 1),
   ('Why do presenters pause?', ['to give the audience time to understand', 'because they forgot the text'], 0)], note='Listen. Mark the pauses and the stressed words.', audio='11.3'),
 'u11a16': quiz('21 · Slides and speaker notes', [
   ('Blue: “Korea · six months in numbers”', ['title slide', 'key number', 'reason', 'next step'], 0),
   ('Teal: “+1,000% – 8,000 to 92,000 bars”', ['title slide', 'key number', 'reason', 'next step'], 1),
   ('Amber: “Why? Flavours · Influencer · GoMart”', ['title slide', 'key number', 'reason', 'next step'], 2),
   ('Purple: “Next: Japan 2027”', ['title slide', 'key number', 'reason', 'next step'], 3)]),
 'u11a20': quiz('17 · The launch pitch', [
   ('Leo says he will talk about three things.', YN, 0), ('Sales peaked in December.', YN, 1), ('Shipping costs have fallen slightly.', YN, 0),
   ('Leo expects sales to fall in the summer.', YN, 0), ('Leo proposes an Asia office in Seoul.', YN, 0), ('Marina wants to talk to Rafael after the call.', YN, 1)], audio='11.4'),
 'u11a21': quiz('18 · True or false?', [('Costs have risen faster than sales.', TF, 1), ("Rafael's question is about the summer.", TF, 0),
   ('The summer forecast is 90,000 bars a month.', TF, 1), ('Leo presents in the morning, Seoul time.', TF, 1), ('No Japanese distributors have contacted Verdeo.', TF, 1)], audio='11.4'),
 'u11a22': gap('19 · What they say', [("Can everyone see the first ___?", ['slide']), ("I'd like to tell you ___ things today.", ['three']),
   ('Then, after the influencer campaign, they rose ___.', ['dramatically']), ("I'm ___ to that.", ['coming']),
   ("That's a good ___.", ['question']), ('Which ___ me to my third point.', ['brings'])]),
 'u11can': cando('In a nutshell · Unit 11', ['structure a presentation with a clear beginning, middle and end.', 'use signposting language to guide my audience.', 'describe trends and graphs with verbs, nouns, adjectives and adverbs.',
   'choose the right tense for results.', 'answer questions politely after a presentation.', 'present effectively online.']),
}

OVERVIEW = {
 'lead': 'Students learn to structure a presentation, guide the audience with signposting, describe trends and graphs, choose the right tense for results, handle questions and present online.',
 'glance': [('Topic', 'Presentations and results'),
   ('Vocabulary', 'Trends and graphs: rise, fall, peak, level off, fluctuate, dramatically, steadily, slightly …'),
   ('Grammar', 'Verbs and adverbs, adjectives and nouns for trends · tenses for results: Past Simple vs Present Perfect'),
   ('Functional language', 'Signposting; handling questions'), ('Pronunciation', 'Pausing and emphasis'),
   ('Reading', 'Death by PowerPoint'),
   ('Listening', '11.1 Describing graphs · 11.2 Signposting · 11.3 Pausing and emphasis · 11.4 Connected, Episode 11'),
   ('Writing', 'Three slides and speaker notes'), ('Real-world task', 'Present the results'),
   ('CEFR (B1+)', 'Can give a short, prepared presentation with clear signposting; can describe the main trends in a chart; can answer straightforward questions from the audience.')],
 'plan': [('Lesson 1', 'Opener (pp. 120–121) · Vocabulary (p. 122) · Grammar (p. 123)'), ('Lesson 2', 'Reading (p. 124) · Functional language and pronunciation (p. 125) · Connected, Episode 11: activities 16–17 (p. 126)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 127) · Real-world task (p. 128) · In a nutshell (p. 129)')],
 'short': 'Set the reading (p. 124) and the slides (activity 23) as homework. In the task, each group presents one graph only.',
 'before': ['Bring a real graph from a newspaper or your company.', 'Print Photocopiable 21 (data cards) for the real-world task.', 'If possible, prepare a short presentation with very bad slides – students love correcting them.'],
 'warmer': ('Warmer · The worst presentation', '<p>Students describe the worst presentation they have ever seen – what made it so bad? Collect ideas on the board (too much text, too long, reading the slides …). Keep the list for the reading on p. 124.</p>'),
}

PAGES = {
 '120': {'title': 'Opener · The big picture', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a presentation, a speaker, a screen, a graph, an audience. Ask: <i>Do you enjoy presenting? What makes you nervous?</i></p>"),
   it('1b', 'Read the slide', 'Individual · 3 min', 3, A('1 8,000  2 May  3 92,000  4 40')),
   it('1c', 'Your presentations', 'Pairs · 4 min', 4, "<p>Students talk about the last presentation they gave or saw.</p>")]},
 '121': {'title': 'Opener · Four graphs', 'items': [
   it('2a', 'Listen and match', 'Individual · 6 min · Audio 11.1', 6, A('1 C (users, peak in July)  2 A (costs, fell sharply in Q3)  3 D (market share, levelled off)  4 B (online orders, dramatic increase)')),
   it('2b', 'Which graph?', 'Pairs · 4 min', 4, "<p>Student A describes a graph; B points to it. Then swap.</p>")]},
 '122': {'title': 'Vocabulary · Trends and graphs', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Draw lines in the air; students say the verb (<i>rise, fall, peak, level off, fluctuate</i>).</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('1 c  2 f  3 a  4 g  5 b  6 h  7 d  8 e')),
   it(4, 'Describe the graph', 'Individual · 5 min', 5, A('1 rose / increased / grew  2 peaked  3 slightly  4 off  5 fluctuated  6 dramatically / sharply')),
   it(5, 'Your graph', 'Pairs · 5 min', 5, "<p>Students draw a simple graph about their life (hours of sleep, coffee per week …) and describe it.</p>"),
   bx('bc', 'Business culture · Presentation styles', "<p>In some cultures, presenters start with the background and the data and give the conclusion at the end. In others, the audience wants the conclusion first. Some audiences expect humour and stories; others prefer facts. Ask: <i>What do audiences expect in your country?</i></p>")]},
 '123': {'title': 'Grammar · Sales rose sharply', 'items': [
   it(6, 'Trends and tenses', 'Individual → pairs · 6 min', 6, A('1 verb  2 adjective  3 the Past Simple  4 the Present Perfect') + X('CONCEPT CHECK', "<i>Sales have risen this year.</i> Is this year finished? (No.) <i>Sales rose last year.</i> Is last year finished? (Yes.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A('1 sharply  2 slight  3 by  4 of  5 was  6 have risen  7 rose')),
   it(8, 'Describe the data', 'Pairs · 5 min', 5, "<p>Students describe the table with verbs + adverbs and adjectives + nouns, using the right tense.</p>"),
   bx('ul', 'Prepositions', "<p><i>rise <b>by</b> 20%</i> (the change) · <i>rise <b>to</b> 80,000</i> (the end point) · <i><b>from</b> … <b>to</b> …</i> · <i>a rise <b>of</b> 20%</i> · <i>stand <b>at</b> 60,000</i>.</p>")]},
 '124': {'title': 'Reading · Death by PowerPoint', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Show the list from the warmer. Students predict the expert advice.</p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('The problem A · Structure and signposts B · Simple slides C · Online D')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('1 a speaker who reads lots of slides full of text  2 tell them what you will say, say it, tell them what you said  3 one  4 tell people what to look at  5 the camera')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('1 signposts  2 script  3 support  4 (prepare) for'))]},
 '125': {'title': "Functional language · Let's move on to …", 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Students sort the phrases into beginning, middle and end. Introduce the rule of three.</p>"),
   it(12, 'Signposting', 'Individual → pairs · 6 min · Audio 11.2', 6, A('1 parts  2 First  3 Finally  4 start  5 on  6 sum')),
   it(13, 'Pausing and emphasis', 'Individual · 4 min · Audio 11.3', 4, A('1 between chunks of meaning  2 thousand  3 to give the audience time to understand') + X('TIP', 'Students mark | for pauses and underline stressed words in the next sentence, then read it aloud.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 11.3', 3, "<p>Pairs read the text with pauses and emphasis. The partner gives feedback: too fast, too slow, just right?</p>"),
   it(15, 'Handling questions', 'Groups · 8 min', 8, "<p>One student presents a graph for one minute; the group asks difficult questions. The presenter uses the phrases from the table.</p>")]},
 '126': {'title': 'Connected · Episode 11: The launch pitch', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Verdeo signed the GoMart deal. Six months after the launch, Leo presents the Korea results to Marina, Rafael and the board – online, from Seoul.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Students predict what Leo will ask the board for. Collect ideas; check after the episode (an Asia office in Seoul).</p>"),
   it(17, 'The launch pitch', 'Individual · 4 min · Audio 11.4', 4, A('Yes: 1, 3, 4, 5 · No: 2 (in May), 6 (with Leo)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 11.4', 5, A('1 F – costs have risen much more slowly  2 T  3 F – about 70,000  4 F – it is late in the evening in Seoul  5 F – three have contacted Verdeo')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('1 slide  2 three  3 dramatically  4 coming  5 question  6 brings')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: rule of three, a clear graph, an honest answer to a hard question, a clear proposal at the end.</p>")]},
 '127': {'title': 'Writing · Slides and speaker notes', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>How many words should a slide have?</i> Collect answers – the model has fewer than ten per slide.</p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('blue title slide · teal key number · amber reason · purple next step')),
   it(22, 'Speaker notes', 'Pairs · 4 min', 4, A('Notes use full sentences with signposts and trend language; slides use only key words and numbers.')),
   it(23, 'Write slides and notes', 'Individual · 15 min', 15, "<p>Students prepare three slides and short notes from the data card.</p>" + X('MODEL NOTES', "Slide 1: Today I'd like to show you how our online shop has grown this year. Slide 2: As you can see, orders have risen steadily since January – from 2,000 to 7,500 a month. That's an increase of 275%. Slide 3: There are three reasons: the new app, free delivery and our summer campaign. To sum up, the trend is very positive, and we expect 10,000 orders a month by December."))]},
 '128': {'title': 'Real-world task · Present the results', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Groups of three. Hand out the data cards (Photocopiable 21). Each group presents in three minutes.</p>"),
   it(24, 'Prepare', 'Groups · 12 min', 12, "<p>Groups prepare an introduction with three parts, one graph, signposts and a conclusion.</p>"),
   it(25, 'Present', 'Groups · 12 min', 12, "<p>Each group presents. The audience asks one hard question each.</p>"),
   it(26, 'Feedback', 'Whole class · 5 min', 5, "<p>Use the criteria. Ask: <i>Which presentation would you remember tomorrow? Why?</i></p>")]},
 '129': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students describe their English progress this year as a graph.</p><p><b>Self-assessment.</b> Students complete the table honestly.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 21</b> (data cards) to repeat the task and <b>Photocopiable 22</b> (Trend match-up) for grammar practice. The Unit 11 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 21 · Real-world task (SB p. 128)', 'Data cards', 'Cut out the cards. Each group presents one company.',
   [('BikeCity app', 'Users: Jan 10k · Mar 18k · May 45k · Jul 60k · Sep 58k. Reason: new e-bikes, summer.', "As you can see, … · rose dramatically · levelled off"),
    ('GreenBox meals', 'Orders: Q1 30k · Q2 26k · Q3 35k · Q4 52k. Reason: new menu in Q3.', 'fell slightly · then rose sharply'),
    ('TechCo shares', 'Price: up and down all year, 40–48. Ended at 47.', 'fluctuated · stood at'),
    ('Audience card', 'Ask one difficult question: Why? What next? What are the risks?', "That's a good question. …")]),
 'b': ('Photocopiable 22 · Grammar (after SB p. 123)', 'Trend match-up', 'Cut up the cards. Students match each sentence with its pair (verb + adverb ↔ adjective + noun).',
   [('Sales rose sharply.', 'There was a sharp rise in sales.'), ('Costs fell slightly.', 'There was a slight fall in costs.'), ('Prices increased steadily.', 'There was a steady increase in prices.'),
    ('Orders decreased dramatically.', 'There was a dramatic decrease in orders.'), ('Profits grew a little.', 'There was a small growth in profits.'),
    ('Users rose by 20%.', 'There was a rise of 20% in users.'), ('Sales have risen this year.', 'This year, sales have gone up.'), ('Sales rose last year.', 'Last year, sales went up.'),
    ('Visitors peaked in July.', 'July was the peak for visitors.'), ('Prices levelled off.', 'Prices stopped changing.')]),
}

TEST = {
 'title': 'Presentations',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Sales ___ in December at 92,000.', 'After the launch, sales levelled ___.', 'Prices went up and down: they ___.', 'Profits fell ___ – only 1%.',
    'The number of stores grew ___ every month.', 'Q3 was our best ___.', 'Our market ___ is now 4%.', "Let's move on to the next ___."],
   'peaked · off · fluctuated · slightly · steadily · quarter · share · slide'),
 'B': ('Grammar', 'Choose the correct form.', 10,
   ['Sales rose (sharp / sharply).', 'There was a (slight / slightly) fall.', 'Costs increased (by / of) 5%.', 'There was a rise (of / by) 5%.',
    'Last year we (sold / have sold) 2 million bars.', 'Since May, prices (rose / have risen).', 'In 2025 our share (was / has been) 2%.', 'This year we (opened / have opened) 40 stores so far.',
    'Users stood (at / on) 60,000.', 'Sales rose (from / since) 50,000 to 80,000.'],
   'sharply · slight · by · of · sold · have risen · was · have opened · at · from'),
 'C': ('Functional language', 'Complete the presentation phrases.', 6,
   ["I've divided my talk into three ___.", "First, I'll ___ you the figures.", "Let's move ___ to costs.", 'As you can ___, sales doubled.', '___ sum up, …', "I'm happy to ___ any questions."],
   'parts · show · on · see · To · take'),
 'D': ('Reading', 'Read SB p. 124 again. True (T) or false (F)?', 6,
   ['"Death by PowerPoint" means too much text on too many slides.', 'Signposts help the audience know where they are.', 'Each slide should have several ideas.',
    'Slides are your script.', 'When you show a graph, say what to look at.', 'Online, look at the screen.'],
   '1 T  2 T  3 F – one idea  4 F – they support you  5 T  6 F – the camera'),
 'E': ('Writing', 'Write three slides and short speaker notes for a two-minute presentation about a graph of your choice.', 10),
 'writing_crit': [('Content', 'Three clear slides and notes', 3), ('Language', 'Trends, tenses for results', 3), ('Vocabulary', 'Trend vocabulary, signposts', 2), ('Organisation', 'Beginning, middle, end', 2)],
 'model': "Slide 1 – Our year in visitors. Notes: Good morning. Today I'd like to show you how visitor numbers have changed this year. Slide 2 – 40,000 → 65,000. Notes: As you can see, numbers rose steadily from January to June and peaked in August at 65,000. Since then they have fallen slightly. Slide 3 – Why? Notes: There are three reasons: the new website, the summer festival and better reviews. To sum up, we have had our best year ever.",
}
