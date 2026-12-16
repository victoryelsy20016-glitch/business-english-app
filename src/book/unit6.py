from ukit import *
from tfkit import lrows

UN = Unit(6, 'Business Travel & Events', 62)

def p62():
    card = card_doc('Trip itinerary · Leo Martins', 'Food Expo Busan', [
        '<b>Fri 10 Oct</b> 23.40 São Paulo (GRU) → Tokyo (NRT)', '<b>Sun 12 Oct</b> 18.20 Tokyo → Busan (PUS), arr. 20.25',
        '<b>Hotel</b> Haeundae Bay Hotel · 4 nights', '<b>Mon 13 Oct</b> Food Expo · Verdeo stand <b>B14</b>', '<b>Mon 13 Oct</b> 10.00 interviews with Hana Kim'])
    return UN.opener1(62, ['booking travel and hotels', 'dealing with travel problems', 'planning an event', 'small talk abroad', 'giving recommendations'],
        'Business Travel & Events', 'Safe<br>travels',
        ('u6-hero', 'A busy food trade fair in Busan: stands, visitors and samples', 'Photorealistic editorial photo, busy international food trade fair in a large modern exhibition hall in Busan, rows of colourful stands, a small stand with healthy snack bars and a green logo, visitors in business clothes tasting samples and exchanging business cards, Korean signs in the background, bright light, candid, 3:2', 'center 40%'),
        card, [
        ex(1, 'Look at the photo. Where are the people? Have you ever been to an event like this?', 'p', 3, sub='a'),
        ex(1, "Read Leo's itinerary. Then answer the questions.", 'i', 3, sub='b', hs='u6a1b', body=ol(['Where does Leo change planes?', 'How many nights does he stay at the hotel?', "What is Verdeo's stand number?", 'What time are the interviews?'])),
        ex(1, 'How often do you travel for work or study? What do you love and hate about it?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:80mm')

def p63():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u6-airport', 'A departures board with delays at an airport', 'Photorealistic photo, airport departures board with several flights marked DELAYED in amber, a businesswoman with a small suitcase checking her phone in front of it, modern European airport, soft morning light, 4:3')}<div class="cap"><b>Sara Weber</b> · Sales, Hamburg</div></div>
<div class="tag" style="left:104mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:106mm;top:37mm;width:89mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">Gift guide · Kenji Mori</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div>✓ something small from your city</div><div>✓ nice wrapping</div><div>✗ anything too expensive</div><div>✗ knives or clocks in some countries</div>
  <div style="color:#5d6b7e;margin-top:1mm">Next trip: Mexico City, 3 clients</div></div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u6-event', 'A conference room being set up for an event', 'Photorealistic photo, large hotel conference room being set up for an event, round tables with white tablecloths, a stage with a screen, an event organiser woman with a headset and a tablet giving instructions to staff, warm light, 4:3')}<div class="cap"><b>Amara Okafor</b> · Events, Lagos</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Asia trip – jet lag plan<br>– morning flight ✈<br>– NO sleep before 10 p.m.!<br>– coffee, daylight, walk ☀</div>'''
    return UN.opener2(63, collage, [
        lex(ex(2, 'Four business travellers give tips. Listen and complete the table.', 'i', 6, sub='a', audio='6.1', body=table(['', 'Where?', 'Tip'], [['A Sara', 'Frankfurt', ''], ['B Kenji', '', 'take a small gift'], ['C Amara', 'on the road', ''], ['D David', '', '']], 't mt')), 'u6L2a'),
        ex(2, 'Which tip is the most useful for you? What is your best travel tip?', 'p', 4, sub='b')])

def p64():
    rows = [('book a flight / a hotel', 'reserve a seat or a room'), ('check in / check out', 'say you have arrived / leave and pay'), ('boarding pass', 'the document you show to get on a plane'),
            ('connecting flight', 'a second flight to complete a journey'), ('delayed / cancelled', 'later than planned / not happening'), ('lost luggage', 'bags the airline cannot find'),
            ('jet lag', 'tiredness after a long flight'), ('itinerary', 'a detailed plan of a trip'), ('venue', 'the place where an event happens'),
            ('trade fair · stand', 'a big product event · a company\'s space there'), ('catering', 'the food and drink at an event'), ('guest list', 'the names of the people invited')]
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u6a3', body=match(['boarding pass', 'connecting flight', 'jet lag', 'itinerary', 'venue', 'catering', 'guest list', 'stand'],
                ['tiredness after flying', 'where an event happens', 'the names of the guests', 'you show it to board', 'a space at a trade fair', 'a second flight', 'a detailed plan of a trip', 'food and drink'])),
             ex(4, "Complete Leo's message to Hana with words from the table.", 'i', 5, sub='a', hs='u6a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Leo Martins</b> → Hana Kim</div><div class="db">Hi Hana, bad news! My flight is {B()} (1) – seven hours late. So I\'ll miss my {B()} (2) flight in Tokyo. The airline will put me on the next one – I\'ve got a new boarding {B()} (3). I\'ll {B()} (4) in at the hotel around midnight. Can you send me the guest {B()} (5) for Monday\'s dinner? PS I think I\'ll have terrible jet {B()} (6) tomorrow! 😴</div></div>'),
             ex(4, "Leo's suitcase is not in Busan. Complete the conversation. Then practise it in pairs.", 'ip', 5, sub='b', hs='u6a4b', body='<div class="wbox" style="margin-bottom:1.6mm">deliver · fill · hasn\'t · tag · take</div>' + dialogue([
                ('LEO', f"Excuse me. My suitcase {B('s')} (1) arrived."), ('AGENT', f"I'm sorry. Can I see your baggage {B('s')} (2), please?"),
                ('LEO', "Here you are. It's a big black suitcase."), ('AGENT', f"It's still in Tokyo. Could you {B('s')} (3) in this form?"),
                ('LEO', f"Sure. How long will it {B('s')} (4)?"), ('AGENT', f"If it's on the morning flight, we'll {B('s')} (5) it to your hotel tomorrow.")], size='11.8px')),
             ex(5, 'Tell a partner about your last trip. Use at least five words from the table.', 'p', 5)]
    return UN.vocab(64, 'travel, hotels and events', 'On the road', rows,
        ('Gifts and hospitality', 'In Korea and Japan, people often give and receive gifts with both hands and may not open them at once. In Brazil or Mexico, people usually open a gift immediately and say thank you. In some countries, business gifts are not allowed at all. What is a good business gift from your country? What would you never give?'), right,
        extra=box('ul', 'Useful language · Lost luggage', "<p style='font-size:11.4px;line-height:1.5'>My suitcase hasn't arrived. · Can I see your baggage tag? · Could you fill in this form? · How long will it take? · We'll deliver it to your hotel.</p>", style='padding-bottom:2mm'))

def p65():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u6a6', body=table(['First conditional', 'Phrasal verbs for travel'], [
        ['<b>If</b> you check in online, you<b>\'ll</b> get a good seat.', 'We <b>set off</b> at six. (start a journey)'],
        ['<b>If</b> the flight <b>is</b> late, we<b>\'ll miss</b> the dinner.', 'The plane <b>took off</b> late. (left the ground)'],
        ['<b>Unless</b> we book today, the hotel <b>will</b> be full.', 'Can you <b>pick me up</b>? (collect by car)'],
        ['<b>When</b> I arrive, I<b>\'ll</b> call you.', 'I\'ll <b>drop</b> the bag <b>off</b>. (leave somewhere)']], 't mt') +
        ol(['Which tense do we use after <i>if</i>?', 'Which form do we use in the other part of the sentence?', 'What does <i>unless</i> mean?', 'In the last sentence, is the speaker sure that he will arrive?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u6a7', body=ol(["If the flight <b>is / will be</b> late, we'll miss the dinner.", "I'll call you when I <b>arrive / 'll arrive</b> at the hotel.",
            '<b>If / Unless</b> you book today, the hotel will be full.', "If you have time, you <b>love / 'll love</b> the fish market.", 'The plane took <b>off / out</b> at 23.40.',
            'Can you pick <b>me up / up me</b> at the airport?', 'We need to set <b>off / on</b> early tomorrow.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Travel chain. In groups, make a chain of first conditional sentences.', 'g', 5, body='<div class="model">If my flight is delayed, I\'ll miss my connection. – If I miss my connection, I\'ll …</div>')]
    right = [box('gr', 'Check the rules', "<p><b>First conditional</b> – a real, possible situation in the future and its result:<br><b>if</b> + Present Simple, <b>will / won't</b> + infinitive<br><i>If it <b>rains</b>, we<b>'ll stay</b> inside.</i></p><p><b>unless</b> = if not: <i><b>Unless</b> we leave now, we'll be late.</i><br><b>when</b> = I'm sure it will happen: <i><b>When</b> I land, I'll text you.</i></p><hr><p><b>Phrasal verbs</b><br>Some are separable – a pronoun goes in the middle: <i>pick <b>me</b> up, drop <b>it</b> off</i>.<br>Some are not: <i>get on the plane, look around the city</i>.</p><p class='sm'>No <i>will</i> after <i>if, when, unless</i>: <i>When I arrive</i>, not <i>When I will arrive</i>.</p>"),
             box('tip', 'More travel phrasal verbs', '<p><i>check in / out · get in</i> (arrive) · <i>get on / off</i> (a plane, a train) · <i>look around</i> (visit a place) · <i>fill in</i> (a form) · <i>hold up</i> (delay): <i>We were held up in traffic.</i></p>'),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">If it will rain, we stay inside.</span><span class="ok">If it rains, we\'ll stay inside.</span><span class="x">Can you pick up me?</span><span class="ok">Can you pick me up?</span><span class="x">When I will arrive, I call you.</span><span class="ok">When I arrive, I\'ll call you.</span><span class="x">Unless you don\'t hurry, …</span><span class="ok">Unless you hurry, …</span></div>')]
    return UN.two(65, 'first conditional · phrasal verbs', 'Language focus · Grammar', "If you check in online, …", left, right)

def p66():
    text = UN.reading_text('Text 6.1 · From the Events Today blog', 'Planning a launch event? Five tips from the professionals', [
        "Before you book anything, decide on one goal. Do you want new customers, journalists or partners? If you don't know why you're having the event, your guests won't know either – and they won't remember it.",
        "Good venues get booked up months in advance, especially in big cities. If you book early, you'll get a better price and more choice. Always visit the venue in person: check the sound, the lighting, wheelchair access and the Wi-Fi.",
        "Think about your guests before the day. Ask about dietary needs when they reply. If guests are coming from abroad, send them an itinerary and some tips for getting around the city. Small things – a name badge, a warm welcome – make a big difference.",
        "Keep the programme short. Speeches should be under ten minutes, and nobody wants to stand for an hour. If people are bored or tired, they'll leave early – and they'll leave with your free samples, not with your message.",
        "The event doesn't end when the guests go home. Follow up within 48 hours: thank everyone, send the best photos and give one clear next step. If you wait two weeks, people will have forgotten you."])
    left = [text, ex(9, 'Read the text. Write the paragraph (A–E) for each heading.', 'i', 4, hs='u6a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} Know why</div><div>{0} The day after</div><div>{0} Book early</div><div>{0} Keep it short</div><div>{0} Look after your guests</div></div>'.format(B('s')))]
    right = [photo('u6-reading', 'A launch event: a short speech, guests with drinks', 'Photorealistic photo, elegant product launch event on a rooftop at dusk, a young woman giving a short speech with a microphone, guests holding drinks and listening, city lights in the background, warm festive mood, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u6a10', body=ol(['Why do you need one clear goal?', 'What happens if you book the venue early?', 'What should you send to guests from abroad?', 'How long should speeches be?', 'What should you do within 48 hours?'])),
             ex(11, 'Find words or phrases in the text that mean …', 'i', 4, hs='u6a11', body=ol(['completely reserved (B)', 'food that some people can\'t or don\'t eat (C)', 'travel from place to place in a city (C)', 'contact someone again after an event (E)'])),
             box('tip', 'Over to you', '<p>Which tip is the most important? Think of an event you went to. Which tips did the organisers follow?</p>')]
    return UN.two(66, 'planning an event', 'Reading', 'Fewer speeches, more memories', left, right)

def p67():
    ul = table(['', 'Useful expressions'], [
        ['Starting', 'Is this your first time in …? · How was your trip? · Are you enjoying the fair?'],
        ['Keeping it going', 'Where are you staying? · How long are you here for? · What brings you to …?'],
        ['Asking for recommendations', 'Can you recommend anywhere to eat? · What should I see while I\'m here?'],
        ['Recommending', 'You should try … · If you like …, you\'ll love … · I\'d really recommend …'],
        ['Responding', 'That sounds great. · I\'ll definitely try it. · Thanks for the tip!'],
        ['Ending', 'It was great talking to you. · Let\'s keep in touch. · Enjoy the rest of the fair!']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo meets Yuna Seo at the trade fair. Complete the conversation with the words in the box. Then listen and check.', 'ip', 6, audio='6.2', hs='u6a12', body='<div class="wbox">first time · staying · recommend · try · love · definitely</div>' + dialogue([
        ('YUNA', f'Is this your first {B()} (1) in Busan?'), ('LEO', "It is, yes. I got in on Sunday night."), ('YUNA', f'Where are you {B()} (2)?'),
        ('LEO', f'Near Haeundae Beach. Can you {B()} (3) anywhere to eat?'), ('YUNA', f'If you like fish, you should {B()} (4) Jagalchi market. And if you like spicy food, you\'ll {B()} (5) dwaeji gukbap.'),
        ('LEO', f"That sounds great. I'll {B()} (6) try it.")])),
        box('str', 'Strategy · Safe small-talk topics', '<p><b>Safe:</b> the trip, the city, food, the event, sport, weather.<br><b>Risky with new contacts:</b> money and salaries, politics, religion, age, family problems. Ask open questions and listen for something to follow up.</p>')]
    right = [lex(ex(13, 'Linking sounds. Listen. Which sounds link?', 'i', 4, audio='6.3', body=ol(['check in', 'pick it up', 'get on a plane', 'look around']) + '<p style="font-size:11.2px;color:#5d6b7e">A consonant at the end of a word often links to a vowel at the start of the next word: <i>pi-ki-tup</i>.</p>'), 'u6L13'),
             ex(14, 'Listen again and repeat the sentences. Then make your own with <i>check in, drop it off, set off early</i>.', 'p', 3, audio='6.3'),
             ex(15, 'Mingle. You are at a trade fair. Talk to three people for two minutes each.', 'c', 8, body='<div class="cards"><div class="card"><b>Start</b> a conversation on a safe topic.</div><div class="card"><b>Ask for</b> and give one recommendation.</div><div class="card"><b>End</b> politely and move on.</div></div>')]
    return UN.two(67, 'small talk abroad', 'Functional language · Pronunciation', 'Is this your first time here?', left, right,
                  top=box('ul', 'Useful language · Small talk and recommendations', ul, style='padding-bottom:2mm'), lw='50%')

def p68():
    m = mail('<b>To</b> Yuna Seo, Hanbit Foods<br><b>Subject</b> Invitation: Verdeo launch party, Seoul', [
        '<span class="hl1">Dear Ms Seo,<br>We are delighted to invite you to the launch party for Verdeo Snacks in Korea.</span>',
        '<span class="hl2">The party will take place on Friday 28 November from 7 to 10 p.m. at the Sky Garden, Lotte Hotel, Myeongdong.</span>',
        '<span class="hl3">After a short welcome at 7.30, our CEO will present our new Korean flavours, and you will be able to taste them. Dinner will be served at 8.15.</span>',
        '<span class="hl4">Please let us know by 14 November whether you will be able to attend, and tell us about any dietary needs.</span>',
        '<span class="hl6">We look forward to seeing you there.<br>Kind regards,<br>Ji-woo Park · Marketing Assistant, Verdeo Snacks</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:14px;margin:2.4mm 0 4mm;width:96%">End-of-year dinner<br>– Fri 12 Dec, 7 p.m.<br>– Casa Verde, Rua Augusta 24<br>– CEO: results 7.45 / dinner 8.30<br>– reply to Ana by 1 Dec<br>– smart casual</div>'
    left = [m, ex(21, 'Match each colour in the invitation to its content.', 'i', 3, hs='u6a16', body=opts(['a programme', 'd date, time and venue', 'b reply', 'e greeting and purpose', 'c closing'])),
            ex(22, 'Find four formal phrases in the invitation. How would you say them in a message to a friend?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Purpose</b> We are delighted / pleased to invite you to …<br><b>Details</b> The event will take place on … at … · It starts at … and ends at …<br><b>Programme</b> After a welcome drink, … · There will be …<br><b>Reply</b> Please let us know by … whether you will be able to attend. · Please RSVP by …<br><b>Closing</b> We look forward to seeing you. · Kind regards,</p>"),
             box('str', 'Strategy · Make it easy to say yes', '<p>Put the date, time and place in the first two lines. Say clearly how and by when to reply – and ask about dietary needs or access.</p>'),
             ex(23, 'Read the notes. Write the invitation (100–130 words). Use the five parts of the model.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(69, 'planning an event', 'Writing', 'An invitation', left, right, intro='A good invitation answers every question before the guest asks it: what, when, where, why – and how to reply.')

def p69():
    left = [ex(16, 'Look at the photo. How does Leo look? What do you think happened to him?', 'p', 3),
            ex(17, 'Listen to the episode. What happens to Leo? Tick (✓) the true sentences.', 'i', 4, audio='6.4', hs='u6a20', body=ticks(['His phone died on the plane.', 'His suitcase went to Tokyo.', 'He took the metro to the hotel.', 'A taxi driver who spoke Portuguese helped him.', 'He bought a suit at the fair.', 'His suitcase arrives at the end.'])),
            ex(18, 'Listen again. True or false?', 'i', 5, audio='6.4', hs='u6a21', body=lrows(['Hana called Leo ten times.', 'It was sunny when Leo arrived.', 'Ji-woo solved a problem at a launch event.', 'Min-jun arrived early for his interview.', 'Leo wants to hire Ji-woo.']))]
    right = [ex(19, 'Complete what they say. Then check in the audioscript on page 161.', 'i', 4, hs='u6a22', body=ol([f'A taxi driver picked me {B("s")}.', f"If the airline doesn't find my bag, I'll {B()} to buy a suit.", f"If they find it, they'll drop it {B('s')} at your hotel.",
                f'What will you do if a big event {B()} wrong?', f'If you join Verdeo, what {B()} you do in your first month?', f'Your suitcase has {B()} from Tokyo!'])),
             ex(20, 'Discuss. Who would you hire, Ji-woo or Min-jun? Why? What question would you ask in a job interview?', 'g', 5)]
    return UN.connected(68, 6, 'Lost in Busan', 'Leo has arrived in Busan for the food trade fair. He is meeting Hana at the Verdeo stand before the interviews for the marketing assistant job. But his journey was … interesting.',
        ('u6-connected', 'Leo at a trade fair café, tired but smiling; Hana and a young Korean woman', 'Photorealistic photo, café area of a busy trade fair in Busan, a Brazilian man in his early thirties with short dark hair in a brand-new white shirt (Leo) looking tired but smiling, a Korean woman in her thirties with a laptop (Hana) laughing, a confident young Korean woman in her twenties with a folder (Ji-woo) waiting at the next table, natural light, 16:9'),
        left, right, '<p>Episode 7: <i>The wrong delivery</i> – the first Verdeo shipment arrives in Seoul. But something is wrong …</p>')

def p70():
    left = [ex(24, 'Plan. In groups, read the brief and plan the event: venue, programme, catering, a gift for guests and the budget.', 'g', 10, body='<div class="wbox" style="font-size:12px;line-height:1.6">• Launch party for a new product, 120 guests (30 from abroad)<br>• Friday evening, 3 hours · budget €12,000<br>• Goal: meet new distributors and journalists</div>'),
            ex(25, 'Problems! Your teacher gives you a problem card. Prepare solutions with the first conditional.', 'g', 5, body='<div class="model">If the venue is booked up, we\'ll use the art gallery instead.</div>')]
    right = [ex(26, 'Present your plan in two minutes. Every member of the group speaks.', 'g', 8),
             ex(27, 'Vote. Give stars to each group\'s plan.', 'c', 4, body=stars(['Clear goal and programme', 'Good for guests from abroad', 'Inside the budget', 'Good solutions to problems', 'First conditional and travel vocabulary']))]
    return UN.task(70, 'Plan a launch event', ('u6-task', 'An event team planning around a table with a floor plan', 'Photorealistic wide banner photo, four diverse colleagues planning an event around a table covered with a venue floor plan, sticky notes and a laptop showing a budget, one pointing at the plan, bright modern office, candid, 5:1 panoramic'),
        '<b>Scenario</b> Your company is launching a new product in another country. <b>Your mission:</b> plan the launch party, solve problems before they happen, and present your plan to the class.',
        [('Plan', '10 min'), ('Problems', '5 min'), ('Present', '8 min'), ('Vote', '4 min')], left, right)

def p71():
    return UN.nutshell(71, [
        ('Travel and events', 'book a flight · check in / out · boarding pass · connecting flight · delayed · jet lag · itinerary · venue · catering · guest list'),
        ('Lost luggage', 'My suitcase hasn\'t arrived. · Could you fill in this form? · We\'ll deliver it to your hotel.'),
        ('Small talk', 'Is this your first time in …? · How was your trip? · Where are you staying?'),
        ('Recommendations', 'Can you recommend …? · You should try … · If you like …, you\'ll love …'),
        ('Responding and ending', 'That sounds great. · Thanks for the tip! · It was great talking to you.'),
        ('Invitations', 'We are delighted to invite you … · Please let us know by …')],
        'First conditional · phrasal verbs', [['first conditional', '<b>If</b> it <b>rains</b>, we<b>\'ll stay</b> inside.'], ['unless', '<b>Unless</b> we hurry, we\'ll be late.'],
        ['when', '<b>When</b> I land, I\'ll call you.'], ['phrasal verbs', 'pick <b>me</b> up · drop <b>it</b> off · set off · take off']],
        'if / when / unless + Present Simple · no <i>will</i> after <i>if</i>',
        'Interactive exercises for this unit: travel words, the first conditional, the events blog and Episode 6.',
        ['book travel and hotels and ask for services.', 'deal with travel problems.', 'talk about possible future situations with the first conditional.',
         'make small talk with new contacts on safe topics.', 'give and ask for recommendations.', 'plan an event and write an invitation.'])

PAGES = [(62, p62, 'Opener'), (63, p63, 'Opener'), (64, p64, 'Vocabulary'), (65, p65, 'Grammar'), (66, p66, 'Reading'),
         (67, p67, 'Functional language & pronunciation'), (68, p69, 'Connected · Ep. 6'), (69, p68, 'Writing'), (70, p70, 'Real-world task'), (71, p71, 'In a nutshell')]

import reviews as _rv
PAGES = PAGES + _rv.pages(_rv.R2)
