from ukit import *

UN = Unit(9, 'Marketing & Sales', 96)

def p96():
    card = ('<div class="wk">Campaign dashboard · Korea</div><div style="font:700 13.4px Montserrat;margin-bottom:1.4mm">Influencer test · Minji × Verdeo</div>'
            '<div style="display:grid;grid-template-columns:1fr 1fr;gap:1.6mm 3mm;font-size:11.4px">'
            '<div><b style="font:800 17px Montserrat;color:#2a6fd6">4</b> weeks</div><div><b style="font:800 17px Montserrat;color:#2a6fd6">3</b> videos</div>'
            '<div><b style="font:800 17px Montserrat;color:#1ea898">1.8 m</b> views</div><div><b style="font:800 17px Montserrat;color:#1ea898">9.4%</b> engagement</div>'
            '<div><b style="font:800 17px Montserrat;color:#e8a038">+65%</b> sales</div><div><b style="font:800 17px Montserrat;color:#e8a038">$12,500</b> budget</div></div>')
    return UN.opener1(96, ['describing a campaign', 'talking about results', 'reporting what customers said', 'pitching a product'],
        'Marketing & Sales', 'Spread the<br>word',
        ('u9-hero', 'A young Korean influencer filming a video with a snack bar', 'Photorealistic editorial photo, a cheerful young Korean woman influencer filming herself with a smartphone on a small tripod in a bright Seoul café, holding a snack bar in a yellow paper pack and laughing, ring light, plants, candid, 3:2', 'center 35%'),
        card, [
        ex(1, 'Look at the photo. What is the woman doing? Have you ever bought something because of a post?', 'p', 3, sub='a'),
        ex(1, 'Read the dashboard. Then answer the questions.', 'i', 3, sub='b', hs='u9a1b', body=ol(['How long did the campaign run?', 'How many times were the videos watched?', 'By how much did sales go up?', 'What was the budget?'])),
        ex(1, 'Which works best for you: adverts, influencers or recommendations from friends?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:76mm')

def p97():
    collage = f'''<div class="frame" style="left:15mm;top:22mm;width:180mm;height:72mm">{photo('u9-store', 'Shoppers at a Seoul store shelf with Verdeo bars and a survey', 'Photorealistic photo, inside a Seoul supermarket, a young Korean woman with a tablet asking shoppers questions next to a shelf of snack bars in colourful paper packs, three customers of different ages smiling and talking, bright light, wide 5:2')}<div class="cap"><b>Ji-woo Park</b> · customer survey, Hanbit test stores</div></div>
<div class="wcard" style="left:22mm;top:101mm;width:52mm;transform:rotate(-2deg)"><b>1</b> "I saw it on Minji's channel. Really tasty!"</div>
<div class="wcard" style="left:80mm;top:104mm;width:52mm;transform:rotate(1.5deg)"><b>2</b> "Yuzu is my favourite. But the box …"</div>
<div class="wcard" style="left:138mm;top:101mm;width:52mm;transform:rotate(-1deg)"><b>3</b> "A bit expensive. Maybe with a discount."</div>
<div class="wcard" style="left:44mm;top:130mm;width:56mm;transform:rotate(1deg)"><b>4</b> "Brazilian? I thought it was Korean!"</div>
<div class="wcard" style="left:108mm;top:132mm;width:62mm;transform:rotate(-1.5deg)"><b>5</b> "Do you sell it in convenience stores?"</div>'''
    return UN.opener2(97, collage, [
        lex(ex(2, 'Listen to five customers. Complete their comments 1–5.', 'i', 6, sub='a', audio='9.1', body=table(['', 'What they like', 'Problem or wish'], [['1', 'tasty', ''], ['2', '', 'box hard to open'], ['3', '', ''], ['4', '', ''], ['5', '', '']], 't mt')), 'u9L2a'),
        ex(2, 'Which two comments are the most useful for Verdeo? What should they do?', 'p', 4, sub='b')])

def p98():
    rows = [('campaign', 'planned activities to sell or promote something'), ('target market', 'the people you want to sell to'), ('brand awareness', 'how many people know a brand'),
            ('launch a campaign', 'start a campaign'), ('influencer', 'a person with many followers who promotes products'), ('reach', 'how many people see an ad or a post'),
            ('engagement', 'likes, comments and shares'), ('conversion rate', 'the percentage of people who buy'), ('free sample', 'a small product people can try'),
            ('word of mouth', 'people telling friends about a product'), ('lead', 'a person or company that might buy'), ('return on investment (ROI)', 'what you earn compared with what you spend')]
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u9a3', body=match(['target market', 'brand awareness', 'reach', 'engagement', 'conversion rate', 'word of mouth', 'lead', 'return on investment'],
                ['how many people know a brand', 'likes, comments, shares', 'telling friends', 'the people you sell to', 'what you earn vs. spend', 'a possible customer', 'how many people see a post', 'the % who buy'])),
             ex(4, "Complete Ji-woo's post with words from the table.", 'i', 5, hs='u9a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Ji-woo Park</b> · Verdeo Korea · team chat</div><div class="db">Our summer {B()} (1) starts today! 🎉 Our {B()} (2) market: young office workers in Seoul. We\'re giving out 5,000 free {B()} (3) in the subway to build brand {B()} (4) fast. Please share this post – {B()} (5) of mouth is everything! PS last month\'s posts had great {B()} (6): 9% likes and comments.</div></div>'),
             ex(5, 'Describe a campaign you liked. Who was the target market? How did it reach people?', 'p', 5)]
    return UN.vocab(98, 'marketing and sales · social media', 'Getting noticed', rows,
        ('Advertising across cultures', 'Humour, family, success, tradition – an advert that works in one country can fail in another. Some brands have changed their names or slogans because of embarrassing translations. In some markets, people trust influencers; in others, they trust experts or friends. Which advert would NOT work in your country? Why?'), right)

def p99():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u9a6', body=table(['The past passive', 'Reported speech'], [
        ['Three videos <b>were posted</b> in four weeks.', '"It\'s tasty." → She <b>said</b> it <b>was</b> tasty.'],
        ['The campaign <b>was launched</b> in May.', '"We\'ll order more." → They <b>said</b> they <b>would</b> order more.'],
        ['The bars <b>were made</b> in Brazil.', '"Do you sell online?" → He <b>asked if</b> we <b>sold</b> online.'],
        ['The videos <b>were watched</b> 1.8 million times.', '"Send me the figures." → She <b>told me to send</b> her the figures.']], 't mt') +
        ol(['In <i>Three videos were posted</i>, do we know who posted them? Is it important?', 'How do we make the past passive?', '"It\'s tasty." → She said it ___ tasty. Which verb form?', 'Which is correct: <i>He told that …</i> or <i>He said that …</i>?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u9a7', body=ol(['The campaign <b>was launched / launched</b> in March.', 'The bars <b>were made / made</b> in Brazil.', 'She <b>told / said</b> me that she loved the yuzu bar.',
            'He said he <b>had seen / has seen</b> the video the day before.', 'They asked if we <b>sold / do we sell</b> online.', 'She told us <b>to send / send</b> her the figures.', 'The results <b>were presented / are presented</b> to the board last week.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Look again at the comments on page 97. Report what the customers said.', 'p', 5, body='<div class="model">One customer said she had seen the bars on Minji\'s channel.</div>')]
    right = [box('gr', 'Check the rules', "<p><b>Past passive</b> was / were + past participle<br>We use it when the action is more important than the person who did it.<br><i>The video <b>was posted</b> on Friday.</i> · <i>… <b>by</b> Minji</i> (only if important)</p><hr><p><b>Reported speech</b> – the tense usually moves back:<br>is → was · will → would · have seen / saw → had seen · can → could<br><b>say</b> (that) … · <b>tell</b> + person (that) …<br><b>ask</b> + <i>if</i> / wh- + normal word order: <i>He asked where it <b>was made</b>.</i><br><b>tell / ask</b> + person + <i>to</i> + infinitive: <i>She told me <b>to call</b> her.</i></p>"),
             box('tip', 'Common errors at B2', '<div class="errs"><span class="x">He told that it was good.</span><span class="ok">He said that it was good.</span><span class="x">She asked if did we sell it.</span><span class="ok">She asked if we sold it.</span><span class="x">The campaign launched in May.</span><span class="ok">The campaign was launched in May.</span><span class="x">She said me …</span><span class="ok">She told me …</span></div>')]
    return UN.two(99, 'the passive (past) · reported speech', 'Language focus · Grammar', 'It was posted … She said …', left, right)

def p100():
    text = UN.reading_text('Text 9.1 · From a business magazine', 'The small campaign that went big', [
        "When a small tea company in Kenya wanted to sell in Europe, it had a tiny marketing budget. So instead of buying ads, the team sent free samples to two hundred office managers in Berlin and Amsterdam. Each box contained a handwritten card from the farmer who grew the tea.",
        "The results exceeded every expectation. Forty office managers ordered tea for their teams in the first month. Many of them posted photos of the cards online, and the posts were seen by half a million people. A food journalist saw one, called the company and asked if she could visit the farm.",
        "When the marketing director was asked what made the campaign work, she said it wasn't the tea. \"People told us they loved the story,\" she explained. \"They said they felt they knew the farmer.\" The return on investment was more than twelve to one.",
        "The lesson? Reach is not everything. A small campaign with a real story can create something that money often can't buy: word of mouth."])
    left = [text, ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u9a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} The idea</div><div>{0} The results</div><div>{0} The secret</div><div>{0} The lesson</div></div>'.format(B('s')))]
    right = [photo('u9-reading', 'A tea farmer in Kenya writing a card next to tea boxes', 'Photorealistic photo, smiling Kenyan tea farmer in his fifties writing a card by hand at a wooden table on a green tea plantation, small tea boxes with simple labels next to him, soft morning light, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u9a10', body=ol(["Why didn't the company buy ads?", 'What was in each box?', 'How many office managers ordered tea in the first month?', 'What did the journalist ask?', 'What did customers say they loved?'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u9a11', body=ol(['very small (A)', 'written by hand (A)', 'was better than (B)', 'a person who writes for newspapers (B)'])),
             box('tip', 'Over to you', '<p>Find four examples of the past passive and three of reported speech in the text. Then tell a partner about a small brand with a big story.</p>')]
    return UN.two(100, 'describing a campaign', 'Reading', 'Small budget, big story', left, right)

def p101():
    ul = table(['', 'Useful expressions'], [
        ['Describing a campaign', 'The aim was to … · We targeted … · Three videos were posted …'],
        ['Results', 'The figures show that … · Sales went up / rose by 65%. · It exceeded our expectations.'],
        ['What people said', 'Customers told us that … · Many said they had … · One customer asked if …'],
        ['Starting a pitch', 'Imagine if … · Let me tell you a story. · Last year, …'],
        ['Proof', 'In our test, … · 40% of buyers came back. · One customer told us …'],
        ['Closing', 'So what we\'re proposing is … · Can we start with …? · What would you need to say yes?']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo reports the results to Marina. Complete the conversation. Then listen and check.', 'ip', 6, audio='9.2', hs='u9a12', body='<div class="wbox">were · watched · up · said · told · if</div>' + dialogue([
        ('LEO', f'Three videos {B("s")} (1) posted in four weeks. They were {B()} (2) 1.8 million times.'), ('MARINA', 'And sales?'),
        ('LEO', f'Sales went {B("s")} (3) by 65%. Almost two thirds of customers {B()} (4) they had seen the bars on Minji\'s channel.'),
        ('LEO', f'Some {B()} (5) us it was a bit expensive, and one customer asked {B("s")} (6) we sold the bars in convenience stores.')])),
        box('str', 'Strategy · Storytelling in sales', '<p>Facts tell, stories sell. Start with a person and a problem (<i>Every morning, Mina has no time for breakfast …</i>), show how your product helps, then add one or two figures as proof. End with a clear next step.</p>')]
    right = [lex(ex(13, 'Numbers and percentages. Listen. How do we say these numbers?', 'i', 4, audio='9.3', body='<div style="display:grid;grid-template-columns:1fr 1fr;gap:1mm 6mm;margin-top:2mm;font-size:13px"><div>1 1.8 million</div><div>5 2/3</div><div>2 9.4%</div><div>6 0.5%</div><div>3 65%</div><div>7 5:1</div><div>4 12,500</div><div>8 2027</div></div><p style="font-size:11.2px;color:#5d6b7e">No -s: <i>two million, five thousand, ten percent</i>. Decimals: <i>point</i>.</p>'), 'u9L13'),
             ex(14, 'Listen again and repeat. Then write six numbers for your partner to say.', 'p', 3, audio='9.3'),
             ex(15, 'Report a campaign in one minute. Use the passive, two numbers and one thing a customer said.', 'p', 8, body='<div class="wbox" style="font-size:12px">Summer sale · 2,000 posters · 4 weeks · visits +32% · "Great prices!" · "The website is slow."</div>')]
    return UN.two(101, 'talking about results', 'Functional language · Pronunciation', 'The figures show that …', left, right,
                  top=box('ul', 'Useful language · Results and pitching', ul, style='padding-bottom:2mm'), lw='50%')

def p102():
    m = mail('<b>Report</b> · Influencer test, Seoul · <b>To</b> Marina Lopes · <b>From</b> Leo Martins', [
        '<span class="hl1"><b>Aim</b> The aim of the campaign was to build brand awareness among young office workers in Seoul.</span>',
        '<span class="hl2"><b>What we did</b> Three videos were posted by the influencer Minji over four weeks, and 5,000 samples were given out in the subway.</span>',
        '<span class="hl3"><b>Results</b> Sales in the twenty test stores rose by 65%, and the videos were watched 1.8 million times. ROI: nearly 5:1.</span>',
        '<span class="hl4"><b>Feedback</b> Customers told us that the box was hard to open. Many said they had discovered us on Minji\'s channel.</span>',
        '<span class="hl6"><b>Recommendations</b> We recommend redesigning the box and talking to convenience store chains.</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Cold brew coffee · Lisbon<br>– aim: students know it<br>– May: 3,000 samples, 2 unis + video<br>– video 240k views, sales +38%<br>– "love the taste" / "can too big"<br>– café: "deliver twice a week?"</div>'
    left = [m, ex(16, 'Match each colour in the report to its content.', 'i', 3, hs='u9a16', body=opts(['a aim', 'd customer feedback', 'b what we did', 'e recommendations', 'c results'])),
            ex(17, 'Find examples of the passive and of reported speech in the report. Why are they useful in reports?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Aim</b> The aim of the campaign was to …<br><b>What we did</b> … were given out / posted / sent …<br><b>Results</b> Sales rose / fell by … · … was / were seen by …<br><b>Feedback</b> Customers told us that … · Many said (that) … · One customer asked if …<br><b>Recommendations</b> We recommend + -ing … · We suggest …</p>"),
             box('str', 'Strategy · Headings and numbers', '<p>Busy managers scan reports. Use short headings, put the most important number in the first line of each part, and keep opinions for the recommendations.</p>'),
             ex(18, 'Read the notes. Write a campaign report (about 150 words). Use the five parts of the model.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(102, 'describing results', 'Writing', 'A campaign report', left, right, intro='A short report tells busy readers what you did, what happened and what to do next – in less than a minute.')

def p103():
    left = [ex(19, 'Look at the photo. Why are Ji-woo and Leo so excited?', 'p', 3),
            ex(20, 'Listen to the episode. Tick (✓) the true sentences.', 'i', 4, audio='9.4', hs='u9a20', body=ticks(["Minji's video was posted on Friday.", 'It was watched three million times in a week.', 'The bars sold out in eleven stores.', 'Ms Han saw the video herself on TV.', 'GoMart has 4,000 stores.', 'Leo will meet Ms Han on Wednesday.'])),
            ex(21, 'Listen again. True or false?', 'i', 5, audio='9.4', hs='u9a21', body=ol(['In the video, Minji is eating a bar on the subway.', 'Minji is laughing in the video.', 'Ms Han is the director for new products.', 'Ms Han asked for a long presentation.', 'Customers say the bars taste like home.']))]
    right = [ex(22, 'Complete what they say. Then check in the audioscript.', 'i', 4, hs='u9a22', body=ol([f'It {B("s")} posted on Friday night.', f'Hundreds of people asked where they {B()} buy the bars.', f'She said the bars {B("s")} sold out in eleven stores.',
                f'My team {B()} me it was your product.', f'The flavours were {B()} here in Seoul.', f'She asked me to {B()} her our story.'])),
             ex(23, 'Discuss. Why does Ms Han want a story, not a product presentation? Write the first sentence of Leo\'s pitch.', 'g', 5)]
    return UN.connected(103, 9, 'Going viral', "The bars are in twenty Hanbit stores, and the influencer test with Minji is almost finished. It's Monday morning at the small Verdeo office in Seoul. Ji-woo has news.",
        ('u9-connected', 'Ji-woo excitedly showing Leo a viral video on her phone', 'Photorealistic photo, small bright startup office in Seoul, a young Korean woman (Ji-woo) excitedly showing her phone to a Brazilian man in his early thirties (Leo) who looks amazed, a laptop on the desk with a social media page full of comments, boxes of snack bars in yellow packs, morning light, 16:9'),
        left, right, '<p>Episode 10: <i>Final offer</i> – Leo and Rafael negotiate with GoMart. Can they reach a deal?</p><p class="sm">The audioscript is at the back of the book.</p>')

def p104():
    left = [ex(24, 'Prepare a 60-second pitch for a product (your own or a card from your teacher).', 'i', 10, body=table(['Part', 'Your notes'], [['Hook · Imagine if …', ''], ['Story · a customer and a problem', ''], ['Proof · two figures', ''], ['Next step', '']], 't mt'))]
    right = [ex(25, 'Pitch in groups of four. The others are buyers: after each pitch they say yes or no – and why.', 'g', 10),
             ex(26, 'Feedback. Give stars and choose the best pitch.', 'g', 5, body=stars(['A strong hook', 'A short, clear story', 'Figures said correctly', 'What customers said (reported speech)', 'A clear next step']))]
    return UN.task(104, 'The 60-second pitch', ('u9-task', 'A young woman pitching to two buyers in a lift', 'Photorealistic wide banner photo, a confident young professional woman talking enthusiastically to two senior business people in a modern glass elevator, holding a tablet, city view behind, candid, 5:1 panoramic'),
        '<b>Scenario</b> You meet an important buyer in the lift. You have 60 seconds before the doors open. <b>Your mission:</b> tell a short story, prove it with numbers and what customers said, and get a meeting.',
        [('Prepare', '10 min'), ('Pitch', '60 sec each'), ('Decide', '2 min'), ('Feedback', '5 min')], left, right)

def p105():
    return UN.nutshell(105, [
        ('Marketing and sales', 'campaign · target market · brand awareness · influencer · reach · engagement · conversion rate · word of mouth · lead · ROI'),
        ('Describing results', 'The figures show that … · Sales went up / rose by … · It exceeded our expectations.'),
        ('Reporting', 'Customers told us that … · Many said they had … · One customer asked if …'),
        ('Pitching', 'Imagine if … · Let me tell you a story. · What would you need to say yes?'),
        ('Numbers', '1.8 million · 9.4% · 12,500 · two thirds · five to one')],
        'The past passive · reported speech', [['past passive', 'The video <b>was posted</b> on Friday.'], ['say', 'She <b>said</b> (that) it <b>was</b> tasty.'],
        ['tell', 'He <b>told me</b> (that) he <b>had seen</b> it.'], ['ask', 'She <b>asked if</b> we <b>sold</b> online.']],
        'tense moves back · tell + person · reported questions: normal word order',
        'Interactive exercises for this unit: marketing words, the passive, reported speech and Episode 9.',
        ['describe a marketing campaign and its aims.', 'talk about results with numbers and percentages.', 'use the past passive to describe what was done.',
         'report what customers and colleagues said.', 'tell a story to make a sales pitch.', 'write a short campaign report.'])

PAGES = [(96, p96, 'Opener'), (97, p97, 'Opener'), (98, p98, 'Vocabulary'), (99, p99, 'Grammar'), (100, p100, 'Reading'),
         (101, p101, 'Functional language & pronunciation'), (102, p102, 'Writing'), (103, p103, 'Connected · Ep. 9'), (104, p104, 'Real-world task'), (105, p105, 'In a nutshell')]

import reviews as _rv
PAGES = PAGES + _rv.pages(_rv.R3)
