"""Unit 11 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

def E(d, eg):
    d['eg'] = eg
    return d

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
 'u11a1b': E(gap('1b · The slide', [('1. The peak was in ___.', ['may']), ('2. Peak sales: ___ bars.', ['92,000', '92000', '92.000']), ('3. Repeat customers: ___%', ['40'])], note='Use the slide on page 120.'),
   'How many bars were sold in December? → <b>8,000.</b>'),
 'u11L2a': E(quiz('2a · Describing graphs', [
   ('Speaker 3: which graph?', ['A · Costs', 'B · Online orders', 'C · Users', 'D · Market share'], 3),
   ('Speaker 2: which graph?', ['A · Costs', 'B · Online orders', 'C · Users', 'D · Market share'], 0),
   ('Speaker 4: which graph?', ['A · Costs', 'B · Online orders', 'C · Users', 'D · Market share'], 1)],
   note='Listen to four people describing graphs and match each speaker with a graph.', audio='11.1'), 'Speaker 1 → <b>C</b> (Users)'),
 'u11a3': E(gap('3 · Trends', [('1. fall / decrease → ___', ['f']), ('2. peak → ___', ['a']), ('3. level off → ___', ['g']), ('4. fluctuate → ___', ['b']),
   ('5. dramatically → ___', ['h']), ('6. steadily → ___', ['d']), ('7. slightly → ___', ['e'])],
   note='a reach the highest point · b go up and down · c go up · d slowly and regularly · e a little · f go down · g stop changing · h very much and very fast'),
   'rise / increase → <b>c</b> (go up)'),
 'u11a4': E(gap('4 · Describe the graph', [('They ___ in May at 90,000.', ['peaked']), ('In June they fell ___ – by just 2%.', ['slightly']), ('Then they levelled ___ at about 88,000.', ['off']),
   ('Prices ___ a lot during the year: up, down, up.', ['fluctuated']), ('Online orders increased ___ – from 5,000 to 20,000.', ['dramatically', 'sharply'])],
   note='Use words from the table on page 122.'), 'Sales ___ steadily from January to April. → <b>rose</b>'),
 'u11a6': E(quiz('6 · Trends and tenses for results', [
   ('In "a sharp rise", sharp is an …', ['adverb', 'adjective'], 1),
   ('In "There was a slight fall", fall is a …', ['noun', 'verb'], 0),
   ('For a finished period (last year, in May), we use the …', ['Past Simple', 'Present Perfect'], 0),
   ('For a period that continues to now (this year, since May), we use the …', ['Past Simple', 'Present Perfect'], 1)],
   note='Look at the sentences on page 123.'), 'In "Sales rose sharply", rose is a … → <b>verb</b>'),
 'u11a7': E(quiz('7 · Choose the correct form', [
   ('There was a ___ fall in costs.', ['slight', 'slightly'], 0),
   ('Prices increased ___ 10%.', ['by', 'of'], 0),
   ('There was an increase ___ 10%.', ['by', 'of'], 1),
   ('Last year our market share ___ 2%.', ['has been', 'was'], 1),
   ('Since January, costs ___ steadily.', ['have risen', 'rose'], 0),
   ('Sales ___ to 92,000 in May.', ['have risen', 'rose'], 1)]), 'Sales rose ___ in March. → <b>sharply</b>'),
 'u11a9': E(gap('9 · Death by PowerPoint', [('Online → paragraph ___', ['d']), ('Structure and signposts → paragraph ___', ['b']), ('Simple slides → paragraph ___', ['c'])],
   note='Write the letter of the paragraph (A–D).'), 'The problem → paragraph <b>A</b>'),
 'u11a10': E(quiz('10 · Death by PowerPoint', [
   ('In paragraph B, what simple structure does the writer suggest?', ['start with a joke', 'tell them what you will say, say it, tell them what you said', 'show the data first'], 1),
   ('In paragraph C, how many ideas should a slide have?', ['three', 'as many as possible', 'one'], 2),
   ('In paragraph C, what should you do when you show a graph?', ['read every number', 'show it very quickly', 'tell people what to look at'], 2),
   ('In paragraph D, where should you look when you present online?', ['the screen', 'the camera', 'your notes'], 1)]),
   'In paragraph A, what is "death by PowerPoint"? → <b>A speaker reads lots of slides full of text.</b>'),
 'u11a11': E(gap('11 · Words from the text', [('the text you read from (C) → ___', ['script']), ('help, give strength to (C) → ___', ['support']), ('get ready for (D) → prepare ___', ['for'])]),
   'words that show where you are in a talk (B) → <b>signposts</b>'),
 'u11a12': E(gap('12 · Signposting', [("___, I'll show you the sales figures.", ['first']), ("___, I'll look at the plan for next year.", ['finally']),
   ("So, let's ___ with sales.", ['start']), ("Let's move ___ to our partners.", ['on']), ('To ___ up, then: strong sales, two good partners and a clear plan.', ['sum'])],
   note='on · Finally · parts · sum · First · start', audio='11.2'), "I've divided my presentation into three ___. → <b>parts</b>"),
 'u11L13': E(quiz('13 · Pausing and emphasis', [
   ('Where does the speaker pause?', ['after every word', 'between chunks of meaning'], 1),
   ('Why do presenters pause?', ['to give the audience time to understand', 'because they forgot the text'], 0)],
   note='Listen. Mark the pauses and the stressed words.', audio='11.3'), 'Which word is stressed? "ninety-two THOUSAND bars" → <b>thousand</b>'),
 'u11a16': E(quiz('21 · Slides and speaker notes', [
   ('Amber: “Why? Flavours · Influencer · GoMart”', ['title slide', 'key number', 'reason', 'next step'], 2),
   ('Teal: “+1,000% – 8,000 to 92,000 bars”', ['title slide', 'key number', 'reason', 'next step'], 1),
   ('Purple: “Next: Japan 2027”', ['title slide', 'key number', 'reason', 'next step'], 3)]), 'Blue: “Korea · six months in numbers” → <b>title slide</b>'),
 'u11a20': E(quiz('17 · The launch pitch', [
   ('Shipping costs have fallen slightly.', YN, 0), ('Sales peaked in December.', YN, 1), ('Marina wants to talk to Rafael alone.', YN, 1),
   ('Leo proposes an Asia office in Seoul.', YN, 0), ('Leo expects sales to fall in the summer.', YN, 0)], audio='11.4'), 'Leo says he will talk about three things. → <b>Yes</b>'),
 'u11a21': E(quiz('18 · True or false?', [("Rafael's question is about the summer.", TF, 0), ('The summer forecast is 90,000 bars a month.', TF, 1),
   ('Leo presents in the morning, Seoul time.', TF, 1), ('Forty percent of the buyers are repeat customers.', TF, 0)], audio='11.4'), 'Costs have risen faster than sales. → <b>False</b>'),
 'u11a22': E(gap('19 · What they say', [("I'd like to tell you ___ things today.", ['three']), ('Then, after the influencer campaign, they rose ___.', ['dramatically']),
   ("I'm ___ to that.", ['coming']), ("That's a good ___.", ['question']), ('Which ___ me to my third point.', ['brings'])]), 'Can everyone see the first ___? → <b>slide</b>'),
 'u11can': cando('In a nutshell · Unit 11', ['structure a presentation with a clear beginning, middle and end.', 'use signposting language to guide my audience.', 'describe trends and graphs with verbs, nouns, adjectives and adverbs.',
   'choose the right tense for results.', 'handle questions politely after a presentation.', 'present effectively online.']),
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
   it('1b', 'Read the slide', 'Individual · 3 min', 3, A('EX 8,000 · 1 May  2 92,000  3 40')),
   it('1c', 'Your presentations', 'Pairs · 4 min', 4, "<p>Students talk about the last presentation they gave or saw.</p>")]},
 '121': {'title': 'Opener · Four graphs', 'items': [
   it('2a', 'Listen and match', 'Individual · 6 min · Audio 11.1', 6, A('EX Speaker 1 C (users, peak in July) · 1 Speaker 3 D (market share, levelled off)  2 Speaker 2 A (costs, fell sharply in Q3)  3 Speaker 4 B (online orders, dramatic increase)')),
   it('2b', 'Which graph?', 'Pairs · 4 min', 4, "<p>Student A describes a graph; B points to it. Then swap.</p>")]},
 '122': {'title': 'Vocabulary · Trends and graphs', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Draw lines in the air; students say the verb (<i>rise, fall, peak, level off, fluctuate</i>).</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('EX c · 1 f  2 a  3 g  4 b  5 h  6 d  7 e')),
   it(4, 'Describe the graph', 'Individual · 5 min', 5, A('EX rose / increased / grew · 1 peaked  2 slightly  3 off  4 fluctuated  5 dramatically / sharply')),
   it(5, 'Your graph', 'Pairs · 5 min', 5, "<p>Students draw a simple graph about their life (hours of sleep, coffee per week …) and describe it.</p>"),
   bx('bc', 'Business culture · Presentation styles', "<p>In some cultures, presenters start with the background and the data and give the conclusion at the end. In others, the audience wants the conclusion first. Some audiences expect humour and stories; others prefer facts. Ask: <i>What do audiences expect in your country?</i></p>")]},
 '123': {'title': 'Grammar · Sales rose sharply', 'items': [
   it(6, 'Trends and tenses', 'Individual → pairs · 6 min', 6, A('EX verb · 1 adjective  2 noun  3 the Past Simple  4 the Present Perfect') + X('CONCEPT CHECK', "<i>Sales have risen this year.</i> Is this year finished? (No.) <i>Sales rose last year.</i> Is last year finished? (Yes.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A('EX sharply · 1 slight  2 by  3 of  4 was  5 have risen  6 rose')),
   it(8, 'Describe the data', 'Pairs · 5 min', 5, "<p>Students describe the table with verbs + adverbs and adjectives + nouns, using the correct tense.</p>"),
   bx('ul', 'Prepositions', "<p><i>rise <b>by</b> 20%</i> (the change) · <i>rise <b>to</b> 80,000</i> (the end point) · <i><b>from</b> … <b>to</b> …</i> · <i>a rise <b>of</b> 20%</i> · <i>stand <b>at</b> 60,000</i>.</p>")]},
 '124': {'title': 'Reading · Death by PowerPoint', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Show the list from the warmer. Students predict the expert advice.</p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('EX The problem A · 1 Online D  2 Structure and signposts B  3 Simple slides C')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('EX A speaker reads lots of slides full of text. · 1 Tell them what you will say, say it, tell them what you said.  2 one  3 Tell people what to look at.  4 the camera')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX signposts · 1 script  2 support  3 (prepare) for'))]},
 '125': {'title': "Functional language · Let's move on to …", 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Students sort the phrases into beginning, middle and end. Introduce the rule of three.</p>"),
   it(12, 'Signposting', 'Individual → pairs · 6 min · Audio 11.2', 6, A('EX parts · 1 First  2 Finally  3 start  4 on  5 sum')),
   it(13, 'Pausing and emphasis', 'Individual · 4 min · Audio 11.3', 4, A('EX thousand · 1 between chunks of meaning  2 to give the audience time to understand') + X('MARKED TEXT', "That's a rise | of more than | a <i>thousand</i> percent.") + X('TIP', 'Students mark | for pauses and underline stressed words in the next sentence, then read it aloud.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 11.3', 3, "<p>Pairs read the text with pauses and emphasis. The partner gives feedback: too fast, too slow, just right?</p>"),
   it(15, 'Handling questions', 'Groups · 8 min', 8, "<p>One student talks about a graph for a minute; the group asks difficult questions. The presenter uses the phrases from the table.</p>")]},
 '126': {'title': 'Connected · Episode 11: The launch pitch', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Verdeo signed the GoMart deal. Six months after the launch, Leo presents the Korea results to Marina, Rafael and the board – online, from Seoul.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Students predict what Leo will ask the board for. Collect ideas; check after the episode (an Asia office in Seoul).</p>"),
   it(17, 'The launch pitch', 'Individual · 4 min · Audio 11.4', 4, A('EX ✓ Leo says he will talk about three things. · True: 1, 4, 5 · Not true: 2 (sales peaked in May), 3 (Marina wants to talk to Leo)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 11.4', 5, A('EX F – costs have risen much more slowly · 1 T  2 F – about 70,000  3 F – it is late in the evening in Seoul  4 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX slide · 1 three  2 dramatically  3 coming  4 question  5 brings')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: rule of three, a clear graph, an honest answer to a hard question, a clear proposal at the end.</p>")]},
 '127': {'title': 'Writing · Slides and speaker notes', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>How many words should a slide have?</i> Collect answers – the model has fewer than ten per slide.</p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('EX blue title slide · 1 amber reason  2 teal key number  3 purple next step')),
   it(22, 'Speaker notes', 'Pairs · 4 min', 4, A('Notes use full sentences with signposts and trend language; slides use only key words and numbers.')),
   it(23, 'Write slides and notes', 'Individual · 15 min', 15, "<p>Students prepare three slides and short notes from the data card.</p>" + X('MODEL NOTES', "Slide 1: Today I'd like to show you how our online shop has grown this year. Slide 2: As you can see, orders have risen steadily since January – from 2,000 to 7,500 a month. That's an increase of 275%. Slide 3: There are three reasons: the new app, free delivery and our summer campaign. To sum up, the trend is very positive, and we expect 10,000 orders a month by December."))]},
 '128': {'title': 'Real-world task · Present the results', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Groups of three. Hand out the data cards (Photocopiable 21). Each group presents in three minutes.</p>"),
   it(24, 'Prepare', 'Groups · 12 min', 12, "<p>Groups prepare a presentation with three parts, one graph, signposts and a conclusion.</p>"),
   it(25, 'Present', 'Groups · 12 min', 12, "<p>Each group presents. Each listener asks one hard question.</p>"),
   it(26, 'Feedback', 'Whole class · 5 min', 5, "<p>Use the criteria. Ask: <i>Which presentation would you remember tomorrow? And why?</i></p>")]},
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
