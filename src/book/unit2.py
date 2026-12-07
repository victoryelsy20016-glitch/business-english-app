"""Unit 2 · Workplace Communication (pp. 18–27), rebuilt in HTML so the pages stay sharp at any zoom.
Photos: src/book/img/u2-*.jpg (cut from the original pages with crops13.py)."""
from ukit import *

UN = Unit(2, 'Workplace Communication', 18)
SH = 'box-shadow:0 2mm 6mm rgba(0,0,0,.28)'
IC = {'mail': '<rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/>',
      'chat': '<rect x="3" y="4" width="18" height="13" rx="2.5"/><path d="M8 21l3-4"/>',
      'phone': '<rect x="6" y="2" width="12" height="20" rx="2.5"/><path d="M11 18h2"/>'}

def icon(k, size='6mm'):
    return (f'<span style="flex:0 0 {size};height:{size};border-radius:1.4mm;background:#13223a;display:inline-flex;align-items:center;justify-content:center">'
            f'<svg viewBox="0 0 24 24" style="width:64%;height:64%" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">{IC[k]}</svg></span>')

def p18():
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="optags">choosing the right channel <b>|</b> making polite requests <b>|</b> asking for information <b>|</b> writing a clear email <b>|</b> leaving and answering voicemails</div>
<div class="opbig">2</div>
<div class="opk">UNIT 2 · WORKPLACE COMMUNICATION</div>
<div class="opt">Can you send<br>me that?</div>
<div class="frame" style="left:15mm;top:62mm;width:84mm;height:104mm">{photo('u2-office', 'An open-plan office seen from above', '')}</div>
<div class="tag" style="left:110.5mm;top:40mm;z-index:3">A</div>
<div class="wcard" style="left:112mm;top:42mm;width:80mm;padding:0;overflow:hidden">
 <div style="background:#eef1f5;padding:1.8mm 3.4mm;font-size:10.6px;color:#5d6b7e;line-height:1.5"><b style="color:#16202e">From:</b> Leo Martins &nbsp; <b style="color:#16202e">To:</b> Hana Kim<br><b style="color:#16202e">Subject:</b> Recruiting in Seoul – quick question</div>
 <div style="padding:2.6mm 3.4mm;font-size:11.8px;line-height:1.55">Hi Hana,<br>Great to meet you at the summit! Could you tell me how long it usually takes to hire a marketing assistant in Seoul?<br>Thanks,<br>Leo</div></div>
<div class="tag" style="left:115.4mm;top:101.6mm;z-index:3">B</div>
<div class="wcard" style="left:117mm;top:104mm;width:75mm;padding:2.6mm 3.2mm;font-size:11.6px">
 <div style="font:700 11px Montserrat;color:#1ea898;margin-bottom:1.6mm"># launch-asia · Verdeo Snacks</div>
 <div><b>Ana</b> <span style="color:#7b8796;font-size:10px">09:14</span><br>Has anyone got the new price list?</div>
 <div style="background:#eef3fb;border-radius:1.4mm;padding:1.2mm 2.4mm;margin:1.4mm 0 1.4mm 4mm"><b>Leo</b> <span style="color:#7b8796;font-size:10px">09:16</span><br>I'll share it after lunch.</div>
 <div><b>Ana</b> <span style="color:#7b8796;font-size:10px">09:17</span><br>Thanks! Could you also add the Korean version?</div></div>
<div class="lower">
{ex(1, 'Look at messages A–D on pages 18 and 19. Which are formal? Which are informal? How do you know?', 'p', 4, sub='a')}
{ex(1, 'What does each message ask for? Match.', 'i', 3, sub='b', hs='u2a1b', body=opts(['1. information about recruitment', '3. a call back', '2. a document', '4. a reminder about a meeting'])
    + f'<div style="font-size:12.8px;margin-top:2.4mm">A {B("s")} &nbsp; B {B("s")} &nbsp; C {B("s")} &nbsp; D {B("s")}</div>')}
{ex(1, 'Which channel would you use to … ask a quick question? · send a contract? · say sorry to a client?', 'p', 3, sub='c')}
</div>'''
    return UN.P(18, '', body, dark=True)

def p19():
    wave = ''.join(f'<span style="display:inline-block;width:.55mm;height:{h}mm;background:#1ea898;margin-right:.45mm;vertical-align:middle;border-radius:.3mm"></span>'
                   for h in [2, 3.5, 2.5, 4, 3, 4.5, 2, 3, 4, 2.5, 3.5, 4.5, 3, 2, 4, 3, 2.5, 4, 3.5, 2, 3, 4.5, 2.5, 3, 4, 2, 3.5, 3, 4, 2.5, 2, 3.5, 4, 3, 2.5, 4.5, 3, 2, 3.5, 2.5, 4, 3, 2, 3.5, 2.5, 3])
    body = f'''<div class="dark"></div><div class="cbar"></div>
<div class="frame" style="left:15.7mm;top:26mm;width:95.5mm;height:81.5mm">{photo('u2-team', 'Two colleagues laughing at a laptop', '')}</div>
<div class="frame" style="left:120mm;top:40mm;width:70mm;height:71.5mm">{photo('u2-phone', 'A hand holding a phone with a voicemail notification', '')}</div>
<div class="tag" style="left:13.6mm;top:113.6mm;z-index:3">C</div>
<div class="wcard" style="left:15.4mm;top:115.7mm;width:85.6mm;height:21mm;padding:2.6mm 3.4mm;display:flex;gap:3mm;align-items:center">
 <div style="flex:0 0 11mm;height:11mm;border-radius:50%;background:#e8a038;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" style="width:5mm;height:5mm"><path d="M8 5v14l11-7z" fill="#13223a"/></svg></div>
 <div style="min-width:0"><div style="font:700 12.4px Montserrat">New voicemail · Tom Clarke</div><div style="font-size:10.4px;color:#7b8796">Nordhaven Shipping · 0:42 · Tuesday 10:42</div><div style="white-space:nowrap;overflow:hidden;margin-top:.8mm">{wave}</div></div></div>
<div class="tag" style="left:126mm;top:116.4mm;z-index:3">D</div>
<div class="sticky" style="left:127mm;top:119mm;width:62mm;font-size:14px;transform:rotate(2deg)">Video call with Hana<br><b>Fri</b> 8 a.m. São Paulo<br>= 8 p.m. Seoul!<br>→ send job description first</div>
<div class="lower">
{lex(ex(2, "Listen to Tom's voicemail (C). Complete the notes.", 'i', 5, sub='a', audio='2.1', body=table(['Message for Leo', ''], [
    ['Caller', 'Tom Clarke, Nordhaven Shipping'], ['About', ''], ['Tom needs to know', ''], ['Deadline', ''], ['Phone number', '+31 10 555 0147']], 't mt', ['36%', '64%'])), 'u2L2a')}
{ex(2, 'How do you communicate at work or at university? Put the channels in order (1 = most often). Compare with a partner.', 'ip', 4, sub='b',
    body='<div style="font-size:12.8px;margin-top:2.4mm">' + ' &nbsp; &nbsp; '.join(f'{B("s")} {c}' for c in ['email', 'chat', 'phone', 'video call', 'face to face']) + '</div>')}
</div>'''
    return UN.P(19, '', body, dark=True)

def p20():
    rows = [('send a reminder', "I'll send everyone a reminder the day before."), ('reply to all', "Please don't reply to all – just to me."), ('attach a file', "I've attached the price list as a PDF."),
            ('copy someone in (cc)', 'Could you copy Emma in on the email?'), ('forward a message', "I'll forward you Tom's message."), ('set a deadline', "Let's set a deadline of 15 May."),
            ('get back to someone', 'Can I get back to you on that tomorrow?'), ('keep someone in the loop', 'Please keep me in the loop about the launch.'), ('touch base', "Let's touch base again next Friday."),
            ('schedule a call', 'Could we schedule a call for Monday?'), ('flag an issue', "I'd like to flag an issue with the delivery date."), ('chase someone up (informal)', 'I need to chase up the designer – no logo yet!')]
    tr = ''.join(f'<tr><td class="k">{a}</td><td>{b}</td></tr>' for a, b in rows)
    left = [ex(3, 'Complete the messages with the correct form of expressions from the table.', 'i', 5, hs='u2a3', body=ol([
                f"Hi Ana, I've {B()} the new price list. Let me know if anything is missing.", f"Sorry for the delay – I'll {B()} to you by Thursday.",
                f"Could you {B()} me in the loop? I'd like to know how the launch is going.", f"Emma hasn't sent the quote yet. I'll {B()} her {B('s')} this afternoon.",
                f"The meeting is on Monday. I'll {B()} on Sunday evening so nobody forgets."])),
            box('str', 'Strategy · Neutral or informal?', '<p>Some expressions are fine with colleagues but too informal for clients. <i>Chase someone up</i> (informal) → <i>follow up with someone</i> (neutral). Mark informal expressions in your notebook with (inf).</p>')]
    right = [ex(4, 'Which expressions are about … <b>a</b> emails? <b>b</b> meetings and calls? <b>c</b> both? Make three lists.', 'p', 4),
             ex(5, 'Ask and answer with a partner.', 'p', 5, body=ol(['How many emails and chat messages do you get on a normal day?', 'Do you often reply to all? When is it a good idea?',
                                                                  'Who do you copy in on your emails? Why?', 'Do you prefer to call or write when there is a problem?'])),
             box('cul', 'Business culture · Response times', '<p>In some companies, people expect an answer to an email within a few hours; in others, two days is normal. What is a polite response time in your workplace – for emails, for chat messages and for voicemails?</p>')]
    body = f'''<style>table.t.vt td{{padding:.95mm 2mm}}table.t.vt th{{padding:1.5mm 2mm}}</style>
<div class="kick">Vocabulary</div><h1>Emails, chats and calls</h1>
<div class="intro">Twelve expressions you will use every day to communicate with colleagues, clients and partners.</div>
<table class="t vt" style="margin-bottom:4mm"><colgroup><col style="width:36%"><col></colgroup><tr><th>Expression</th><th>Example</th></tr>{tr}</table>
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(20, 'choosing the right words', body)

def p21():
    left = [ex(6, 'Compare the direct and the polite versions. Then answer the questions with a partner.', 'ip', 6, hs='u2a6', body=table(['Direct', 'More polite'], [
                ['What time is the meeting?', 'Could you tell me what time the meeting <b>is</b>?'], ['Is the report ready?', 'Do you know <b>if</b> the report <b>is</b> ready?'],
                ['Where does Emma work?', 'Do you know where Emma <b>works</b>?'], ['Send me the file.', '<b>Could you</b> send me the file?'],
                ['Wait a moment.', '<b>Would you mind</b> wait<b>ing</b> a moment?'], ['Help me with the slides.', '<b>I was wondering if you could</b> help me with the slides.']], 't mt vt', ['40%', '60%'])
                + ol(['What happens to the word order in the polite questions?', 'Where is <i>does</i> in the direct question? What happens to it in the polite version?', 'When do we use <i>if</i>?', 'Which form comes after <i>Would you mind …</i>?'], 'li tight')),
            ex(7, 'Make the questions and requests more polite. Use the words in brackets.', 'i', 6, hs='u2a7', body=ol([
                'Where is the meeting room? (Could you tell me …)', 'Has Tom sent the quote? (Do you know if …)', 'When does the delivery arrive? (Do you know …)',
                'Call me back. (Could you …)', 'Check the figures. (Would you mind …)', 'Can you help me? (I was wondering if …)'], 'li tight') + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
            ex(8, "Write three polite questions about your partner's workplace or university. Ask and answer.", 'p', 4, body='<div class="model">Could you tell me how many people work in your team?</div>')]
    right = [box('gr', 'Check the rules', '<p><b>Indirect questions</b><br>After <i>Could you tell me … / Do you know …</i>, use statement word order (subject + verb). No <i>do / does / did</i>.<br><i>Could you tell me where the office <b>is</b>?<br>Do you know when the train <b>leaves</b>?</i></p>'
                 '<p>For yes/no questions, use <b>if</b> or <b>whether</b>.<br><i>Do you know <b>if</b> Hana is free?</i></p><hr>'
                 '<p><b>Polite requests</b> – from less to more polite:<br>Can you …? → Could you …? → Would you mind + <b>-ing</b>? → I was wondering if you could …</p>'),
             box('tip', "Answering 'Would you mind …?'", "<p><i>Would you mind sending me the file?</i><br>✓ <b>No, not at all. / Of course not.</b> = Yes, I'll do it!<br>✗ <i>Yes, I mind.</i> = No (very direct)</p>"),
             box('tip', 'Common errors at B2', '<div class="errs"><span class="x">Could you tell me where is the office?</span><span class="ok">… where the office is?</span>'
                 '<span class="x">Do you know when does it start?</span><span class="ok">… when it starts?</span><span class="x">Would you mind to send it?</span><span class="ok">… mind sending it?</span>'
                 '<span class="x">Do you know is she free?</span><span class="ok">… if she is free?</span></div>')]
    return '<style>table.t.vt td{padding:1.2mm 2mm}</style>' + UN.two(21, 'asking for information', 'Language focus · Grammar', 'Asking politely', left, right)

def p22():
    text = UN.reading_text('Text 2.1 · From a business blog', 'Email, chat or call? Choosing the right channel', [
        'The average office worker sends and receives more than a hundred messages a day. Yet many communication problems at work have nothing to do with grammar or vocabulary. They happen because the message travels through the wrong channel.',
        '<b>Email</b> is still the best choice for anything that needs a record: decisions, prices, deadlines and agreements. It is also polite to people in different time zones, who can answer when their working day starts. But email is slow for solving problems. If a thread has more than five replies and nobody agrees, it is time to talk.',
        "<b>Chat tools</b> are perfect for quick questions and short updates: 'Is the meeting still at three?' They create a friendly team atmosphere. However, important information gets lost in long chat histories, and people often feel they must reply immediately – even at 9 p.m.",
        '<b>Phone and video calls</b> are best for sensitive topics, complex questions and anything that might cause a misunderstanding. Tone of voice carries information that text cannot. A two-minute call can save twenty emails. Just remember to follow up with a short email that summarises what you agreed.',
        '<b>Face-to-face conversations</b> remain the most powerful channel for building trust, giving difficult feedback and celebrating success.',
        "So before you press 'send', ask yourself three questions: How urgent is it? How complex is it? Do I need a written record? The answers will usually tell you which channel to choose."], letters=False)
    left = [text.replace('<div class="text">', '<div class="text" style="font-size:12.2px;line-height:1.56;margin-bottom:4mm">'),
            ex(9, 'Read the text quickly. Which sentence is the best summary?', 'i', 2, hs='u2a9', body='<ol class="li tight" style="list-style:lower-alpha">' + ''.join(f'<li>{s}</li>' for s in [
                'Email is always better than chat.', 'Each channel is good for different kinds of messages.', 'People send too many messages at work.']) + '</ol>')]
    right = [photo('u2-reading', 'A woman at her desk with a laptop and a phone', '', 'round', 'height:39mm;margin-bottom:3.6mm'),
             ex(10, 'True or false? Correct the false sentences.', 'i', 5, hs='u2a10', body=ol(['Most communication problems are caused by grammar mistakes.', 'Email is good for people in other time zones.',
                 'Chat messages are easy to find later.', 'After a call, it is a good idea to send a summary.', 'The writer thinks difficult feedback should be given by email.'], 'li tight')),
             ex(11, 'Find words in the text that mean:', 'i', 3, hs='u2a11', body='<ol class="li tight" style="list-style:lower-alpha">' + ''.join(f'<li>{s}</li>' for s in [
                 'a series of emails on one topic (para. 2)', 'at once, without waiting (para. 3)', 'when people understand something wrongly (para. 4)', 'a written document you can check later (para. 6)']) + '</ol>'),
             box('cul', 'Business culture · Direct or indirect?', "<p>In some cultures, people say exactly what they mean: <i>'Send me the report by Friday.'</i> In others, requests are softer and the context matters more: <i>'I was wondering if the report might be ready by Friday?'</i> Both are polite – in their own culture. Which style is more common in your country? How could this cause problems in an international team?</p>")]
    return UN.two(22, 'choosing the right channel', 'Reading', 'The right channel', left, right)

def p23():
    ul = table(['', 'Neutral', 'More formal'], [
        ['Making a request', 'Can you …? · Could you …?', 'Would you mind + -ing …? · I was wondering if you could …'], ['Saying yes', 'Sure. · No problem. · Of course.', "Not at all. · I'd be happy to."],
        ['Saying no politely', "Sorry, I can't today.", "I'm afraid I won't be able to … · Unfortunately, …"], ['Asking for time', 'Can I get back to you on that?', 'Would it be possible to send it on Monday?'],
        ['Following up', 'Just checking: did you get my email?', "I'm writing to follow up on …"]], 't keycol vt', ['24%', '34%', '42%'])
    dl = dialogue([('L', 'Verdeo Snacks, Leo Martins speaking.'), ('E', 'Hello, Mr Martins. This is Emma Visser from Nordhaven Shipping. Tom Clarke gave me your number.'),
                   ('L', 'Oh, hello. Please, call me Leo.'), ('E', f"Thank you, Leo. (1) {B('l')} help me. We're preparing a quote for your shipment to Busan."),
                   ('L', 'Of course. What do you need to know?'), ('E', f'(2) {B()} how many containers you need?'), ('L', 'Two for the first order.'),
                   ('E', f'Great. And (3) {B()} when the goods will be ready?'), ('L', f"(4) {B()} I'm not sure yet. Can I get back to you on that?"),
                   ('E', f'(5) {B()}. Would you mind sending me an email when you know?'), ('L', f"(6) {B()}. I'll do it by Friday.")], '12.4px')
    left = [ex(12, 'Emma Visser from Nordhaven Shipping calls Leo. Complete the call with expressions from the box. Then listen and check.', 'ip', 6, audio='2.2', hs='u2a12',
               body=dl + "<div class=\"wbox\">I'm afraid · Not at all · I was wondering if you could · No problem · Could you tell me · do you know</div>")]
    right = [lex(ex(13, 'Polite intonation. Listen to each request twice. Which version sounds friendly – <b>a</b> or <b>b</b>?', 'i', 4, audio='2.3', body=ol([
                 'Could you send me the file? <span style="white-space:nowrap">&nbsp; a / b</span>', 'Would you mind waiting a moment? <span style="white-space:nowrap">&nbsp; a / b</span>', 'Sorry, could you repeat that? <span style="white-space:nowrap">&nbsp; a / b</span>', 'Thanks so much! <span style="white-space:nowrap">&nbsp; a / b</span>'], 'li tight')
                 + '<p style="font-size:11.2px;color:#5d6b7e">A friendly voice goes up and down more. A flat voice can sound bored or even rude – even when the words are polite.</p>'), 'u2L13'),
             lex(ex(14, 'Listen again and repeat the friendly versions.', 'p', 3, audio='2.3'), 'u2L13'),
             ex(15, 'Role-play. Student A makes a request; Student B says yes, says no politely or asks for more time. Then swap.', 'p', 6,
                body='<div class="cards"><div class="card"><b>A</b> You need: the sales figures by tomorrow · a lift to the airport · a colleague to join a call at 7 a.m.</div><div class="card"><b>B</b> You are very busy this week, but you want to help if you can. Be polite!</div></div>')]
    body = f'''<style>table.t.vt td{{padding:1mm 2mm;font-size:11.2px}}table.t.vt th{{padding:1.4mm 2mm}}</style>
<div class="kick">Functional language · Pronunciation</div><h1>Making and answering requests</h1>
{box('ul', 'Useful language', ul, style='padding-bottom:2mm')}
<div class="cols"><div class="col" style="flex:0 0 53.5%">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(23, 'making polite requests', body)

def p24():
    def tile(slot, label, extra=''):
        return (f'<div style="flex:1;position:relative;border-radius:2mm;overflow:hidden;height:40mm">{photo(slot, label, "", style="width:100%;height:100%")}'
                f'<div style="position:absolute;left:2mm;bottom:2mm;background:rgba(19,34,58,.82);color:#fff;font:700 10.4px Montserrat;padding:.8mm 2.2mm;border-radius:1mm">{label}</div>{extra}</div>')
    mute = ('<div style="position:absolute;right:2.4mm;top:2.4mm;width:7mm;height:7mm;border-radius:50%;background:#d9443a;display:flex;align-items:center;justify-content:center">'
            '<svg viewBox="0 0 24 24" style="width:4.2mm;height:4.2mm" fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round"><rect x="9" y="3" width="6" height="11" rx="3"/><path d="M5 11a7 7 0 0 0 14 0M12 18v3M3 3l18 18"/></svg></div>')
    join = '<div style="position:absolute;right:2mm;bottom:2mm;background:#e8a038;color:#13223a;font:700 10.4px Montserrat;padding:1mm 2.6mm;border-radius:3mm">Tom wants to join</div>'
    screen = (f'<div style="background:#13223a;border-radius:2.6mm;padding:2.6mm;display:flex;gap:2.6mm;margin-bottom:4.4mm">'
              f'{tile("u2-call-leo", "Leo · São Paulo · 8:02 a.m.", mute)}{tile("u2-call-hana", "Hana · Seoul · 8:02 p.m.", join)}</div>')
    left = [ex(16, 'Look at the screen. How do you think Leo feels? What will they talk about?', 'p', 3),
            ex(17, 'Listen to the episode. Choose the correct answer.', 'i', 4, audio='2.4', hs='u2a20', body=ol([
                'Leo thanks Hana for <b>a</b> staying late <b>b</b> sending the link <b>c</b> reading his email.', 'The recruitment process usually takes about <b>a</b> two weeks <b>b</b> six weeks <b>c</b> three months.',
                'Tom joins the call because he wants <b>a</b> a link <b>b</b> a job <b>c</b> the delivery dates.'], 'li tight')),
            lex(ex(18, "Listen again and complete Hana's notes.", 'i', 5, audio='2.4', body=table(["Hana's notes", ''], [['Job', 'marketing assistant'], ['Leo sends job description', ''], ['Office or home?', ''], ['Next call', '']], 't mt', ['48%', '52%'])), 'u2L21')]
    right = [ex(19, 'Who says it – Leo (L), Hana (H) or Tom (T)? Then check in the audioscript on page 157.', 'i', 3, hs='u2a22', body=ol([
                f'Could you tell me how long the process usually takes? {B("s")}', f'I was wondering if you could send me a short job description. {B("s")}', f'Can I get back to you on that? {B("s")}',
                f'Would you mind sending me the link? {B("s")}', f"Not at all. I'll put it in the chat now. {B('s')}", f"Let's touch base again next Friday. {B('s')}"], 'li tight')),
             ex(20, "Discuss. What are the 'rules' for video calls in your company or country? Camera on or off? Who speaks first? Is it OK to eat?", 'g', 5),
             box('tip', 'Next in Connected', "<p>Episode 3: <i>Welcome to Verdeo</i> – Hana visits Verdeo's office in São Paulo.</p>")]
    body = f'''<span class="conn"><span class="ci">{ICONS["link"]}</span>CONNECTED · Episode 2</span>
<h1 style="margin-top:3mm">You're on mute!</h1>
<div class="intro">Three weeks after the summit. Leo and Hana have their first video call – 8 a.m. in São Paulo, 8 p.m. in Seoul.</div>
{screen}
<div class="cols"><div class="col">{''.join(left)}</div><div class="col">{''.join(right)}</div></div>'''
    return UN.P(24, 'Connected · Episode 2', body)

def p25():
    m = mail('<b>From:</b> Leo Martins &nbsp; <b>To:</b> Hana Kim', [
        '<span class="hl1">Subject: Marketing assistant – candidate profiles by 15 May?</span>', '<span class="hl6">Dear Hana,</span>',
        '<span class="hl2">Thank you for your call yesterday. It was very helpful to hear how recruitment works in Seoul.</span>',
        '<span class="hl3">As we discussed, we would like to hire a marketing assistant for our Seoul office before the launch in September. Could you send me three or four candidate profiles by 15 May?</span>',
        '<span class="hl4">Ideally, candidates should speak Korean and English and have some experience in food or retail marketing. I would also be grateful if you could let me know your fees for this kind of search.</span>',
        '<span class="hl5">If you need any more information, please let me know.</span>', '<span class="hl6">Best regards,<br>Leo Martins<br>Marketing Manager · Verdeo Snacks · São Paulo</span>'])
    left = [m, '<div style="height:4mm"></div>',
            ex(21, "Match each colour in Leo's email to its purpose.", 'i', 4, hs='u2a16', body=opts(['a. the request and the deadline', 'd. context: why you are writing', 'b. details of the request', 'e. offer of help', 'c. a clear subject line', 'f. greeting and closing'])),
            ex(22, 'Rewrite this chat message as a polite email to a client.', 'ip', 5, body='<div class="wbox" style="font-size:12.4px;color:#16202e;background:#fff;border:1.2px solid #dde3ea">hey, need the signed contract asap. send by fri?? thx</div>')]
    right = [box('ul', 'Useful phrases', '<p><b>Context</b> Thank you for … · Following our call, … · As we discussed, …<br><b>Request</b> Could you …? · I would be grateful if you could … · Would it be possible to …?<br>'
                 '<b>Deadline</b> by Friday · before the end of the month · at your earliest convenience<br><b>Closing</b> If you need any more information, please let me know. · I look forward to hearing from you.</p>'),
             box('str', 'Strategy · Write a subject line that works', '<p>Put the topic and the action in the subject line: <i>Q3 report – comments by Monday?</i> is better than <i>Report</i>.</p>'),
             ex(23, "Write a request email (80–120 words) to a supplier, a colleague or a university office. Use Leo's email as a model.", 'i', 12, body='<div class="lines"><div></div><div></div><div></div><div></div><div></div></div>')]
    return UN.two(25, 'writing a clear email', 'Writing', 'A clear request email', left, right,
                  intro='A good request email is short, polite and easy to answer. The reader knows what you need and by when.')

def p26():
    msgs = [('mail', '1 · Email · Ms Rahman, client', "We still haven't received the invoice for March. Could you send it today, please?"),
            ('chat', '2 · Chat · Pedro, colleague', "Lunch on Friday for Ana's birthday – are you in?"),
            ('phone', '3 · Voicemail · Kraft Packaging, supplier', 'The delivery of boxes is delayed by two weeks. Please call us back.'),
            ('mail', '4 · Email · your manager', "Could you prepare three slides on Q2 sales for Monday's meeting?"),
            ('chat', '5 · Chat · Lina, new colleague', 'Hi! Do you know where I can find the holiday request form?')]
    inbox = ''.join(f'<div style="display:flex;gap:2.6mm;border:1.2px solid #dde3ea;border-radius:2mm;padding:2mm 2.6mm;margin-bottom:2.4mm;font-size:11.6px;line-height:1.45">{icon(k)}'
                    f'<div><div style="font:700 11.6px Montserrat">{h}</div>{t}</div></div>' for k, h, t in msgs)
    st = ''.join(f'<div>{i + 1}. {a}<small>{b}</small></div>' for i, (a, b) in enumerate([('Prioritise', '5 min'), ('Choose the channel', '3 min'), ('Respond', '15 min'), ('Compare', '5 min')]))
    right = [ex(24, 'Prioritise the messages. Complete the table.', 'i', 8, body=table(['No.', 'Urgent? (✓)', 'Channel', 'My action'], [[str(i), '', '', ''] for i in range(1, 6)], 't mt', ['14%', '24%', '26%', '36%'])),
             ex(25, 'Write replies to messages 1 and 5. Use polite requests and indirect questions.', 'i', 10),
             ex(26, 'Role-play the call to the supplier (message 3). Student A: you need the boxes before the 20th. Student B: you work for Kraft Packaging.', 'p', 5),
             ex(27, 'Compare your decisions with another pair. Did you choose the same channels? Why / why not?', 'g', 5)]
    chk = ['I answered the most urgent message first.', 'My emails have clear subject lines.', 'I chose the right channel for each message.', 'I said no politely when necessary.',
           'I used polite requests (Could you …? Would you mind …?).', 'I gave a deadline or a next step.']
    body = f'''<div class="kick amber">Real-world task</div><h1>Back to work: clear your inbox</h1>
{photo('u2-task', 'A woman looking at a full inbox on her screen', '', 'round', 'height:28mm')}
<div class="scen" style="margin-top:3mm;padding:2.4mm 4mm"><b>Scenario</b> It's Monday, 9 a.m. You work in the sales team of a food company and you're back after three days off. Five new messages are waiting for you. <b>Your mission:</b> decide what to do first, choose the right channel and answer every message politely.</div>
<div class="steps" style="margin:3mm 0 3.6mm">{st}</div>
<div class="cols"><div class="col" style="flex:0 0 46%">{inbox}</div><div class="col">{''.join(right)}</div></div>
{box('tip', 'Checklist', '<div style="display:grid;grid-template-columns:1fr 1fr;gap:.6mm 6mm;font-size:12.2px">' + ''.join(f'<div>☐ {c}</div>' for c in chk) + '</div>')}'''
    return UN.P(26, 'real-world task', body)

def p27():
    h = UN.nutshell(27, [
        ('Making requests', 'Could you …? · Would you mind + -ing …? · I was wondering if you could … · I would be grateful if you could …'),
        ('Answering requests', "Sure. · Not at all. · I'm afraid I can't … · Can I get back to you on that?"),
        ('On the phone', 'Verdeo Snacks, Leo speaking. · This is … from … · Could you call me back? · You can reach me on …'),
        ('In emails', 'As we discussed, … · Could you send me … by …? · If you need any more information, please let me know.'),
        ('Following up', "Just checking: did you get my email? · I'm writing to follow up on … · Let's touch base next week.")],
        'Indirect questions · polite requests', [['wh- questions', 'Could you tell me where the office <b>is</b>?'], ['yes/no questions', 'Do you know <b>if</b> Hana is free?'],
                                                 ['requests', 'Would you mind <b>sending</b> it today?']],
        'No <i>do / does / did</i> in indirect questions · <i>mind</i> + <i>-ing</i>',
        'Interactive exercises for this unit: vocabulary, indirect questions, the voicemail and Episode 2.',
        ['choose the right channel for different messages.', 'make polite requests and answer them.', 'ask for information with indirect questions.',
         'leave and understand a voicemail.', 'write a clear, polite request email.', 'say no or ask for more time without sounding rude.'])
    return h.replace('<table class="t cando">', '<table class="t cando" data-ex="u2can">')

PAGES = [(18, p18, 'Opener'), (19, p19, 'Opener'), (20, p20, 'Vocabulary'), (21, p21, 'Grammar'), (22, p22, 'Reading'), (23, p23, 'Conversations & pronunciation'),
         (24, p24, 'Connected · Episode 2'), (25, p25, 'Writing'), (26, p26, 'Real-world task'), (27, p27, 'In a nutshell')]
