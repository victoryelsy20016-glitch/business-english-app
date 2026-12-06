from kit import *

U, T = 4, 'Meetings'
P = lambda num, label, body, dark=False: page(num, U, T, label, body, dark)

def p42():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="optags">preparing an agenda <b>|</b> giving and asking for opinions <b>|</b> agreeing and disagreeing politely <b>|</b> interrupting <b>|</b> summarising action points</div>
<div class="opbig">4</div>
<div class="opk">UNIT 4 · MEETINGS</div>
<div class="opt">Let's get<br>started</div>
<div class="frame" style="left:15mm;right:15mm;top:59mm;height:103mm">{photo('u4-hero', 'Verdeo marketing team in a glass meeting room, a woman chairing at the head of the table', 'Photorealistic editorial photo, modern bright meeting room with glass walls in a São Paulo food-tech company, six diverse colleagues around a wooden table with laptops, notebooks and coffee, a confident Brazilian woman in her fifties (the CEO) standing at the head of the table pointing at a screen with a simple chart, plants, natural daylight, warm tones, candid, 3:2', pos='center top')}</div>
<div class="wcard" style="left:19mm;top:63mm;width:74mm">
 <div class="wk">Verdeo Snacks · Agenda</div>
 <div style="font:700 13.4px Montserrat;margin-bottom:1mm">Asia launch – planning meeting</div>
 <div style="color:#5d6b7e;font-size:11.2px;margin-bottom:1.6mm">Tuesday 14 May · 9.30–10.30 · Room 3 + online<br>Chair: Marina Lopes · Minutes: Rafael Costa</div>
 <div><b>1</b> Launch date and cities</div><div><b>2</b> Marketing budget</div><div><b>3</b> Recruitment update (Hana Kim)</div><div><b>4</b> AOB</div>
</div>
<div class="lower">
{ex(1, 'Look at the photo. What kind of meeting is it? How many meetings do you have in a typical week?', 'p', 3, sub='a')}
{ex(1, 'Read the agenda. Then answer the questions.', 'i', 3, sub='a'.replace('a','b'), hs='u4a1b', body=ol(['When is the meeting, and how long is it?', 'Who is chairing the meeting? Who is taking the minutes?', 'Where is the meeting? Is everyone in the same room?', 'What do you think <i>AOB</i> means?']))}
{ex(1, 'Which meetings are useful in your job or studies? Which ones are a waste of time? Tell your partner.', 'p', 4, sub='c')}
</div>'''
    return P(42, '', body, dark=True)

def p43():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>
<div class="frame" style="left:15mm;top:25mm;width:85mm;height:62mm">{photo('u4-standup', 'Morning stand-up meeting in a factory', 'Photorealistic photo, short morning stand-up meeting on a clean food factory floor, five workers in white coats and hairnets standing in a semicircle around a whiteboard with a production plan, a female supervisor with a tablet leading, natural light, candid, 4:3')}<div class="cap"><b>Ana Ribeiro</b> · Production</div></div>
<div class="tag" style="left:104mm;top:35mm;z-index:2">B</div>
<div class="wcard" style="left:106mm;top:37mm;width:89mm;padding:0;overflow:hidden">
 <div style="background:#2a6fd6;color:#fff;padding:2.4mm 3.6mm;font:700 12px Montserrat">Invitation · Monthly budget review</div>
 <div style="padding:2.8mm 3.6mm;font-size:11.6px;line-height:1.6">
  <div><b>When</b> First Monday of the month · 14.00–16.00</div>
  <div><b>Who</b> Rafael Costa + all department heads</div>
  <div><b>Where</b> Board room</div>
  <div style="color:#c0392b;margin-top:1mm">⚠ Last meeting ran over time (2 h 45 min)</div>
  <div style="display:flex;gap:2mm;margin-top:2mm"><span style="background:#1ea898;color:#fff;border-radius:1.4mm;padding:.6mm 3mm;font-weight:600">Accept</span><span style="border:1px solid #cfd6df;border-radius:1.4mm;padding:.6mm 3mm">Maybe</span><span style="border:1px solid #cfd6df;border-radius:1.4mm;padding:.6mm 3mm">Decline</span></div>
 </div></div>
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:85mm;height:60mm">{photo('u4-hybrid', 'Hybrid meeting: people in the room and faces on a big screen', 'Photorealistic photo, hybrid meeting in a modern office, three colleagues at a table facing a large wall screen showing four remote participants in a video call grid, one Korean woman on screen talking, laptop and conference speaker on table, soft daylight, 4:3')}<div class="cap"><b>Helena Duarte</b> · HR</div></div>
<div class="tag" style="left:111mm;top:103mm;z-index:2">D</div>
<div class="sticky" style="left:113mm;top:105mm;width:76mm;transform:rotate(2.2deg)">Team meeting Friday<br>– 12 people, 1 hour<br>– same 3 people talk!<br>→ <b>no decision again</b> ☹</div>
<div class="lower">
{ex(2, 'Four people talk about meetings at Verdeo. Listen and complete the table.', 'i', 6, sub='a', audio='4.1', hs=None, body=table(['', 'Type of meeting', 'How often?', 'Problem'], [['A Ana', 'stand-up meeting', '', ''], ['B Rafael', '', 'once a month', ''], ['C Helena', '', '', 'bad sound'], ['D Leo', '', '', '']], 't mt'), style='margin-left:9mm' ).replace('class="ex au hassub"', 'class="ex au hassub" data-lex="u4L2a"')}
{ex(2, 'Which of these problems happen in your meetings? What can you do about them?', 'p', 4, sub='b')}
</div>'''
    return P(43, '', body, dark=True)

def p44():
    vocab = [
        ('chair a meeting', 'lead it and make sure it runs well'),
        ('set / circulate an agenda', 'write / send the list of points'),
        ('take the minutes', 'write notes of what people decide'),
        ('stick to the agenda', 'talk only about the points on the list'),
        ('raise an issue', 'start talking about a problem'),
        ('make a proposal', 'suggest a plan for others to accept'),
        ('reach a decision / an agreement', 'finally decide / agree'),
        ('run over time', 'take longer than planned'),
        ('postpone / put off', 'move to a later date'),
        ('action points', 'tasks for people after the meeting'),
        ('follow up on', 'check or continue later'),
        ('AOB', '<i>any other business</i>: last point for other topics'),
    ]
    rows = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in vocab)
    left = f'''<table class="t"><colgroup><col style="width:46%"><col></colgroup><tr><th>Expression</th><th>Meaning</th></tr>{rows}</table>
<div style="height:4mm"></div>
{box('cul', 'Business culture · Who speaks first?', '<p>In some meetings the most senior person speaks first and the others follow. In others, the boss speaks last so that everyone else feels free to give an opinion. Some teams use a round: everyone speaks once before the discussion starts. What happens in your meetings? Who speaks most – and who never speaks?</p>')}'''
    right = f'''{ex(3, 'Match the verbs 1–8 with a–h to make collocations.', 'i', 4, hs='u4a3', body='<div style="display:flex;gap:6mm;margin-top:2mm;font-size:13px;line-height:1.75"><div>1 chair<br>2 take<br>3 reach<br>4 raise<br>5 run<br>6 set<br>7 stick to<br>8 follow up on</div><div>a a deadline<br>b an issue<br>c the minutes<br>d the agenda<br>e an agreement<br>f the action points<br>g a meeting<br>h over time</div></div>')}
{ex(4, 'Complete Rafael\'s message with words from the table.', 'i', 5, hs='u4a4', body=f'<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Rafael Costa</b> · Marketing team chat</div><div class="db">Hi all, quick update. Our meeting yesterday {B()} (1) over time again – two hours! We didn\'t {B()} (2) a decision on the budget, so Marina wants to {B()} (3) it until next week. I took the {B()} (4) – they\'re in the shared folder. Please read your {B()} (5) points before Friday. And next time, let\'s {B()} (6) to the agenda! 😉</div></div>')}
{ex(5, 'Think about the last meeting you went to. Who chaired it? Did it stick to the agenda? Did you reach a decision? Tell a partner.', 'p', 5)}'''
    body = f'''<div class="kick">Vocabulary</div><h1>Meetings and decisions</h1>
<div class="cols"><div class="col" style="flex:0 0 48%">{left}</div><div class="col">{right}</div></div>'''
    return P(44, '', body).replace('<div class="lb"></div>', '<div class="lb">meetings and decisions</div>')

def p45():
    left = f'''{ex(6, 'Read the sentences from Verdeo meetings. Then answer the questions.', 'ip', 6, hs='u4a6', body=table(['Opinions', 'Suggestions'], [
        ['We <b>should</b> launch in Seoul first.', '<b>Why don\'t we</b> ask Hana?'],
        ['We <b>must</b> finish the packaging by June.', '<b>How about</b> test<b>ing</b> the flavours online?'],
        ['The budget <b>might not</b> be enough.', 'We <b>could</b> use local influencers.'],
        ['I don\'t think we <b>should</b> spend more on TV.', '<b>Shall we</b> take a short break?']], 't mt') + ol(['Which modal shows a strong opinion or something necessary?', 'Which modals show that something is possible but not certain?', 'Which form is followed by <i>-ing</i>?', 'What form of the verb follows <i>should, must, might</i> and <i>could</i>?']))}
{ex(7, 'Choose the correct form.', 'i', 5, hs='u4a7', body=ol(['We <b>should / should to</b> send the agenda the day before.', '<b>Why don\'t we / Why we don\'t</b> start with the budget?', 'How about <b>to move / moving</b> the meeting to Thursday?', 'The launch <b>might / must</b> be in September, but we aren\'t sure yet.', 'We <b>mustn\'t / don\'t have to</b> decide today – there\'s no hurry.', '<b>Shall / Should</b> I take the minutes today?', 'I think we <b>could / might</b> try a 15-minute stand-up instead.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')}
{ex(8, 'Your team wants better meetings. Make three suggestions with different forms. Your partner agrees or disagrees.', 'p', 5, body='<div class="model">Why don\'t we start every meeting on time, even if people are late?</div>')}'''
    right = f'''{box('gr', 'Check the rules', '<p><b>Opinions</b><br><b>should / shouldn\'t</b> – what you think is a good idea: <i>We <b>should</b> wait.</i><br><b>must</b> – strong opinion, something necessary: <i>We <b>must</b> finish by June.</i><br><b>might / may / could</b> – possible, not certain: <i>It <b>might</b> rain.</i></p><hr><p><b>Suggestions</b><br><i>We <b>could</b> …</i> · <i><b>Shall we</b> …?</i> · <i><b>Let\'s</b> …</i> · <i><b>Why don\'t we</b> …?</i> + infinitive<br><i><b>How / What about</b> …?</i> + <b>-ing</b></p><hr><p class="sm">Modal + infinitive without <i>to</i>: <i>should go</i>, not <i>should to go</i>.<br><b>mustn\'t</b> = don\'t do it! · <b>don\'t have to</b> = it isn\'t necessary.</p>')}
{box('tip', 'Softening your opinion', '<p>At B2, it sounds more professional to soften strong opinions:<br><i>I think we should … · Maybe we could … · It might be better to … · I\'m not sure we should …</i></p>')}
{box('tip', 'Common errors at B2', '<div class="errs"><span class="x">We should to wait.</span><span class="ok">We should wait.</span><span class="x">How about to ask Hana?</span><span class="ok">How about asking Hana?</span><span class="x">Why we don\'t start?</span><span class="ok">Why don\'t we start?</span><span class="x">We don\'t must decide now.</span><span class="ok">We don\'t have to decide now.</span></div>')}'''
    body = f'''<div class="kick">Language focus · Grammar</div><h1>What should we do?</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(45, 'giving opinions and suggestions', body)

def p46():
    text = '''<div class="text"><div class="tk">Text 4.1 · From the Verdeo staff blog</div>
<h3>Fewer, shorter, better: how we fixed our meetings</h3>
<p><span class="pl">A</span>A year ago, our managers spent around fifteen hours a week in meetings. Most started late, ran over time and ended without a decision. 'We were busy, but we weren't productive,' says CEO Marina Lopes. So we tried an experiment.</p>
<p><span class="pl">B</span>First, every meeting now needs an agenda, and it must be circulated the day before. If there's no agenda, people can decline the invitation – even if the boss sent it.</p>
<p><span class="pl">C</span>Second, we made meetings shorter. The standard slot is now 25 minutes, not an hour. Production teams have a 10-minute stand-up every morning, and nobody sits down, so nobody wants to talk for too long.</p>
<p><span class="pl">D</span>Third, the chair gives everyone a voice. We start with a quick round, and the most senior person speaks last. 'Our junior staff often have the best ideas,' says Marina, 'but they won't share them if the CEO has already decided.'</p>
<p><span class="pl">E</span>Finally, every meeting ends with action points: who does what, and by when. The minutes go out the same day. The result? Meeting time is down by 40%, and decisions happen faster. We still have a few long meetings – but now they're worth it.</p></div>'''
    left = f'''{text}
{ex(9, 'Read the text. Write the paragraph (A–E) for each heading.', 'i', 4, hs='u4a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} The problem</div><div>{0} Always end with tasks</div><div>{0} No agenda, no meeting</div><div>{0} Everyone speaks</div><div>{0} Keep it short</div></div>'.format(B('s')))}'''
    right = f'''{photo('u4-reading', 'Short stand-up meeting at a high table, no chairs', 'Photorealistic photo, four young colleagues having a quick stand-up meeting around a high table without chairs in a modern open office, one holding a phone timer, sticky notes on a glass wall, relaxed and energetic, natural light, 3:2', 'round', 'height:52mm;margin-bottom:4mm')}
{ex(10, 'Answer the questions.', 'i', 5, hs='u4a10', body=ol(['What was the problem with Verdeo\'s meetings a year ago?', 'What can people do if there is no agenda?', 'Why do production teams stand up?', 'Why does the most senior person speak last?', 'What has changed since the experiment?']))}
{ex(11, 'Find words or phrases in the text that mean …', 'i', 4, hs='u4a11', body=ol(['say no to an invitation (B)', 'a period of time in a plan or calendar (C)', 'the right to give your opinion (D)', 'have value; be useful (E)']))}
{box('tip', 'Over to you', '<p>Which of Verdeo\'s four rules would work in your company or school? Which would not? Why?</p>')}'''
    body = f'''<div class="kick">Reading</div><h1>Fewer, shorter, better</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(46, 'preparing an agenda', body)

def p47():
    ul = table(['', 'Useful expressions'], [
        ['Asking for opinions', 'What do you think, Rafael? · How do you feel about …? · Any thoughts on this?'],
        ['Giving opinions', 'In my opinion, … · I think we should … · From a finance point of view, …'],
        ['Agreeing', 'I agree. · Absolutely. · That\'s a good point. · I couldn\'t agree more.'],
        ['Disagreeing politely', 'I see what you mean, but … · I\'m not sure about that. · I\'m afraid I disagree.'],
        ['Interrupting', 'Sorry to interrupt, but … · Can I just come in here? · If I could just add something …'],
        ['Dealing with interruptions', 'Could I just finish? · Just a moment, please. · Go ahead.'],
        ['Summarising', 'So, to sum up, … · Let\'s go over the action points. · Leo will … by Friday.']], 't keycol', ['27%', '73%'])
    left = f'''{ex(12, 'Listen to part of Leo\'s Friday team meeting about the packaging for Korea. Complete the conversation with expressions from the box. Then listen and check.', 'ip', 6, audio='4.2', hs='u4a12', body=f'''<div class="wbox">I see what you mean · Can I just come in here · What do you think · Could I just finish · That's a good point · to sum up</div>
<div style="font-size:12.4px;line-height:1.58"><b>LEO</b> So, the packaging for Korea. (1) {B()}, Bia?<br><b>BIA</b> I think we should use green. It's our brand colour and –<br><b>CAIO</b> Sorry. (2) {B()}? In Korea, green is everywhere on snacks.<br><b>BIA</b> (3) {B()}? Green shows that the bars are plant-based.<br><b>CAIO</b> (4) {B()}, but we need to stand out on the shelf.<br><b>LEO</b> (5) {B()}. Why don't we test two designs with Korean customers?<br><b>BIA</b> OK. So, (6) {B()}: two designs, one online test, then we decide.</div>''')}
{box('str', 'Strategy · Listening for action points', '<p>At the end of a meeting, listen for three things: <b>who</b> (<i>Leo will …</i>), <b>what</b> (<i>… send the proposal …</i>) and <b>when</b> (<i>… by Friday</i>). Check at once: <i>So, I\'ll send it by Friday, right?</i></p>')}'''
    right = f'''{ex(13, 'Stress for contrast. Listen. Which word is stressed in each answer?', 'i', 4, audio='4.3', hs='u4L13', body=ol(['A Is the launch in <i>September</i>? – B No, it\'s in <b>October</b>.', 'A So we need <i>two</i> influencers? – B No, we need <b>three</b>.', 'A Is Marina taking the minutes? – B No, <b>Rafael</b> is taking them.', 'A Should we test it in Seoul? – B No, we should test it <b>online</b>.']) + '<p style="font-size:11.2px;color:#5d6b7e">We stress the word that corrects or contrasts with what the other person said.</p>')}
{ex(14, 'Listen again and repeat the answers. Then make your own mini-dialogues.', 'p', 3, audio='4.3')}
{ex(15, 'Role-play. Discuss the plan. Use the expressions in the table.', 'g', 8, body='<div class="cards"><div class="card"><b>A (chair)</b> Your team has €5,000 for a team event. Ask everyone\'s opinion and summarise.</div><div class="card"><b>B</b> You want a weekend trip. Interrupt politely if needed.</div><div class="card"><b>C</b> You think a training course is better. Disagree politely.</div></div>')}
'''
    body = f'''<div class="kick">Functional language · Pronunciation</div><h1>Can I just come in here?</h1>
{box('ul', 'Useful language · Opinions, agreeing and interrupting', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(47, 'agreeing and disagreeing politely', body)

def p48():
    mail = '''<div class="doc"><div class="dh"><b>To</b> Marketing team · <b>Cc</b> Marina Lopes<br><b>Subject</b> Action points – Asia launch meeting, 14 May</div><div class="db">
<p class="m"><span class="hl1">Hi everyone,<br>Thanks for a really useful meeting this morning. Here's a quick summary.</span></p>
<p class="m"><span class="hl2">We agreed to launch in Seoul first, in October, not in all of Korea. We decided to test one influencer for one month before we spend more.</span></p>
<p class="m"><span class="hl3"><b>Action points</b><br>• Leo: send the influencer proposal to Marina by Friday<br>• Rafael: prepare a new budget by Wednesday<br>• Hana: arrange interviews for the marketing assistant next week</span></p>
<p class="m"><span class="hl4">Our next meeting is on Tuesday 21 May at 9.30.</span></p>
<p class="m" style="margin:0"><span class="hl6">Please let me know if I've missed anything.<br>Best, Rafael</span></p></div></div>'''
    left = f'''{mail}
{ex(16, 'Match each colour in the email to its content.', 'i', 3, hs='u4a16', body='<div style="display:grid;grid-template-columns:1fr 1fr;gap:.6mm 5mm;margin-top:2mm;font-size:12.8px"><div>a decisions</div><div>d greeting and purpose</div><div>b next meeting</div><div>e who does what, when</div><div>c closing</div></div>')}
{ex(17, 'Find the expressions Rafael uses for decisions and for action points. Which tense does he use for decisions? Why?', 'p', 4)}'''
    notes = '''<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:14px;margin:2.4mm 0 4mm;width:96%">Team event – meeting 3 June<br>– weekend trip ✗ too expensive<br>– cooking class ✓ 28 June<br>– Sara: book venue (Fri)<br>– Tom: ask about dietary needs (Wed)<br>– next mtg 10 June 2 p.m.</div>'''
    right = f'''{box('ul', 'Useful phrases', '<p><b>Opening</b> Thanks for … this morning. · Here\'s a quick summary.<br><b>Decisions</b> We agreed to … · We decided (not) to … · … is still open.<br><b>Action points</b> Leo: send … by Friday · Could you … by …?<br><b>Next meeting</b> Our next meeting is on … at …<br><b>Closing</b> Let me know if I\'ve missed anything.</p>')}
{box('str', 'Strategy · Who, what, when', '<p>Make action points easy to scan: one line for each task, with a <b>name</b>, a <b>verb</b> and a <b>deadline</b>. Send them the same day – people forget fast!</p>')}
{ex(18, 'Read the notes from a meeting. Write a follow-up email to the team (80–120 words). Use the five parts of the model.', 'i', 15, body=notes + '<div class="lines"><div></div><div></div><div></div><div></div></div>')}'''
    body = f'''<div class="kick">Writing</div><h1>A follow-up email</h1><div class="intro">After a meeting, a short email with decisions and action points makes sure everyone does what they agreed – and nobody forgets.</div>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(48, 'summarising action points', body)

def p49():
    left = f'''{ex(19, 'Look at the photo. Who is chairing the meeting? How do you think Leo feels?', 'p', 3)}
{ex(20, 'Listen to the episode. What do they decide? Tick (✓) three things.', 'i', 4, audio='4.4', hs='u4a20', body='<div style="font-size:12.8px;line-height:1.75;margin-top:1.6mm">☐ to launch in all of Korea in September<br>☐ to launch in Seoul first, in October<br>☐ to test one influencer for a month<br>☐ to stop the TV campaign in Brazil<br>☐ to interview three candidates next week<br>☐ to hire two marketing assistants</div>')}
{ex(21, 'Listen again. True or false?', 'i', 5, audio='4.4', hs='u4a21', body=ol(['Rafael is taking the minutes.', 'Hana is in the meeting room in São Paulo.', 'Rafael thinks the influencer plan is too expensive.', 'Marina speaks first on every point.', 'Leo wants to go to a trade fair in Busan.']))}'''
    right = f'''{ex(22, 'Complete what they say. Then check in the audioscript on page 159.', 'i', 4, hs='u4a22', body=ol([f'Let\'s {B()} started. We\'ve got a lot to cover.', f'Leo, what do you {B()}?', f'Sorry to {B()}, but that\'s a lot of money.', f'I see what you {B()}, but …', f'So, to {B()} up: …', f'Is there any other {B()}?']))}
{ex(23, 'Discuss. Was Marina a good chair? Why? Would you like to have her as a boss?', 'g', 5)}
{box('tip', 'Next in Connected', '<p>Episode 5: <i>Can we move the call?</i> – Leo has to change his plans before his trip, but the video call with Hana doesn\'t go well.</p><p class="sm">The audioscript is on page 159.</p>')}'''
    body = f'''<span class="conn"><span class="ci">{ICONS["link"]}</span>CONNECTED · Episode 4</span>
<h1 style="margin-top:3mm">Any other business?</h1>
<div class="intro">Three weeks later. Leo has his first big meeting with the CEO, Marina Lopes, about the Asia launch. Rafael from Finance is there too, and Hana joins online from Seoul.</div>
{photo('u4-connected', 'Leo presenting to Marina (CEO) and Rafael; Hana on a screen', 'Photorealistic photo, meeting room in a São Paulo office: a Brazilian man in his early thirties with short dark hair and a teal shirt (Leo) presenting with a slightly nervous smile, a confident Brazilian woman in her fifties with short grey hair (CEO) listening at the head of the table, a young man with glasses taking notes on a laptop, a Korean woman in her thirties visible on a wall screen, natural light, 16:9', 'round', 'height:66mm;margin-bottom:4.4mm', pos='center 30%')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(49, 'Connected · Episode 4', body)

def p50():
    left = f'''{ex(24, 'Prepare. In groups of four, choose a situation from the box. Write a short agenda with three points + AOB.', 'g', 7, body='<div class="wbox" style="font-size:12px;line-height:1.6">• Your company has €20,000 to improve the office.<br>• Your department must cut travel costs by 30%.<br>• Your school wants a new online learning tool.</div>')}
{ex(25, 'Choose roles. Read your role card and prepare two opinions and one suggestion.', 'g', 5, body=table(['Role', 'Your job in the meeting'], [['Chair', 'start and end on time · ask everyone · summarise'], ['Minute-taker', 'write decisions and action points'], ['Enthusiast', 'loves new ideas · interrupts a little too often'], ['Sceptic', 'worries about cost and time · disagrees politely']], 't mt keycol', ['30%', '70%']))}'''
    right = f'''{ex(26, 'Hold the meeting (15 minutes maximum). The minute-taker reads the action points at the end.', 'g', 15)}
{ex(27, 'Feedback. Another group watches your meeting and gives stars for each point.', 'g', 5, body='<table class="t mt"><colgroup><col style="width:52%"><col><col><col></colgroup><tr><th>Criteria</th><th style="text-align:center">★</th><th style="text-align:center">★★</th><th style="text-align:center">★★★</th></tr><tr><td>Clear agenda, started and ended on time</td><td></td><td></td><td></td></tr><tr><td>Everyone gave an opinion</td><td></td><td></td><td></td></tr><tr><td>Polite disagreement and interruptions</td><td></td><td></td><td></td></tr><tr><td>Modals for opinions and suggestions</td><td></td><td></td><td></td></tr><tr><td>Clear decisions and action points</td><td></td><td></td><td></td></tr></table>')}'''
    body = f'''<div class="kick amber">Real-world task</div><h1>The 15-minute meeting</h1>
{photo('u4-task', 'Small team meeting, one person writing action points on a whiteboard', 'Photorealistic wide banner photo, four diverse colleagues in a small meeting room, one woman writing a numbered list of action points on a whiteboard, the others discussing and gesturing, a timer on the table, bright modern office, candid, 5:1 panoramic', 'round', 'height:34mm')}
<div class="scen"><b>Scenario</b> Your team needs to make a decision – fast. <b>Your mission:</b> hold a 15-minute meeting with a clear agenda, give and ask for opinions, disagree politely, reach a decision and agree on action points.</div>
<div class="steps"><div>1. Prepare<small>7 min</small></div><div>2. Roles<small>5 min</small></div><div>3. Meeting<small>15 min</small></div><div>4. Feedback<small>5 min</small></div></div>
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(50, 'real-world task', body)

def p51():
    nut = '''<div class="nut"><h4>Meetings</h4><p>chair a meeting · circulate the agenda · take the minutes · stick to the agenda · reach a decision · run over time · AOB</p>
<h4>Asking for and giving opinions</h4><p>What do you think? · How do you feel about …? · In my opinion, … · I think we should …</p>
<h4>Agreeing and disagreeing</h4><p>Absolutely. · That's a good point. · I see what you mean, but … · I'm not sure about that.</p>
<h4>Interrupting</h4><p>Sorry to interrupt, but … · Can I just come in here? · Could I just finish?</p>
<h4>Action points</h4><p>So, to sum up, … · Leo will send the proposal by Friday. · We agreed to …</p></div>'''
    gr = box('gr', 'Modals for opinions and suggestions', table([], [['opinion', 'We <b>should</b> launch in Seoul.'], ['necessary', 'We <b>must</b> finish by June.'], ['possible', 'It <b>might / could</b> be too expensive.'], ['suggestion', '<b>Why don\'t we</b> ask Hana? · <b>How about</b> test<b>ing</b> it?']], 't keycol', ['30%', '70%']) + '<p class="sm" style="margin-top:2mm">modal + infinitive without <i>to</i> · <i>How / What about</i> + -ing · <i>mustn\'t</i> ≠ <i>don\'t have to</i></p>')
    app = box('app', 'In the app', '<p>Interactive exercises for this unit: meeting collocations, modals, the Verdeo blog and Episode 4.</p>')
    cans = ['prepare and understand a meeting agenda.', 'ask for and give opinions in a meeting.', 'agree and disagree politely.', 'interrupt and deal with interruptions.', 'make suggestions with modals and other forms.', 'summarise decisions and write action points.']
    rows = ''.join(f'<tr><td>{c}</td><td class="o"><span></span></td><td class="o"><span></span></td><td class="o"><span></span></td></tr>' for c in cans)
    body = f'''<div class="kick">In a nutshell</div><h1>Useful language and grammar</h1>
<div class="cols"><div class="col">{nut}</div><div class="col">{gr}{app}</div></div>
<div class="kick" style="color:#2a6fd6;margin:1mm 0 2mm">How well can you do these things now?</div>
<table class="t cando"><tr><th>I can …</th><th style="text-align:center">Not yet</th><th style="text-align:center">With help</th><th style="text-align:center;width:24mm">Confidently</th></tr>{rows}</table>
<div class="refl"><div>The most useful thing I learnt:<div class="lines"><div></div><div></div></div></div><div>Where I will use it this month:<div class="lines"><div></div><div></div></div></div></div>'''
    return P(51, 'in a nutshell', body).replace('<table class="t cando">', '<table class="t cando" data-ex="u4can" style="margin-top:0">', 1)

PAGES = [(42, p42, 'Opener'), (43, p43, 'Opener'), (44, p44, 'Vocabulary'), (45, p45, 'Grammar'), (46, p46, 'Reading'),
         (47, p47, 'Functional language & pronunciation'), (48, p48, 'Writing'), (49, p49, 'Connected · Ep. 4'), (50, p50, 'Real-world task'), (51, p51, 'In a nutshell')]
