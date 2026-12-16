from ukit import *
from tfkit import lrows

UN = Unit(12, 'Leadership & Career Development', 130)

def p130():
    card = card_doc('Profile · Verdeo intranet', 'Leo Martins · Head of Asia', [
        '<b>Based in</b> Seoul (since last June)', '<b>With Verdeo</b> for 5 years', '<b>Team</b> 22 people · Korea, soon Japan',
        '<b>Reports to</b> Marina Lopes, CEO', '<i>"My job is to help the team do their best work."</i>'])
    return UN.opener1(130, ['describing leadership styles', 'giving feedback', 'setting goals', 'job interviews', 'planning your career'],
        'Leadership & Career Development', 'What comes<br>next?',
        ('u12-hero', 'A manager mentoring a young colleague over coffee', 'Photorealistic editorial photo, an experienced manager in her forties mentoring a young professional over coffee by a big window in a modern Seoul office, both smiling, a notebook with a career plan on the table, warm natural light, 3:2', 'center 40%'),
        card, [
        ex(1, 'Look at the photo. What are they talking about? Who has helped you most in your career or studies?', 'p', 3, sub='a'),
        ex(1, "Read Leo's profile. Then answer the questions.", 'i', 3, sub='b', hs='u12a1b', body=ol(["What is Leo's job now?", 'Where is he based?', 'How long has he been working for Verdeo?', 'How big is his team?'])),
        ex(1, 'Where would you like to be in five years? What do you need to get there?', 'p', 4, sub='c')],
        card_style='left:19mm;top:63mm;width:80mm')

def p131():
    collage = f'''<div class="tag" style="left:13mm;top:22.5mm;z-index:2">1</div>
<div class="frame" style="left:15mm;top:25mm;width:56mm;height:66mm">{photo('u12-boss1', 'A woman manager listening to her team', 'Photorealistic portrait, calm British woman manager in her fifties listening to a team member with a warm smile, office background, 3:4')}<div class="cap"><b>Ruth</b></div></div>
<div class="tag" style="left:75mm;top:22.5mm;z-index:2">2</div>
<div class="frame" style="left:77mm;top:25mm;width:56mm;height:66mm">{photo('u12-boss2', 'A hotel manager giving feedback in a lobby', 'Photorealistic portrait, Portuguese hotel manager in his forties in a suit talking to a young receptionist in a hotel lobby, kind but serious, 3:4')}<div class="cap"><b>The hotel manager</b></div></div>
<div class="tag" style="left:137mm;top:22.5mm;z-index:2">3</div>
<div class="frame" style="left:139mm;top:25mm;width:56mm;height:66mm">{photo('u12-boss3', 'A manager encouraging a young employee', 'Photorealistic portrait, an Indian woman manager in her forties encouraging a nervous young colleague holding a job advert, bright office, 3:4')}<div class="cap"><b>The first manager</b></div></div>
<div class="sticky" style="left:52mm;top:102mm;width:106mm;transform:rotate(-1.5deg);font-size:15px">A good boss …<br>✓ listens · ✓ trusts · ✓ gives feedback · ✓ helps you grow</div>'''
    return UN.opener2(131, collage, [
        lex(ex(2, 'Listen to three people talking about their best boss. Complete the table.', 'i', 6, sub='a', audio='12.1', body=table(['', 'What did the boss do?', 'Result'], [['1 Ruth', 'let her decide', ''], ['2 Hotel manager', '', ''], ['3 First manager', '', 'works in Singapore']], 't mt')), 'u12L2a'),
        ex(2, 'Which boss would you like to work for? Why?', 'p', 4, sub='b')])

def p132():
    rows = [('leadership style', 'the way a person leads a team'), ('delegate', 'give part of your work to someone'), ('empower', 'give people freedom to decide'), ('motivate', 'make someone want to work hard'),
            ('give feedback', 'say what someone does well and can improve'), ('constructive', 'helpful, with the aim of improving'), ('strengths and weaknesses', 'what you are good and not so good at'),
            ('set a goal', 'decide what you want to achieve'), ('promotion', 'a move to a more important job'), ('relocate', 'move to live and work in another place'),
            ('mentor', 'an experienced adviser'), ('work-life balance', 'a healthy mix of work and private life')]
    right = [ex(3, 'Match the words 1–8 with the definitions a–h.', 'i', 4, hs='u12a3', body=match(['delegate', 'empower', 'motivate', 'constructive', 'promotion', 'relocate', 'mentor', 'work-life balance'],
                ['make someone want to work hard', 'a more important job', 'give part of your work to someone', 'an experienced adviser', 'a mix of work and private life', 'give people freedom to decide', 'move to another place', 'helpful, to improve'])),
             ex(4, "Complete Ji-woo's goals with words from the table.", 'i', 5, hs='u12a4', body=f'<div class="sticky" style="position:relative;transform:rotate(-1deg);font-size:13.2px;margin-top:2.4mm;width:96%">My goals this year<br>1 Get a {B()} to manager in the next year.<br>2 Learn to {B()} – I can\'t do everything!<br>3 Ask Leo to be my {B()}.<br>4 Ask for {B()} feedback every month.<br>5 Be ready to {B()} to Tokyo.<br>6 Better work-life {B()}: no emails after 9 p.m.!</div>'),
             ex(5, 'Write three goals for your career or studies. Use words from the table. Share them with a partner.', 'ip', 5)]
    return UN.vocab(132, 'leadership and careers', 'Lead the way', rows,
        ('Feedback styles', 'Some cultures give direct negative feedback ("This is wrong."); others soften it a lot ("Maybe we could look at this again?"). In some places, people praise a lot; in others, "not bad" is a big compliment! In international teams, ask people how they like to receive feedback.'), right)

def p133():
    left = [ex(6, 'Read the sentences. Then answer the questions.', 'ip', 6, hs='u12a6', body=table(['Present Perfect Continuous', 'Third conditional'], [
        ["I<b>'ve been working</b> here for a year.", "If Leo <b>hadn't gone</b> to Busan, he <b>wouldn't have met</b> Yuna."],
        ["Hana <b>has been interviewing</b> all week.", "If he<b>'d slept</b> on the plane, he <b>wouldn't have been</b> so tired."],
        ["How long <b>have</b> you <b>been learning</b> English?", "If I<b>'d seen</b> the advert, I <b>would have applied</b> for the job."]], 't mt') +
        ol(['In <i>I\'ve been working here for a year</i>, do I still work here?', 'How do we make the Present Perfect Continuous?', "In <i>If Leo hadn't gone to Busan, …</i>, did Leo go to Busan?", 'Which tense do we use after <i>if</i> in these sentences?'])),
        ex(7, 'Choose the correct form.', 'i', 5, hs='u12a7', body=ol(["I've <b>been studying / studying</b> English for six years.", 'How long <b>have you been / are you</b> working here?', "She's been <b>interviewing / interviewed</b> all morning.",
            "I've <b>written / been writing</b> three reports today.", "If I hadn't moved to Seoul, I <b>wouldn't have learned / wouldn't learn</b> Korean.", 'If she <b>had taken / took</b> the job last year, she would have moved to Tokyo.',
            "If I'd known about the job, I <b>would have applied / would apply</b> for it."]) + f'<div class="app">{ICONS["phone"]}Interactive version in the app</div>'),
        ex(8, 'Tell your partner what you have been doing lately – and imagine a different past.', 'p', 5, body="<div class=\"model\">I've been learning to cook. If I hadn't moved out, I wouldn't have learned!</div>")]
    right = [box('gr', 'Check the rules', "<p><b>Present Perfect Continuous</b> have / has + been + -ing<br>An activity that started in the past and continues now, or has just stopped: <i>I<b>'ve been waiting</b> for an hour.</i><br>With <i>for, since, How long …?, all day, lately</i>.<br>Use the simple form for results and numbers: <i>I<b>'ve written</b> three emails.</i></p><hr><p><b>Third conditional</b> – an imaginary past, the opposite of what really happened:<br><b>If</b> + Past Perfect, <b>would have</b> + past participle<br><i>If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean.</i> (I moved, and I learned it.)<br>Short forms: <i>If I<b>'d</b> known</i> (= had), <i>I<b>'d</b> have called</i> (= would).</p><p class='sm'><b>Going further · mixed conditionals</b> A past condition can have a result <b>now</b>: <i>If I hadn't moved, I wouldn't speak Korean now.</i></p>"),
             box('tip', 'Common errors at B1+', '<div class="errs"><span class="x">I\'m working here since May.</span><span class="ok">I\'ve been working here since May.</span><span class="x">I\'ve been writing 3 reports.</span><span class="ok">I\'ve written 3 reports.</span><span class="x">If I would have known, I would have called.</span><span class="ok">If I had known, I would have called.</span></div>')]
    return UN.two(133, 'Present Perfect Continuous · third conditional', 'Language focus · Grammar', "I've been working here for a year", left, right)

def p134():
    text = UN.reading_text('Text 12.1 · From a leadership magazine', 'What makes a good leader?', [
        "For many years, people thought that leaders were born, not made: confident, loud and always in control. Today, most research tells a different story. Many of the best leaders are quiet people who are very good at listening.",
        "In a large study of successful teams, one factor was more important than any other: psychological safety. In these teams, people were not afraid to make mistakes, ask questions or disagree with the boss. And the person who made people feel safe was usually the leader.",
        "Good leaders do three things well. They delegate, which means trusting people to do work their own way. They give regular feedback, both positive and constructive – not just once a year. And they help each person to grow, often by acting as a mentor.",
        "Leadership styles also change with culture. A style that seems direct and efficient in one country can feel rude in another. The best international leaders learn to adapt – and they never stop asking their teams what they need."])
    left = [text, ex(9, 'Read the text. Write the paragraph (A–D) for each heading.', 'i', 4, hs='u12a9', body='<div style="margin-top:2mm;font-size:12.8px;line-height:1.85;columns:2"><div>{0} Old ideas</div><div>{0} Three things good leaders do</div><div>{0} Feeling safe</div><div>{0} Culture</div></div>'.format(B('s')))]
    right = [photo('u12-reading', 'A relaxed team meeting where a junior colleague disagrees with the boss', 'Photorealistic photo, relaxed team meeting, a young colleague confidently disagreeing with a senior manager who listens with interest, other team members nodding, bright modern office, 3:2', 'round', 'height:52mm;margin-bottom:4mm'),
             ex(10, 'Answer the questions.', 'i', 5, hs='u12a10', body=ol(['What did people use to think about leaders?', 'What was the most important factor in successful teams?', 'What does <i>delegate</i> mean in the text?', 'How often do good leaders give feedback?', 'What do the best international leaders learn to do?'])),
             ex(11, 'Find words in the text that mean …', 'i', 4, hs='u12a11', body=ol(['a reason that helps something happen (B)', 'not worried about what others will think (B)', 'develop, become better (C)', 'change to suit a new situation (D)'])),
             box('tip', 'Over to you', '<p>Think of the best leader you know. Which of the three things in paragraph C do they do?</p>')]
    return UN.two(134, 'describing leadership styles', 'Reading', 'Quiet leaders', left, right)

def p135():
    ul = table(['', 'Useful expressions'], [
        ['Starting feedback', "Have you got ten minutes? · I'd like to give you some feedback on …"],
        ['Positive feedback', 'I was really impressed by … · … was excellent because …'],
        ['Constructive feedback', 'One thing you could improve is … · Next time, you could try …'],
        ['Receiving feedback', "Thanks, that's useful. · You're right. · Could you give me an example?"],
        ['Interview answers', "I've been working as … for … · My greatest strength is … · In my last job, …"],
        ['The STAR method', 'Situation: Last year, … · Task: I had to … · Action: So I … · Result: In the end, …']], 't keycol', ['27%', '73%'])
    left = [ex(12, 'Leo gives Ji-woo feedback. Complete the conversation. Then listen and check.', 'ip', 6, audio='12.2', hs='u12a12', body='<div class="wbox">feedback · excellent · managing · improve · weakness · goal</div>' + dialogue([
        ('LEO', f"I'd like to give you some {B()} (1) on the GoMart launch. First, the store displays were {B()} (2). You've been {B()} (3) fifty stores on your own."),
        ('LEO', f"One thing you could {B()} (4) is asking for help earlier."), ('JI-WOO', "You're right. I didn't want to look like I couldn't do it."),
        ('LEO', f"But asking for help isn't a {B()} (5). So, what would you like to do next?"), ('JI-WOO', "I'd love to manage a campaign on my own."), ('LEO', f"Then let's make that your {B()} (6) for next quarter.")])),
        box('str', 'Strategy · The STAR method for interviews', '<p>When an interviewer asks <i>Tell me about a time when …</i>, answer in four steps: <b>S</b>ituation (where, when), <b>T</b>ask (what you had to do), <b>A</b>ction (what <i>you</i> did) and <b>R</b>esult (what happened – with a number if possible).</p>')]
    right = [lex(ex(13, 'Sounding confident. Listen. You hear each sentence twice (a and b). Which version sounds confident?', 'i', 4, audio='12.3', body=ol(["I'm very interested in this position.", "I've been leading a team of twelve people.", 'My greatest strength is solving problems.', "I'm ready to take on a new challenge.", "I'd be happy to relocate."]) + '<p style="font-size:11.2px;color:#5d6b7e">Confident speakers end with a clear fall. A rise can sound unsure.</p>'), 'u12L13'),
             ex(14, 'Listen again and repeat in a confident voice.', 'p', 3, audio='12.3'),
             ex(15, 'Prepare a STAR answer to one question. Tell it to your partner in one minute.', 'p', 8, body='<div class="cards"><div class="card">Tell me about a problem you solved.</div><div class="card">Tell me about a time you worked in a team.</div><div class="card">Tell me about a mistake you learned from.</div></div>')]
    return UN.two(135, 'giving feedback · job interviews', 'Functional language · Pronunciation', 'One thing you could improve is …', left, right,
                  top=box('ul', 'Useful language · Feedback and interviews', ul, style='padding-bottom:2mm'), lw='50%')

def p136():
    m = mail('<b>To</b> careers@verdeo.com · <b>Subject</b> Application: Marketing Manager, Japan launch', [
        '<span class="hl1">Dear Ms Kim,<br>I am writing to apply for the position of Marketing Manager for the Japan launch, advertised on the Verdeo intranet.</span>',
        '<span class="hl2">For the past year and a half, I have been working as Marketing Assistant in the Seoul office. I have been managing our convenience store campaigns, and last year I organised the launch in 50 GoMart stores, which increased sales by 40%.</span>',
        '<span class="hl3">I am particularly good at solving problems under pressure, and I enjoy working with partners from different cultures. I speak Korean, English and some Japanese, and I would be happy to relocate to Tokyo.</span>',
        '<span class="hl4">I would welcome the opportunity to discuss my application at an interview. Thank you for your time.<br>Yours sincerely,<br>Ji-woo Park</span>'])
    ad = '<div class="sticky" style="position:relative;transform:rotate(-1.2deg);font-size:13.2px;margin:2.4mm 0 4mm;width:96%">JOB · Events Coordinator<br>Global conference company · Lisbon<br>– events for 300+ guests<br>– English + one other language<br>– problem-solver, team player<br>– apply with CV + cover letter</div>'
    left = [m, ex(21, 'Match each colour in the letter to its content.', 'i', 3, hs='u12a16', body=opts(['a reason for writing', 'c strengths and fit', 'b experience', 'd closing'])),
            ex(22, "Find the Present Perfect Continuous in Ji-woo's letter. Why does she use it?", 'p', 4)]
    right = [box('ul', 'Useful phrases', "<p><b>Reason</b> I am writing to apply for the position of … advertised on / in …<br><b>Experience</b> For the past … years, I have been working as … · In my current role, I …<br><b>Strengths</b> I am particularly good at … · I would bring … to your team.<br><b>Closing</b> I would welcome the opportunity to … · Thank you for your time. · Yours sincerely,</p>"),
             box('str', 'Strategy · Match the advert', '<p>Underline the three most important things in the job advert. Then give one example from your experience for each – with a number if you can. Keep it to one page.</p>'),
             ex(23, 'Read the job advert. Write a cover letter (150–180 words). Use the four parts of the model.', 'i', 15, body=ad + '<div class="lines"><div></div><div></div><div></div><div></div></div>')]
    return UN.two(137, 'planning your career', 'Writing', 'A cover letter', left, right, intro='A cover letter answers one question for the employer: why you, for this job? Keep it short, specific and confident.')

def p137():
    left = [ex(16, 'Look at the photo. What has changed since Episode 6 in Busan?', 'p', 3),
            ex(17, 'Listen to the episode. Tick (✓) the true sentences.', 'i', 4, audio='12.4', hs='u12a20', body=ticks(['Leo has been Head of Asia for a year.', 'Marina is unhappy with the numbers.', 'Hana has been interviewing for the Japan launch.', 'Ji-woo talked about the wrong delivery in her interview.', 'Ji-woo says no to the job.', 'Leo is wearing the shirt from Busan.'])),
            ex(18, 'Listen again. True or false?', 'i', 5, audio='12.4', hs='u12a21', body=lrows(["Leo thinks it's the best job he has ever had.", 'Hana has been building the team since June.', "Ji-woo's interview answer followed the STAR method.", 'Marina tells Ji-woo to delegate more.', 'Verdeo is launching in Japan because of Min-jun.']))]
    right = [ex(19, 'Complete what they say. Then check in the audioscript on page 167.', 'i', 4, hs='u12a22', body=ol([f"We've been working non-{B()} since the GoMart deal.", f"She's been {B()} all week for the Japan launch.", f"She's been doing half of that job for {B()} already.",
                f"I won't let you {B()}.", f"If you'd asked for help last year, you {B()} have been so tired.", f"If you hadn't hired Ji-woo, we wouldn't have {B()} our Japan manager."])),
             ex(20, 'Discuss. Which character has changed most since Unit 1? Where will they be in five years?', 'g', 5)]
    return UN.connected(136, 12, 'One year later', "A year has passed. Leo has been Head of Asia in Seoul since last June, and Hana has joined Verdeo as Head of People. Marina is visiting the Seoul office.",
        ('u12-connected', 'The Seoul team celebrating: Leo, Hana, Ji-woo and Marina', 'Photorealistic photo, cheerful celebration in a bright Seoul office: a Brazilian man in his thirties in a white shirt (Leo), a Korean woman in her thirties (Hana), a young Korean woman holding flowers and smiling (Ji-woo), and a Brazilian woman in her fifties with short grey hair (Marina) raising coffee cups in a toast, a diverse team in the background, 16:9'),
        left, right, '<p><b>The end.</b> Thank you for following Leo, Hana and Ji-woo! Review 4 follows on page 140.</p>')

def p138():
    left = [ex(24, 'Prepare. Candidates: prepare two STAR answers. Interviewers: prepare five questions and one follow-up.', 'i', 10, body=table(['STAR', 'My notes'], [['Situation', ''], ['Task', ''], ['Action', ''], ['Result', '']], 't mt keycol', ['30%', '70%']))]
    right = [ex(25, 'Interview for five minutes. Then change roles.', 'p', 10),
             ex(26, 'Feedback. Interviewers give one strength and one thing to improve.', 'p', 5, body=stars(['Confident voice and body language', 'Clear STAR answers with results', 'Present Perfect (Continuous) for experience', 'Good questions for the interviewer', 'Positive, professional tone']))]
    return UN.task(138, 'The job interview', ('u12-task', 'A job interview with two interviewers and a confident candidate', 'Photorealistic wide banner photo, a confident young candidate in a job interview with two friendly interviewers at a round table in a bright modern office, the candidate gesturing while explaining, CV on the table, 5:1 panoramic'),
        '<b>Scenario</b> You are applying for an international job. The interview is today. <b>Your mission:</b> present your experience, answer with STAR stories, sound confident – and give the other candidate useful feedback.',
        [('Prepare', '10 min'), ('Interview 1', '5 min'), ('Interview 2', '5 min'), ('Feedback', '5 min')], left, right)

def p139():
    return UN.nutshell(139, [
        ('Leadership and careers', 'leadership style · delegate · empower · motivate · constructive feedback · promotion · relocate · mentor · work-life balance'),
        ('Giving feedback', "I'd like to give you some feedback on … · I was really impressed by … · One thing you could improve is …"),
        ('Receiving feedback', "Thanks, that's useful. · Could you give me an example?"),
        ('Interviews', "I've been working as … for … · My greatest strength is … · STAR: Situation, Task, Action, Result"),
        ('Cover letters', 'I am writing to apply for … · I would welcome the opportunity to …')],
        'Present Perfect Continuous · third conditional', [['PPC', "I<b>'ve been working</b> here for a year."], ['simple for results', "I<b>'ve written</b> three reports."],
        ['third conditional', "If I <b>hadn't moved</b>, I <b>wouldn't have learned</b> Korean."], ['short forms', "If I<b>'d known</b>, I<b>'d have called</b>."]],
        'for · since · How long …? · all day · lately',
        'Interactive exercises for this unit: career words, the Present Perfect Continuous, the third conditional and the final episode.',
        ['describe leadership styles.', 'give and receive constructive feedback.', 'talk about my experience with the Present Perfect Continuous.',
         'imagine a different past with the third conditional.', 'answer interview questions with the STAR method.', 'write a cover letter.'])

PAGES = [(130, p130, 'Opener'), (131, p131, 'Opener'), (132, p132, 'Vocabulary'), (133, p133, 'Grammar'), (134, p134, 'Reading'),
         (135, p135, 'Functional language & pronunciation'), (136, p137, 'Connected · Ep. 12'), (137, p136, 'Writing'), (138, p138, 'Real-world task'), (139, p139, 'In a nutshell')]

import reviews as _rv
PAGES = PAGES + _rv.pages(_rv.R4)
