from ukit import *

UN = Unit(11, 'Presentations', 120)

def graph(points, labels, color='#1ea898', title=''):
    """Small line graph: points as (x 0–100, y 0–100 where 100 = top)."""
    pts = ' '.join(f'{14 + x * 1.7:.0f},{86 - y * 0.72:.0f}' for x, y in points)
    lab = ''.join(f'<text x="{14 + x * 1.7:.0f}" y="98" font-size="8" fill="#9aa5b1" text-anchor="middle" font-family="Inter">{t}</text>' for x, t in labels)
    return (f'<svg viewBox="0 0 190 104" style="width:100%;display:block"><text x="4" y="10" font-size="9" font-weight="700" fill="#16223c" font-family="Montserrat">{title}</text>'
            f'<g stroke="#e8edf3"><line x1="14" y1="22" x2="186" y2="22"/><line x1="14" y1="50" x2="186" y2="50"/><line x1="14" y1="86" x2="186" y2="86"/></g>'
            f'<polyline fill="none" stroke="{color}" stroke-width="3" stroke-linejoin="round" points="{pts}"/>{lab}</svg>')

def p120():
    card = ('<div class="wk">Slide 2 · Korea in numbers</div><div style="font:700 13.4px Montserrat;margin-bottom:1.4mm">Six months, one big trend</div>'
            + graph([(0, 2), (20, 6), (40, 32), (60, 55), (80, 98), (100, 92)], [(0, 'Dec'), (40, 'Feb'), (80, 'May')], '#2a6fd6')
            + '<div style="font-size:11.2px;margin-top:1mm"><b>8,000</b> bars in Dec → <b>92,000</b> in May · repeat customers <b>40%</b></div>')
    return UN.opener1(120, ['structuring a presentation', 'signposting', 'describing trends and graphs', 'handling questions', 'presenting online'],
        'Presentations', 'The big<br>picture',
        ('u11-hero', 'A presenter in front of a big screen with a graph, audience listening', 'Photorealistic editorial photo, confident young presenter on a small stage in a modern auditorium pointing at a large screen with a simple rising line graph, audience of professionals listening attentively, warm stage light, 3:2', 'center 40%'),
        card, [
        ex(1, 'Look at the photo. How does the presenter keep the audience interested?', 'p', 3, sub='a'),
        ex(1, "Read Leo's slide. Then answer the questions.", 'i', 3, sub='b', hs='u11a1b', body=ol(['How many bars were sold in December?', 'When was the peak?', 'How many bars were sold at the peak?', 'What percentage are repeat customers?'])),
        ex(1, 'When did you last give or watch a presentation? Was it good? Why (not)?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:78mm')

def p121():
    gs = [('A', 'Costs', [(0, 60), (20, 75), (40, 55), (60, 70), (80, 20), (100, 15)], [(0, 'Q1'), (40, 'Q2'), (80, 'Q3')], '#c0392b'),
          ('B', 'Online orders', [(0, 10), (20, 12), (40, 14), (60, 16), (80, 80), (100, 85)], [(0, 'Aug'), (80, 'Nov')], '#2a6fd6'),
          ('C', 'Users', [(0, 15), (20, 30), (40, 45), (60, 60), (80, 95), (100, 85)], [(0, 'Jan'), (60, 'Jun'), (80, 'Jul')], '#1ea898'),
          ('D', 'Market share', [(0, 30), (25, 32), (50, 50), (75, 52), (100, 52)], [(0, '2025'), (100, 'now')], '#e8a038')]
    pos = [(15, 22), (106, 22), (15, 82), (106, 82)]
    collage = ''.join(f'<div class="tag" style="left:{x - 2}mm;top:{y - 2.5}mm;z-index:2">{l}</div><div class="wcard" style="left:{x}mm;top:{y}mm;width:89mm;height:54mm">{graph(p, lb, c, t)}</div>'
                      for (l, t, p, lb, c), (x, y) in zip(gs, pos))
    collage += '<div class="sticky" style="left:60mm;top:141mm;width:90mm;transform:rotate(-1.5deg);font-size:14px">Rule of three: say it in 3 parts – people remember 3!</div>'
    return UN.opener2(121, collage, [
        lex(ex(2, 'Listen to four people describing graphs. Match each speaker 1–4 with a graph A–D.', 'i', 6, sub='a', audio='11.1', body=opts(['Speaker 1 ___', 'Speaker 3 ___', 'Speaker 2 ___', 'Speaker 4 ___'])), 'u11L2a'),
        ex(2, 'Choose a graph and describe it. Your partner points to it.', 'p', 4, sub='b')])

def p122():
    rows = [('rise / increase / go up', 'move to a higher level'), ('fall / decrease / go down', 'move to a lower level'), ('peak', 'reach the highest point'),
            ('level off', 'stop rising or falling'), ('fluctuate', 'go up and down'), ('stand at', 'be at a level'), ('dramatically / sharply', 'very much and very fast'),
            ('steadily', 'slowly and regularly'), ('slightly', 'a little'), ('quarter (Q1–Q4)', 'a period of three months'),
            ('market share', 'the part of a market a company has'), ('forecast', 'what will probably happen')]
    right = [ex(3, 'Match the words 1–8 with the meanings a–h.', 'i', 4, hs='u11a3', body=match(['rise / increase', 'fall / decrease', 'peak', 'level off', 'fluctuate', 'dramatically', 'steadily', 'slightly'],
                ['reach the highest point', 'go up and down', 'go up', 'slowly and regularly', 'a little', 'go down', 'stop changing', 'very much and fast'])),
             ex(4, 'Complete the description of the graph.', 'i', 5, hs='u11a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="db">Sales {B()} (1) steadily from January to April. They {B()} (2) in May at 90,000. In June they fell {B()} (3) – only 2%. Then they levelled {B("s")} (4) at about 88,000. Prices {B()} (5) a lot during the year: up, down, up. And online orders increased {B()} (6) – from 5,000 to 20,000.</div></div>'),
             ex(5, 'Draw a simple graph about your life (sleep, coffee, sport, screen time). Describe it to a partner.', 'p', 5)]
    return UN.vocab(122, 'trends and graphs', 'Up, down and level', rows,
        ('Presentation styles', 'In some cultures, presenters give the background and the data first and the conclusion at the end. In others, the audience wants the conclusion in the first minute. Some audiences enjoy stories and humour; others expect facts and detail. What do audiences expect in your country?'), right)

def p123():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u11a6', body=table(['Describing trends', 'Tenses for results'], [
        ['Sales <b>rose sharply</b>. (verb + adverb)', 'Last year, sales <b>rose</b> by 20%. (finished)'],
        ['There was <b>a sharp rise</b> in sales. (adjective + noun)', 'This year, sales <b>have risen</b> by 30%. (until now)'],
        ['Costs <b>fell slightly</b> in May.', 'In May, sales <b>peaked</b> at 92,000.'],
        ['There was <b>a slight fall</b> in costs.', 'Since May, costs <b>have fallen</b> slightly.']], 't mt') +
        ol(['In <i>Sales rose sharply</i>, is <i>rose</i> a verb or a noun?', 'In <i>a sharp rise</i>, is <i>sharp</i> an adjective or an adverb?', 'Which tense do we use for a finished period (<i>last year, in May</i>)?', 'Which tense do we use for a period that continues to now (<i>this year, since May</i>)?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u11a7', body=ol(['Sales rose <b>sharply / sharp</b> in March.', 'There was a <b>slight / slightly</b> fall in costs.', 'Prices increased <b>by / of</b> 10%.',
            'There was an increase <b>of / by</b> 10%.', 'Last year our market share <b>was / has been</b> 2%.', 'Since January, costs <b>have risen / rose</b> steadily.', 'Sales <b>rose / have risen</b> to 92,000 in May.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Describe the data in five sentences. Use both forms and the right tense.', 'p', 5, body=table(['Online shop', 'Last year', 'This year (so far)'], [['Orders', '24,000', '41,000'], ['Returns', '8%', '5%'], ['App users', '2,000', '9,500']], 't mt'))]
    right = [box('gr', 'Check the rules', "<p><b>verb + adverb</b> rise sharply · fall slightly · increase steadily · grow dramatically<br><b>adjective + noun</b> a sharp rise · a slight fall · a steady increase · a dramatic growth</p><p><b>Prepositions</b> rise <b>by</b> 20% (the change) · rise <b>to</b> 80k (the end point) · <b>from</b> 50k <b>to</b> 80k · a rise <b>of</b> 20% · stand <b>at</b> 60k</p><hr><p><b>Tenses for results</b><br>Past Simple – a finished time: <i>last year, in May, in Q1</i><br>Present Perfect – up to now: <i>this year, since May, so far</i></p>"),
             box('tip', 'Common errors at B2', '<div class="errs"><span class="x">Sales rose sharp.</span><span class="ok">Sales rose sharply.</span><span class="x">a rise by 20%</span><span class="ok">a rise of 20%</span><span class="x">Last year sales have risen.</span><span class="ok">Last year sales rose.</span><span class="x">Since May costs fell.</span><span class="ok">Since May costs have fallen.</span></div>')]
    return UN.two(123, 'verbs and adverbs for trends · tenses for results', 'Language focus · Grammar', 'Sales rose sharply', left, right)

def p124():
    text = UN.reading_text('Text 11.1 · From a communication blog', 'Death by PowerPoint', [
        "Most of us have seen it: a speaker reads forty slides of small text while the audience looks at their phones. Experts call it \"death by PowerPoint\", and it is one of the biggest wastes of time in business.",
        "So what makes a presentation work? Start with a simple structure that the audience can follow: tell them what you are going to say, say it, then tell them what you said. Use signposts – \"First …\", \"Let's move on to …\", \"To sum up …\" – so they always know where they are.",
        "Keep the slides simple: one idea per slide, a big number or a clear picture, and only a few words. The slides support you; they are not your script. When you show a graph, tell people what to look at: \"As you can see, sales doubled after the campaign.\"",
        "Online, it is even more important. Look at the camera, not the screen. Stop every few minutes to ask a question. And always prepare for the hardest question you could get – because someone will ask it."])
    left = [text, ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u11a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} The problem</div><div>{0} Simple slides</div><div>{0} Structure and signposts</div><div>{0} Online</div></div>'.format(B('s')))]
    right = [photo('u11-reading', 'A bored audience looking at phones during a presentation full of text', 'Photorealistic photo, bored audience in a meeting room looking at their phones while a presenter reads a slide full of tiny text and bullet points, one person yawning, slightly humorous mood, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u11a10', body=ol(['What is "death by PowerPoint"?', 'What is the simple structure?', 'How many ideas should a slide have?', 'What should you do when you show a graph?', 'Where should you look when you present online?'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u11a11', body=ol(['words that show where you are in a talk (B)', 'the text you read from (C)', 'help, give strength to (C)', 'get ready for (D)'])),
             box('tip', 'Over to you', '<p>Look at your last presentation or a slide from work. How could you make it simpler?</p>')]
    return UN.two(124, 'structuring a presentation', 'Reading', 'Less is more', left, right)

def p125():
    ul = table(['', 'Useful expressions'], [
        ['Introduction', "Today I'd like to talk about … · I've divided my talk into three parts."],
        ['Sequencing', 'First, … · Then … · Finally, …'],
        ['Moving on', "That brings me to … · Let's move on to … · Now let's look at …"],
        ['Visuals', 'As you can see, … · If you look at this graph, … · The key number here is …'],
        ['Concluding', 'To sum up, … · So, the three key points are … · Thank you for listening.'],
        ['Questions', "That's a good question. · I'm coming to that. · Can I get back to you on that?"]], 't keycol', ['27%', '73%'])
    left = [ex(12, "Complete the start and the end of Leo's presentation. Then listen and check.", 'ip', 6, audio='11.2', hs='u11a12', body='<div class="wbox">parts · First · Finally · start · on · sum</div>' + dialogue([
        ('LEO', f"Today I'd like to talk about our first six months in Korea. I've divided my presentation into three {B()} (1). {B()} (2), I'll show you the sales figures. Then I'll talk about our partners. {B()} (3), I'll look at the plan for next year."),
        ('LEO', f"So, let's {B()} (4) with sales. … Let's move {B('s')} (5) to our partners. … To {B()} (6) up, then: strong sales, two good partners and a clear plan.")])),
        box('str', 'Strategy · The rule of three', '<p>People remember things in threes. Give three parts, three reasons or three key numbers – not seven. <i>Where we are, why it worked, what\'s next.</i></p>')]
    right = [lex(ex(13, 'Pausing and emphasis. Listen. Mark the pauses ( | ) and underline the stressed words.', 'i', 4, audio='11.3', body='<div class="wbox" style="font-size:12.6px;line-height:1.7">In our first six months sales rose steadily and in May they reached ninety-two thousand bars. That\'s a rise of more than a thousand percent.</div><p style="font-size:11.2px;color:#5d6b7e">Pause between chunks of meaning. Stress the key word in each chunk – usually a number or a new idea.</p>'), 'u11L13'),
             ex(14, 'Listen again and read the text aloud with the same pauses. Your partner says: too fast, too slow or just right?', 'p', 3, audio='11.3'),
             ex(15, 'Handling questions. Present a graph from page 121 for one minute. The group asks difficult questions.', 'g', 8, body='<div class="model">That\'s a good question. Let me show you the figures again.</div>')]
    return UN.two(125, 'signposting · handling questions', 'Functional language · Pronunciation', "Let's move on to …", left, right,
                  top=box('ul', 'Useful language · Signposting and questions', ul, style='padding-bottom:2mm'), lw='50%')

def p126():
    def slide(cls, t, sub):
        return f'<div class="{cls}" style="border:1.2px solid #d5dce5;border-radius:1.6mm;padding:2.4mm 3mm;margin-bottom:2mm"><div style="font:800 13px Montserrat">{t}</div><div style="font-size:11px;color:#5d6b7e">{sub}</div></div>'
    slides = (slide('hl1', 'Korea · six months in numbers', 'Leo Martins · board meeting · June') + slide('hl2', '+1,000%', '8,000 → 92,000 bars a month')
              + slide('hl3', 'Why? Flavours · Influencer · GoMart', 'three reasons') + slide('hl4', 'Next: Japan 2027', 'an Asia office in Seoul'))
    notes = '<div class="doc" style="margin-top:2mm"><div class="dh"><b>Speaker notes · slide 2</b></div><div class="db">As you can see, sales started slowly in December. After the influencer campaign they rose dramatically, and in May they peaked at 92,000. That\'s a rise of more than a thousand percent.</div></div>'
    card = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Online shop · this year<br>– orders: 2,000 (Jan) → 7,500 (now)<br>– why? new app, free delivery, summer campaign<br>– forecast: 10,000/month by Dec</div>'
    left = [slides, notes, ex(16, 'Match each colour to its slide type.', 'i', 3, hs='u11a16', body=opts(['a title slide', 'c reason', 'b key number', 'd next step'])),
            ex(17, 'Compare the slide and the speaker notes. What is on the slide? What is only in the notes?', 'p', 4)]
    right = [box('ul', 'Useful phrases for notes', "<p><b>Start</b> Today I'd like to show you …<br><b>Graph</b> As you can see, … rose / fell / peaked …<br><b>Reasons</b> There are three reasons: … · This was because …<br><b>End</b> To sum up, … · So the next step is …</p>"),
             box('str', 'Strategy · Slides vs notes', '<p>Slides: one idea, a big number, under ten words. Notes: full sentences, signposts and the story behind the number. If you can read your slide in two seconds, it\'s a good slide.</p>'),
             ex(18, 'Read the data card. Write three slides and short speaker notes for each.', 'i', 15, body=card + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(126, 'structuring a presentation', 'Writing', 'Slides and speaker notes', left, right, intro='Good slides are short. The story is in what you say – so write your speaker notes as carefully as your slides.')

def p127():
    left = [ex(19, 'Look at the photo. Who is Leo presenting to? How do you think he feels?', 'p', 3),
            ex(20, 'Listen to the episode. Tick (✓) the true sentences.', 'i', 4, audio='11.4', hs='u11a20', body=ticks(['Leo says he will talk about three things.', 'Sales peaked in December.', 'Shipping costs have fallen slightly.', 'Leo expects sales to fall in the summer.', 'Leo proposes an Asia office in Seoul.', 'Marina wants to talk to Rafael after the call.'])),
            ex(21, 'Listen again. True or false?', 'i', 5, audio='11.4', hs='u11a21', body=ol(['Sales rose by more than 1,000% in six months.', "Rafael's question is about the summer.", 'The summer forecast is 90,000 bars a month.', '40% of buyers are repeat customers.', 'No Japanese distributors have contacted Verdeo.']))]
    right = [ex(22, 'Complete what they say. Then check in the audioscript.', 'i', 4, hs='u11a22', body=ol([f'Can everyone see the first {B()}?', f"I'd like to tell you {B()} things today.", f'Then, after the influencer campaign, they rose {B()}.',
                f"I'm {B()} to that.", f"That's a good {B()}.", f'Which {B()} me to my third point.'])),
             ex(23, 'Discuss. Why was the presentation successful? Why do you think Marina wants to talk to Leo alone?', 'g', 5)]
    return UN.connected(127, 11, 'The launch pitch', "It's June. The bars are now in 1,000 GoMart stores. Leo presents the first six months in Korea to Marina, Rafael and the board in São Paulo – online, from the Seoul office, late in the evening.",
        ('u11-connected', 'Leo presenting online from a Seoul office at night, graph on screen', 'Photorealistic photo, a Brazilian man in his early thirties (Leo) presenting confidently on a video call from a small Seoul office at night, laptop camera, a second screen with a rising sales graph, city lights through the window, a young Korean woman (Ji-woo) watching nervously from the back, 16:9'),
        left, right, '<p>Episode 12: <i>One year later</i> – a lot has changed for Leo, Hana and Ji-woo. The final episode.</p><p class="sm">The audioscript is at the back of the book.</p>')

def p128():
    left = [ex(24, 'Prepare a three-minute presentation of the data on your card. Plan three parts, one graph, signposts and a conclusion.', 'g', 12, body=table(['Part', 'Key message', 'Signpost'], [['1', '', 'First, …'], ['2', '', "Let's move on to …"], ['3', '', 'To sum up, …']], 't mt'))]
    right = [ex(25, 'Present to the class. The audience asks one difficult question each.', 'g', 12),
             ex(26, 'Feedback. Which presentation would you remember tomorrow?', 'c', 5, body=stars(['Clear structure in three parts', 'Signposting', 'Trends described accurately', 'Pausing and emphasis', 'Questions handled well']))]
    return UN.task(128, 'Present the results', ('u11-task', 'A small team presenting a chart to colleagues', 'Photorealistic wide banner photo, three young colleagues presenting a bar chart on a large screen to a small audience in a bright meeting room, one pointing at the chart, others listening, candid, 5:1 panoramic'),
        '<b>Scenario</b> The board wants to know how your company is doing. You have three minutes and one graph. <b>Your mission:</b> structure the talk, describe the trend clearly, use the rule of three and handle the hard questions.',
        [('Prepare', '12 min'), ('Present', '3 min each'), ('Questions', '2 min each'), ('Feedback', '5 min')], left, right)

def p129():
    return UN.nutshell(129, [
        ('Trends', 'rise · fall · peak · level off · fluctuate · stand at · dramatically · sharply · steadily · slightly'),
        ('Structure', "Today I'd like to … · I've divided my talk into three parts. · First, … Then … Finally, …"),
        ('Signposting', "That brings me to … · Let's move on to … · As you can see, … · To sum up, …"),
        ('Questions', "That's a good question. · I'm coming to that. · Can I get back to you on that?"),
        ('Data', 'Q1–Q4 · market share · forecast · from … to … · by 20%')],
        'Trends and tenses for results', [['verb + adverb', 'Sales <b>rose sharply</b>.'], ['adjective + noun', 'a <b>sharp rise</b> in sales'],
        ['Past Simple', 'Last year, sales <b>rose</b> by 20%.'], ['Present Perfect', 'This year, sales <b>have risen</b> by 30%.']],
        'rise <b>by</b> 20% · a rise <b>of</b> 20% · rise <b>to</b> 80k',
        'Interactive exercises for this unit: trends, tenses for results, the presentation blog and Episode 11.',
        ['structure a presentation with a clear beginning, middle and end.', 'use signposting language to guide my audience.', 'describe trends and graphs with verbs, nouns, adjectives and adverbs.',
         'choose the right tense for results.', 'handle questions, including difficult ones.', 'present effectively online.'])

PAGES = [(120, p120, 'Opener'), (121, p121, 'Opener'), (122, p122, 'Vocabulary'), (123, p123, 'Grammar'), (124, p124, 'Reading'),
         (125, p125, 'Functional language & pronunciation'), (126, p126, 'Writing'), (127, p127, 'Connected · Ep. 11'), (128, p128, 'Real-world task'), (129, p129, 'In a nutshell')]
