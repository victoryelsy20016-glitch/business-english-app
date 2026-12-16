from ukit import *
from tfkit import lrows

UN = Unit(7, 'Customer Service', 76)

def p76():
    card = ('<div class="wk">Email · Hanbit Foods</div><div style="font:700 13.4px Montserrat;margin-bottom:1mm">Order KO-2291 – wrong products</div>'
            '<div style="color:#5d6b7e;font-size:11.2px;margin-bottom:1.6mm">From Yuna Seo · To Leo Martins</div>'
            '<div style="font-size:11.4px;line-height:1.55">Dear Leo, I am afraid there is a problem with our first order. The labels are in <b>Portuguese</b> and the flavours are not the Korean ones. Our stores need the correct products by <b>Friday 21 November</b>. Could you call me today? Best, Yuna</div>')
    return UN.opener1(76, ['handling complaints', 'apologising and offering solutions', 'explaining what went wrong', 'replying to a complaint in writing'],
        'Customer Service', 'We have a<br>problem',
        ('u7-hero', 'A customer service team with headsets in a bright office', 'Photorealistic editorial photo, modern customer service centre, diverse young agents with headsets at their desks, one woman in focus listening carefully and taking notes with a calm, friendly face, screens with customer tickets, plants, natural light, 3:2', 'center 35%'),
        card, [
        ex(1, 'Look at the photo. What do these people do? Would you like their job?', 'p', 3, sub='a'),
        ex(1, "Read Yuna's email to Leo. Then answer the questions.", 'i', 3, sub='b', hs='u7a1b', body=ol(['Which company is the email from?', 'What is the order number?', 'What is wrong with the labels?', 'When do the stores need the products?'])),
        ex(1, 'When did you last complain about a product or a service? What happened?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:84mm')

def p77():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u7-parcel', 'An empty doorstep and a delivery app showing "delayed"', 'Photorealistic photo, close-up of a hand holding a phone showing a delivery tracking app with the status DELAYED in red, an empty apartment doorstep in the background, evening light, 4:3')}<div class="cap"><b>Call 1</b> · Online order</div></div>
<div class="tag" style="left:104mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:106mm;top:37mm;width:89mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">Invoice 40877 · Office Supplies Ltd</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div>Printer paper, 20 boxes ……… €185.00</div><div style="color:#c0392b">Printer paper, 20 boxes ……… €185.00</div>
  <div style="border-top:1px solid #dde3ea;margin-top:1mm;padding-top:1mm"><b>Total €370.00</b></div>
  <div style="color:#5d6b7e;margin-top:1mm">Call 2 · paid by card, 2 March</div></div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u7-software', 'A frustrated team looking at a frozen screen', 'Photorealistic photo, three frustrated colleagues in a meeting room looking at a laptop with an error message on the screen, one holding her head, presentation slides printed on the table, office at late afternoon, 4:3')}<div class="cap"><b>Call 3</b> · Software</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Good service = LAST<br><b>L</b>isten<br><b>A</b>pologise<br><b>S</b>olve<br><b>T</b>hank ✓</div>'''
    return UN.opener2(77, collage, [
        lex(ex(2, 'Listen to three customer service calls. Complete the table.', 'i', 6, sub='a', audio='7.1', body=table(['', 'Problem', 'Solution'], [['Call 1', 'the coffee machine hasn\'t arrived', ''], ['Call 2', '', 'a refund in 3–5 days'], ['Call 3', '', '']], 't mt')), 'u7L2a'),
        ex(2, 'Give each agent a mark out of 10. Who was the best? Why?', 'p', 4, sub='b')])

def p78():
    rows = [('make a complaint', 'say you are not happy with something'), ('deal with', 'take action to solve a problem'), ('faulty', 'not working correctly'), ('damaged', 'broken or harmed'),
            ('delayed / missing', 'late / not there'), ('look into', 'try to find out the facts'), ('sort out', 'solve a problem'), ('a refund', 'money you give back'),
            ('a replacement', 'a new product instead of a broken one'), ('compensation', 'money or a service because of a problem'), ('a goodwill gesture', 'something you give to keep a good relationship'),
            ('escalate', 'pass a problem to a more senior person')]
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u7a3', body=match(['a refund', 'a replacement', 'faulty', 'damaged', 'look into', 'sort out', 'compensation', 'a goodwill gesture'],
                ['not working correctly', 'try to find out the facts', 'money you give back', 'money or a service because of a problem', 'a new product instead of a broken one', 'something to keep a good relationship', 'broken or harmed', 'solve'])),
             ex(4, "Complete Leo's notes with words from the table.", 'i', 5, hs='u7a4', body=f'<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:13.4px;margin-top:2.4mm;width:96%">The Korean flavours are {B()} (1) – Hanbit got Brazilian bars.<br>I\'ll {B()} (2) into it with Diego today.<br>Some boxes are also {B()} (3).<br>Offer a full {B()} (4) or a replacement?<br>Maybe a goodwill {B()} (5): free samples.<br>We\'ll {B()} (6) it out by Wednesday!</div>'),
             ex(5, 'Tell a partner about a problem you had with a product or service. What did the company do? What should it have done?', 'p', 5)]
    return UN.vocab(78, 'problems and solutions', 'What seems to be the problem?', rows,
        ('Complaining across cultures', 'In some countries, customers complain directly and expect a fast answer. In others, people prefer not to complain at all – they just don\'t come back. A silent customer is not always a happy customer! How do people complain in your country: face to face, by phone, online?'), right)

def p79():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u7a6', body=table(['Polite language', 'Past Continuous and Past Simple'], [
        ['<b>I\'m afraid</b> there <b>seems to be</b> a problem.', 'We <b>were loading</b> the container <b>when</b> the system <b>crashed</b>.'],
        ['<b>Would you mind</b> send<b>ing</b> me the photos?', '<b>While</b> they <b>were unpacking</b>, they <b>noticed</b> the labels.'],
        ['<b>I was wondering if</b> you could call me.', 'What <b>were</b> you <b>doing</b> when it <b>happened</b>?'],
        ['<b>Could</b> you <b>possibly</b> check the address?', 'The box <b>was</b> already damaged.']], 't mt') +
        ol(['Which is more polite: <i>Send me the photos.</i> or <i>Would you mind sending me the photos?</i>', 'Which form follows <i>Would you mind …?</i>', 'In <i>We were loading the container when the system crashed</i>, which action was longer?', 'Which tense describes the action that interrupts?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u7a7', body=ol(['The system crashed while we <b>were checking / checked</b> the order.', 'When the parcel arrived, the box <b>was / was being</b> damaged.',
            'Would you mind <b>sending / to send</b> me the invoice again?', 'I was wondering <b>if / that</b> you could call me back.', "I'm afraid there <b>seems / is seeming</b> to be a problem.",
            'We <b>were unpacking / unpacked</b> the boxes when we noticed the labels.', 'Could you <b>possibly / possible</b> check the address?']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Explain what went wrong – politely! Use the prompts.', 'p', 5, body='<div class="wbox">update the website → crash · move to a new warehouse → lose orders · print labels → printer stop</div><div class="model">I\'m afraid we were updating the website when it crashed, so your order wasn\'t saved.</div>')]
    right = [box('gr', 'Check the rules', "<p><b>Polite language</b><br><i>I'm afraid …</i> (bad news) · <i>There seems to be …</i><br><i>Would you mind</i> + <b>-ing</b>? · <i>Could you possibly …?</i><br><i>I was wondering if you could …</i> · <i>I'd be grateful if you could …</i></p><hr><p><b>Past Continuous</b> (was / were + -ing) – a longer action in progress, the background.<br><b>Past Simple</b> – a short action, often one that interrupts.<br><i>We <b>were loading</b> the truck <b>when</b> it <b>started</b> to rain.</i><br><i><b>While</b> I <b>was talking</b> to her, the line <b>went</b> dead.</i></p><p class='sm'>State verbs (be, know, seem) are not usually continuous.</p>"),
             box('tip', 'Explaining, not making excuses', '<p>Explain what went wrong in one or two clear sentences, then move on to the solution. <i>While we were moving warehouses, some orders were delayed. We\'ll send yours today.</i></p>'),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">Would you mind to send it?</span><span class="ok">Would you mind sending it?</span><span class="x">When I was arriving, it rained.</span><span class="ok">When I arrived, it was raining.</span><span class="x">The box was being damaged.</span><span class="ok">The box was damaged.</span><span class="x">I was wondering that you …</span><span class="ok">I was wondering if you …</span></div>')]
    return UN.two(79, 'polite language · Past Continuous and Past Simple', 'Language focus · Grammar', 'While we were loading, …', left, right)

def p80():
    text = UN.reading_text('Text 7.1 · From a customer service magazine', 'Turning angry customers into fans', [
        "A customer who complains is a customer who still cares. Research suggests that when a company solves a problem quickly and well, customers are often more loyal than before the problem happened. Experts call this the <i>service recovery paradox</i>.",
        "So what do the best companies do? First, they listen. They let the customer explain everything without interrupting – even when the agent already knows the answer. Frustrated people need to feel heard before they can listen to a solution.",
        "Second, they apologise sincerely. Not \"We're sorry if you were unhappy\", but \"We're sorry, we made a mistake.\" Then they explain what went wrong in simple words. Customers don't want excuses, but they do want to understand.",
        "Then comes the solution: a replacement, a refund or a goodwill gesture. Good agents offer a choice when they can, so the customer feels in control. Finally, they follow up. A short message a week later – \"Is everything OK now?\" – can turn an angry customer into a fan who tells their friends.",
        "The one thing that never works? Silence. A complaint without an answer quickly becomes a one-star review – and thousands of people read it."])
    left = [text, ex(9, 'Read the text. Write the paragraph (A–E) for each heading.', 'i', 4, hs='u7a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} Listen first</div><div>{0} A real apology</div><div>{0} Complaints are good news</div><div>{0} The danger of silence</div><div>{0} Solve and follow up</div></div>'.format(B('s')))]
    right = [photo('u7-reading', 'A happy customer receiving a replacement at the door', 'Photorealistic photo, smiling middle-aged woman opening her front door to a friendly courier who hands her a new parcel and a small card, warm morning light, candid, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u7a10', body=ol(['What is the <i>service recovery paradox</i>?', 'What should agents do while the customer is talking?', 'What is the difference between the two apologies in C?', 'Why do good agents offer a choice?', 'What happens to a complaint without an answer?'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u7a11', body=ol(['faithful, buying again from the same company (A)', 'reasons you give to avoid blame (C)', 'honestly, really meaning it (C)', 'angry and impatient (B)'])),
             box('tip', 'Over to you', '<p>Think of a company that solved a problem for you very well – or very badly. Which steps in the text did it follow?</p>')]
    return UN.two(80, 'handling complaints', 'Reading', 'Complaints are a gift', left, right)

def p81():
    ul = table(['LAST', 'Useful expressions'], [
        ['<b>L</b>isten', 'I see. · Could you tell me exactly what happened? · Can I just check: …?'],
        ['<b>A</b>pologise', "I'm really sorry about that. · I do apologise. · I completely understand – that must be very frustrating."],
        ['Explain', 'We\'ve looked into it. · While we were …, … · I\'m afraid there was a mistake in …'],
        ['<b>S</b>olve', "What I can do is … · We'll send you … by … · Would you prefer a refund or a replacement?"],
        ['<b>T</b>hank', 'Thank you for letting us know. · Thanks for your patience. · It won\'t happen again.']], 't keycol', ['20%', '80%'])
    left = [ex(12, 'Yuna calls Leo about the delivery. Complete the call with the words in the box. Then listen and check.', 'ip', 6, audio='7.2', hs='u7a12', body='<div class="wbox">seems · were · sorry · mind · understand · possibly</div>' + dialogue([
        ('YUNA', f"I'm afraid there {B()} (1) to be a problem with your first delivery. We {B('s')} (2) unpacking the boxes this morning when we noticed the labels."),
        ('LEO', f"I'm really {B()} (3), Yuna. Would you {B()} (4) sending me some photos?"), ('YUNA', 'Of course. But our stores are expecting the Korean flavours next week.'),
        ('LEO', f'I completely {B()} (5). Could I {B()} (6) call you back by five o\'clock?')])),
        box('str', 'Strategy · The LAST method', '<p>Use the four steps in order: <b>Listen</b> without interrupting, <b>Apologise</b> sincerely, <b>Solve</b> the problem with a clear next step and a time, and <b>Thank</b> the customer. Don\'t argue about who was right.</p>')]
    right = [lex(ex(13, 'Sounding sympathetic. Listen. You hear each sentence twice (a and b). Which version sounds warm and sympathetic?', 'i', 4, audio='7.3', body=ol(["I'm really sorry about that.", 'I do apologise.', 'I completely understand.', 'That must be very frustrating.', 'Let me sort it out for you.']) + '<p style="font-size:11.2px;color:#5d6b7e">A sympathetic voice is a little slower, with a clear fall at the end.</p>'), 'u7L13'),
             ex(14, 'Listen again and repeat with a warm voice. Then react to your partner\'s problems.', 'p', 3, audio='7.3'),
             ex(15, 'Role-play. Student A is a customer, Student B an agent. Use LAST. Then change roles.', 'p', 8, body='<div class="cards"><div class="card"><b>1</b> Your hotel room was noisy all night.</div><div class="card"><b>2</b> Your new phone stopped charging.</div><div class="card"><b>3</b> The restaurant forgot your vegetarian meal.</div></div>')]
    return UN.two(81, 'handling complaints', 'Functional language · Pronunciation', 'I completely understand', left, right,
                  top=box('ul', 'Useful language · Handling a complaint', ul, style='padding-bottom:2mm'), lw='50%')

def p82():
    m = mail('<b>To</b> Yuna Seo, Hanbit Foods<br><b>Subject</b> RE: Order KO-2291 – wrong products', [
        '<span class="hl1">Dear Ms Seo,<br>Thank you for letting us know about the problem with order KO-2291, and for sending the photos so quickly.</span>',
        '<span class="hl2">I am very sorry for the inconvenience this has caused you and your stores.</span>',
        '<span class="hl3">We have looked into the matter. While our team was loading two containers on 3 October, our system crashed and the labels were swapped.</span>',
        '<span class="hl4">The correct products will arrive by air on Wednesday 19 November, and we will collect the wrong boxes at no cost to you. As a goodwill gesture, we would like to offer you 500 free samples for your stores.</span>',
        '<span class="hl6">Thank you again for your patience. Please do not hesitate to contact me if you have any questions.<br>Kind regards,<br>Leo Martins</span>'])
    note = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.6px;margin:2.4mm 0 4mm;width:96%">Customer: Mr Alves<br>– hotel booking paid twice (€180)<br>– why? system update 3 March<br>– solution: refund in 5 days<br>– gesture: free breakfast next stay</div>'
    left = [m, ex(21, 'Match each colour in the email to its content.', 'i', 3, hs='u7a16', body=opts(['a explanation', 'd solution', 'b apology', 'e closing', 'c thanks'])),
            ex(22, 'Find five formal phrases in Leo\'s email. Which ones would you use in a phone call?', 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Thanks</b> Thank you for letting us know about … · Thank you for your email.<br><b>Apology</b> I am very sorry for the inconvenience. · Please accept our apologies for …<br><b>Explanation</b> We have looked into the matter. · While we were …, …<br><b>Solution</b> We will … by … · As a goodwill gesture, …<br><b>Closing</b> Please do not hesitate to contact me. · Thank you again for your patience.</p>"),
             box('str', 'Strategy · Reply fast, promise carefully', '<p>Answer within 24 hours, even if you don\'t have the full solution yet. Never promise a date you can\'t keep – a second disappointment is worse than the first.</p>'),
             ex(23, 'Read the notes. Write a reply to the customer (120–150 words). Use the five parts of the model.', 'i', 15, body=note + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(83, 'replying to a complaint', 'Writing', 'A reply to a complaint', left, right, intro='A good reply turns a problem into trust: thank, apologise, explain briefly, solve – and close warmly.')

def p83():
    left = [ex(16, 'Look at the photo. How does Leo feel? What do you think went wrong – and who is responsible?', 'p', 3),
            ex(17, 'Listen to the episode. What went wrong? Tick (✓) the true sentences.', 'i', 4, audio='7.4', hs='u7a20', body=ticks(['The team was loading two containers.', 'The system crashed.', 'A truck had an accident.', 'The labels were swapped.', 'The Korean bars went to Lisbon.', 'Verdeo pays for the air freight.'])),
            ex(18, 'Listen again. True or false?', 'i', 5, audio='7.4', hs='u7a21', body=lrows(['The containers were in Santos.', 'Nordhaven was moving four containers that day.', 'The Korean bars will arrive on Wednesday.', 'Yuna is angry with Leo at the end.', "Leo offers the Brazilian bars to Yuna's office."]))]
    right = [ex(19, 'Complete what they say. Then check in the audioscript on page 162.', 'i', 4, hs='u7a22', body=ol([f'While they were {B()}, the computer system crashed.', f'Nobody {B()}.', f'The mistake {B()} in our system.',
                f'First, thank you for being so {B()}.', f"We've found {B('s')} what went wrong.", f"It's our job to {B('s')} it."])),
             ex(20, 'Discuss. Which LAST steps does Leo use with Yuna? Would you buy from Verdeo again?', 'g', 5)]
    return UN.connected(82, 7, 'The wrong delivery', "After the trade fair, Yuna placed a small first order to try the Korean flavours in five Hanbit stores. The shipment has arrived – but Yuna isn't happy. Leo calls an urgent video meeting.",
        ('u7-connected', 'Leo on a video call with Diego and Emma, serious faces', 'Photorealistic photo, a Brazilian man in his early thirties with short dark hair (Leo) at a desk in a small Seoul office at night, on a video call on his laptop with two people on screen: a Brazilian man in a warehouse with containers behind him (Diego) and a Dutch woman in her thirties with blond hair in an office (Emma), serious but calm faces, a box of snack bars with Portuguese labels on the desk, 16:9'),
        left, right, '<p>Episode 8: <i>The taste test</i> – Leo and Ji-woo present the new flavours to Hanbit\'s toughest manager.</p>')

def p84():
    left = [ex(24, 'Prepare. Customers: read your card and prepare your story. Agents: prepare one phrase for each LAST step.', 'p', 6, body='<div class="wbox" style="font-size:12px;line-height:1.6">• What happened? When? How do you feel?<br>• What do you want: a refund, a replacement, an apology?<br>• Agents: explain what went wrong with the Past Continuous.</div>'),
            ex(25, 'Role-play three calls, four minutes each. Change roles after each call.', 'p', 12)]
    right = [ex(26, 'Feedback. Customers give stars to their agent.', 'p', 5, body=stars(['Listened without interrupting', 'Apologised sincerely, with a sympathetic voice', 'Explained what went wrong clearly', 'Offered a good solution with a time', 'Polite language and a warm thank-you']))]
    return UN.task(84, 'The complaints desk', ('u7-task', 'Two colleagues role-playing a customer call with headsets', 'Photorealistic wide banner photo, two young professionals sitting back to back in a training room, both with headsets, one acting as an angry customer and gesturing, the other calmly taking notes, a trainer watching, bright room, candid, 5:1 panoramic'),
        '<b>Scenario</b> You work on the customer service desk of an online company. Today is a busy day. <b>Your mission:</b> deal with three complaints using LAST, explain what went wrong and keep every customer.',
        [('Prepare', '6 min'), ('Call 1', '4 min'), ('Calls 2–3', '8 min'), ('Feedback', '5 min')], left, right)

def p85():
    return UN.nutshell(85, [
        ('Problems and solutions', 'faulty · damaged · delayed · look into · sort out · a refund · a replacement · compensation · a goodwill gesture'),
        ('Listen and apologise', 'Could you tell me exactly what happened? · I\'m really sorry about that. · I completely understand.'),
        ('Explain and solve', 'We\'ve looked into it. · What I can do is … · Would you prefer a refund or a replacement?'),
        ('Thank', 'Thank you for letting us know. · Thanks for your patience. · It won\'t happen again.'),
        ('Writing', 'I am very sorry for the inconvenience. · Please do not hesitate to contact me.')],
        'Polite language · past tenses', [['polite request', '<b>Would you mind</b> send<b>ing</b> …? · <b>Could you possibly</b> …?'], ['bad news', '<b>I\'m afraid</b> there <b>seems to be</b> a problem.'],
        ['Past Continuous', 'We <b>were loading</b> the truck …'], ['Past Simple', '… <b>when</b> the system <b>crashed</b>.']],
        '<i>while</i> + Past Continuous · <i>when</i> + Past Simple',
        'Interactive exercises for this unit: problems and solutions, polite language, past tenses and Episode 7.',
        ['listen to a complaint and show that I understand.', 'apologise sincerely and sound sympathetic.', 'explain what went wrong with the Past Continuous and Past Simple.',
         'use polite language to make requests.', 'offer solutions such as a refund or a replacement.', 'reply to a complaint in writing.'])

PAGES = [(76, p76, 'Opener'), (77, p77, 'Opener'), (78, p78, 'Vocabulary'), (79, p79, 'Grammar'), (80, p80, 'Reading'),
         (81, p81, 'Functional language & pronunciation'), (82, p83, 'Connected · Ep. 7'), (83, p82, 'Writing'), (84, p84, 'Real-world task'), (85, p85, 'In a nutshell')]
