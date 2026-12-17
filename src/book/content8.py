"""Unit 8 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

def E(d, eg):
    d['eg'] = eg
    return d

TRACKS = [
 {'id': '8.1', 'title': 'Three products', 'src': '', 'script':
  "SPEAKER 1: This is our new office chair. It's slightly more expensive than the old model, but it's far more comfortable. You can adjust everything – the height, the back, the arms – which means you can sit well all day.\n"
  "SPEAKER 2: Our cloud storage plan is the best value on the market. You get two terabytes for the price of one, and it's just as secure as the big names. So you never have to delete your photos again.\n"
  "SPEAKER 3: These headphones aren't as cheap as the basic ones, but the noise cancellation is much better. So you can work on a plane or in a busy office without any distractions. They're also the lightest headphones we've ever made."},
 {'id': '8.2', 'title': 'Features and benefits', 'src': '', 'script':
  "JI-WOO: So, Yuna, these are our three Korean flavours: sesame and honey, yuzu, and black rice.\n"
  "YUNA: Interesting. How are they different from the bars you sell in Brazil?\n"
  "JI-WOO: They're less sweet, because Korean customers told us they prefer that. And the bars are a bit smaller – forty grams instead of fifty.\n"
  "YUNA: Why smaller?\n"
  "JI-WOO: People here eat them between meals, so a smaller bar is the perfect snack. It also means we can keep the price under two thousand won.\n"
  "YUNA: That's important for us. And the shelf life?\n"
  "JI-WOO: Nine months. That's much longer than most fresh snacks, so your stores waste less food."},
 {'id': '8.3', 'title': 'Stress in compound nouns', 'src': '', 'script':
  "EX SHELF life · 1 PRICE point · 2 SNACK bar · 3 TRADE fair · 4 CUSTOMER service · 5 SALES team\n"
  "EX The shelf life is nine months. 1 What's the price point? 2 It's a healthy snack bar. 3 We met at a trade fair. 4 Call customer service. 5 Our sales team is in Seoul."},
 {'id': '8.4', 'title': 'Connected · Ep. 8: The taste test', 'src': '', 'script':
  "YUNA: Thank you for coming, Leo, Ji-woo. The bars are selling well in my five test stores, but for a bigger order I need my boss. Our category manager, Mr Park, will join us in a minute. He's … not easy to impress.\n"
  "LEO: Then let's keep it simple. Ji-woo, would you like to start?\n[Mr Park comes in]\n"
  "MR PARK: Good afternoon. I have fifteen minutes. Tell me why Hanbit needs more of your snack bars.\n"
  "JI-WOO: Of course. This is our yuzu bar. Please try it.\n"
  "MR PARK: Hm. It's … good. Fresher than I expected.\n"
  "JI-WOO: Thank you. It has ten grams of protein and no added sugar. What this means for your customers is a healthy snack that still tastes like a treat.\n"
  "MR PARK: Every company says \"healthy\". What makes you different?\n"
  "LEO: Two things. First, the flavours. We developed them in Seoul, with Korean customers. Second, the price. Our bar is slightly cheaper than the imported brands, but it's just as good – and it's by far the only one made for this market.\n"
  "MR PARK: \"By far the only one\"? Is that correct English, Mr Martins?\n"
  "LEO: Ha – no. It's the only one. Full stop.\n"
  "MR PARK: I like a man who admits his mistakes. And the packaging?\n"
  "JI-WOO: Recyclable paper, and the pack closes again. So people can eat half now and half later.\n"
  "MR PARK: Hm. Five stores isn't enough, Yuna. Put them in twenty. Three months. Then we'll see.\n"
  "YUNA: Yes, Mr Park.\n"
  "LEO: Thank you. You won't regret it.\n"
  "MR PARK: We'll see. And Mr Martins – the black rice one. Leave me a box."},
]

EX = {
 'u8a1b': E(gap('1b · The Verdeo Korea range', [('1. How much does each bar weigh? ___', ['40', '40 g', '40 grams', 'forty', 'forty grams']), ('2. What is the shelf life? ___', ['9 months', 'nine months', '9', 'nine']),
   ('3. What is the packaging made of? ___', ['recyclable paper', 'paper'])], note='Use the product card on page 86.'), 'How many flavours are there? → <b>Three.</b>'),
 'u8L2a': E(quiz('2a · Three products', [
   ('Cloud plan: compared with the big names, it is …', ['less secure', 'just as secure', 'much cheaper'], 1),
   ('Cloud plan: what is the benefit?', ['It is the fastest.', 'You get a free phone.', 'You never have to delete your photos.'], 2),
   ('Headphones: compared with the basic ones, they are …', ['cheaper', 'the same price', 'not as cheap'], 2),
   ('Headphones: what is the benefit?', ['They are waterproof.', 'You can work without distractions.', 'They last a long time.'], 1)],
   note='Listen to three product descriptions and choose the correct answer.', audio='8.1'), 'Chair: compared with the old model, it is … → <b>slightly more expensive</b>'),
 'u8a3': E(gap('3 · Describing products', [('1. benefit → ___', ['f']), ('2. shelf life → ___', ['a']), ('3. price point → ___', ['h']),
   ('4. range → ___', ['b']), ('5. durable → ___', ['g']), ('6. user-friendly → ___', ['d']), ('7. eco-friendly → ___', ['e'])],
   note="a how long it can be kept before it goes bad · b a set of similar products · c something a product has or does · d easy to use · e not harmful to the environment · f how a feature helps the customer · g strong and able to last · h the price at which it is sold"), 'feature → <b>c</b>'),
 'u8a4': E(gap('4 · A product review', [('The zips are very ___ – even my mum can use them.', ['user-friendly', 'user friendly']),
   ('Great value for ___ at only €35.', ['money']), ('My favourite ___ is the hidden pocket.', ['feature']),
   ('The biggest ___ is that I never lose my keys now.', ['benefit']), ("It's also ___: it's made from recycled bottles.", ['eco-friendly', 'eco friendly'])], note='Use the words in the table on the left (page 88).'),
   "It's the most <b>durable</b> bag I've ever had – it's ten years old!"),
 'u8a6': E(quiz('6 · Comparing', [
   ('Long adjectives form the comparative with ___.', ['-er', 'more'], 1),
   ('We form the superlative of a short adjective with ___.', ['the most', 'the + -est'], 1),
   ('___ shows a big difference.', ['Much', 'Slightly'], 0),
   ('"It isn\'t as sweet as the original" means it is ___.', ['sweeter', 'less sweet'], 1),
   ('The superlative of good is ___.', ['the best', 'the most good'], 0)], note='Read the sentences in the table on page 89. Then choose the correct option in each rule.'),
   'Short adjectives form the comparative with (<b>-er</b> / more).'),
 'u8a7': E(quiz('7 · Choose the correct form', [
   ('It\'s ___ the cheapest option on the market.', ['a lot', 'by far'], 1),
   ('The new bar is ___ as sweet as the old one.', ['nearly', 'much'], 0),
   ('This plan is ___ more expensive – only €1 more.', ['far', 'slightly'], 1),
   ('It\'s the ___ product we\'ve ever made.', ['popularest', 'most popular'], 1),
   ('Our delivery is ___ than theirs.', ['faster', 'more fast'], 0),
   ('It isn\'t ___ good as I expected.', ['so much', 'as'], 1)], note='Underline the correct option in each sentence.'),
   'This model is (<b>lighter</b> / more light) than the old one.'),
 'u8a9': E(gap("9 · Don't sell the drill", [('Two sellers → paragraph ___', ['b']), ('Keep it short → paragraph ___', ['d']), ('Customers buy results → paragraph ___', ['a'])],
   note='Write the letter of the paragraph (A–D).'), 'Three steps → paragraph <b>C</b>'),
 'u8a10': E(quiz("10 · Don't sell the drill – sell the hole", [
   ('In paragraph B, why is the second seller better?', ['He talks about benefits.', 'He is cheaper.', 'He knows more features.'], 0),
   ('In paragraph C, what is the first step of a good demo?', ['show all the features', 'give the price', 'find out what the customer needs'], 2),
   ('In paragraph C, how many features should you show?', ['all of them', 'two or three', 'ten'], 1),
   ('In paragraph D, how long did viewers watch an online demo, on average?', ['30 seconds', 'ten minutes', 'two and a half minutes'], 2)]),
   'In paragraph A, what do customers really buy? → <b>What the features do for them.</b>'),
 'u8a11': E(gap('11 · Words from the text', [('people who watch something → ___', ['viewers']), ('gets slower → slows ___', ['down']), ('change into other words → ___', ['translate'])]),
   'a tool for making holes → <b>drill</b>'),
 'u8a12': E(gap('12 · Features and benefits', [('And the bars are a bit ___ – forty grams instead of fifty.', ['smaller']), ('A smaller bar is the ___ snack.', ['perfect']),
   ('It also ___ we can keep the price under 2,000 won.', ['means']), ("That's much ___ than most fresh snacks.", ['longer']), ('So your stores ___ less food.', ['waste'])],
   note='means · less · waste · smaller · longer · perfect', audio='8.2'), "They're <b>less</b> sweet, because Korean customers told us they prefer that."),
 'u8L13': E(quiz('13 · Stress in compound nouns', [
   ('price point', ['price POINT', 'PRICE point'], 1), ('snack bar', ['SNACK bar', 'snack BAR'], 0), ('trade fair', ['trade FAIR', 'TRADE fair'], 1),
   ('customer service', ['CUSTOMER service', 'customer SERVICE'], 0), ('sales team', ['sales TEAM', 'SALES team'], 1)],
   note='Listen and choose the stressed word in each compound noun.', audio='8.3'), 'shelf life → <b>SHELF life</b>'),
 'u8a16': E(quiz('21 · A product description', [
   ('Teal: “With 10 g of protein and no added sugar, it keeps you going …”', ['a comparison', 'a call to action', 'features and benefits', 'a name and what it is'], 2),
   ('Amber: “It\'s less sweet than most snack bars, but just as tasty …”', ['a comparison', 'a call to action', 'features and benefits', 'a name and what it is'], 0),
   ('Purple: “Try all three flavours – now in Hanbit stores.”', ['a comparison', 'a call to action', 'features and benefits', 'a name and what it is'], 1)]),
   'Blue: “Meet the Verdeo Yuzu Bar …” → <b>a name and what it is</b>'),
 'u8a20': E(quiz('17 · The taste test', [
   ('Mr Park puts the bars in 200 stores.', YN, 1), ('Mr Park wants a box of the black rice bars.', YN, 0), ('Leo makes a mistake in English.', YN, 0),
   ('He thinks the bar is too sweet.', YN, 1), ('The test lasts three months.', YN, 0)], audio='8.4'), 'Mr Park tries the yuzu bar. → <b>Yes</b>'),
 'u8a21': E(quiz('18 · True or false?', [('Mr Park likes people who admit mistakes.', TF, 0), ('Yuna is not at the meeting.', TF, 1),
   ('Hanbit already sells the bars in twenty stores.', TF, 1), ('Ji-woo starts the presentation.', TF, 0)], note='Then do activity 19.', audio='8.4'), 'Mr Park has thirty minutes. → <b>False</b>'),
 'u8a22': E(gap('19 · What they say', [('What this ___ for your customers is a healthy snack.', ['means']),
   ('Our bar is ___ cheaper than the imported brands.', ['slightly', 'a bit', 'a little', 'much', 'far', 'a lot']), ("… but it's just as ___.", ['good', 'tasty']),
   ("It's the ___ one made for this market.", ['only', 'first', 'best']), ('Leave me a ___.', ['box', 'sample'])]), "It's <b>fresher</b> than I expected."),
 'u8can': cando('In a nutshell · Unit 8', ['describe a product and its features.', 'compare products with comparatives, superlatives and (not) as … as.', 'show big and small differences with much, slightly and by far.',
   'turn features into benefits for the customer.', 'give a short product demo and answer questions.', 'write a clear product description.']),
}

OVERVIEW = {
 'lead': 'Students learn to describe products, compare options with comparatives, superlatives and (not) as … as, explain features and benefits, and give a short product demo.',
 'glance': [('Topic', 'Products, services and product demos'),
   ('Vocabulary', 'Product features and descriptive adjectives: shelf life, price point, range, durable, user-friendly, eco-friendly …'),
   ('Grammar', 'Comparatives and superlatives with modifiers (much, slightly, by far) · (not) as … as'),
   ('Functional language', 'Explaining features and benefits; giving a product demo'), ('Pronunciation', 'Stress in compound nouns'),
   ('Reading', "Don't sell the drill – sell the hole"),
   ('Listening', '8.1 Three products · 8.2 Features and benefits · 8.3 Stress in compound nouns · 8.4 Connected, Episode 8'),
   ('Writing', 'A product description (100–120 words)'), ('Real-world task', 'The two-minute demo'),
   ('CEFR (B1+)', 'Can describe and compare familiar products; can present the main advantages of a product and answer straightforward questions about it.')],
 'plan': [('Lesson 1', 'Opener (pp. 86–87) · Vocabulary (p. 88) · Grammar (p. 89)'), ('Lesson 2', 'Reading (p. 90) · Functional language and pronunciation (p. 91) · Connected, Episode 8: activities 16–17 (p. 92)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 93) · Real-world task (p. 94) · In a nutshell (p. 95)')],
 'short': 'Set the reading (p. 90) and the product description (activity 23) as homework. In the task, groups can cut each demo to one minute if time is short.',
 'before': ['Bring two or three everyday products to class (a pen, a phone case, a water bottle) for comparisons.', 'Print Photocopiable 15 (product cards) for the real-world task.', 'Optional: bring a snack for a real "taste test"!'],
 'warmer': ('Warmer · Better or worse?', '<p>Hold up two objects (e.g. two pens). Students compare them in as many ways as they can in one minute: <i>This one is lighter. That one is more expensive.</i> The pair with the most correct sentences wins.</p>'),
}

PAGES = {
 '86': {'title': 'Opener · Made for you', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a product display, snack bars, packaging, a supermarket. Ask: <i>What do you look at first when you buy a snack: the price, the brand, the ingredients?</i></p>"),
   it('1b', 'Read the product card', 'Individual · 3 min', 3, A('EX three · 1 40 g  2 nine months  3 recyclable paper') + X('FOCUS', 'Pre-teach <i>shelf life</i> and <i>range</i>. Both come back on p. 88.')),
   it('1c', 'Your favourite product', 'Pairs · 4 min', 4, "<p>Students describe a product they love and say why. Collect adjectives on the board – they will need them on p. 88.</p>")]},
 '87': {'title': 'Opener · Three products', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 8.1', 6, A('<b>EX Chair</b> the old model · slightly more expensive · you can sit well all day<br><b>B Cloud plan</b> the big names · just as secure · you never have to delete your photos<br><b>C Headphones</b> the basic ones · not as cheap · you can work without distractions')),
   it('2b', 'Which one?', 'Pairs · 4 min', 4, "<p>Students choose one product to buy and justify it. Listen for comparatives – don't correct yet.</p>"),
   bx('st', 'Audioscript 8.1', "<p>Highlight the pattern <i>feature → which means / so → benefit</i>. It is the key idea of this unit.</p>")]},
 '88': {'title': 'Vocabulary · Product features', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Go through the table. Students find one product in the room for each adjective. Drill the stress: <i>DUrable</i>, <i>user-FRIENDly</i>, <i>eco-FRIENDly</i>.</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('EX feature c · 1 f  2 a  3 h  4 b  5 g  6 d  7 e')),
   it(4, 'A product review', 'Individual · 5 min', 5, A('EX durable · 1 user-friendly  2 money  3 feature  4 benefit  5 eco-friendly')),
   it(5, 'Describe a product', 'Pairs · 5 min', 5, "<p>Students describe an object without naming it; the partner guesses. They must use three words from the table.</p>"),
   bx('bc', 'Business culture · Quality and price', "<p>In some markets, a high price signals quality and customers distrust cheap products; in others, value for money is everything. Ask: <i>In your country, do people pay more for a famous brand or for a local product?</i></p>")]},
 '89': {'title': 'Grammar · Much better, slightly cheaper', 'items': [
   it(6, 'Comparing', 'Individual → pairs · 6 min', 6, A('EX -er · 1 more  2 the + -est  3 much  4 less sweet  5 the best') + X('CONCEPT CHECK', '<i>It\'s slightly more expensive.</i> Is the difference big or small? (small) <i>It\'s by far the best.</i> Is it a little or a lot better than the others? (a lot)')),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A('EX lighter · 1 by far  2 nearly  3 slightly  4 most popular  5 faster  6 as')),
   it(8, 'Compare', 'Pairs · 5 min', 5, "<p>Students compare the three phones in the table with at least five sentences using modifiers.</p>" + X('MODEL', 'The X2 is slightly more expensive than the X1, but its battery is a bit better. The Pro is by far the most expensive phone and has by far the best camera. The X1 isn\'t as heavy as the Pro. The X2 is nearly as light as the X1.')),
   bx('ul', 'Modifiers', "<p>Big difference: <i>much, far, a lot</i> · small difference: <i>slightly, a bit, a little</i> · superlatives: <i>by far, easily</i>. Note: <i>very</i> is not used with comparatives (<i>very cheaper</i> ✗).</p>")]},
 '90': {'title': "Reading · Don't sell the drill", 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Write <i>drill</i> on the board with a picture. Ask: <i>Why do people buy a drill?</i> Lead to: <i>They want a hole – or a picture on the wall.</i></p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('EX Three steps C · 1 Two sellers B  2 Keep it short D  3 Customers buy results A')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A('EX what the features do for them · 1 He talks about benefits.  2 find out what the customer needs  3 two or three  4 two and a half minutes')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX drill · 1 viewers  2 slows down  3 translate') + X('DISCUSSION', 'Use <b>Over to you</b>: students translate three features of their own product into benefits.'))]},
 '91': {'title': 'Functional language · What this means for you is …', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Students sort the expressions into the stages of a demo. Ask: <i>Which phrase turns a feature into a benefit?</i> (<i>which means …, so you can …, what this means for you is …</i>)</p>"),
   it(12, 'Features and benefits', 'Individual → pairs · 6 min · Audio 8.2', 6, A('EX less · 1 smaller  2 perfect  3 means  4 longer  5 waste')),
   it(13, 'Stress in compound nouns', 'Individual · 4 min · Audio 8.3', 4, A('EX SHELF life · The first word is stressed in all five: PRICE point, SNACK bar, TRADE fair, CUSTOMER service, SALES team.') + X('TIP', 'Contrast: a <i>GREEN house</i> (a plant house) vs a <i>green HOUSE</i> (a house that is green).')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 8.3', 3, "<p>Pairs make sentences with six compound nouns from the unit and check the stress.</p>"),
   it(15, 'Mini-demo', 'Pairs · 8 min', 8, "<p>Students choose an object from their bag and give a one-minute demo with two features and two benefits.</p>" + X('MIXED ABILITY', 'Weaker students write their benefit sentences first; stronger students take a "tough customer" question.'))]},
 '92': {'title': 'Connected · Episode 8: The taste test', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> After the wrong delivery, the Korean bars arrived on time, and Leo moved to Seoul for six months to lead the launch. The bars are selling well in Yuna's five test stores. For a bigger order she needs Hanbit's category manager, Mr Park, who decides which products go into the stores.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: Mr Park looks serious, maybe difficult. Students predict his first question.</p>"),
   it(17, 'The taste test', 'Individual · 4 min · Audio 8.4', 4, A('Ticked: EX, 2, 3, 5 · Not ticked: 1 (twenty stores, not 200), 4 (he says it\'s fresher than he expected)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 8.4', 5, A('EX F – fifteen minutes · 1 T  2 F – she is at the meeting  3 F – only in five test stores  4 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX fresher · 1 means  2 slightly  3 good  4 only  5 box') + X('LANGUAGE NOTE', 'Ask: <i>What was wrong with "by far the only one"?</i> (<i>by far</i> goes with a superlative: <i>by far the best</i>. <i>The only one</i> is not a superlative.)')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: Ji-woo lets him taste first and gives clear benefits; Leo admits his mistake with humour and Mr Park likes honesty.</p>")]},
 '93': {'title': 'Writing · A product description', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Do you read product descriptions online? What makes you click \"buy\"?</i></p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('EX blue d · 1 teal c  2 amber a  3 purple b')),
   it(22, 'Persuasive language', 'Pairs · 4 min', 4, A('EX keeps you going between meals · fits in any pocket · means you can eat half now and half later')),
   it(23, 'Write a description', 'Individual · 15 min', 15, "<p>Students describe the product in the notes in 100–120 words. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (3 features + benefits) · Language (comparatives, modifiers) · Organisation (4 parts) · Style (short, positive). Mark out of 5 each.') + X('MODEL ANSWER', "Meet the AirLite backpack – the perfect bag for people who travel for work. At just 900 grams, it's much lighter than most laptop bags, which weigh about 1.5 kilos, so your shoulders won't hurt after a long day. The padded pocket fits a 16-inch laptop, which means your computer is always safe. The bag is waterproof, so you can walk in the rain without worry, and it's made from recycled bottles, so it's kind to the planet too. With a five-year guarantee, it's by far the best value in its price range at only €79. Order yours today and travel light!"))]},
 '94': {'title': 'Real-world task · The two-minute demo', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario. Groups of three. Hand out the product cards (Photocopiable 15) or let groups invent a product.</p>"),
   it(24, 'Prepare', 'Groups · 10 min', 10, "<p>Groups choose three features, write a benefit for each and one comparison with a competitor. Go through the EX row first.</p>"),
   it(25, 'Present', 'Groups · 12 min', 12, "<p>Each group gives a two-minute demo. A \"tough buyer\" from another group asks two questions.</p>" + X('MIXED ABILITY', 'Give each group member one feature to present.')),
   it(26, 'Feedback', 'Groups · 5 min', 5, "<p>The class gives stars. Would they buy the product? Why (not)?</p>")]},
 '95': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students compare two cities, two jobs and two phones with modifiers.</p><p><b>Self-assessment.</b> Students complete the table honestly. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 15</b> (product cards) to repeat the task and <b>Photocopiable 16</b> (Comparison match-up) for grammar practice. The Unit 8 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 15 · Real-world task (SB p. 94)', 'Product cards', 'Cut out the cards. Each group presents one product.',
   [('SmartBottle', 'A water bottle that reminds you to drink. Keeps water cold for 24 h. €39.', 'which means … · so you can …'),
    ('DeskBike', 'A small bike under your desk. Silent, folds away, counts calories. €149.', "It's much … than … · What this means for you is …"),
    ('SnackBox Office', 'A monthly box of 40 healthy snacks for teams. Free delivery. €59 / month.', "It's by far the … · It's just as … as …"),
    ('Tough buyer card', 'Ask: Why is it so expensive? · What makes it different? · Who is it for?', "That's a good question. …")]),
 'b': ('Photocopiable 16 · Grammar (after SB p. 89)', 'Comparison match-up', 'Cut up the cards. Students match the two halves of each sentence.',
   [('This model is much', 'lighter than the old one.'), ("It's by far", 'the best value on the market.'), ('The new bar is nearly', 'as sweet as the original.'),
    ("It isn't as", 'cheap as the basic model.'), ("It's slightly", 'more expensive, but far better.'), ('Our delivery is a lot', 'faster than theirs.'),
    ("It's the most", "durable bag we've ever made."), ('The app is easily', 'the most user-friendly.'), ('This plan is a bit', 'cheaper than last year.'), ("It's just as", 'secure as the big names.')]),
}

TEST = {
 'title': 'Products & Services',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['The ___ life of the crackers is nine months.', 'Our ___ includes six bars and three crackers.', 'Good value for ___.', 'The app is very user-___.',
    "The bag is very ___ – it's ten years old.", 'A useful ___ is the resealable pack.', 'The ___ is that it stays fresh.', 'Our main ___ launched a new bar.'],
   'shelf · range · money · friendly · durable · feature · benefit · competitor'),
 'B': ('Grammar', 'Choose the correct form.', 10,
   ['This one is (lighter / more light).', "It's (by far / much) the cheapest.", "It's (slightly / very) more expensive.", "It isn't (as / so much) good as the old one.",
    "It's the (most / more) popular flavour.", 'Our prices are (much / by far) lower.', "It's (the best / the most good) option.", 'The new model is (far / very) better.',
    "It's (nearly / slightly) as fast as the Pro.", 'This is (easier / more easy) to use.'],
   'lighter · by far · slightly · as · most · much · the best · far · nearly · easier'),
 'C': ('Functional language', 'Complete the demo expressions.', 6,
   ['Let me ___ you how it works.', 'It has a long battery life, ___ means you can work all day.', "What this means for ___ is less waste.", 'It\'s light, ___ you can take it anywhere.',
    "That's a good ___.", 'Any ___ questions?'],
   'show · which · you · so · question · more'),
 'D': ('Reading', 'Read SB p. 90 again. True (T) or false (F)?', 6,
   ['Customers buy what features do for them.', 'The first seller talks about benefits.', 'A good demo starts with the customer\'s needs.',
    'You should show all the features.', '"Which means that …" helps to explain benefits.', 'Online viewers watch demos for ten minutes.'],
   '1 T  2 F – the second seller  3 T  4 F – two or three  5 T  6 F – about two and a half minutes'),
 'E': ('Writing', 'Write a product description (100–120 words) for a product you use every day.', 10),
 'writing_crit': [('Content', 'What it is, 3 features + benefits', 3), ('Language', 'Comparatives and modifiers', 3), ('Vocabulary', 'Product vocabulary', 2), ('Organisation', 'Clear parts; call to action', 2)],
 'model': "Meet the FlexDesk – a standing desk for small offices and home workers. It goes up and down at the touch of a button, so you can change position every hour and feel much less tired. It's slightly smaller than most standing desks, which means it fits in any room. The top is made from recycled wood, and the motor is by far the quietest in its price range. It isn't as cheap as a normal desk, but your back will thank you. Order today and get free delivery and a two-year guarantee.",
}
