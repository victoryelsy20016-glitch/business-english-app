from ukit import *
from tfkit import lrows

UN = Unit(8, 'Products & Services', 86)

def p86():
    card = card_doc('Product card · Verdeo Korea', 'The Korean range', [
        '<b>Flavours</b> sesame & honey · yuzu · black rice', '<b>Size</b> 40 g bar · 10 g protein · no added sugar', '<b>Shelf life</b> 9 months',
        '<b>Packaging</b> recyclable paper, resealable', '<b>Price point</b> under ₩2,000'])
    return UN.opener1(86, ['describing products', 'comparing options', 'explaining features and benefits', 'giving a product demo'],
        'Products & Services', 'Made for<br>you',
        ('u8-hero', 'Snack bars in colourful packs on a modern store shelf', 'Photorealistic editorial photo, modern Korean convenience store shelf with neat rows of healthy snack bars in colourful recyclable paper packs (green, yellow, purple), a young shopper picking one up and reading the label, bright clean light, shallow depth of field, 3:2', 'center 45%'),
        card, [
        ex(1, 'Look at the photo. What do you look at first when you buy a snack?', 'p', 3, sub='a'),
        ex(1, 'Read the product card. Then answer the questions.', 'i', 3, sub='b', hs='u8a1b', body=ol(['How many flavours are there?', 'How much does each bar weigh?', 'What is the shelf life?', 'What is the packaging made of?'])),
        ex(1, 'Describe a product you love. Why is it better than the others?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:78mm')

def p87():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u8-chair', 'A modern ergonomic office chair', 'Photorealistic product photo, modern ergonomic office chair in dark grey with adjustable arms and headrest, in a bright minimalist office, soft natural light, 4:3')}<div class="cap"><b>A</b> · The ErgoMax chair</div></div>
<div class="tag" style="left:104mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:106mm;top:37mm;width:89mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">CloudPlus · Plans</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div>Basic · 1 TB · €4.99 / month</div><div><b>Plus · 2 TB · €4.99 / month</b> ★ best value</div><div>Pro · 5 TB · €11.99 / month</div>
  <div style="color:#5d6b7e;margin-top:1mm">Bank-level security · all devices</div></div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u8-headphones', 'A woman working with noise-cancelling headphones on a plane', 'Photorealistic photo, young businesswoman working on a laptop on a plane wearing large noise-cancelling headphones, calm and focused, window light, 4:3')}<div class="cap"><b>C</b> · QuietPro headphones</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Feature → <b>so / which means</b><br>→ benefit!<br>light → you can take it<br>everywhere ✓</div>'''
    return UN.opener2(87, collage, [
        lex(ex(2, 'Listen to three product descriptions. Complete the table.', 'i', 6, sub='a', audio='8.1', body=table(['', 'Compared with …', 'Benefit'], [['A Chair', 'slightly more expensive', ''], ['B Cloud plan', '', 'never delete photos'], ['C Headphones', '', '']], 't mt')), 'u8L2a'),
        ex(2, 'Which product would you buy? Why?', 'p', 4, sub='b')])

def p88():
    rows = [('feature', 'something a product has or does'), ('benefit', 'how a feature helps the customer'), ('ingredients', 'the things used to make a food'), ('shelf life', 'how long a product stays good in a shop'),
            ('price point', 'the price at which a product is sold'), ('range', 'a group of similar products'), ('value for money', 'good quality for the price'),
            ('durable', 'strong, lasting a long time'), ('user-friendly', 'easy to use'), ('eco-friendly', 'not harmful to the environment'), ('lightweight · compact', 'not heavy · small'),
            ('unique selling point (USP)', 'what makes a product different')]
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u8a3', body=match(['feature', 'benefit', 'shelf life', 'price point', 'range', 'durable', 'user-friendly', 'eco-friendly'],
                ['how long it stays good in a shop', 'a group of similar products', 'something a product has or does', 'easy to use', 'not harmful to the environment', 'how a feature helps you', 'strong, lasting', 'the price at which it is sold'])),
             ex(4, 'Complete the online review with words from the table.', 'i', 5, hs='u8a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>★★★★★</b> Anna, Lisbon · <i>Urban backpack</i></div><div class="db">It\'s the most {B()} (1) bag I\'ve ever had – it\'s ten years old! The zips are very {B()} (2) – even my mum uses them easily. Great value for {B()} (3) at only €35. My favourite {B()} (4) is the hidden pocket, and the best {B()} (5) is that I never lose my keys now. It\'s {B("s")} (6)-friendly too: made from recycled bottles.</div></div>'),
             ex(5, 'Describe an object without saying its name. Use three words from the table. Your partner guesses.', 'p', 5)]
    return UN.vocab(88, 'product features', 'What makes it special?', rows,
        ('Quality and price', 'In some markets, a high price means high quality, and customers don\'t trust cheap products. In others, value for money is everything. Some customers pay more for a famous brand; others prefer local products. What do people in your country pay more for?'), right)

def p89():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u8a6', body=table(['Comparatives and superlatives', '(not) as … as'], [
        ['The new bar is <b>much healthier than</b> a chocolate bar.', "It's <b>as good as</b> the original."],
        ["It's <b>slightly more expensive</b>, but <b>far better</b>.", "It's <b>nearly as sweet as</b> the old one."],
        ["It's <b>by far the best-selling</b> flavour.", "The basic model <b>isn't as fast as</b> the Pro."],
        ['This is <b>the lightest</b> bag we\'ve ever made.', "It's <b>not quite as cheap as</b> theirs."]], 't mt') +
        ol(['How do we make the comparative of a short adjective like <i>cheap</i>?', 'Which word shows a big difference: <i>slightly</i> or <i>much</i>?', 'What does <i>It\'s not as sweet as the original</i> mean?', 'Which is correct: <i>the most good</i> or <i>the best</i>?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u8a7', body=ol(['This model is <b>lighter / more light</b> than the old one.', "It's <b>by far / a lot</b> the cheapest option on the market.", 'The new bar is <b>nearly / much</b> as sweet as the old one.',
            'This plan is <b>slightly / far</b> more expensive – only €1 more.', "It's the <b>most popular / popularest</b> product we've ever made.", 'Our delivery is <b>faster / more fast</b> than theirs.', "It isn't <b>as / so much</b> good as I expected."]) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Compare the three phones. Write five sentences with <i>much, slightly, by far</i> and <i>(not) as … as</i>.', 'p', 5, body=table(['', 'X1', 'X2', 'Pro'], [['Price', '€299', '€449', '€999'], ['Battery', '20 h', '22 h', '30 h'], ['Camera', '★★', '★★★', '★★★★★'], ['Weight', '160 g', '170 g', '210 g']], 't mt'))]
    right = [box('gr', 'Check the rules', "<p><b>Comparatives</b> short adjectives: <i>cheap<b>er</b>, light<b>er</b>, bigg<b>er</b>, heal<b>thier</b></i> · long adjectives: <i><b>more</b> expensive</i><br><b>Superlatives</b> <i><b>the</b> cheap<b>est</b>, <b>the most</b> popular</i><br>Irregular: <i>good – better – the best · bad – worse – the worst · far – further – the furthest</i></p><hr><p><b>Modifiers</b><br>big difference: <i><b>much / far / a lot</b> better</i><br>small difference: <i><b>slightly / a bit / a little</b> cheaper</i><br>superlatives: <i><b>by far / easily</b> the best</i></p><hr><p><b>(not) as … as</b> <i>It's <b>as</b> good <b>as</b> … · It <b>isn't as</b> cheap <b>as</b> …</i><br><i>nearly as / not quite as</i> = a small difference</p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">It\'s very cheaper.</span><span class="ok">It\'s much cheaper.</span><span class="x">more cheap than</span><span class="ok">cheaper than</span><span class="x">as good than</span><span class="ok">as good as</span><span class="x">the most good</span><span class="ok">the best</span></div>')]
    return UN.two(89, 'comparatives and superlatives · (not) as … as', 'Language focus · Grammar', 'Much better, slightly cheaper', left, right)

def p90():
    text = UN.reading_text('Text 8.1 · From a sales training blog', "Don't sell the drill – sell the hole", [
        "A famous marketing professor once said that people don't want a drill. They want a hole in the wall – or really, a picture on the wall. In other words, customers don't buy features. They buy what those features do for them.",
        "Imagine two sellers. The first says: \"This laptop has 32 gigabytes of memory.\" The second says: \"You can have twenty programs open and it never slows down.\" They are talking about the same feature, but only the second seller is speaking the customer's language – the language of benefits.",
        "The best product demos follow three steps. First, find out what the customer needs. Second, show only the two or three features that answer that need – not all twenty. Third, translate each feature into a benefit with a simple phrase such as \"which means that …\" or \"so you can …\".",
        "And keep it short. In one study of online product demos, viewers stopped watching after an average of two and a half minutes. If they haven't seen a clear benefit by then, you have probably lost them – however good your product is."])
    left = [text, ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u8a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} Two sellers</div><div>{0} Customers buy results</div><div>{0} Three steps</div><div>{0} Keep it short</div></div>'.format(B('s')))]
    right = [photo('u8-reading', 'A salesperson showing a laptop to a customer in a store', 'Photorealistic photo, friendly young salesperson showing a thin laptop to an interested middle-aged customer in a modern electronics store, both smiling, pointing at the screen, bright light, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u8a10', body=ol(['What do customers really buy?', 'Why is the second seller better?', 'What is the first step of a good demo?', 'How many features should you show?', 'When did viewers stop watching online demos?'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u8a11', body=ol(['a tool for making holes (A)', 'becomes slower (B)', 'change into other words (C)', 'people who watch something (D)'])),
             box('tip', 'Over to you', '<p>Choose a product you sell, use or study. Translate three of its features into benefits: <i>It has …, which means you can …</i></p>')]
    return UN.two(90, 'explaining features and benefits', 'Reading', 'Sell the hole', left, right)

def p91():
    ul = table(['', 'Useful expressions'], [
        ['Starting a demo', 'Let me show you how it works. · I\'d like to show you our new …'],
        ['Features', 'It has … · It comes with … · It\'s made of / from …'],
        ['Features → benefits', '…, which means (that) … · …, so you can … · What this means for you is …'],
        ['Comparing', "It's much lighter than … · It's just as … as … · It's by far the …"],
        ['Checking interest', 'Is this something you could use? · How does that sound?'],
        ['Handling questions', "That's a good question. · Let me show you. · I'll find out and get back to you."]], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Ji-woo presents the new flavours to Yuna. Complete the conversation. Then listen and check.', 'ip', 6, audio='8.2', hs='u8a12', body='<div class="wbox">less · smaller · perfect · means · longer · waste</div>' + dialogue([
        ('YUNA', 'How are they different from the bars you sell in Brazil?'), ('JI-WOO', f"They're {B('s')} (1) sweet, because Korean customers prefer that. And they're a bit {B()} (2) – forty grams instead of fifty."),
        ('JI-WOO', f'People eat them between meals, so a smaller bar is the {B()} (3) snack. It also {B()} (4) we can keep the price under 2,000 won.'),
        ('YUNA', 'And the shelf life?'), ('JI-WOO', f"Nine months. That's much {B()} (5) than most fresh snacks, so your stores {B()} (6) less.")])),
        box('str', 'Strategy · Features vs benefits', '<p>A <b>feature</b> is a fact about the product (<i>40 grams</i>). A <b>benefit</b> is what it means for the customer (<i>the perfect size between meals</i>). Customers remember benefits – so always answer the question <i>So what?</i></p>')]
    right = [lex(ex(13, 'Stress in compound nouns. Listen. Where is the stress?', 'i', 4, audio='8.3', body=ol(['shelf life', 'price point', 'snack bar', 'trade fair', 'customer service', 'sales team']) + '<p style="font-size:11.2px;color:#5d6b7e">In most compound nouns, the first word is stressed: <i>SHELF life</i>.</p>'), 'u8L13'),
             ex(14, 'Listen again and repeat. Then make sentences with three compound nouns from the unit.', 'p', 3, audio='8.3'),
             ex(15, 'Mini-demo. Take an object from your bag. Present it in one minute: two features, two benefits, one comparison.', 'p', 8, body='<div class="model">This pen has a soft grip, which means you can write for hours. It\'s much cheaper than …</div>')]
    return UN.two(91, 'giving a product demo', 'Functional language · Pronunciation', 'What this means for you is …', left, right,
                  top=box('ul', 'Useful language · Giving a product demo', ul, style='padding-bottom:2mm'), lw='50%')

def p92():
    m = mail('<b>Hanbit Foods online shop</b> · Product page', [
        '<span class="hl1">Meet the Verdeo Yuzu Bar – a light, fresh snack made for busy days in Seoul.</span>',
        '<span class="hl2">With 10 g of protein and no added sugar, it keeps you going between meals. The 40 g size fits in any pocket, and the resealable paper pack means you can eat half now and half later.</span>',
        "<span class=\"hl3\">It's less sweet than most snack bars, but just as tasty – and it's much better for you than a chocolate bar.</span>",
        '<span class="hl4">Try all three flavours – now in Hanbit stores and online.</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.6px;margin:2.4mm 0 4mm;width:96%">AirLite backpack<br>– 900 g (most laptop bags 1.5 kg)<br>– padded pocket, 16" laptop<br>– waterproof, recycled bottles<br>– 5-year guarantee · €79</div>'
    left = [m, ex(21, 'Match each colour in the description to its content.', 'i', 3, hs='u8a16', body=opts(['a name and what it is', 'c comparison', 'b features and benefits', 'd call to action'])),
            ex(22, 'Underline the phrases that make the product sound attractive. Which ones turn features into benefits?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Introducing</b> Meet the … · Introducing … – the perfect … for …<br><b>Features → benefits</b> With …, it … · …, which means … · …, so you can …<br><b>Comparing</b> It's much … than … · It's just as … as … · It's by far the …<br><b>Call to action</b> Try it now. · Order today and get … · Now available in …</p>"),
             box('str', 'Strategy · Write for scanners', '<p>Online, people scan before they read. Start with the name and the main benefit, use short sentences, put numbers in figures (<i>10 g, 5 years</i>) and finish with one clear call to action.</p>'),
             ex(23, 'Read the notes. Write a product description (100–120 words). Use the four parts of the model.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(93, 'describing products', 'Writing', 'A product description', left, right, intro='A good product description tells the customer three things fast: what it is, why it is better and what to do next.')

def p93():
    left = [ex(16, 'Look at the photo. Who do you think the older man is? How does Ji-woo feel?', 'p', 3),
            ex(17, 'Listen to the episode. Tick (✓) the true sentences.', 'i', 4, audio='8.4', hs='u8a20', body=ticks(['Mr Park tries the yuzu bar.', 'He thinks it is too sweet.', 'Leo makes a mistake in English.', 'Mr Park puts the bars in 200 stores.', 'The test lasts three months.', 'Mr Park wants a box of the black rice bars.'])),
            ex(18, 'Listen again. True or false?', 'i', 5, audio='8.4', hs='u8a21', body=lrows(['Mr Park has thirty minutes.', 'Ji-woo starts the presentation.', 'Hanbit already sells the bars in twenty stores.', 'Yuna is not at the meeting.', 'Mr Park likes people who admit mistakes.']))]
    right = [ex(19, 'Complete what they say. Then check in the audioscript on page 163.', 'i', 4, hs='u8a22', body=ol([f"It's {B()} than I expected.", f'What this {B()} for your customers is a healthy snack.', f'Our bar is {B()} cheaper than the imported brands.',
                f"… but it's just as {B()}.", f"It's the {B()} one made for this market.", f'Leave me a {B()}.'])),
             ex(20, "Discuss. Why does Mr Park say yes? What was wrong with Leo's English – and why did it help?", 'g', 5)]
    return UN.connected(92, 8, 'The taste test', "The Korean bars arrived on time, and Leo has moved to Seoul for six months to lead the launch. Yuna's five test stores are selling well, and she wants a bigger order. Now Leo and Ji-woo are at Hanbit Foods' head office. Yuna has invited someone important.",
        ('u8-connected', 'Ji-woo presenting snack bars to a serious older Korean man and Yuna', 'Photorealistic photo, meeting room at a Korean food company head office, a confident young Korean woman (Ji-woo) presenting snack bars on a plate, a serious Korean man in his sixties in a dark suit (Mr Park) tasting one with a thoughtful face, a Korean woman in her thirties (Yuna) and a Brazilian man in his early thirties (Leo) watching, natural light, 16:9'),
        left, right, '<p>Episode 9: <i>Going viral</i> – an influencer posts a video about Verdeo, and suddenly everybody wants the bars.</p>')

def p94():
    left = [ex(24, 'Prepare. Choose a product. Write three features, a benefit for each and one comparison with a competitor.', 'g', 10, body=table(['Feature', '→ which means / so you can …'], [['', ''], ['', ''], ['', '']], 't mt'))]
    right = [ex(25, 'Present your demo in two minutes. A "tough buyer" from another group asks two questions.', 'g', 12),
             ex(26, 'Feedback. Would you buy it? Give stars.', 'c', 5, body=stars(['Started with the customer\'s need', 'Clear features and benefits', 'Good comparisons', 'Handled the buyer\'s questions', 'Under two minutes']))]
    return UN.task(94, 'The two-minute demo', ('u8-task', 'A young team presenting a product to buyers at a table', 'Photorealistic wide banner photo, three young entrepreneurs presenting a small product prototype to two buyers across a table, one holding the product up, the buyers taking notes, bright modern office, candid, 5:1 panoramic'),
        '<b>Scenario</b> A big retail chain is looking for new products. You have two minutes with their buyer. <b>Your mission:</b> show the product, turn features into benefits, compare it with the competition and answer tough questions.',
        [('Prepare', '10 min'), ('Demo', '2 min each'), ('Questions', '2 min'), ('Feedback', '5 min')], left, right)

def p95():
    return UN.nutshell(95, [
        ('Product features', 'feature · benefit · shelf life · price point · range · value for money · durable · user-friendly · eco-friendly'),
        ('Giving a demo', 'Let me show you how it works. · It comes with … · It\'s made of …'),
        ('Features → benefits', '…, which means … · …, so you can … · What this means for you is …'),
        ('Comparing', "It's much lighter than … · It's just as good as … · It's by far the best …"),
        ('Questions', "That's a good question. · I'll find out and get back to you.")],
        'Comparatives and superlatives', [['comparative', 'cheap<b>er</b> than · <b>more</b> expensive than'], ['superlative', '<b>the</b> cheap<b>est</b> · <b>the most</b> popular'],
        ['modifiers', '<b>much / far</b> better · <b>slightly</b> cheaper · <b>by far</b> the best'], ['(not) as … as', '<b>as</b> good <b>as</b> · <b>not as</b> cheap <b>as</b>']],
        'no <i>very</i> with comparatives · good – better – the best',
        'Interactive exercises for this unit: product words, comparatives, the sales blog and Episode 8.',
        ['describe a product and its features.', 'compare products with comparatives, superlatives and (not) as … as.', 'show big and small differences with much, slightly and by far.',
         'turn features into benefits for the customer.', 'give a short product demo and answer questions.', 'write a clear product description.'])

PAGES = [(86, p86, 'Opener'), (87, p87, 'Opener'), (88, p88, 'Vocabulary'), (89, p89, 'Grammar'), (90, p90, 'Reading'),
         (91, p91, 'Functional language & pronunciation'), (92, p93, 'Connected · Ep. 8'), (93, p92, 'Writing'), (94, p94, 'Real-world task'), (95, p95, 'In a nutshell')]
