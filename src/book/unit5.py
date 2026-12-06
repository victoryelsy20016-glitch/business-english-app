from kit import *

U, T = 5, 'Phone & Video Calls'
P = lambda num, label, body, dark=False: page(num, U, T, label, body, dark)

def p52():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="optags">arranging and changing appointments <b>|</b> dealing with technical problems <b>|</b> checking and clarifying <b>|</b> leaving messages</div>
<div class="opbig">5</div>
<div class="opk">UNIT 5 · PHONE &amp; VIDEO CALLS</div>
<div class="opt">Can you<br>hear me?</div>
<div class="frame" style="left:15mm;right:15mm;top:59mm;height:103mm">{photo('u5-hero', 'Man with a headset on a video call at a desk, laptop and city view', 'Photorealistic editorial photo, Brazilian man in his early thirties with short dark hair and a teal shirt wearing a light headset, smiling and waving at his laptop on a video call, modern office desk by a window with São Paulo skyline, notebook and coffee, natural light, 3:2')}</div>
<div class="wcard" style="right:18mm;top:84mm;width:80mm">
 <div class="wk">Leo's week · 7–11 October</div>
 <div style="color:#5d6b7e;font-size:10.6px;margin-bottom:1.6mm">All times São Paulo (Rotterdam +5 h · Seoul +12 h)</div>
 <table style="width:100%;font-size:11.6px;line-height:1.5;border-collapse:collapse">
 <tr><td style="font-weight:700;width:11mm;vertical-align:top">Mon</td><td>9.00 Call with Tom <span style="color:#5d6b7e">(14.00 Rotterdam)</span></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Tue</td><td>8.00 Video call with Hana <span style="color:#5d6b7e">(20.00 Seoul)</span></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Wed</td><td>15.00 Launch meeting with Marina – <b>in person</b></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Thu</td><td><s style="color:#8a95a3">10.00 Supplier call</s> → Fri 9.00<br>21.00 Interviews with Hana <span style="color:#5d6b7e">(Fri 9.00 Seoul)</span></td></tr>
 <tr><td style="font-weight:700;vertical-align:top">Fri</td><td>23.40 ✈ Flight to Busan</td></tr></table>
</div>
<div class="lower">
{ex(1, 'Look at the photo. Do you prefer phone calls, video calls or meetings face to face? Why?', 'p', 3, sub='a')}
{ex(1, 'Look at Leo\'s calendar. Then answer the questions.', 'i', 3, sub='b', hs='u5a1b', body=ol(['What time is Leo\'s call with Hana in Seoul?', 'Which meeting is face to face?', 'Which call has Leo moved? When is it now?', 'What is Leo doing on Friday night?']))}
{ex(1, 'Tell your partner about three calls or meetings you have next week.', 'p', 4, sub='c')}
</div>'''
    return P(52, '', body, dark=True)

def p53():
    vc = '''<div class="wcard" style="left:15mm;top:25mm;width:96mm;padding:0;overflow:hidden;background:#0f1a2b">
 <div style="background:#c0392b;color:#fff;font-size:11px;padding:1.4mm 3mm;font-weight:600">⚠ Your internet connection is unstable</div>
 <div style="display:grid;grid-template-columns:1fr 1fr;gap:1.6mm;padding:2mm">
  <div style="height:27mm;background:#24364f;border-radius:1.4mm;display:flex;align-items:center;justify-content:center;position:relative"><div style="width:13mm;height:13mm;border-radius:50%;background:#1ea898;color:#fff;font:800 15px/13mm Montserrat;text-align:center">LM</div><span style="position:absolute;left:1.6mm;bottom:1.2mm;color:#fff;font-size:9.6px">Leo Martins 🔇</span></div>
  <div style="height:27mm;background:#24364f;border-radius:1.4mm;display:flex;align-items:center;justify-content:center;position:relative"><div style="width:13mm;height:13mm;border-radius:50%;background:#7a5bd0;color:#fff;font:800 15px/13mm Montserrat;text-align:center">HK</div><span style="position:absolute;left:1.6mm;bottom:1.2mm;color:#fff;font-size:9.6px">Hana Kim</span></div>
  <div style="grid-column:span 2;height:13mm;background:#24364f;border-radius:1.4mm;display:flex;align-items:center;gap:2.4mm;padding:0 3mm;color:#dfe6ef;font-size:10.6px"><div style="width:8mm;height:8mm;border-radius:50%;background:#e8a038;color:#13223a;font:800 11px/8mm Montserrat;text-align:center">TC</div>Tom Clarke · reconnecting …</div>
 </div>
 <div style="display:flex;justify-content:center;gap:3mm;padding:0 0 2.4mm"><span style="width:7mm;height:7mm;border-radius:50%;background:#34465f"></span><span style="width:7mm;height:7mm;border-radius:50%;background:#34465f"></span><span style="width:11mm;height:7mm;border-radius:3.5mm;background:#c0392b"></span></div>
</div>'''
    phone = '''<div class="wcard" style="left:122mm;top:30mm;width:60mm;padding:0;overflow:hidden;border-radius:5mm;border:2mm solid #0f1a2b">
 <div style="background:#f4f6f9;padding:2mm 3mm;font-size:9.6px;color:#5d6b7e;display:flex;justify-content:space-between"><span>10:42</span><span>●●● 4G</span></div>
 <div style="padding:2.6mm 3mm"><div style="font:700 11.6px Montserrat;color:#c0392b">3 missed calls</div><div style="font-size:11px">Emma Visser · Nordhaven</div>
 <div style="margin-top:2.4mm;font:700 11.6px Montserrat">Voicemail · 0:38</div><div style="height:4mm;margin-top:1mm;background:repeating-linear-gradient(90deg,#1ea898 0 1mm,transparent 1mm 2mm);border-radius:1mm"></div>
 <div style="display:flex;gap:2mm;margin-top:2.6mm"><span style="flex:1;text-align:center;background:#1ea898;color:#fff;border-radius:1.4mm;padding:1mm 0;font-size:10.4px;font-weight:600">Call back</span><span style="flex:1;text-align:center;border:1px solid #cfd6df;border-radius:1.4mm;padding:1mm 0;font-size:10.4px">Message</span></div></div></div>'''
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="tag" style="left:13mm;top:22.5mm;z-index:2">A</div>{vc}
<div class="tag" style="left:120mm;top:27.5mm;z-index:2">B</div>{phone}
<div class="tag" style="left:13mm;top:97mm;z-index:2">C</div>
<div class="frame" style="left:15mm;top:99.5mm;width:92mm;height:62mm">{photo('u5-cafe', 'Woman on the phone in a noisy café, hand over one ear', 'Photorealistic photo, young businesswoman in a busy noisy café holding a smartphone to her ear and covering her other ear with her hand, frowning slightly as she tries to hear, people and coffee machine blurred in the background, warm light, 3:2')}<div class="cap"><b>Sara</b> · Sales, at a café</div></div>
<div class="tag" style="left:118mm;top:106mm;z-index:2">D</div>
<div class="sticky" style="left:120mm;top:108mm;width:72mm;transform:rotate(-2deg)">Call Tom back re: Busan dates!<br>– before 4 p.m. <b>HIS</b> time<br>= 11 a.m. here ✓</div>
<div class="lower">
{ex(2, 'Listen to four short calls. Match each call with a picture (A–D). What is the problem? What do the people do?', 'i', 6, sub='a', audio='5.1', body=table(['Call', 'Picture', 'Problem', 'What do they do?'], [['1', '', 'the video freezes', ''], ['2', '', '', 'leave a message'], ['3', '', '', ''], ['4', 'D', '', '']], 't mt', ['12%', '14%', '37%', '37%'])).replace('class="ex au hassub"', 'class="ex au hassub" data-lex="u5L2a"', 1)}
{ex(2, 'What problems do you have with calls at work or university? How do you solve them?', 'p', 4, sub='b')}
</div>'''
    return P(53, '', body, dark=True)

def p54():
    vocab = [('set up a call', 'organise a call'), ('bring forward', 'move to an earlier time'), ('put back / push back', 'move to a later time'),
             ('call off', 'cancel'), ('fit someone in', 'find time for someone on a busy day'), ('a slot', 'a free period in a calendar'),
             ('get through (to someone)', 'manage to talk to someone on the phone'), ('put someone through', 'connect a caller to another person'),
             ('hold on / hang on', 'wait a moment (on the phone)'), ('call back / return a call', 'phone someone who called you'),
             ('break up / cut out', 'the sound stops for a moment'), ('freeze', 'the picture on the screen stops moving')]
    rows = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in vocab)
    left = f'''<table class="t"><colgroup><col style="width:46%"><col></colgroup><tr><th>Expression</th><th>Meaning</th></tr>{rows}</table>
<div style="height:4mm"></div>
{box('cul', 'Business culture · Punctuality and time', '<p>In some countries, a meeting at ten starts at ten – or at 9.55. In others, it starts when everyone has arrived, and ten minutes late is normal. For video calls, joining a minute early is polite almost everywhere. What does <i>on time</i> mean in your country? How late is too late – for a meeting, a call or a dinner?</p>')}'''
    right = f'''{ex(3, 'Bring forward, put back or call off? Choose the correct verb.', 'i', 4, hs='u5a3', body=ol(['The call was at 3 p.m. Now it\'s at 1 p.m. We\'ve <b>brought it forward / put it back</b>.', 'The meeting was on Monday. Now it\'s on Thursday. They\'ve <b>put it back / called it off</b>.', 'There\'s no meeting this week. They\'ve <b>called it off / brought it forward</b>.', 'Can we <b>push back / bring forward</b> the call by an hour? I\'m stuck in traffic.', 'Marina is very busy, but she can <b>fit you in / put you through</b> at 4.']))}
{ex(4, 'Complete the phone call with words from the table.', 'i', 5, hs='u5a4', body=f'''<div style="font-size:12.6px;line-height:1.8;margin-top:2mm"><b>R</b> Nordhaven Shipping, good morning.<br><b>LEO</b> Hi, could you put me {B()} (1) to Tom Clarke, please?<br><b>R</b> Of course. Hold {B()} (2), please. … I'm sorry, he's in a meeting. Can he call you {B()} (3)?<br><b>LEO</b> Yes, please. I'm free until 12. After that, I'm afraid I can't {B()} (4) him in.<br><b>R</b> Sorry, you're breaking {B()} (5). Did you say 12?<br><b>LEO</b> Yes, 12 o'clock. Thanks!</div>''')}
{ex(5, 'Do you like to plan meetings and calls weeks ahead, or at the last minute? Has anyone ever called off a meeting with you at the last minute? Tell your partner.', 'p', 5)}'''
    body = f'''<div class="kick">Vocabulary</div><h1>Calls and scheduling</h1>
<div class="cols"><div class="col" style="flex:0 0 48%">{left}</div><div class="col">{right}</div></div>'''
    return P(54, 'calls and scheduling', body)

def p55():
    left = f'''{ex(6, 'Read the sentences from Leo\'s calls. Then answer the questions.', 'ip', 6, hs='u5a6', body='<div class="doc" style="margin-top:2.4mm"><div class="db" style="line-height:1.7;font-size:12.4px">a I\'m <b>flying</b> to Busan on Friday at 23.40.<br>b We\'re <b>meeting</b> the candidates on Monday.<br>c I\'m <b>going to ask</b> Marina for more budget.<br>d The battery is at 2% – it\'s <b>going to die</b>!<br>e Hang on, I\'<b>ll call</b> you back in five minutes.<br>f I think the launch <b>will be</b> a big success.</div></div>' + ol(['Which sentences are about arrangements with a fixed time, often with other people?', 'Which sentence is a plan that Leo decided before?', 'Which sentence is a decision at the moment of speaking?', 'Which two sentences are predictions? Which one is based on what Leo can see now?']))}
{ex(7, 'Choose the correct form.', 'i', 5, hs='u5a7', body=ol(['A The line is terrible. B OK, <b>I\'ll call / I\'m calling</b> you on your mobile.', '<b>I\'m meeting / I\'ll meet</b> Tom at the port at ten tomorrow. It\'s all arranged.', 'Look at the queue! We <b>\'re going to / will</b> miss the train.', 'A I can\'t find the link. B Don\'t worry, <b>I\'ll send / I\'m sending</b> it again.', 'We\'ve decided: we <b>\'re going to / will</b> hire two assistants next year.', '<b>Are you doing / Will you do</b> anything on Friday evening?', 'I\'m sure Hana <b>will like / is liking</b> the candidates.']) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>')}
'''
    right = f'''{box('gr', 'Check the rules', '<p><b>Present Continuous</b> – arrangements: plans with a time, a place or other people.<br><i>I\'<b>m meeting</b> Tom at ten.</i></p><p><b>going to</b> – plans and intentions: you decided before.<br><i>I\'<b>m going to</b> ask for more budget.</i><br>– predictions from what you see now: <i>It\'s <b>going to</b> rain.</i></p><p><b>will</b> – decisions at the moment of speaking, offers and promises.<br><i>I\'<b>ll</b> send it now. I\'<b>ll</b> call you back.</i><br>– predictions and opinions: <i>I think it <b>will</b> work.</i></p><hr><p class="sm">Offers with <b>Shall I</b> …? <i>Shall I send you the link?</i><br>Often with will: <i>I think / I\'m sure / probably / maybe</i></p>')}
{box('tip', 'Common errors at B2', '<div class="errs"><span class="x">I call you back later.</span><span class="ok">I\'ll call you back later.</span><span class="x">I will meet Tom tomorrow at 10. (arranged)</span><span class="ok">I\'m meeting Tom tomorrow at 10.</span><span class="x">Are you going come?</span><span class="ok">Are you going to come?</span><span class="x">Will you to join the call?</span><span class="ok">Will you join the call?</span></div>')}
{box('tip', 'Tip', '<p>When you speak, the short forms sound more natural: <i>I\'ll, we\'re, she\'s going to</i>. In a formal email, you can write <i>I will</i>.</p>')}
{ex(8, 'Find a time for a 30-minute call next week. Use your real diary.', 'p', 5, body='<div class="model">What are you doing on Tuesday afternoon? – I\'m meeting a client at two, but I\'ll be free after four.</div>')}'''
    body = f'''<div class="kick">Language focus · Grammar</div><h1>What are you doing on Friday?</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(55, 'arranging and changing appointments', body)

def p56():
    text = '''<div class="text"><div class="tk">Text 5.1 · From the Nordhaven Shipping newsletter</div>
<h3>Nine time zones, one team</h3>
<p>Our customer team works from Rotterdam, Singapore and São Paulo. Here are five lessons we've learnt – some of them the hard way.</p>
<p><span class="pl">A</span><b>Share the pain.</b> If the same people always join calls at 7 a.m. or 10 p.m., they get tired – and quiet. We change the meeting time every month, so everyone has some early and some late calls.</p>
<p><span class="pl">B</span><b>Always write the time zone.</b> '3 p.m.' means nothing in a global team. Write '15.00 CET / 22.00 SGT' and send a calendar invitation, so it appears in everyone's own time.</p>
<p><span class="pl">C</span><b>Not everything needs a call.</b> Updates and simple questions work well in writing or in a short recorded video. Save live calls for discussions and decisions.</p>
<p><span class="pl">D</span><b>Agree on the camera.</b> Some people love video, others hate it. We keep cameras on for the first five minutes to say hello, then people can switch them off.</p>
<p><span class="pl">E</span><b>Check, then check again.</b> On a bad line, it's easy to hear 15 instead of 50. Repeat important numbers and dates, and send a short summary after every call.</p>
<p style="margin:0;color:#5d6b7e;font-size:11.4px">Emma Visser, Customer Team Lead</p></div>'''
    left = f'''{text}'''
    right = f'''{photo('u5-reading', 'Woman on a late-evening video call, world clocks on the wall', 'Photorealistic photo, Dutch woman in her late thirties with blond hair tied back, working late in a home office in the evening, on a video call on her laptop with colleagues, three wall clocks labelled with cities behind her, warm desk lamp, cosy and professional, 3:2', 'round', 'height:50mm;margin-bottom:4mm')}
{ex(9, 'Read the text. Which tip (A–E) helps in each situation?', 'i', 4, hs='u5a9', body=ol(['A colleague in Singapore is always tired in your 9 a.m. meetings.', 'You only want to tell the team that the report is ready.', 'A customer thinks the price is €15, not €50.', 'Half the team arrives one hour late for a call.', 'A new colleague feels shy on camera.'], 'li tight'))}
{ex(10, 'True or false? Correct the false sentences.', 'i', 4, hs='u5a10', body=ol(['The team has offices in three countries.', 'Nordhaven always has meetings at the same time.', 'Calls are best for discussions and decisions.', 'Cameras must be on for the whole meeting.'], 'li tight'))}
{ex(11, 'Find words in the text that mean …', 'i', 3, hs='u5a11', body=ol(['the difficult or unpleasant part (A)', 'filmed and saved to watch later (C)', 'turn off (D)', 'a phone connection (E)'], 'li tight'))}'''
    body = f'''<div class="kick">Reading</div><h1>Nine time zones, one team</h1>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}
{box('tip', 'Over to you', '<p>Which tip is the most useful for you? Do you work or study with people in other time zones? What problems do you have?</p>', style='margin-top:4mm')}</div><div class="col">{right}</div></div>'''
    return P(56, 'working across time zones', body)

def p57():
    ul = table(['', 'Useful expressions'], [
        ['Answering', 'Verdeo Snacks, Leo speaking. · Good morning, how can I help you?'],
        ['Asking for someone', 'Could I speak to …, please? · Could you put me through to …?'],
        ['Taking a message', 'I\'m afraid she\'s not available. · Can I take a message? · Can I tell her who\'s calling?'],
        ['Leaving a message', 'Could you ask him to call me back? · My number is … · It\'s about …'],
        ['Technical problems', 'Sorry, you\'re breaking up. · I think you\'re on mute. · Your screen has frozen.'],
        ['Checking and clarifying', 'Sorry, did you say 15 or 50? · Could you spell that, please? · So that\'s …, right?'],
        ['Ending the call', 'Thanks for calling. · I\'ll get back to you by … · Speak soon.']], 't keycol', ['27%', '73%'])
    pad = f'''<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Message for Leo</b> · Verdeo reception</div><div class="db" style="line-height:2">
Caller: Emma {B()} (1)<br>Company: Nordhaven Shipping<br>Phone: +31 10 555 {B()} (2)<br>The ship leaves on {B()} (3) October<br>Containers at the port by: {B()} (4)<br>Call back before: {B()} (5) São Paulo time</div></div>'''
    left = f'''{ex(12, 'Emma Visser calls Verdeo, but Leo isn\'t there. Listen and complete the message.', 'i', 5, audio='5.2', hs='u5a12', body=pad)}
{box('str', 'Strategy · Asking for clarification', '<p>Never pretend you understood! On the phone it\'s normal to check. Repeat the important information: <i>So that\'s the 14th, right?</i> Ask for spelling: <i>Is that V for Victor?</i> And ask people to slow down: <i>Could you say that again a bit more slowly?</i></p>')}'''
    right = f'''{ex(13, 'Numbers, dates and spelling. Listen and circle what you hear.', 'i', 4, audio='5.3', hs='u5L13', body=ol(['13 / 30', '15 / 50', 'the 3rd / the 23rd', 'VISSER / BISSER', '0162 / 0612', 'G / J'], 'li tight'))}
{ex(14, 'Write the letters in the correct group. Then listen and check.', 'i', 4, audio='5.3', hs='u5a14', body='<div class="wbox" style="letter-spacing:.14em">A B C E F G I J K M O Q R S T U W X Y</div>' + table(['/eɪ/', '/iː/', '/e/', '/aɪ/', '/əʊ/', '/uː/', '/ɑː/'], [['H', 'D, P, V', 'L, N, Z', '', '', '', ''], ['', '', '', '', '', '', '']], 't', None).replace('<th>', '<th style="text-transform:none;letter-spacing:0;text-align:center;padding:1.8mm .6mm;font:600 12px Inter;white-space:nowrap">').replace('<td>', '<td style="text-align:center;height:6mm;padding:1.4mm .6mm;font-size:11.4px">'))}
{ex(15, 'Role-play. Student A calls; Student B answers and takes a message. Then swap.', 'p', 6, body='<div class="cards"><div class="card"><b>A</b> You want to speak to Ms Okafor about an invoice. Give your name (spell it!), number and a time to call back.</div><div class="card"><b>B</b> Ms Okafor is in a meeting. Take a message and check all the details.</div></div>')}'''
    body = f'''<div class="kick">Functional language · Pronunciation</div><h1>Sorry, could you repeat that?</h1>
{box('ul', 'Useful language · On the phone', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(57, 'checking and clarifying', body)

def p58():
    mail = '''<div class="doc"><div class="dh"><b>To</b> Hana Kim<br><b>Subject</b> Can we move Thursday's interviews?</div><div class="db">
<p><span class="hl6">Hi Hana,</span></p>
<p><span class="hl1">I'm really sorry, but I'm afraid I can't do the interviews on Thursday. Marina has moved the launch meeting to Thursday evening, and it's going to finish very late.</span></p>
<p><span class="hl2">Would Friday work for you instead? I could do 8.00–10.00 São Paulo time (20.00–22.00 in Seoul). Alternatively, we could meet the candidates in person in Busan on Monday the 14th.</span></p>
<p><span class="hl3">Could you let me know which option is better for you? I'll send a new invitation as soon as you confirm.</span></p>
<p style="margin:0"><span class="hl4">Sorry again, and thanks for being so flexible!<br>Best, Leo</span></p></div></div>'''
    left = f'''{mail}
{ex(16, 'Match each colour in the email to its content.', 'i', 3, hs='u5a16', body='<div style="display:grid;grid-template-columns:1fr 1fr;gap:.6mm 5mm;margin-top:2mm;font-size:12.8px"><div>a suggesting new times</div><div>c apologising and giving a reason</div><div>b thanks and closing</div><div>d asking for confirmation</div></div>')}
{ex(17, 'How does Leo make the time clear for Hana? Find two future forms in the email. Why does he use them?', 'p', 4)}'''
    right = f'''{box('ul', 'Useful phrases', '<p><b>Apologising</b> I\'m really sorry, but … · I\'m afraid I can\'t make …<br><b>Reason</b> Something urgent has come up. · I\'m going to be travelling.<br><b>New time</b> Would … work for you instead? · How about …? · I could do …<br><b>Confirming</b> Could you let me know …? · Please confirm …<br><b>Closing</b> Thanks for being so flexible. · Sorry for any inconvenience.</p>')}
{box('str', 'Strategy · Always add the time zone', '<p>Write times in both zones: <i>8.00 São Paulo / 20.00 Seoul</i>. Offer two options so the other person can choose quickly – and send a new calendar invitation when they confirm.</p>')}
{ex(18, 'Choose a situation. Write an email (70–100 words) to move the call. Use the four parts of the model.', 'i', 12, body='<div class="wbox" style="font-size:12px;line-height:1.6"><b>A</b> You have a call with a client in London on Thursday at 10.00 (their time), but you have to fly that day.<br><b>B</b> You have a team call with a colleague in Mexico City tomorrow, but you\'re ill.</div><div class="lines"><div></div><div></div><div></div><div></div><div></div></div>')}'''
    body = f'''<div class="kick">Writing</div><h1>Can we move our call?</h1><div class="intro">Plans change. A clear, polite email helps you move a meeting without problems – and keeps a good relationship.</div>
<div class="cols"><div class="col" style="flex:0 0 53.5%">{left}</div><div class="col">{right}</div></div>'''
    return P(58, 'changing appointments', body)

def p59():
    notes = f'''<div class="doc" style="margin-top:2.4mm"><div class="dh"><b>Hana's notes</b></div><div class="db" style="line-height:2">New day: {B()} (1) the 14th<br>Place: {B()} (2), at the trade fair<br>Time: {B()} (3) a.m.<br>Candidates: Ji-woo {B()} (4) and Min-jun Lee<br>Leo's hotel: Haeundae {B()} (5) Hotel</div></div>'''
    left = f'''{ex(19, 'Look at the photo. What problem is Leo having? What do you think he needs to ask Hana?', 'p', 3)}
{ex(20, 'Listen to the episode. Tick (✓) the problems they have.', 'i', 4, audio='5.4', hs='u5a20', body='<div style="font-size:12.8px;line-height:1.75;margin-top:1.6mm">☐ Leo\'s screen freezes.<br>☐ Hana can\'t hear Leo – he\'s breaking up.<br>☐ There\'s a lot of background noise.<br>☐ Leo\'s battery is going to die.<br>☐ Tom joins the call by mistake.</div>')}
{ex(21, 'Listen again and complete Hana\'s notes.', 'i', 5, audio='5.4', hs='u5a21', body=notes)}'''
    right = f'''{ex(22, 'Complete what they say. Then check in the audioscript on page 160.', 'i', 4, hs='u5a22', body=ol([f'Leo? You\'re {B()} up. Can you hear me?', f'I\'m afraid I can\'t {B()} Thursday.', f'Would Monday {B()} for you instead?', f'Sorry, did you {B()} nine or ten?', f'Could you {B()} that, please?', f'I\'ll {B()} you the details by email.']))}
{ex(23, 'Discuss. Are job interviews better on video or in person? Why?', 'g', 5)}
{box('tip', 'Next in Connected', '<p>Episode 6: <i>Lost in Busan</i> – Leo arrives in Korea for the trade fair. What could possibly go wrong?</p><p class="sm">The audioscript is on page 160.</p>')}'''
    body = f'''<span class="conn"><span class="ci">{ICONS["link"]}</span>CONNECTED · Episode 5</span>
<h1 style="margin-top:3mm">Can we move the call?</h1>
<div class="intro">October. Leo is flying to Busan on Friday for a food trade fair. Before he goes, he needs to talk to Hana about the interviews for his new marketing assistant – but the connection isn't on his side.</div>
{photo('u5-connected', 'Leo on a laptop video call, frustrated; Hana on screen', 'Photorealistic photo, Brazilian man in his early thirties with short dark hair and a teal shirt sitting at a desk with a packed suitcase next to him, leaning towards his laptop with a frustrated smile, the laptop screen shows a Korean woman in her thirties in a Seoul office with a frozen, pixelated image, evening light, 16:9', 'round', 'height:64mm;margin-bottom:4.4mm', pos='center 25%')}
<div class="cols"><div class="col">{left}</div><div class="col">{right}</div></div>'''
    return P(59, 'Connected · Episode 5', body)

def p60():
    cards = '''<div class="cards" style="margin-top:2.4mm;font-size:11px;white-space:nowrap">
<div class="card" style="font-size:11.2px;padding:2.4mm 2.4mm"><b style="color:#1ea898">A · Leo</b><br><span class="meta" style="margin:0">São Paulo · UTC−3</span><br>Mon 7.00–10.00<br>Tue 7.00–8.30<br>Thu 14.00–16.00</div>
<div class="card" style="font-size:11.2px;padding:2.4mm 2.4mm"><b style="color:#2a6fd6">B · Tom</b><br><span class="meta" style="margin:0">Rotterdam · UTC+2</span><br>Mon 9.00–11.00<br>Tue 11.30–14.00<br>Thu 13.00–15.00</div>
<div class="card" style="font-size:11.2px;padding:2.4mm 2.4mm"><b style="color:#7a5bd0">C · Hana</b><br><span class="meta" style="margin:0">Seoul · UTC+9</span><br>Mon 21.00–23.00<br>Tue 18.30–20.30<br>Thu 22.00–24.00</div></div>'''
    left = f'''{ex(24, 'Work in groups of three. Choose a role. Look only at your own free times (in your local time).', 'g', 3, body=cards)}
{ex(25, 'Call your colleagues and find a slot for a 45-minute call next week. Ask, suggest and check the times.', 'g', 10, body='<div class="model">Are you free on Monday morning, my time? – I\'m afraid I\'m meeting a client then. How about …?</div>')}
{ex(26, 'Problem! Your teacher gives one person a problem card. Call the others and move the call.', 'g', 5)}'''
    right = f'''{ex(27, 'Write a short confirmation for the team chat with the time in all three cities. Then give feedback.', 'g', 7, body='<table class="t mt"><colgroup><col style="width:52%"><col><col><col></colgroup><tr><th>Criteria</th><th style="text-align:center">★</th><th style="text-align:center">★★</th><th style="text-align:center">★★★</th></tr><tr><td>Clear phone language: answering, asking, ending</td><td></td><td></td><td></td></tr><tr><td>Checked and clarified times and numbers</td><td></td><td></td><td></td></tr><tr><td>Future forms used correctly</td><td></td><td></td><td></td></tr><tr><td>Polite when moving the call</td><td></td><td></td><td></td></tr><tr><td>Correct time in all three cities</td><td></td><td></td><td></td></tr></table>')}
{box('tip', 'Useful tip', '<p>Work in one time zone first (for example UTC), then change it to each city. Write it down and read it back: <i>So that\'s Tuesday, 7 a.m. for me and 12 noon for you, right?</i></p>')}'''
    body = f'''<div class="kick amber">Real-world task</div><h1>One call, three time zones</h1>
{photo('u5-task', 'Three colleagues in three cities on one video call', 'Photorealistic wide banner photo, split composition of three people in three different cities each on a video call with a laptop: a Brazilian man in a bright morning office, a Dutch man at midday in an office by a canal, a Korean woman in the evening with city lights behind her, 5:1 panoramic', 'round', 'height:34mm')}
<div class="scen"><b>Scenario</b> Your project team works in São Paulo, Rotterdam and Seoul. <b>Your mission:</b> find a time for a 45-minute video call next week, deal with a last-minute change and confirm the call in writing.</div>
<div class="steps"><div>1. Your diary<small>3 min</small></div><div>2. Call<small>10 min</small></div><div>3. Problem!<small>5 min</small></div><div>4. Confirm<small>7 min</small></div></div>
<div class="cols"><div class="col" style="flex:0 0 57%">{left}</div><div class="col">{right}</div></div>'''
    return P(60, 'real-world task', body)

def p61():
    nut = '''<div class="nut"><h4>Calls and scheduling</h4><p>set up a call · bring forward · put back · call off · fit someone in · a slot · get through · put someone through · hold on</p>
<h4>On the phone</h4><p>Could I speak to …? · Can I take a message? · Could you ask him to call me back? · Thanks for calling.</p>
<h4>Technical problems</h4><p>You're breaking up. · I think you're on mute. · Your screen has frozen.</p>
<h4>Checking and clarifying</h4><p>Sorry, did you say 15 or 50? · Could you spell that, please? · So that's …, right?</p>
<h4>Changing appointments</h4><p>I'm afraid I can't make … · Would … work for you instead? · Could you let me know …?</p></div>'''
    gr = box('gr', 'Future forms', table([], [['arrangement', 'I\'<b>m flying</b> to Busan on Friday.'], ['plan', 'I\'<b>m going to</b> ask for more budget.'], ['evidence', 'It\'s <b>going to</b> die – 2% battery!'], ['decision now', 'I\'<b>ll</b> call you back.'], ['prediction', 'I think it <b>will</b> be a success.']], 't keycol', ['33%', '67%']) + '<p class="sm" style="margin-top:2mm">offers: <i>I\'ll …</i> / <i>Shall I …?</i> · promises: <i>I\'ll …</i></p>')
    app = box('app', 'In the app', '<p>Interactive exercises for this unit: scheduling verbs, future forms, numbers and spelling, and Episode 5.</p>')
    cans = ['arrange, move and cancel calls and meetings.', 'deal with technical problems on a call.', 'check and clarify numbers, dates and spelling.', 'take and leave a phone message.', 'use future forms for plans, arrangements and decisions.', 'write a polite email to move an appointment.']
    rows = ''.join(f'<tr><td>{c}</td><td class="o"><span></span></td><td class="o"><span></span></td><td class="o"><span></span></td></tr>' for c in cans)
    body = f'''<div class="kick">In a nutshell</div><h1>Useful language and grammar</h1>
<div class="cols"><div class="col">{nut}</div><div class="col">{gr}{app}</div></div>
<div class="kick" style="color:#2a6fd6;margin:1mm 0 2mm">How well can you do these things now?</div>
<table class="t cando" data-ex="u5can"><tr><th>I can …</th><th style="text-align:center">Not yet</th><th style="text-align:center">With help</th><th style="text-align:center;width:24mm">Confidently</th></tr>{rows}</table>
<div class="refl"><div>The most useful thing I learnt:<div class="lines"><div></div><div></div></div></div><div>Where I will use it this month:<div class="lines"><div></div><div></div></div></div></div>'''
    return P(61, 'in a nutshell', body)

PAGES = [(52, p52, 'Opener'), (53, p53, 'Opener'), (54, p54, 'Vocabulary'), (55, p55, 'Grammar'), (56, p56, 'Reading'),
         (57, p57, 'Functional language & pronunciation'), (58, p58, 'Writing'), (59, p59, 'Connected · Ep. 5'), (60, p60, 'Real-world task'), (61, p61, 'In a nutshell')]
