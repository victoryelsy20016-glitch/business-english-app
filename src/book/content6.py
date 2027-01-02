"""Unit 6 · app data (tracks, interactive exercises) and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']
OPT21 = ['programme', 'reply', 'closing', 'date, time and venue', 'greeting and purpose']

OPT12 = ["Of course. Here's my card – and a sample.", 'Near Haeundae Beach.', 'Very busy!', 'If you like fish, you should try Jagalchi market.', 'About twenty minutes by taxi.']
def E(d, eg):
    d['eg'] = eg
    return d

TRACKS = [
 {'id': '6.1', 'title': 'Business travellers', 'src': 'audio/6.1.mp3?v=5d8906a5', 'script':
  "SARA: I fly to Frankfurt every month for work. My tip? Always check in online the night before. If you check in online, you can choose a good seat and you don't have to queue at the airport.\n"
  "KENJI: When I visit clients in Mexico, I always take a small gift from my home city in Japan. If you bring a gift, people remember you. But never bring anything too expensive – it can make people uncomfortable.\n"
  "AMARA: I organise conferences all over West Africa, so I'm always on the road. The worst thing is a cancelled flight. If my flight is cancelled, I call the hotel first, not the airline. Hotels fill up fast during a big event!\n"
  "DAVID: I hate jet lag. When I fly to Asia, I set off on a morning flight and stay awake until ten p.m. local time. If you go to bed early, you wake up at three in the morning – every night for a week!"},
 {'id': '6.2', 'title': 'Small talk at the trade fair', 'src': 'audio/6.2.mp3?v=d37bd77b', 'script':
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
 {'id': '6.3', 'title': 'Linking sounds', 'src': 'audio/6.3.mp3?v=d05a40fa', 'script':
  
  "EX check in · 1 pick it up · 2 get on a plane · 3 look around\n"
  "EX We need to check in at six. 1 Can you pick it up at the airport? 2 Let's get on the plane. 3 If you have time, look around the old town."},
 {'id': '6.4', 'title': 'Connected · Ep. 6: Lost in Busan', 'src': 'audio/6.4.mp3?v=61cc0b68', 'script':
  "HANA: Leo! There you are! I called you ten times last night.\n"
  "LEO: Sorry, Hana. My phone died on the plane. And when I got to the baggage hall, my suitcase wasn't there. It's in Tokyo!\n"
  "HANA: Oh no! So how did you get to the hotel?\n"
  "LEO: I tried to walk. Big mistake. It was dark, it was raining and I had no map. In the end, a taxi driver picked me up – and he spoke Portuguese! He lived in São Paulo for two years.\n"
  "HANA: Only you, Leo. … And that's a nice shirt.\n"
  "LEO: Hotel shop. If the airline doesn't find my bag today, I'll have to buy a suit too.\n"
  "HANA: Don't worry. If they find it, they'll drop it off at your hotel. Now – are you ready? Ji-woo is waiting at the café.\n[At the café: the interview]\n"
  "LEO: So, Ji-woo, what will you do if a big event goes wrong on the day?\n"
  "JI-WOO: Stay calm first. Last year a pipe broke at our launch venue two hours before the guests arrived. I found a rooftop restaurant, messaged every guest with the new address and called the VIPs. We started only thirty minutes late.\n"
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
 'u6a1b': E(gap("1b · Leo's itinerary", [('1. He is staying at the hotel for ___ nights.', ['4', 'four']),
   ("2. Verdeo's stand at the fair is ___.", ['b14', 'b 14', 'stand b14']), ('3. The interviews are on Monday at ___.', ['10', '10.00', '10:00', '10 am', '10 a.m.', 'ten'])],
   note="Use Leo's itinerary on page 62."), "Where does Leo change planes? → <b>In Tokyo.</b>"),
 'u6L2a': E(quiz('2a · Business travellers', [
   ('Why does Kenji take a gift?', ['People remember him.', 'It is a rule in Mexico.', 'His company pays for it.'], 0),
   ('What does Amara do when her flight is cancelled?', ['She calls the airline.', 'She takes a train.', 'She calls the hotel first.'], 2),
   ('What is David\'s problem?', ['He hates flying.', 'Jet lag.', 'Lost luggage.'], 1),
   ('What does David do to avoid it?', ['He goes to bed early.', 'He takes a morning flight and stays awake until 10 p.m.', 'He sleeps on the plane.'], 1)],
   note='Listen to four business travellers and choose the correct answer.', audio='6.1'), "What is Sara's tip? → <b>Check in online the night before.</b>"),
 'u6a3': E(gap('3 · Travel and events', [('1. connecting flight → ___', ['f']), ('2. jet lag → ___', ['a']), ('3. itinerary → ___', ['g']),
   ('4. venue → ___', ['b']), ('5. catering → ___', ['h']), ('6. guest list → ___', ['c']), ('7. stand → ___', ['e'])],
   note='a tiredness after flying · b where an event happens · c the names of the guests · d you show it to get on a plane · e a space at a trade fair · f a second flight · g a detailed plan of a trip · h food and drink'), 'boarding pass → <b>d</b>'),
 'u6a4': E(quiz("4a · Leo's message", [("So I'll miss my ___ flight in Tokyo.", ['boarding', 'connecting'], 1), ("I've got a boarding ___ for the next one.", ['pass', 'list'], 0),
   ("So I'll ___ in at the hotel around midnight.", ['book', 'check'], 1), ("Can you send me the ___ list for Monday's dinner?", ['venue', 'guest'], 1),
   ("PS I'll have terrible ___ tomorrow!", ['jet lag', 'itinerary'], 0)], note='Choose the correct word or expression.'), 'My flight is ___ – seven hours late. → <b>delayed</b>'),
 'u6a4b': E(gap('4b · At the lost luggage desk', [("AGENT: I'm sorry. Can I see your baggage ___, please?", ['tag']),
   ("AGENT: It's still in Tokyo. Could you ___ in this form?", ['fill']), ('LEO: Sure. How long will it ___?', ['take']),
   ("AGENT: If it's on the morning flight, we'll ___ it to your hotel.", ['deliver'])],
   note="take · deliver · hasn't · fill · tag"), "LEO: Excuse me. My suitcase <b>hasn't</b> arrived."),
 'u6a6': E(quiz('6 · The first conditional', [
   ('Which form do we use in the other part of the sentence?', ['will / won\'t + infinitive', 'the Present Continuous', 'would + infinitive'], 0),
   ('"Unless you check in online, you\'ll queue." Unless means …', ['if', 'if not', 'when'], 1),
   ('"When I arrive, I\'ll call you." The speaker is …', ['sure he will arrive', 'not sure he will arrive'], 0)],
   note='Look at the sentences on page 65.'), 'Which tense do we use after if? → <b>the Present Simple</b>'),
 'u6a7': E(quiz('7 · First conditional and phrasal verbs', [
   ('I\'ll call you when I ___ at the hotel.', ['arrive', 'will arrive'], 0),
   ('___ you book today, the hotel will be full.', ['If', 'Unless'], 1),
   ('If you have time, you ___ the fish market.', ['love', 'will love'], 1),
   ('The plane took ___ at 23.40.', ['out', 'off'], 1),
   ('Can you pick ___ at the airport?', ['me up', 'up me'], 0),
   ('We need to set ___ early tomorrow.', ['on', 'off'], 1)],
   note='Underline the correct option in each sentence.'), "If the flight <b><u>is</u></b> late, we'll miss the dinner."),
 'u6a9': E(gap('9 · Planning a launch event', [('The day after → paragraph ___', ['e']), ('Book early → paragraph ___', ['b']),
   ('Keep it short → paragraph ___', ['d']), ('Look after your guests → paragraph ___', ['c'])], note='Write the letter of the paragraph (A–E).'), 'Know why → paragraph <b>A</b>'),
 'u6a10': E(quiz('10 · Five tips from the professionals', [
   ('What happens if you book a venue early?', ['You get a better price.', 'You can change the date.', 'The catering is free.'], 0),
   ('What should you send to guests from abroad?', ['a gift', 'an itinerary and tips for getting around', 'a guest list'], 1),
   ('How long should speeches be?', ['under ten minutes', 'about twenty minutes', 'one hour'], 0),
   ('What should you do within 48 hours?', ['pay the venue', 'thank the guests and send photos', 'plan the next event'], 1)]),
   "Why do you need one clear goal? → <b>If you don't know why, your guests won't know either.</b>"),
 'u6a11': E(gap('11 · Words from the text', [('food that some people can\'t or don\'t eat → dietary ___', ['needs']),
   ('travel from place to place in a city → get ___', ['around']), ('contact someone again after an event → follow ___', ['up'])]), 'completely reserved → booked <b>up</b>'),
 'u6a12': E(quiz('12 · Small talk at the trade fair', [('YUNA: Where are you staying?', OPT12, 1), ('LEO: Can you recommend anywhere to eat?', OPT12, 3),
   ("LEO: And how's the fair going for Hanbit?", OPT12, 2), ("YUNA: If you have a minute, I'd love to hear about your bars.", OPT12, 0)],
   note='Match the questions with the answers. Then listen and check.', audio='6.2'), 'YUNA: Is this your first time in Busan? → <b>It is, yes. I got in on Sunday night.</b>'),
 'u6L13': E(quiz('13 · Linking sounds', [
   ('pick it up – which sounds link?', ['k + i and t + u', 'p + i'], 0),
   ('get on a plane – which sounds link?', ['t + o and n + a', 'g + e'], 0), ('look around – which sounds link?', ['k + a', 'd + l'], 0)],
   note='A consonant at the end of a word links to a vowel at the start of the next word.', audio='6.3'), 'check in → <b>k + i</b>'),
 'u6a16': E(quiz("21 · Bia's draft", [
   ('"It\'s on Thu 5 June, 6–9, at our São Paulo office."', ['The event will take place on Thursday 5 June from 6 to 9 p.m. at our São Paulo office.', "It will be on Thu 5 June, 6–9, at our office, OK?", 'The event takes place on Thursday 5 June, I think.'], 0),
   ('"Our chef shows the new bars at 6.30, then there\'s food at 7."', ['Our chef shows the bars, and then there is food.', 'After a short welcome at 6.30, our chef will present the new bars. Dinner will be served at 7.', 'At 6.30 the chef will presenting the bars, and dinner serves at 7.'], 1),
   ('"Tell us by 20 May if you\'re coming – and if you can\'t eat anything!"', ["Tell us by 20 May if you're coming, please.", 'Please let us know by 20 May if you come and if you eat everything!', 'Please let us know by 20 May whether you will be able to attend, and tell us about any dietary needs.'], 2),
   ('"See you there! Cheers, Bia"', ['We look forward to seeing you there. Kind regards, Bia', 'See you there! Best, Bia', 'We are looking forward to see you. Regards, Bia'], 0)],
   note='Choose the sentence in the style of the invitation on page 69. In the book, you write it yourself.'),
   '"Hey! Wanna come to our tasting day?" → <b>We are delighted to invite you to our tasting day.</b>'),
 'u6a20': E(quiz('17 · What happens to Leo?', [
   ('His suitcase went to Tokyo.', YN, 0), ('A taxi driver who spoke Portuguese helped him.', YN, 0),
   ('He took the metro to the hotel.', YN, 1), ('He bought a suit at the fair.', YN, 1), ('His suitcase arrives at the end.', YN, 0)], note='Listen to the episode. Is it true?', audio='6.4'),
   'His phone died on the plane. → <b>Yes</b>'),
 'u6a21': E(quiz('18 · True or false?', [('Ji-woo solved a problem at a launch event.', TF, 0),
   ('It was sunny when Leo arrived.', TF, 1), ('Min-jun arrived early for his interview.', TF, 1), ('Leo wants to hire Ji-woo.', TF, 0)], note='Then do activity 19.', audio='6.4'),
   'Hana called Leo ten times. → <b>True</b>'),
 'u6a22': E(gap('19 · What they say', [("If the airline doesn't find my bag, I'll ___ to buy a suit.", ['have']),
   ("If they find it, they'll drop it ___ at your hotel.", ['off']), ('What will you do if a big event ___ wrong?', ['goes']),
   ("If you join Verdeo, what ___ you do in your first month?", ['will']), ('Your suitcase has ___ from Tokyo!', ['arrived'])]), 'A taxi driver picked me <b>up</b>.'),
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
   it('1b', "Read Leo's itinerary", 'Individual · 3 min', 3, A('EX In Tokyo. · 1 four  2 B14  3 10.00 (10 a.m.)') + X('FOCUS', 'Pre-teach <i>itinerary</i> and <i>stand</i>. Both come back on p. 64.')),
   it('1c', 'Your travel', 'Pairs · 4 min', 4, "<p>Students ask and answer the three questions. Collect the most common travel problems on the board – they come back in activity 8.</p>"),
   bx('bc', 'Teaching tip · The Verdeo story', "<p>At the end of Episode 5, Leo's phone was going to die and he was flying to Busan. Ask: <i>What do you think will happen in Busan?</i> Keep the predictions for p. 68.</p>")]},
 '63': {'title': 'Opener · On the road', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 6.1', 6, "<p>Students look at A–D and predict each person's tip. Play the audio twice.</p>" + A('1 <b>Sara</b> B · Frankfurt · check in online the night before<br>2 <b>Kenji</b> D · Mexico · take a small gift (not too expensive)<br>3 <b>Amara</b> A · West Africa · if a flight is cancelled, call the hotel first<br>4 <b>David</b> C · Asia · morning flight, stay awake until 10 p.m.')),
   it('2b', 'Your tips', 'Pairs · 4 min', 4, "<p>Pairs agree on the best tip and add one of their own. Write the best tips on the board – students can use them in the real-world task.</p>"),
   bx('st', 'Audioscript 6.1', "<p><b>Sara</b> If you check in online, you can choose a good seat … <b>Kenji</b> If you bring a gift, people remember you … <b>Amara</b> If my flight is cancelled, I call the hotel first … <b>David</b> If you go to bed early, you wake up at three in the morning.</p><p class='sm'>Notice: these are real conditionals; they prepare the grammar on p. 65.</p>")]},
 '64': {'title': 'Vocabulary · Travel, hotels and events', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Read the words aloud. Students mark the ones they have used in real life. Check the stress: <i>itinerary</i> /aɪˈtɪnərəri/, <i>catering</i> /ˈkeɪtərɪŋ/, <i>venue</i> /ˈvenjuː/.</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('EX d · 1 f  2 a  3 g  4 b  5 h  6 c  7 e')),
   it('4a', "Leo's message", 'Individual · 4 min', 5, A('EX delayed · 1 connecting  2 pass  3 check  4 guest  5 jet lag') + X('WATCH OUT', '<i>delayed</i> = later than planned; <i>cancelled</i> = it will not happen.')),
   it('4b', 'At the lost luggage desk', 'Individual → pairs · 5 min', 5, A("EX hasn't · 1 tag  2 fill  3 take  4 deliver") + "<p>Students complete the conversation, check in pairs and then read it aloud, changing roles. Point out the phrases in the <b>Useful language</b> box and the first conditional in the last line – it comes back on p. 65.</p>" + X('EXTENSION', 'Pairs repeat the conversation with a different problem: a damaged suitcase, or a bag left on the plane. Leo reports his lost suitcase again in Episode 6 (p. 68).')),
   it(5, 'Your last trip', 'Pairs · 5 min', 5, "<p>Students use at least five words from the table. The partner asks two follow-up questions.</p>"),
   bx('bc', 'Business culture · Gifts and hospitality', "<p>In Korea, Japan and China, gifts are often given and received with both hands, and they may not be opened in front of the giver. In many Latin American countries, people open them at once and show their thanks. Ask: <i>What is a good business gift from your country? What would you never give?</i></p>")]},
 '65': {'title': 'Grammar · If you check in online, …', 'items': [
   it(6, 'The first conditional', 'Individual → pairs · 6 min', 6, A('EX the Present Simple · 1 will / won\'t + infinitive  2 if not  3 sure') + X('CONCEPT CHECK', "<i>If the flight is late, we'll miss the dinner.</i> Is the flight late now? (We don't know.) Is it possible? (Yes, quite possible.)")),
   it(7, 'Underline the correct option', 'Individual · 5 min', 5, A("EX is · 1 arrive  2 Unless  3 will love  4 off  5 me up  6 off") + X('WATCH OUT', 'No <i>will</i> after <i>if</i>, <i>when</i> or <i>unless</i>: <i>When I arrive</i>, not <i>When I will arrive</i>.')),
   it(8, 'Travel chain', 'Groups · 5 min', 5, "<p>Student A: <i>If my flight is delayed, I'll miss my connection.</i> Student B continues: <i>If I miss my connection, I'll …</i> The group that makes the longest logical chain wins.</p>"),
   bx('ul', 'Phrasal verbs', "<p>Point out the two types: <b>separable</b> (<i>pick sb up, drop sb off</i>) – a pronoun must go in the middle: <i>pick me up</i>, not <i>pick up me</i>; <b>not separable</b> (<i>get on the plane, look around the city</i>).</p>")]},
 '66': {'title': 'Reading · Planning a launch event?', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What was the best company event you have been to? Why was it good?</i> Students predict three tips before reading.</p>"),
   it(9, 'Headings', 'Individual · 4 min', 4, A('EX Know why A · 1 The day after E · 2 Book early B · 3 Keep it short D · 4 Look after your guests C')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A("EX If you don't know why, your guests won't know either. · 1 You get a better price.  2 an itinerary and tips for getting around  3 under ten minutes  4 thank the guests and send photos")),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX (booked) up · 1 (dietary) needs  2 (get) around  3 (follow) up') + X('DISCUSSION', 'Use <b>Over to you</b>. Which tip is the hardest to follow? Why?'))]},
 '67': {'title': 'Functional language · Is this your first time here?', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask: <i>Which topics are safe with a new contact? Which are risky?</i> (See the Strategy box.)</p>"),
   it(12, 'Small talk at the trade fair', 'Individual → pairs · 6 min · Audio 6.2', 6, A('EX c · 1 b  2 e  3 d  4 a (f is not used)') + X('FOCUS', 'Ask: <i>How does Yuna move from small talk to business?</i> (<i>Actually, we\'re looking for … If you have a minute, …</i>)')),
   it(13, 'Linking sounds', 'Individual · 4 min · Audio 6.3', 4, A('EX k + i · 1 k + i and t + u  2 t + o and n + a  3 k + a') + X('TIP', 'Students draw a curve between the linked sounds, then say the phrases fast: <i>pi-ki-tup</i>.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 6.3', 3, "<p>Pairs repeat the sentences, then make new ones with <i>pick it up, drop it off, check in</i>.</p>"),
   it(15, 'Mingle', 'Whole class · 8 min', 8, "<p>Students stand up and imagine they are at a trade fair. Each conversation lasts two minutes: start, keep it going with safe topics, give one recommendation, end politely, move on.</p>" + X('MIXED ABILITY', 'Weaker students can keep the table open. Stronger students must use two first conditionals.'))]},
 '68': {'title': 'Connected · Episode 6: Lost in Busan', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Leo is in Busan for a food trade fair. Hana has organised interviews with two candidates for the marketing assistant job. At the end of Episode 5, Leo's phone was dying …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit: Leo looks tired; he is wearing a new shirt; maybe he got lost. Compare with the predictions from p. 62.</p>"),
   it(17, 'What happens to Leo?', 'Individual · 4 min · Audio 6.4', 4, A('EX ✓ · ✓ 1, 2, 5 · ✗ 3 (he tried to walk, then a taxi), 4 (a shirt from the hotel shop)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 6.4', 5, A('EX T · 1 T  2 F – it was raining.  3 F – he arrived an hour late.  4 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX up · 1 have  2 off  3 goes  4 will  5 arrived')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Most groups choose Ji-woo: she stays calm, solves problems fast and has a clear plan – and Min-jun arrived late. Ask students for one interview question they would add.</p>")]},
 '69': {'title': 'Writing · An invitation', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What information do you need before you say yes to an invitation?</i></p>"),
   it(21, "Improve Bia's draft", 'Individual · 6 min', 6, A('Model answers: EX We are delighted to invite you to our tasting day. · 1 The event will take place on Thursday 5 June from 6 to 9 p.m. at our São Paulo office.  2 After a short welcome at 6.30, our chef will present the new bars. Dinner will be served at 7.  3 Please let us know by 20 May whether you will be able to attend, and tell us about any dietary needs.  4 We look forward to seeing you there. Kind regards, Bia') + X('FOCUS', 'Accept other correct formal versions. Students check: full dates and times, <i>will</i> for the programme, the passive (<i>will be served</i>), no contractions.')),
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
   [('The brief', 'Launch party for 120 guests in Seoul, Friday 7–10 p.m. Budget: 18 million won (about €12,000).', "Our main goal is … · We're going to …"),
    ('Venue options', 'Rooftop bar (100 people, 6m won) · Hotel ballroom (200 people, 9m won) · Art gallery (130 people, 7m won)', "If we choose …, we'll …"),
    ('Problem card A', 'The rooftop bar is booked up on Friday. What will you do?', "If the venue is booked up, we'll …"),
    ('Problem card B', 'Your keynote speaker has cancelled. 20 guests are vegetarian.', "Unless we find …, we'll …")]),
 'b': ('Photocopiable 12 · Grammar (after SB p. 65)', 'If … match-up', 'Cut up the cards. Students match the two halves. The first pair to finish reads them aloud.',
   [('If you check in online,', "you won't have to queue."),
    ('If the flight is delayed,', "we'll miss the dinner."),
    ('Unless we book today,', 'the hotel will be full.'),
    ('When I arrive,', "I'll call you."),
    ('If you like spicy food,', "you'll love this soup."),
    ('If they find your bag,', "they'll drop it off at the hotel."),
    ('If you bring a gift,', 'people will remember you.'),
    ('If it rains tomorrow,', "we'll have the party inside."),
    ('If you go to bed early,', "you'll wake up at three."),
    ('Unless the taxi comes soon,', "we'll be late.")],
   {'note': 'Accept other combinations that are correct and make sense.'}),
}

TEST = {
 'title': 'Business Travel & Events',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ['Can I see your passport and boarding ___?',
    'Our flight was ___ by two hours.',
    "I've emailed you my ___ for the trip.",
    'I always have jet ___ after a long flight.',
    'The ___ for the party is a rooftop restaurant.',
    'The ___ was excellent – great food!',
    'Please send me the final guest ___.',
    'Come and visit us at ___ B14.'],
   'pass · delayed · itinerary · lag · venue · catering · list · stand'),
 'B': ('Grammar', 'Underline the correct option in each sentence.', 10,
   ["If the train (is / will be) late, I'll call you.",
    "We'll miss the flight (if / unless) we leave now.",
    "I'll send you the photos when I (will get / get) home.",
    'If you (book / will book) early, it will be cheaper.',
    "If it rains, (we have / we'll have) the party inside.",
    'The plane took (up / off) on time.',
    'Can you pick (me up / up me) at eight?',
    'We set (off / away) at six tomorrow.',
    "I'll drop the keys (on / off) at reception.",
    "Let's get (on / in) the plane."],
   "is · unless · get · book · we'll have · off · me up · off · off · on"),
 'C': ('Functional language', 'Complete the small talk.', 6,
   ['Is this your first ___ in Seoul?',
    'Where are you ___?',
    'Can you ___ a good restaurant?',
    'If you like fish, you should ___ the market.',
    "That sounds great. I'll ___ try it.",
    'It was great ___ to you.'],
   'time (visit / trip) · staying · recommend · try (visit) · definitely · talking'),
 'D': ('Reading', 'Read SB p. 66 again. True (T) or false (F)?', 6,
   ['An event needs one clear goal.',
    'Good venues are easy to find at the last minute.',
    'You should visit the venue in person.',
    'Guests from abroad need an itinerary.',
    'Speeches should be at least 20 minutes.',
    'You should thank guests within 48 hours.'],
   '1 T  2 F – they get booked up  3 T  4 T  5 F – under ten minutes  6 T'),
 'E': ('Writing', "Write an invitation (100–130 words) to your company's summer party: purpose, date, time, venue, programme, how to reply.", 10),
 'writing_crit': [('Content', 'All details of the event', 3), ('Language', 'Formal phrases; future forms', 3), ('Vocabulary', 'Event vocabulary from the unit', 2), ('Organisation', 'Clear parts; 100–130 words', 2)],
 'model': 'Dear colleagues, We are delighted to invite you to our summer party on Friday 27 June from 6 to 10 p.m. It will take place in the garden of the Hotel Mar Azul. After a welcome drink, our director will thank the team for a great year, and then dinner will be served. There will be live music and a vegetarian menu, and we will take a team photo at sunset. If it rains, the party will move to the hotel restaurant. Please reply to Ana by 13 June and let her know if you are bringing a partner. We look forward to seeing you there! Best wishes, The Events Team',
}

# Review 2 follows this unit: its track, interactive exercises and Teacher's notes belong here (like Review 1 in Unit 3).
import reviews as _rv
TRACKS.append(_rv.R2["track"])
EX.update(_rv.app_ex(_rv.R2))
PAGES.update(_rv.tb_pages(_rv.R2))
