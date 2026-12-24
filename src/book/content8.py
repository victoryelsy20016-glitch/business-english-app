"""Unit 8 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']
NA = ['Nouns', 'Adjectives']

PH12 = ['your stores waste less food', 'a bit smaller', 'we can keep the price under two thousand won', "That's much longer than", 'a smaller bar is the perfect snack']
def E(d, eg):
    d['eg'] = eg
    return d

TRACKS = [
 {'id': '8.1', 'title': 'Three products', 'src': '', 'script':
  
  "SPEAKER 1: This is our new office chair. It's slightly more expensive than the old model, but it's far more comfortable. You can adjust everything – the height, the back, the arms – which means you can sit well all day.\n"
  "SPEAKER 2: These headphones aren't as cheap as the basic ones, but the noise cancellation is much better. So you can work on a plane or in a busy office without any distractions. They're also the lightest headphones we've ever made.\n"
  "SPEAKER 3: Our cloud storage plan is the best value on the market. You get two terabytes for the price of one, and it's just as secure as the big names. So you never have to delete your photos again."},
 {'id': '8.2', 'title': 'Features and benefits', 'src': '', 'script':
  "JI-WOO: So, Yuna, these are our three Korean flavours: sesame and ginger, yuzu, and black rice.\n"
  "YUNA: Interesting. How are they different from the bars you sell in Brazil?\n"
  "JI-WOO: They're less sweet, because Korean customers told us they prefer that. And the bars are a bit smaller – forty grams instead of fifty.\n"
  "YUNA: Why smaller?\n"
  "JI-WOO: People here eat them between meals, so a smaller bar is the perfect snack. It also means we can keep the price under two thousand won.\n"
  "YUNA: That's important for us. And the shelf life?\n"
  "JI-WOO: Nine months. That's much longer than most fresh snacks, so your stores waste less food."},
 {'id': '8.3', 'title': 'Stress in compound nouns', 'src': '', 'script':
  
  "EX SHELF life · 1 PRICE point · 2 healthy SNACK · 3 TRADE fair · 4 CUSTOMER service · 5 new FLAVOUR\n"
  "EX The shelf life is nine months. 1 What's the price point? 2 It's a healthy snack. 3 We met at a trade fair. 4 Call customer service. 5 We have a new flavour."},
 {'id': '8.4', 'title': 'Connected · Ep. 8: The taste test', 'src': '', 'script':
  
  "YUNA: Thank you for coming, Leo, Ji-woo. The bars are selling well in my five test stores, but for a bigger order I need my boss. Our category manager, Mr Park, will join us in a minute. He's … not easy to impress.\n"
  "LEO: Then let's keep it simple. Ji-woo, would you like to start?\n"
  "[Mr Park comes in]\n"
  "MR PARK: Good afternoon. I have fifteen minutes. Tell me why Hanbit needs more of your snack bars.\n"
  "JI-WOO: Of course. This is our yuzu bar. Please try it.\n"
  "MR PARK: Hm. It's … good. It's fresher than I expected.\n"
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
 'u8a3': E(quiz('3 · Nouns and adjectives', [('compact', NA, 1), ('shelf life', NA, 0), ('eco-friendly', NA, 1), ('range', NA, 0),
   ('benefit', NA, 0), ('lightweight', NA, 1), ('ingredients', NA, 0), ('user-friendly', NA, 1)],
   note='Write the words in the correct column: nouns (a / the …) or adjectives (It\'s …).'), 'feature → <b>Nouns</b> · durable → <b>Adjectives</b>'),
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
 'u8a7': E(gap('7 · Find the mistake', [('The new model is by far cheaper than the Pro. → ___', ['much cheaper', 'far cheaper', 'a lot cheaper', 'much', 'far', 'a lot']),
   ("It's the popularest flavour in Korea. → ___", ['most popular', 'the most popular']), ("This plan is slightly more cheaper than last year's. → ___", ['cheaper', 'slightly cheaper']),
   ('Our delivery is faster that theirs. → ___', ['than', 'faster than']), ("It's the lighter bag we've ever made. → ___", ['lightest', 'the lightest']),
   ("The basic model isn't as fast like the Pro. → ___", ['as', 'as fast as'])],
   note='Each sentence has one mistake. Write the correct word or words.'), 'This bar is <s>more healthy</s> than a chocolate bar. → <b>healthier</b>'),
 'u8a9': E(gap("9 · Don't sell the drill", [('… mentions how long people watch a demo? → paragraph ___', ['d']), ('… uses a famous example from a professor? → paragraph ___', ['a']),
   ('… compares two sellers talking about the same feature? → paragraph ___', ['b']), ('… says you should not show every feature? → paragraph ___', ['c'])],
   note='Which paragraph (A–D) …? Write the letter.'), '… gives two phrases you can use to explain a benefit? → paragraph <b>C</b>'),
 'u8a10': E(quiz("10 · True or false?", [("The second seller speaks the customer's language.", TF, 0), ('A good demo shows every feature.', TF, 1),
   ('The professor says customers want the drill.', TF, 1), ('First, find out what the customer needs.', TF, 0), ('You should show a clear benefit early.', TF, 0)],
   note='Read the text on page 90 again.'), 'The two sellers talk about different features. → <b>False</b>'),
 'u8a11': E(gap('11 · Words from the text', [('people who watch something → ___', ['viewers']), ('gets slower → slows ___', ['down']), ('change into other words → ___', ['translate'])]),
   'a tool for making holes → <b>drill</b>'),
 'u8a12': E(quiz('12 · Features and benefits', [('And the bars are (1) ___ – forty grams instead of fifty.', PH12, 1),
   ('People here eat them between meals, so (2) ___.', PH12, 4), ('It also means (3) ___.', PH12, 2),
   ('Nine months. (4) ___ most fresh snacks, …', PH12, 3), ('… so (5) ___.', PH12, 0)],
   note='Choose the phrase from the box for each gap. Then listen and check.', audio='8.2'), "They're less sweet, ___. → <b>because Korean customers told us they prefer that</b>"),
 'u8L13': E(quiz('13 · Stress in compound nouns', [
   ('price point', ['price POINT', 'PRICE point'], 1), ('snack bar', ['SNACK bar', 'snack BAR'], 0), ('trade fair', ['trade FAIR', 'TRADE fair'], 1),
   ('customer service', ['CUSTOMER service', 'customer SERVICE'], 0), ('sales team', ['sales TEAM', 'SALES team'], 1)],
   note='Listen and choose the stressed word in each compound noun.', audio='8.3'), 'shelf life → <b>SHELF life</b>'),
 'u8a16': E(gap('21 · A product description', [('___ and no added sugar, it keeps you going between meals.', ['with 10 g of protein', 'with 10g of protein', 'with 10 grams of protein']),
   ('___ fits in any pocket.', ['the 40 g size', 'the 40g size']), ('… and ___ means you can eat half now and half later.', ['the resealable paper pack']),
   ("It's ___ most snack bars, but just as tasty.", ['less sweet than']), ('___ – now in Hanbit stores and online.', ['try all three flavours', 'try all three flavors'])],
   note='the resealable paper pack · Try all three flavours · a light, fresh snack · With 10 g of protein · less sweet than · The 40 g size'),
   'Meet the Verdeo Yuzu Bar – <b>a light, fresh snack</b> made for busy days in Seoul.'),
 'u8a20': E(gap('17 · Who says it?', [('"Recyclable paper, and the pack closes again." → ___', ['j', 'ji-woo', 'jiwoo']), ('"Every company says \'healthy\'." → ___', ['p', 'mr park', 'park']),
   ('"Then let\'s keep it simple." → ___', ['l', 'leo']), ('"Five stores isn\'t enough, Yuna." → ___', ['p', 'mr park', 'park']), ('"Yes, Mr Park." → ___', ['y', 'yuna']),
   ('"You won\'t regret it." → ___', ['l', 'leo'])], note='Listen. Write Y (Yuna), L (Leo), J (Ji-woo) or P (Mr Park).', audio='8.4'), '"He\'s … not easy to impress." → <b>Y</b>'),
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
   it(3, 'Nouns and adjectives', 'Individual · 4 min', 4, A('EX feature (noun) · durable (adjective) · Nouns: shelf life, range, benefit, ingredients · Adjectives: compact, eco-friendly, lightweight, user-friendly') + X('TIP', 'Students test each word in the frames: <i>a / the … </i> (noun) or <i>It\'s …</i> (adjective).')),
   it(4, 'A product review', 'Individual · 5 min', 5, A('EX durable · 1 user-friendly  2 money  3 feature  4 benefit  5 eco-friendly')),
   it(5, 'Describe a product', 'Pairs · 5 min', 5, "<p>Students describe an object without naming it; the partner guesses. They must use three words from the table.</p>"),
   bx('bc', 'Business culture · Quality and price', "<p>In some markets, a high price signals quality and customers distrust cheap products; in others, value for money is everything. Ask: <i>In your country, do people pay more for a famous brand or for a local product?</i></p>")]},
 '89': {'title': 'Grammar · Much better, slightly cheaper', 'items': [
   it(6, 'Comparing', 'Individual → pairs · 6 min', 6, A('EX -er · 1 more  2 the + -est  3 much  4 less sweet  5 the best') + X('CONCEPT CHECK', '<i>It\'s slightly more expensive.</i> Is the difference big or small? (small) <i>It\'s by far the best.</i> Is it a little or a lot better than the others? (a lot)')),
   it(7, 'Find the mistake', 'Individual · 5 min', 5, A('EX more healthy → healthier · 1 by far → much / far / a lot  2 popularest → most popular  3 more cheaper → cheaper  4 that → than  5 lighter → lightest  6 like → as') + X('LANGUAGE NOTE', '<i>By far</i> goes with superlatives (<i>by far the cheapest</i>), not with comparatives.')),
   it(8, 'Compare', 'Pairs · 5 min', 5, "<p>Students compare the three phones in the table with at least five sentences using modifiers.</p>" + X('MODEL', 'The X2 is slightly more expensive than the X1, but its battery is a bit better. The Pro is by far the most expensive phone and has by far the best camera. The X1 isn\'t as heavy as the Pro. The X2 is nearly as light as the X1.')),
   bx('ul', 'Modifiers', "<p>Big difference: <i>much, far, a lot</i> · small difference: <i>slightly, a bit, a little</i> · superlatives: <i>by far, easily</i>. Note: <i>very</i> is not used with comparatives (<i>very cheaper</i> ✗).</p>")]},
 '90': {'title': "Reading · Don't sell the drill", 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Write <i>drill</i> on the board with a picture. Ask: <i>Why do people buy a drill?</i> Lead to: <i>They want a hole – or a picture on the wall.</i></p>"),
   it(9, 'Which paragraph?', 'Individual · 4 min', 4, A('EX C · 1 D  2 A  3 B  4 C') + X('TIP', 'Paragraph C is used twice. Tell weaker students before they start.')),
   it(10, 'True or false?', 'Individual · 5 min', 5, A('EX F – the same feature · 1 T  2 F – only two or three  3 F – they want a hole (or a picture on the wall)  4 T  5 T')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX drill · 1 viewers  2 slows down  3 translate') + X('DISCUSSION', 'Use <b>Over to you</b>: students translate three features of their own product into benefits.'))]},
 '91': {'title': 'Functional language · What this means for you is …', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Students sort the expressions into the stages of a demo. Ask: <i>Which phrase turns a feature into a benefit?</i> (<i>which means …, so you can …, what this means for you is …</i>)</p>"),
   it(12, 'Features and benefits', 'Individual → pairs · 6 min · Audio 8.2', 6, A("EX because Korean customers told us they prefer that · 1 a bit smaller  2 a smaller bar is the perfect snack  3 we can keep the price under two thousand won  4 That's much longer than  5 your stores waste less food") + X('FOCUS', 'Ask: <i>Which phrases give a feature? Which give a benefit?</i> (Features: smaller, longer shelf life. Benefits: the perfect snack, a low price, less waste.)')),
   it(13, 'Stress in compound nouns', 'Individual · 4 min · Audio 8.3', 4, A('EX SHELF life · The first word is stressed in all five: PRICE point, SNACK bar, TRADE fair, CUSTOMER service, SALES team.') + X('TIP', 'Contrast: a <i>GREEN house</i> (a plant house) vs a <i>green HOUSE</i> (a house that is green).')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 8.3', 3, "<p>Pairs make sentences with six compound nouns from the unit and check the stress.</p>"),
   it(15, 'Mini-demo', 'Pairs · 8 min', 8, "<p>Students choose an object from their bag and give a one-minute demo with two features and two benefits.</p>" + X('MIXED ABILITY', 'Weaker students write their benefit sentences first; stronger students take a "tough customer" question.'))]},
 '92': {'title': 'Connected · Episode 8: The taste test', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> After the wrong delivery, the Korean bars arrived on time, and Leo moved to Seoul for six months to lead the launch. The bars are selling well in Yuna's five test stores. For a bigger order she needs Hanbit's category manager, Mr Park, who decides which products go into the stores.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: Mr Park looks serious, maybe difficult. Students predict his first question.</p>"),
   it(17, 'Who says it?', 'Individual · 4 min · Audio 8.4', 4, A('EX Y · 1 J  2 P  3 L  4 P  5 Y  6 L')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 8.4', 5, A('EX F – fifteen minutes · 1 T  2 F – she is at the meeting  3 F – only in five test stores  4 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX fresher · 1 means  2 slightly  3 good  4 only  5 box') + X('LANGUAGE NOTE', 'Ask: <i>What was wrong with "by far the only one"?</i> (<i>by far</i> goes with a superlative: <i>by far the best</i>. <i>The only one</i> is not a superlative.)')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: Ji-woo lets him taste first and gives clear benefits; Leo admits his mistake with humour and Mr Park likes honesty.</p>")]},
 '93': {'title': 'Writing · A product description', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Do you read product descriptions online? What makes you click \"buy\"?</i></p>"),
   it(21, 'Complete the product page', 'Individual · 3 min', 3, A('EX a light, fresh snack · 1 With 10 g of protein  2 The 40 g size  3 the resealable paper pack  4 less sweet than  5 Try all three flavours') + X('FOCUS', 'Elicit the four parts of the page: a name and what it is, features and benefits, a comparison, a call to action. Students use them in activity 23.')),
   it(22, 'Persuasive language', 'Pairs · 4 min', 4, A('EX keeps you going between meals · fits in any pocket · means you can eat half now and half later')),
   it(23, 'Write a description', 'Individual · 15 min', 15, "<p>Students describe the product in the notes in 100–120 words. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (3 features + benefits) · Language (comparatives, modifiers) · Organisation (4 parts) · Style (short, positive). Mark out of 5 each.') + X('MODEL ANSWER', "Meet the AirLite backpack – the perfect bag for people who travel for work. At just 900 grams, it's much lighter than most laptop bags, which weigh about 1.5 kilos, so your shoulders won't hurt after a long day. The padded pocket fits a 16-inch laptop, which means your computer is always safe. The bag is waterproof, so you can walk in the rain without worry, and it's made from recycled bottles, so it's kind to the planet too. With a five-year guarantee, it's by far the best value in its price range at only €79. Order yours today and travel light!"))]},
 '94': {'title': 'Real-world task · The two-minute demo', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario. Groups of three. Hand out the product cards (Photocopiable 15) or let groups invent a product.</p>"),
   it(24, 'Prepare', 'Groups · 10 min', 10, "<p>Groups choose three features, write a benefit for each and one comparison with a competitor. Go through the EX row first.</p>"),
   it(25, 'Present', 'Groups · 12 min', 12, "<p>Each group gives a two-minute demo. A \"tough buyer\" from another group asks two questions.</p>" + X('MIXED ABILITY', 'Give each group member one feature to present.')),
   it(26, 'Vote', 'Groups · 5 min', 5, "<p>Each student votes for one demo (not their own) and writes the best benefit they heard. Count the votes on the board. Ask the winning group: <i>What made your demo work?</i></p>" + X('MIXED ABILITY', 'Ask each student to give one reason for their vote, using <i>much / slightly / by far</i>.'))]},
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
   [('This model is much', 'lighter than the old one.'),
    ("It's by far", 'the best value on the market.'),
    ('The new bar is nearly', 'as sweet as the original.'),
    ("It isn't as", 'cheap as the basic model.'),
    ("It's slightly", 'more expensive, but far better.'),
    ('Our delivery is a lot', 'faster than theirs.'),
    ("It's the most", "durable bag we've ever made."),
    ('The app is easily', 'the most user-friendly.'),
    ('This plan is a bit', 'cheaper than last year.'),
    ("It's just as", 'secure as the big names.')],
   {'note': 'Other combinations are possible: accept any that is correct and makes sense.'}),
}

TEST = {
 'title': 'Products & Services',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['The ___ life of the crackers is nine months.',
    'Our ___ includes six bars and three crackers.',
    "It's good value for ___.",
    'The app is very user-___.',
    'The bag is very ___ – it still looks new after ten years.',
    'A useful ___ is the resealable pack.',
    'The ___ is that it stays fresh.',
    'Our main ___ launched a new bar.'],
   'shelf · range · money · friendly · durable · feature · benefit · competitor'),
 'B': ('Grammar', 'Underline the correct option in each sentence.', 10,
   ['This one is (more light / lighter).',
    "It's (by far / much) the cheapest.",
    "It's (very / slightly) more expensive.",
    "It isn't (as / so much) good as the old one.",
    "It's the (more / most) popular flavour.",
    'Our prices are (by far / much) lower.',
    "It's (the best / the most good) option.",
    'The new model is (far / very) better.',
    "It's (slightly / nearly) as fast as the Pro.",
    'This is (easier / more easy) to use.'],
   'lighter · by far · slightly · as · most · much · the best · far · nearly · easier'),
 'C': ('Functional language', 'Complete the demo expressions.', 6,
   ['Let me ___ you how it works.',
    'It has a long battery life, ___ means you can work all day.',
    'What this means for ___ is less waste.',
    "It's light, ___ you can take it anywhere.",
    "That's a good ___.",
    'How does that ___?'],
   'show · which · you · so · question · sound'),
 'D': ('Reading', 'Read SB p. 90 again. True (T) or false (F)?', 6,
   ['Customers buy what features do for them.',
    'The first seller talks about benefits.',
    'You should show all the features.',
    "A good demo starts with the customer's needs.",
    '"Which means that …" helps to explain benefits.',
    'Online viewers watch demos for ten minutes.'],
   '1 T  2 F – the second seller  3 F – only two or three  4 T  5 T  6 F – about two and a half minutes'),
 'E': ('Writing', 'Write a product description (80–100 words) for a product you use every day.', 10),
 'writing_crit': [('Content', 'What it is, 3 features + benefits', 3), ('Language', 'Comparatives and modifiers', 3), ('Vocabulary', 'Product vocabulary', 2), ('Organisation', 'Clear parts; call to action', 2)],
 'model': "Meet the FlexDesk – a standing desk for small offices and home workers. It goes up and down at the touch of a button, so you can change position every hour and feel much less tired. It's slightly smaller than most standing desks, which means it fits in any room. The top is made from recycled wood, and the motor is by far the quietest in its price range. It isn't as cheap as a normal desk, but your back will thank you. Order today and get free delivery and a two-year guarantee.",
}
