from ukit import *

UN = Unit(10, 'Negotiating', 110)

def p110():
    card = card_doc('Negotiation plan · GoMart', 'Verdeo × GoMart contract', [
        '<b>Our first offer</b> 1,500 won per bar', '<b>Our bottom line</b> 1,300 won', '<b>Our alternative</b> stay with Hanbit (sales growing)',
        '<b>They will want</b> low price · exclusivity', '<b>We can offer</b> fast delivery · marketing budget'])
    return UN.opener1(110, ['preparing a negotiation', 'making proposals', 'bargaining and conceding', 'dealing with conflict', 'closing a deal'],
        'Negotiating', "Let's make<br>a deal",
        ('u10-hero', 'Two teams negotiating across a table in a Seoul office', 'Photorealistic editorial photo, business negotiation in a modern Seoul office tower, two small teams facing each other across a long table with documents and laptops, a calm Korean woman in her fifties in a dark suit on one side, a Brazilian man and colleague on the other, city skyline through the window, serious but friendly mood, 3:2', 'center 40%'),
        card, [
        ex(1, 'Look at the photo. Who do you think is buying and who is selling? Who looks more confident?', 'p', 3, sub='a'),
        ex(1, "Read Verdeo's negotiation plan. Then answer the questions.", 'i', 3, sub='b', hs='u10a1b', body=ol(["What is Verdeo's bottom line?", 'What is their first offer?', 'What will they do if there is no deal?', 'What will GoMart probably ask for?'])),
        ex(1, 'When did you last negotiate something? Did you get a good deal?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:80mm')

def p111():
    collage = f'''<div class="frame" style="left:15mm;top:22mm;width:100mm;height:80mm">{photo('u10-prep', 'Leo and Rafael preparing at a table with notes', 'Photorealistic photo, two Brazilian colleagues (a man in his early thirties and a man in his forties with glasses) preparing a negotiation in a small meeting room at night, a whiteboard with numbers, laptops and coffee cups, focused faces, 4:3')}<div class="cap"><b>Leo &amp; Rafael</b> · the night before</div></div>
<div class="wcard" style="left:122mm;top:26mm;width:72mm"><div class="wk">Whiteboard</div><div style="font-size:12px;line-height:1.7">cost ≈ 1,100 ₩<br>bottom line = <b>?</b><br>alternative = <b>?</b><br>they want: <b>?</b><br>we can offer: <b>?</b></div></div>
<div class="sticky" style="left:126mm;top:86mm;width:66mm;transform:rotate(2.5deg)">Rule no. 1:<br>never give without<br>getting something back!<br>– R.</div>'''
    return UN.opener2(111, collage, [
        lex(ex(2, 'Listen to Leo and Rafael preparing the negotiation. Complete the whiteboard.', 'i', 6, sub='a', audio='10.1', body=table(['', 'Notes'], [['Bottom line', ''], ['GoMart will want', ''], ['Our alternative', ''], ['We can offer', '']], 't mt keycol', ['35%', '65%'])), 'u10L2a'),
        ex(2, 'Why is a good alternative so important in a negotiation?', 'p', 4, sub='b')])

def p112():
    rows = [('negotiate', 'discuss to reach an agreement'), ('terms', 'the conditions of an agreement'), ('volume', 'the amount in an order'), ('discount', 'a lower price'),
            ('payment terms', 'when the customer has to pay'), ('exclusivity', 'only one company can sell it'), ('make a concession', 'agree to give something'),
            ('counter-offer', 'a new offer in reply'), ('bottom line', 'the lowest you can accept'), ('walk away', 'stop without a deal'),
            ('deadlock', 'nobody will change position'), ('compromise · win-win', 'both accept less · good for both sides')]
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u10a3', body=match(['terms', 'volume', 'bottom line', 'concession', 'counter-offer', 'deadlock', 'compromise', 'walk away'],
                ['the lowest you can accept', 'a new offer in reply', 'the conditions', 'both sides accept less', 'stop without a deal', 'something you agree to give', 'the amount in an order', 'nobody will move'])),
             ex(4, "Complete Rafael's notes with words from the table.", 'i', 5, hs='u10a4', body=f'<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:13.2px;margin-top:2.4mm;width:96%">GoMart – day 1<br>Their first offer was too low, so we made a {B()}-offer (1).<br>They want {B()} (2) in convenience stores.<br>We can\'t go below our bottom {B("s")} (3).<br>We made one {B()} (4): longer payment terms.<br>Talks reached a {B()} (5) over price.<br>Tomorrow: find a {B("s")}-win (6) deal!</div>'),
             ex(5, 'Describe a deal you made (a car, a flat, a phone contract). Use five words from the table.', 'p', 5)]
    return UN.vocab(112, 'negotiation', 'Give and take', rows,
        ("When yes doesn't mean yes", 'In some cultures, "yes" can mean "I hear you" or "I understand", not "I agree". People may avoid saying "no" directly to protect the relationship and use phrases like "That might be difficult." Always check agreement with open questions – and a written summary.'), right)

def p113():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u10a6', body=table(['First conditional (real)', 'Second conditional (imaginary / softer)'], [
        ["<b>If</b> you <b>order</b> 20,000 bars, we<b>'ll give</b> you a discount.", "<b>If</b> we <b>sold</b> at 1,200, we<b>'d lose</b> money."],
        ["We<b>'ll deliver</b> weekly <b>as long as</b> you pay in 30 days.", "<b>If</b> you <b>ordered</b> more, we <b>could</b> lower the price."],
        ["We <b>won't</b> sign <b>unless</b> the price is right.", "<b>If</b> I <b>were</b> you, I<b>'d</b> accept."]], 't mt') +
        ol(['In the first sentence, is the situation real and possible?', 'In <i>If we sold at 1,200</i>, is the situation real or imaginary?', 'Which form follows <i>if</i> in the second conditional?', 'Why do negotiators often use the second conditional?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u10a7', body=ol(['If we <b>signed / will sign</b> a longer contract, we could lower the price.', "If you order today, we <b>'ll / 'd</b> deliver on Monday.",
            'What would you do if they <b>said / say</b> no?', "If I <b>were / am</b> you, I'd accept the offer.", "We won't agree <b>unless / if</b> the price is right.",
            'If we had more time, we <b>would / will</b> test the product first.', 'We can deliver weekly as <b>long / soon</b> as you pay in 30 days.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Bargain with a partner. Make proposals with first and second conditionals. Always ask for something back.', 'p', 5, body='<div class="wbox">a used car · a holiday flat for a month · a new laptop for the office</div><div class="model">If you paid in cash, I could lower the price a little.</div>')]
    right = [box('gr', 'Check the rules', "<p><b>First conditional</b> – real, likely<br><b>if</b> + Present Simple, <b>will / can</b> + infinitive<br><i>If you <b>order</b> today, we<b>'ll deliver</b> on Monday.</i></p><p><b>Second conditional</b> – imaginary, unlikely or softer<br><b>if</b> + Past Simple, <b>would / could</b> + infinitive<br><i>If you <b>ordered</b> more, we <b>could</b> lower the price.</i><br><i>If I <b>were</b> you, …</i> (advice)</p><hr><p><b>as long as / provided that</b> = only if<br><b>unless</b> = if not</p>"),
             box('tip', 'Real or softer?', "<p>Negotiators often choose the second conditional to sound open and less direct: <i>If you <b>ordered</b> …, we <b>could</b> …</i> means <i>this is just an idea – what do you think?</i></p>"),
             box('tip', 'Common errors at B2', '<div class="errs"><span class="x">If we would sell cheaper, …</span><span class="ok">If we sold cheaper, …</span><span class="x">If I was you …</span><span class="ok">If I were you …</span><span class="x">Unless you don\'t pay, …</span><span class="ok">Unless you pay, …</span><span class="x">If you order, we would …</span><span class="ok">If you order, we\'ll …</span></div>')]
    return UN.two(113, 'second conditional · first vs second', 'Language focus · Grammar', 'If we sold at 1,200, …', left, right)

def p114():
    paras = ["<b>Know your alternative.</b> Your BATNA – Best Alternative To a Negotiated Agreement – is what you will do if there is no deal. A strong BATNA gives you confidence: you won't accept a bad offer just because you're afraid to leave with nothing.",
             "<b>Talk about interests, not positions.</b> A position is what people say they want: \"We need a lower price.\" An interest is why they want it: \"Our margins are very small in convenience stores.\" When you understand the interest, you can often find a creative solution – a smaller pack, a longer contract, a shared risk.",
             "<b>Never give without getting.</b> Every concession should have a price. Not \"OK, we'll lower the price\", but \"If you increased the volume, we could lower the price.\" Otherwise, the other side will simply ask for more.",
             "<b>Separate the people from the problem.</b> Negotiations can become emotional. Be hard on the problem but soft on the people. You will probably work with them for years – a good relationship is often worth more than one extra percent."]
    text = '<div class="text"><div class="tk">Text 10.1 · From a negotiation course</div><h3>Four rules of win-win negotiation</h3>' + ''.join(f'<p><span class="pl">{i + 1}</span>{p}</p>' for i, p in enumerate(paras)) + '</div>'
    left = [text, ex(9, 'Read the text. Match the headings to the rules (1–4).', 'i', 4, hs='u10a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} Interests, not positions</div><div>{0} Never give without getting</div><div>{0} Know your alternative</div><div>{0} People and problems</div></div>'.format(B('s')))]
    right = [photo('u10-reading', 'Two business people shaking hands after a deal, both smiling', 'Photorealistic photo, two business people of different cultures shaking hands across a table after signing a contract, both smiling sincerely, colleagues clapping softly in the background, bright meeting room, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u10a10', body=ol(['What is a BATNA?', 'Why is a strong BATNA useful?', 'Is <i>Our margins are very small</i> a position or an interest?', 'What should every concession have?', 'How should you treat the people in a negotiation?'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u10a11', body=ol(['feeling sure about yourself (1)', 'the profit made on each product (2)', 'full of new, clever ideas (2)', 'with strong feelings (4)'])),
             box('tip', 'Over to you', '<p>Think of a negotiation in your life. What was your position? What was your real interest?</p>')]
    return UN.two(114, 'preparing a negotiation', 'Reading', 'Everybody wins', left, right)

def p115():
    ul = table(['', 'Useful expressions'], [
        ['Making proposals', 'What if we …? · How would you feel about …? · We could offer …'],
        ['Conditions', 'If you …, we could … · as long as … · provided that … · only if …'],
        ['Rejecting politely', "I'm afraid that would be difficult for us. · I'm not sure we could agree to that."],
        ['Tentative language', 'We were hoping for something a little lower. · Perhaps we could meet in the middle?'],
        ['Dealing with deadlock', "Can I ask what's really important for you here? · Let's look at it another way."],
        ['Closing', "That's our final offer. · I think we have a deal. · So, to sum up what we agreed …"]], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo and Rafael negotiate with Ms Han. Complete the conversation. Then listen and check.', 'ip', 6, audio='10.2', hs='u10a12', body='<div class="wbox">lose · if · ordered · long · if · need</div>' + dialogue([
        ('MS HAN', "1,500 won is too high. We'd like 1,200."), ('LEO', f"If we sold at 1,200, we'd {B()} (1) money on every bar."),
        ('RAFAEL', f'What {B("s")} (2) we looked at the volume? If you {B()} (3) 30,000 bars a month, we could go down to 1,400.'),
        ('MS HAN', 'What about 20,000 at 1,350?'), ('LEO', f'That might be possible, as {B()} (4) as you agree to a twelve-month contract.'),
        ('MS HAN', f'Only {B("s")} (5) you give us exclusivity.'), ('RAFAEL', f"We'd {B()} (6) to discuss it with our CEO.")])),
        box('str', 'Strategy · Win-win negotiating', '<p>Prepare three things: your <b>bottom line</b>, your <b>alternative</b> and a list of things you can <b>trade</b>. In the meeting, ask questions to find the other side\'s real interests – then look for solutions where both sides win something.</p>')]
    right = [lex(ex(13, 'Tentative intonation. Listen. You hear each sentence twice. Which version sounds polite and tentative?', 'i', 4, audio='10.3', body=ol(['We were hoping for something a little lower.', 'That might be a bit difficult for us.', 'Would you consider a longer contract?', "I'm not sure we could agree to that.", 'Perhaps we could meet in the middle?'])), 'u10L13'),
             ex(14, 'Listen again and repeat. Then make these sentences softer: <i>That\'s too expensive. · We want a discount. · No.</i>', 'p', 3, audio='10.3'),
             ex(15, 'Mini-negotiation. Choose a situation. Make two proposals and one concession.', 'p', 8, body='<div class="cards"><div class="card"><b>A</b> sells a used bike (€300). Bottom line €220.</div><div class="card"><b>B</b> wants to buy it. Budget €200–250.</div></div>')]
    return UN.two(115, 'making proposals · bargaining', 'Functional language · Pronunciation', 'What if we …?', left, right,
                  top=box('ul', 'Useful language · Negotiating', ul, style='padding-bottom:2mm'), lw='50%')

def p116():
    m = mail('<b>To</b> Han Seo-yeon, GoMart · <b>Cc</b> Rafael Costa<br><b>Subject</b> Summary of our agreement', [
        '<span class="hl1">Dear Ms Han,<br>Thank you for a very productive meeting today. I am writing to confirm what we agreed.</span>',
        '<span class="hl2">Price: 1,350 won per bar. Volume: 20,000 bars a month for twelve months. Exclusivity in convenience stores, with a place by the till in 1,000 stores.</span>',
        '<span class="hl3">If bars remain unsold after 90 days, Verdeo will take back the stock at the original price.</span>',
        '<span class="hl4">Our lawyers will send you the contract by Friday 6 March.</span>',
        '<span class="hl6">Could you please confirm that this summary is correct?<br>Kind regards,<br>Leo Martins</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.4px;margin:2.4mm 0 4mm;width:96%">Deal with Ms Rossi (Milan)<br>– €4.20 / unit<br>– 5,000 units/month, 18 months<br>– delivery every 2 weeks<br>– payment 45 days<br>– displays free if orders &gt; 5,000<br>– contract by Fri 14 March</div>'
    left = [m, ex(16, 'Match each colour in the email to its content.', 'i', 3, hs='u10a16', body=opts(['a thanks', 'd next steps', 'b what we agreed', 'e request for confirmation', 'c conditions'])),
            ex(17, 'Underline the condition in the email. How else could you say it with <i>as long as</i> or <i>provided that</i>?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Opening</b> Thank you for a very productive meeting. · I am writing to confirm what we agreed.<br><b>Agreement</b> Price: … · Volume: … · Delivery: … · Payment: …<br><b>Conditions</b> If …, … will … · as long as … · provided that …<br><b>Next steps</b> Our team will send … by …<br><b>Confirmation</b> Could you please confirm that this summary is correct?</p>"),
             box('str', 'Strategy · Write it down the same day', '<p>Memories change fast after a negotiation. A clear summary on the same day avoids misunderstandings – especially when people come from different cultures or speak different first languages.</p>'),
             ex(18, 'Read the notes. Write a deal summary email (120–150 words). Use the five parts of the model.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(116, 'closing a deal', 'Writing', 'A deal summary', left, right, intro='After a negotiation, a short written summary makes the deal clear for everybody – and gives the other side a chance to correct mistakes.')

def p117():
    left = [ex(19, 'Look at the photo. Who looks happy and who looks worried? What do you think will happen?', 'p', 3),
            ex(20, 'Listen to the episode. Tick (✓) the true sentences.', 'i', 4, audio='10.4', hs='u10a20', body=ticks(['Verdeo offers exclusivity for twelve months.', 'Ms Han agrees to 4,000 stores by the till.', 'Rafael says 1,350 is the final offer.', 'Ms Han is worried about the risk.', 'Verdeo will take back unsold stock.', "They don't reach a deal."])),
            ex(21, 'Listen again. True or false?', 'i', 5, audio='10.4', hs='u10a21', body=ol(['The space by the till is cheap.', 'They agree on 1,000 stores.', 'The final price is 1,300 won.', 'Rafael was ready to walk away.', 'Leo asked a question before making a new offer.']))]
    right = [ex(22, 'Complete what they say. Then check in the audioscript.', 'i', 4, hs='u10a22', body=ol([f'If the bars were by the till, sales {B()} be much higher.', f'1,350 is our {B()} offer.', f"Can I ask what's really {B()} for you here?",
                f'So what {B("s")} we shared the risk?', f"If the bars don't sell, we'll take {B()} the unsold stock.", f"If I hadn't asked, we'd {B('s')} on the plane home now."])),
             ex(23, 'Discuss. How did Leo break the deadlock? Was it a win-win deal?', 'g', 5)]
    return UN.connected(117, 10, 'Final offer', "After Leo's pitch, GoMart wants Verdeo's bars in its convenience stores. Today is the second day of negotiations. Leo and Rafael have flown in from São Paulo. There's one big question left: exclusivity.",
        ('u10-connected', 'Tense negotiation: Ms Han, Leo and Rafael at a table', 'Photorealistic photo, tense moment in a negotiation in a Seoul office, a calm Korean businesswoman in her fifties (Ms Han) with folded hands, a Brazilian man in his early thirties (Leo) leaning forward asking a question, a Brazilian man in his forties with glasses (Rafael) looking worried, contract papers on the table, 16:9'),
        left, right, '<p>Episode 11: <i>The launch pitch</i> – Leo presents the Korea results to the board – and asks for something big.</p><p class="sm">The audioscript is at the back of the book.</p>')

def p118():
    left = [ex(24, 'Prepare. Read your role card. Write your bottom line, your interests, your alternative and three things you can trade.', 'i', 8, body=table(['', 'My notes'], [['Bottom line', ''], ['Interests', ''], ['Alternative', ''], ['Things to trade', '']], 't mt keycol', ['35%', '65%']))]
    right = [ex(25, 'Negotiate for ten minutes. Use conditionals and tentative language. Try to reach a win-win deal.', 'p', 10),
             ex(26, 'Compare. Write your deal on the board. Which pair got the best deal for both sides?', 'c', 7, body=stars(['Clear proposals with conditions', 'Asked about interests', 'Never gave without getting', 'Polite, tentative language', 'Clear summary at the end']))]
    return UN.task(118, 'Negotiate a supply deal', ('u10-task', 'Two people negotiating with papers and a calculator', 'Photorealistic wide banner photo, two professionals negotiating at a small round table, one using a calculator, the other pointing at a price list, coffee cups, both concentrating, bright office, 5:1 panoramic'),
        '<b>Scenario</b> A supplier and a buyer meet to agree a new contract. Both want the deal – but not at any price. <b>Your mission:</b> prepare, make proposals, bargain, deal with deadlock and close a win-win deal in ten minutes.',
        [('Prepare', '8 min'), ('Negotiate', '10 min'), ('Summarise', '2 min'), ('Compare', '7 min')], left, right)

def p119():
    return UN.nutshell(119, [
        ('Negotiation', 'terms · volume · discount · payment terms · exclusivity · concession · counter-offer · bottom line · deadlock · compromise · win-win'),
        ('Proposals', 'What if we …? · How would you feel about …? · We could offer …'),
        ('Tentative language', 'We were hoping for … · That might be difficult. · Perhaps we could meet in the middle?'),
        ('Deadlock', "Can I ask what's really important for you? · Let's look at it another way."),
        ('Closing', "That's our final offer. · I think we have a deal.")],
        'First and second conditionals', [['first', '<b>If</b> you <b>order</b> today, we<b>\'ll</b> deliver.'], ['second', '<b>If</b> we <b>sold</b> cheaper, we<b>\'d</b> lose money.'],
        ['advice', '<b>If</b> I <b>were</b> you, I<b>\'d</b> …'], ['conditions', '<b>as long as · provided that · unless</b>']],
        'second conditional = imaginary or softer · no <i>would</i> after <i>if</i>',
        'Interactive exercises for this unit: negotiation words, conditionals, the win-win text and Episode 10.',
        ['prepare a negotiation: my bottom line, interests and alternative.', 'make proposals and counter-offers.', 'use first and second conditionals to bargain.',
         'make concessions and get something back.', 'deal with deadlock politely, with tentative language.', 'close a deal and summarise it in writing.'])

PAGES = [(110, p110, 'Opener'), (111, p111, 'Opener'), (112, p112, 'Vocabulary'), (113, p113, 'Grammar'), (114, p114, 'Reading'),
         (115, p115, 'Functional language & pronunciation'), (116, p116, 'Writing'), (117, p117, 'Connected · Ep. 10'), (118, p118, 'Real-world task'), (119, p119, 'In a nutshell')]
