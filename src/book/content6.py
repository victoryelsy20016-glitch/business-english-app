"""Unit 6 · app data (tracks, interactive exercises) and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

TRACKS = [
 {'id': '6.1', 'title': 'Business travellers', 'src': '', 'script':
  "SARA: I fly to Frankfurt every month for work. My tip? Always check in online the night before. If you check in online, you can choose a good seat and you don't have to queue at the airport.\n"
  "KENJI: When I visit clients in Mexico, I always take a small gift from my city in Japan. If you bring a gift, people remember you. But never bring anything too expensive – it can make people uncomfortable.\n"
  "AMARA: I organise conferences, so I'm always on the road. The worst thing is a cancelled flight. If my flight is cancelled, I call the hotel first, not the airline. Hotels fill up fast during a big event!\n"
  "DAVID: I hate jet lag. When I fly to Asia, I set off on a morning flight and stay awake until ten p.m. local time. If you go to bed early, you wake up at three in the morning – every night for a week!"},
 {'id': '6.2', 'title': 'Small talk at the trade fair', 'src': '', 'script':
  "YUNA: Hello! You're from Verdeo, aren't you? I'm Yuna Seo, from Hanbit Foods.\n"
  "LEO: Nice to meet you, Yuna. Leo Martins.\n"
  "YUNA: Is this your first time in Busan?\n"
  "LEO: It is, yes. I got in on Sunday night.\n"
  "YUNA: Where are you staying?\n"
  "LEO: Near Haeundae Beach. Can you recommend anywhere to eat?\n"
  "YUNA: If you like fish, you should try Jagalchi market. And if you like spicy food, you'll love dwaeji gukbap – it's a pork soup. It's a Busan speciality.\n"
  "LEO: That sounds great. I'll definitely try it. And how's the fair going for Hanbit?\n"
  "YUNA: Very busy! Actually, we're looking for new plant-based brands. If you have a minute, I'd love to hear about your bars.\n"
  "LEO: Of course. Here's my card – and a sample."},
 {'id': '6.3', 'title': 'Linking sounds', 'src': '', 'script':
  "1 check in · 2 pick it up · 3 get on a plane · 4 set off early · 5 drop it off · 6 look around\n"
  "1 We need to check in at six. 2 Can you pick it up at the airport? 3 Let's get on the plane. 4 We'll set off early. 5 I'll drop it off at the hotel. 6 If you have time, look around the old town."},
 {'id': '6.4', 'title': 'Connected · Ep. 6: Lost in Busan', 'src': '', 'script':
  "HANA: Leo! There you are! I called you ten times last night.\n"
  "LEO: Sorry, Hana. My phone died on the plane. And when I got to the baggage hall, my suitcase wasn't there. It's in Tokyo!\n"
  "HANA: Oh no! So how did you get to the hotel?\n"
  "LEO: I tried to walk. Big mistake. It was dark, it was raining and I had no map. In the end, a taxi driver picked me up – and he spoke Portuguese! He lived in São Paulo for two years.\n"
  "HANA: Only you, Leo. … And that's a nice shirt.\n"
  "LEO: Hotel shop. If the airline doesn't find my bag today, I'll have to buy a suit too.\n"
  "HANA: Don't worry. If they find it, they'll drop it off at your hotel. Now – are you ready? Ji-woo is waiting at the café.\n[At the café: the interview]\n"
  "LEO: So, Ji-woo, what will you do if a big event goes wrong on the day?\n"
  "JI-WOO: Stay calm first. Last year a pipe broke at our launch venue two hours before the guests arrived. I found a rooftop restaurant, sent new invitations and called everyone. We started only thirty minutes late.\n"
  "LEO: Impressive. And if you join Verdeo, what will you do in your first month?\n"
  "JI-WOO: I'll visit every shop near the big office buildings – and I'll take your bars with me.\n[After the interview]\n"
  "HANA: Well?\n"
  "LEO: If Min-jun is half as good as Ji-woo, we'll have a difficult decision.\n"
  "HANA: He isn't. He arrived an hour late and didn't apologise.\n"
  "LEO: Then I think we've found our marketing assistant.\n[Ji-woo comes back with a phone]\n"
  "JI-WOO: Sorry … Hello? … Leo, it's for you. It's your hotel. Your suitcase has arrived from Tokyo!\n"
  "LEO: Busan, I love you."},
]

EX = {
 'u6a1b': gap("1b · Leo's itinerary", [('1. Leo changes planes in ___.', ['tokyo']), ('2. He stays at the hotel for ___ nights.', ['4', 'four']),
   ("3. Verdeo's stand at the fair is ___.", ['b14', 'b 14', 'stand b14']), ('4. The interviews are on Monday at ___.', ['10', '10.00', '10:00', '10 am', '10 a.m.', 'ten'])],
   note="Use Leo's itinerary on page 62."),
 'u6L2a': quiz('2a · Business travellers', [
   ("What is Sara's tip?", ['Arrive at the airport early.', 'Check in online the night before.', 'Always travel with hand luggage.'], 1),
   ('Why does Kenji take a gift?', ['People remember him.', 'It is a rule in Mexico.', 'His company pays for it.'], 0),
   ('What does Amara do when her flight is cancelled?', ['She calls the airline.', 'She takes a train.', 'She calls the hotel first.'], 2),
   ('What is David\'s problem?', ['He hates flying.', 'Jet lag.', 'Lost luggage.'], 1),
   ('What does David do to avoid it?', ['He goes to bed early.', 'He takes a morning flight and stays awake until 10 p.m.', 'He sleeps on the plane.'], 1)],
   note='Listen to four business travellers and choose the correct answer.', audio='6.1'),
 'u6a3': gap('3 · Travel and events', [('1. boarding pass → ___', ['d']), ('2. connecting flight → ___', ['f']), ('3. jet lag → ___', ['a']), ('4. itinerary → ___', ['g']),
   ('5. venue → ___', ['b']), ('6. catering → ___', ['h']), ('7. guest list → ___', ['c']), ('8. stand → ___', ['e'])],
   note='a tiredness after a long flight · b the place where an event happens · c the names of people invited · d the document you show to get on a plane · e the space where a company shows its products at a fair · f a second flight to complete a journey · g a detailed plan of a trip · h the food and drink at an event'),
 'u6a4': gap("4a · Leo's message", [('Hi Hana, bad news! My flight is ___ – seven hours late.', ['delayed']), ("So I'll miss my ___ flight in Tokyo.", ['connecting']),
   ("The airline will put me on the next one. I've got a new boarding ___.", ['pass']), ("I'll ___ in at the hotel around midnight.", ['check']),
   ("Can you send me the guest ___ for Monday's dinner?", ['list']), ('PS I think I\'ll have terrible jet ___ tomorrow!', ['lag'])]),
 'u6a4b': gap('4b · At the lost luggage desk', [('LEO: Excuse me. My suitcase ___ arrived.', ["hasn't", 'hasn’t', 'hasnt', 'has not']), ("AGENT: I'm sorry. Can I see your baggage ___, please?", ['tag']),
   ("AGENT: It's still in Tokyo. Could you ___ in this form?", ['fill']), ('LEO: Sure. How long will it ___?', ['take']),
   ("AGENT: If it's on the morning flight, we'll ___ it to your hotel tomorrow.", ['deliver'])],
   note="deliver · fill · hasn't · tag · take"),
 'u6a6': quiz('6 · The first conditional', [
   ('Which tense do we use after if?', ['will + infinitive', 'the Present Simple', 'the Past Simple'], 1),
   ('Which form do we use in the other part of the sentence?', ['will / won\'t + infinitive', 'the Present Continuous', 'would + infinitive'], 0),
   ('"Unless you check in online, you\'ll queue." Unless means …', ['if', 'if not', 'when'], 1),
   ('"When I arrive, I\'ll call you." The speaker is …', ['sure he will arrive', 'not sure he will arrive'], 0)],
   note='Look at the sentences on page 65.'),
 'u6a7': quiz('7 · First conditional and phrasal verbs', [
   ('If the flight ___ late, we\'ll miss the dinner.', ['is', 'will be'], 0),
   ('I\'ll call you when I ___ at the hotel.', ['arrive', "'ll arrive"], 0),
   ('___ you book today, the hotel will be full.', ['If', 'Unless'], 1),
   ('If you have time, you ___ the fish market.', ['love', "'ll love"], 1),
   ('The plane took ___ at 23.40.', ['off', 'out'], 0),
   ('Can you pick ___ at the airport?', ['me up', 'up me'], 0),
   ('We need to set ___ early tomorrow.', ['off', 'on'], 0)]),
 'u6a9': gap('9 · Planning a launch event', [('Know why → paragraph ___', ['a']), ('Book early → paragraph ___', ['b']), ('Look after your guests → paragraph ___', ['c']),
   ('Keep it short → paragraph ___', ['d']), ('The day after → paragraph ___', ['e'])], note='Write the letter of the paragraph (A–E).'),
 'u6a10': quiz('10 · Five tips from the professionals', [
   ('Why do you need one clear goal for an event?', ['It is cheaper.', 'If you don\'t know why, your guests won\'t know either.', 'The venue asks for it.'], 1),
   ('What happens if you book a venue early?', ['You get a better price.', 'You can change the date.', 'The catering is free.'], 0),
   ('What should you send to guests from abroad?', ['a gift', 'an itinerary and tips for getting around', 'a guest list'], 1),
   ('How long should speeches be?', ['under ten minutes', 'about twenty minutes', 'one hour'], 0),
   ('What should you do within 48 hours?', ['pay the venue', 'thank the guests and send photos', 'plan the next event'], 1)]),
 'u6a11': gap('11 · Words from the text', [('completely reserved, with no free places → booked ___', ['up']), ('food that some people can\'t or don\'t eat → dietary ___', ['needs']),
   ('travel from place to place in a city → get ___', ['around']), ('contact someone again after an event → follow ___', ['up'])]),
 'u6a12': gap('12 · Small talk at the trade fair', [('Is this your first ___ in Busan?', ['time']), ('Where are you ___?', ['staying']),
   ('Can you ___ anywhere to eat?', ['recommend']), ('If you like fish, you should ___ Jagalchi market.', ['try']),
   ("If you like spicy food, you'll ___ dwaeji gukbap.", ['love']), ("That sounds great. I'll ___ try it.", ['definitely'])],
   note='first time · staying · recommend · try · love · definitely', audio='6.2'),
 'u6L13': quiz('13 · Linking sounds', [
   ('check in – which sounds link?', ['k + i', 'n + c'], 0), ('pick it up – how many links?', ['one', 'two'], 1),
   ('get on a plane – which sounds link?', ['t + o and n + a', 'g + e'], 0), ('look around – which sounds link?', ['k + a', 'd + l'], 0)],
   note='A consonant at the end of a word links to a vowel at the start of the next word.', audio='6.3'),
 'u6a16': quiz("21 · Ji-woo's invitation", [
   ('Blue: “Dear Ms Seo, We are delighted to invite you …”', ['programme', 'reply', 'greeting and purpose', 'date, time and venue', 'closing'], 2),
   ('Teal: “The party will take place on Friday 28 November …”', ['programme', 'reply', 'greeting and purpose', 'date, time and venue', 'closing'], 3),
   ('Amber: “After a short welcome at 7.30, our CEO …”', ['programme', 'reply', 'greeting and purpose', 'date, time and venue', 'closing'], 0),
   ('Purple: “Please let us know by 14 November …”', ['programme', 'reply', 'greeting and purpose', 'date, time and venue', 'closing'], 1),
   ('Grey: “We look forward to seeing you …”', ['programme', 'reply', 'greeting and purpose', 'date, time and venue', 'closing'], 4)]),
 'u6a20': quiz('17 · What happens to Leo?', [
   ('His phone died on the plane.', YN, 0), ('His suitcase went to Tokyo.', YN, 0), ('He took the metro to the hotel.', YN, 1),
   ('A taxi driver who spoke Portuguese helped him.', YN, 0), ('He bought a suit at the fair.', YN, 1), ('His suitcase arrives at the end.', YN, 0)], audio='6.4'),
 'u6a21': quiz('18 · True or false?', [('Hana called Leo ten times.', TF, 0), ('It was sunny when Leo arrived.', TF, 1),
   ('Ji-woo solved a problem at a launch event.', TF, 0), ('Min-jun arrived early for his interview.', TF, 1), ('Leo wants to hire Ji-woo.', TF, 0)], audio='6.4'),
 'u6a22': gap('19 · What they say', [('A taxi driver picked me ___.', ['up']), ("If the airline doesn't find my bag, I'll ___ to buy a suit.", ['have']),
   ("If they find it, they'll drop it ___ at your hotel.", ['off']), ('What will you do if a big event ___ wrong?', ['goes']),
   ("If you join Verdeo, what ___ you do in your first month?", ['will']), ('Your suitcase has ___ from Tokyo!', ['arrived'])]),
 'u6can': cando('In a nutshell · Unit 6', ['book travel and hotels and ask for services.', 'deal with travel problems.', 'talk about possible future situations with the first conditional.',
   'make small talk with new contacts on safe topics.', 'give and ask for recommendations.', 'plan an event and write an invitation.']),
}

OVERVIEW = {
 'lead': 'Students learn to talk about business travel and events, deal with travel problems, make small talk on safe topics, give recommendations, use the first conditional and phrasal verbs for travel, and plan a launch event.',
 'glance': [('Topic', 'Business trips, trade fairs and company events'),
   ('Vocabulary', 'Travel, hotels and events: boarding pass, connecting flight, jet lag, itinerary, venue, catering …'),
   ('Grammar', 'First conditional (if, unless, when) · phrasal verbs for travel: check in, set off, pick up, drop off …'),
   ('Functional language', 'Reporting lost luggage; small talk abroad; asking for and giving recommendations'), ('Pronunciation', 'Linking sounds'),
   ('Reading', 'Planning a launch event? Five tips from the professionals'),
   ('Listening', '6.1 Business travellers · 6.2 Small talk at the trade fair · 6.3 Linking sounds · 6.4 Connected, Episode 6 · R2 Review 2'),
   ('Writing', 'An invitation to a company event (100–130 words)'), ('Real-world task', 'Plan a launch event for 120 guests and present it'),
   ('CEFR (B1+)', 'Can deal with most common situations when travelling for work; can make small talk with new contacts; can present a simple plan and say what will happen if things change.')],
 'plan': [('Lesson 1', 'Opener (pp. 62–63) · Vocabulary (p. 64) · Grammar (p. 65)'), ('Lesson 2', 'Reading (p. 66) · Functional language and pronunciation (p. 67) · Connected, Episode 6: activities 16–17 (p. 68)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 69) · Real-world task (p. 70) · In a nutshell (p. 71)')],
 'short': 'Set the reading (p. 66) and the invitation (activity 23) as homework. Do the real-world task with one budget for the whole class.',
 'before': ['Bring a real boarding pass, hotel booking or event invitation if you have one.', 'Print Photocopiable 11 (event planning cards) for the real-world task.', 'Find out about gift customs in your students\' main business partner countries.'],
 'warmer': ('Warmer · The best and worst trip', '<p>Tell students about your best and worst trip in two sentences each. Students guess which details are true. Then in pairs they share their own best and worst trips and choose the funniest one for the class.</p>'),
}

PAGES = {
 '62': {'title': 'Opener · Safe travels', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a trade fair, stands, visitors, samples, business cards. Ask: <i>Have you ever been to a trade fair? What did you do there?</i></p>"),
   it('1b', "Read Leo's itinerary", 'Individual · 3 min', 3, A('1 Tokyo  2 four  3 B14  4 10.00 (10 a.m.)') + X('FOCUS', 'Pre-teach <i>itinerary</i> and <i>stand</i>. Both come back on p. 64.')),
   it('1c', 'Your travel', 'Pairs · 4 min', 4, "<p>Students ask and answer the three questions. Collect the most common travel problems on the board – they come back in activity 8.</p>"),
   bx('bc', 'Teaching tip · The Verdeo story', "<p>At the end of Episode 5, Leo's phone was going to die and he was flying to Busan. Ask: <i>What do you think will happen in Busan?</i> Keep the predictions for p. 68.</p>")]},
 '63': {'title': 'Opener · On the road', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 6.1', 6, "<p>Students look at A–D and predict each person's tip. Play the audio twice.</p>" + A('<b>Sara</b> Frankfurt · check in online the night before<br><b>Kenji</b> Mexico · take a small gift (not too expensive)<br><b>Amara</b> on the road · if a flight is cancelled, call the hotel first<br><b>David</b> Asia · morning flight, stay awake until 10 p.m.')),
   it('2b', 'Your tips', 'Pairs · 4 min', 4, "<p>Pairs agree on the best tip and add one of their own. Write the best tips on the board – students can use them in the real-world task.</p>"),
   bx('st', 'Audioscript 6.1', "<p><b>Sara</b> If you check in online, you can choose a good seat … <b>Kenji</b> If you bring a gift, people remember you … <b>Amara</b> If my flight is cancelled, I call the hotel first … <b>David</b> If you go to bed early, you wake up at three in the morning.</p><p class='sm'>Notice: these are real conditionals; they prepare the grammar on p. 65.</p>")]},
 '64': {'title': 'Vocabulary · Travel, hotels and events', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Read the words aloud. Students mark the ones they have used in real life. Check the stress: <i>itinerary</i> /aɪˈtɪnərəri/, <i>catering</i> /ˈkeɪtərɪŋ/, <i>venue</i> /ˈvenjuː/.</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('1 d  2 f  3 a  4 g  5 b  6 h  7 c  8 e')),
   it('4a', "Leo's message", 'Individual · 5 min', 5, A('1 delayed  2 connecting  3 pass  4 check  5 list  6 lag') + X('WATCH OUT', '<i>delayed</i> = later than planned; <i>cancelled</i> = it will not happen.')),
   it('4b', 'At the lost luggage desk', 'Individual → pairs · 5 min', 5, A("1 hasn't  2 tag  3 fill  4 take  5 deliver") + "<p>Students complete the conversation, check in pairs and then read it aloud, changing roles. Point out the phrases in the <b>Useful language</b> box and the first conditional in the last line – it comes back on p. 65.</p>" + X('EXTENSION', 'Pairs repeat the conversation with a different problem: a damaged suitcase, or a bag left on the plane. Leo reports his lost suitcase again in Episode 6 (p. 68).')),
   it(5, 'Your last trip', 'Pairs · 5 min', 5, "<p>Students use at least five words from the table. The partner asks two follow-up questions.</p>"),
   bx('bc', 'Business culture · Gifts and hospitality', "<p>In Korea, Japan and China, gifts are often given and received with both hands, and they may not be opened in front of the giver. In many Latin American countries, people open them at once and show their thanks. Ask: <i>What is a good business gift from your country? What would you never give?</i></p>")]},
 '65': {'title': 'Grammar · If you check in online, …', 'items': [
   it(6, 'The first conditional', 'Individual → pairs · 6 min', 6, A('1 the Present Simple  2 will / won\'t + infinitive  3 if not  4 sure') + X('CONCEPT CHECK', "<i>If the flight is late, we'll miss the dinner.</i> Is the flight late now? (We don't know.) Is it possible? (Yes, quite possible.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A("1 is  2 arrive  3 Unless  4 'll love  5 off  6 me up  7 off") + X('WATCH OUT', 'No <i>will</i> after <i>if</i>, <i>when</i> or <i>unless</i>: <i>When I arrive</i>, not <i>When I will arrive</i>.')),
   it(8, 'Travel chain', 'Groups · 5 min', 5, "<p>Student A: <i>If my flight is delayed, I'll miss my connection.</i> Student B continues: <i>If I miss my connection, I'll …</i> The group that makes the longest logical chain wins.</p>"),
   bx('ul', 'Phrasal verbs', "<p>Point out the two types: <b>separable</b> (<i>pick sb up, drop sb off</i>) – a pronoun must go in the middle: <i>pick me up</i>, not <i>pick up me</i>; <b>not separable</b> (<i>get on the plane, look around the city</i>).</p>")]},
 '66': {'title': 'Reading · Planning a launch event?', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What was the best company event you have been to? Why was it good?</i> Students predict three tips before reading.</p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('Know why A · Book early B · Look after your guests C · Keep it short D · The day after E')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A("1 If you don't know why, your guests won't know either.  2 You get a better price.  3 an itinerary and tips for getting around  4 under ten minutes  5 thank the guests and send photos")),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('1 (booked) up  2 (dietary) needs  3 (get) around  4 (follow) up') + X('DISCUSSION', 'Use <b>Over to you</b>. Which tip is the hardest to follow? Why?'))]},
 '67': {'title': 'Functional language · Is this your first time here?', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask: <i>Which topics are safe with a new contact? Which are risky?</i> (See the Strategy box.)</p>"),
   it(12, 'Small talk at the trade fair', 'Individual → pairs · 6 min · Audio 6.2', 6, A("1 first time  2 staying  3 recommend  4 try  5 love  6 definitely") + X('FOCUS', 'Ask: <i>How does Yuna move from small talk to business?</i> (<i>Actually, we\'re looking for … If you have a minute, …</i>)')),
   it(13, 'Linking sounds', 'Individual · 4 min · Audio 6.3', 4, A('1 k + i  2 two (k + i, t + u)  3 t + o and n + a  4 k + a') + X('TIP', 'Students draw a curve between the linked sounds, then say the phrases fast: <i>pi-ki-tup</i>.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 6.3', 3, "<p>Pairs repeat the sentences, then make new ones with <i>pick it up, drop it off, check in</i>.</p>"),
   it(15, 'Mingle', 'Whole class · 8 min', 8, "<p>Students stand up and imagine they are at a trade fair. Each conversation lasts two minutes: start, keep it going with safe topics, give one recommendation, end politely, move on.</p>" + X('MIXED ABILITY', 'Weaker students can keep the table open. Stronger students must use two first conditionals.'))]},
 '68': {'title': 'Connected · Episode 6: Lost in Busan', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Leo is in Busan for a food trade fair. Hana has organised interviews with two candidates for the marketing assistant job. At the end of Episode 5, Leo's phone was dying …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: Leo looks tired; he is wearing a new shirt; maybe he got lost. Compare with the predictions from p. 62.</p>"),
   it(17, 'What happens to Leo?', 'Individual · 4 min · Audio 6.4', 4, A('Yes: 1, 2, 4, 6 · No: 3 (he tried to walk, then a taxi), 5 (a shirt from the hotel shop)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 6.4', 5, A('1 T  2 F – it was raining.  3 T  4 F – he arrived an hour late.  5 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('1 up  2 have  3 off  4 goes  5 will  6 arrived')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Most groups choose Ji-woo: she stays calm, solves problems fast and has a clear plan – and Min-jun arrived late. Ask students for one interview question they would add.</p>")]},
 '69': {'title': 'Writing · An invitation', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What information do you need before you say yes to an invitation?</i></p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('blue greeting and purpose · teal date, time and venue · amber programme · purple reply · grey closing')),
   it(22, 'Formal phrases', 'Pairs · 4 min', 4, A('We are delighted to invite you … · The party will take place on … · Please let us know by … whether you will be able to attend. · We look forward to seeing you.')),
   it(23, 'Write an invitation', 'Individual · 15 min', 15, "<p>Students use the event card. They write 100–130 words in five parts. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (all details) · Language (formal phrases, future forms) · Organisation (5 parts) · Register (friendly but formal). Mark out of 5 each.') + X('MODEL ANSWER', "Dear colleagues, We are delighted to invite you to our end-of-year dinner. It will take place on Friday 12 December at 7 p.m. at Casa Verde, 24 Rua Augusta. After a welcome drink, our CEO will present the year's results, and dinner will be served at 8.30. Dress code: smart casual. Please let Ana know by 1 December if you can come and if you have any dietary needs. We look forward to celebrating with you! Best wishes, The Events Team"))]},
 '70': {'title': 'Real-world task · Plan a launch event', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario. Put students in groups of three or four. Hand out the planning cards (Photocopiable 11).</p>"),
   it(24, 'Plan', 'Groups · 10 min', 10, "<p>Groups choose a venue, a programme, catering and a gift for guests, and stay inside the budget. Remind them to think about guests from abroad.</p>"),
   it(25, 'Problems', 'Groups · 5 min', 5, "<p>Give each group a problem card (the venue is booked up, a speaker cancels …). Groups prepare first conditional solutions: <i>If the venue is booked up, we'll …</i></p>"),
   it(26, 'Present', 'Groups · 8 min', 8, "<p>Each group presents in two minutes. The class asks one question each.</p>" + X('MIXED ABILITY', 'Give quieter students the budget or the programme to present – they can read from notes.')),
   it(27, 'Vote', 'Whole class · 4 min', 4, "<p>Students use the criteria to give stars and vote for the best event. Finish with feedback on language.</p>")]},
 '71': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> In pairs, one student says a travel problem; the partner gives a first conditional solution.</p><p><b>Self-assessment.</b> Students complete the table honestly. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 11</b> (event planning cards) to repeat the task and <b>Photocopiable 12</b> (If … match-up) for grammar practice. The Unit 6 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 11 · Real-world task (SB p. 70)', 'Event planning cards', 'Cut out the cards. Each group gets the brief and one problem card later.',
   [('The brief', 'Launch party for 120 guests in Seoul, Friday 7–10 p.m. Budget: 18 million won (about €12,000).', 'Our main goal is … · We\'re going to …'),
    ('Venue options', 'Rooftop bar (100 people, 6m won) · Hotel ballroom (200 people, 9m won) · Art gallery (130 people, 7m won)', 'If we choose …, we\'ll …'),
    ('Problem card A', 'The rooftop bar is booked up on Friday. What will you do?', "If the venue is booked up, we'll …"),
    ('Problem card B', 'Your keynote speaker has cancelled. 20 guests are vegetarian.', "Unless we find …, we'll …")]),
 'b': ('Photocopiable 12 · Grammar (after SB p. 65)', 'If … match-up', 'Cut up the cards. Students match the two halves. The first pair to finish reads them aloud.',
   [('If you check in online,', "you won't have to queue."), ("If the flight is delayed,", "we'll miss the dinner."), ('Unless we book today,', 'the hotel will be full.'),
    ("When I arrive,", "I'll call you."), ('If you like spicy food,', "you'll love this soup."), ('If they find your bag,', "they'll drop it off at the hotel."),
    ('If you bring a gift,', 'people will remember you.'), ("If it rains tomorrow,", "we'll have the party inside."),
    ('If you go to bed early,', "you'll wake up at three."), ('Unless the taxi comes soon,', "we'll be late.")]),
}

TEST = {
 'title': 'Business Travel & Events',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Can I see your passport and boarding ___?', 'Our flight was ___ by two hours.', "I've emailed you my ___ for the trip.", 'I always have jet ___ after a long flight.',
    'The ___ for the party is a rooftop restaurant.', 'The ___ was excellent – great food!', 'Please send me the final guest ___.', 'Come and visit us at ___ B14.'],
   'pass · delayed · itinerary · lag · venue · catering · list · stand'),
 'B': ('Grammar', 'Choose the correct word.', 10,
   ["If the train (is / will be) late, I'll call you.", "We'll miss the flight (if / unless) we leave now.", "I'll send you the photos when I (get / will get) home.", 'If you (book / will book) early, it will be cheaper.',
    "If it rains, we (have / 'll have) the party inside.", 'The plane took (off / up) on time.', 'Can you pick (me up / up me) at eight?', 'We set (off / out) at six tomorrow.',
    "I'll drop the keys (off / on) at reception.", 'Let\'s get (on / in) the plane.'],
   "is · unless · get · book · 'll have · off · me up · off · off · on"),
 'C': ('Functional language', 'Complete the small talk.', 6,
   ['Is this your first ___ in Seoul?', 'Where are you ___?', 'Can you ___ a good restaurant?', 'If you like fish, you should ___ the market.', "That sounds great. I'll ___ try it.", 'It was great ___ to you.'],
   'time · staying · recommend · try · definitely · talking'),
 'D': ('Reading', 'Read SB p. 66 again. True (T) or false (F)?', 6,
   ['An event needs one clear goal.', 'Good venues are easy to find at the last minute.', 'You should visit the venue in person.',
    'Guests from abroad need an itinerary.', 'Speeches should be at least 20 minutes.', 'You should thank guests within 48 hours.'],
   '1 T  2 F – they get booked up  3 T  4 T  5 F – under ten minutes  6 T'),
 'E': ('Writing', 'Write an invitation (100–130 words) to your company\'s summer party: purpose, date, time, venue, programme, how to reply.', 10),
 'writing_crit': [('Content', 'All details of the event', 3), ('Language', 'Formal phrases; future forms', 3), ('Vocabulary', 'Event vocabulary from the unit', 2), ('Organisation', 'Clear parts; 100–130 words', 2)],
 'model': "Dear colleagues, We are delighted to invite you to our summer party on Friday 27 June from 6 to 10 p.m. It will take place in the garden of the Hotel Mar Azul. After a welcome drink, our director will thank the team for a great year, and then dinner will be served. There will be live music and a vegetarian menu. Please reply to Ana by 13 June and let her know if you are bringing a partner. We look forward to seeing you there! Best wishes, The Events Team",
}

# Review 2 follows this unit: its track, interactive exercises and Teacher's notes belong here (like Review 1 in Unit 3).
import reviews as _rv
TRACKS.append(_rv.R2["track"])
EX.update(_rv.app_ex(_rv.R2))
PAGES.update(_rv.tb_pages(_rv.R2))
