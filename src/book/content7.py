"""Unit 7 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']
_F22 = ['I am very sorry for the inconvenience.', 'We have looked into the matter.', 'As a goodwill gesture, …', 'Please do not hesitate to contact me.']

def E(d, eg):
    d['eg'] = eg
    return d

TRACKS = [
 {'id': '7.1', 'title': 'Three complaints', 'src': 'audio/7.1.mp3?v=c0a2d2e8', 'script':
  "CALL 1\n"
  "CUSTOMER: Hello. I ordered a coffee machine three weeks ago, and it still hasn't arrived. This is the third time I've called.\n"
  "AGENT: I'm so sorry about that. Could you give me your order number? … I see. I'm afraid it was sent to the wrong address. I'll send a new machine today, with free express delivery.\n"
  "CALL 2\n"
  "CUSTOMER: Hi. I've just received my invoice, and you've charged me twice for the same order.\n"
  "AGENT: Oh, I do apologise. Let me look into it … Yes, you're right. I'll refund the extra payment immediately. You'll see it in your account in three to five days. Thank you for telling us.\n"
  "CALL 3\n"
  "CUSTOMER: The new software stopped working while we were preparing a big presentation. My whole team can't work.\n"
  "AGENT: I completely understand – that must be very frustrating. I'm passing this to our technical team now, and they'll call you within thirty minutes."},
 {'id': '7.2', 'title': 'A call from Hanbit Foods', 'src': 'audio/7.2.mp3?v=13c4f959', 'script':
  "YUNA: Leo, it's Yuna from Hanbit Foods. I'm afraid there seems to be a problem with your first delivery.\n"
  "LEO: Oh no. What's happened?\n"
  "YUNA: We were unpacking the boxes this morning when we noticed the labels. They're in Portuguese. And the flavours are wrong – there's no yuzu, no sesame. These are your Brazilian bars.\n"
  "LEO: I'm really sorry, Yuna. That's not what you ordered. Would you mind sending me some photos of the labels?\n"
  "YUNA: Of course. But our stores are expecting the Korean flavours next week.\n"
  "LEO: I completely understand. I'll find out what happened today. Could I possibly call you back by five o'clock with a solution?\n"
  "YUNA: Yes, please. I'll be in the office."},
 {'id': '7.3', 'title': 'Sounding sympathetic', 'src': '', 'script':
  
  "EX I'm really sorry about that. 1 I do apologise. 2 I completely understand. 3 That must be very frustrating. 4 Let me sort it out for you.\n"
  "You hear each sentence twice (a and b). One version is flat and bored; the other is warm and sympathetic, with a fall at the end. Warm version: EX b · 1 b · 2 a · 3 a · 4 b."},
 {'id': '7.4', 'title': 'Connected · Ep. 7: The wrong delivery', 'src': '', 'script':
  
  "LEO: Diego, Emma, Ji-woo, thanks for joining so quickly. So, what happened?\n"
  "DIEGO: OK. On the third of October our team was loading the containers at the warehouse in Santos – two for Busan and one for a customer in Recife. While they were loading, the computer system crashed.\n"
  "EMMA: And when the system came back, two of the labels were swapped. Nobody noticed. We were moving forty containers that day.\n"
  "LEO: So Korea got the Recife order …\n"
  "DIEGO: … and Recife got the yuzu and sesame bars. Our customer in Recife called me an hour ago – she checked the papers and was very confused.\n"
  "JI-WOO: I went to Hanbit's warehouse this morning and checked every box with Yuna. They're all the Brazilian bars, so the stores can't use any of them.\n"
  "LEO: Thanks, Ji-woo. OK. It's only a small first order, but Hanbit's stores need the Korean bars by next Friday. What can we do?\n"
  "EMMA: The Recife container is still in the port. If you agree, we'll send the Korean bars to Seoul by air. They'll arrive on Wednesday.\n"
  "LEO: Who pays for the air freight?\n"
  "EMMA: We do. The mistake happened in our system. I'm really sorry, Leo.\n"
  "LEO: Thank you, Emma. That's very fair. Right – now I need to call Yuna.\n"
  "[Later: Leo phones Yuna]\n"
  "LEO: Yuna? It's Leo. First, thank you for being so patient. We've found out what went wrong: while our team was loading the containers, the system crashed and two labels were swapped.\n"
  "YUNA: I see. And the Korean flavours?\n"
  "LEO: They're coming by air. They'll be in your warehouse on Wednesday – two days before your stores need them. Ji-woo will be there to check every box with you. And of course we'll collect the wrong boxes at no cost to you.\n"
  "YUNA: That's good news. Thank you for being so honest, Leo. Many suppliers just make excuses.\n"
  "LEO: We made a mistake. It's our job to fix it. And Yuna – would you like the Brazilian bars for your office? They're very good with coffee.\n"
  "YUNA: Ha! I'll ask my team. Maybe my boss will like them."},
]

EX = {
 'u7a1b': gap('1b · The complaint', [('1. The email is from ___ Foods.', ['hanbit']), ('2. The order number is ___.', ['ko-2291', 'ko 2291', 'ko2291']),
   ('3. The problem: the labels are in ___.', ['portuguese']), ('4. The stores need the products by ___.', ['friday', 'next friday', 'friday 21 november', '21 november'])],
   note='Use the email on page 76.'),
 'u7L2a': quiz('2a · Three complaints', [
   ('Call 1: What is the problem?', ['The machine is broken.', 'The machine hasn\'t arrived.', 'The price is wrong.'], 1),
   ('Call 1: What does the agent offer?', ['a refund', 'a new machine with free express delivery', 'a discount'], 1),
   ('Call 2: What is the problem?', ['a double payment', 'a late invoice', 'a wrong address'], 0),
   ('Call 3: When did the software stop working?', ['while they were preparing a presentation', 'during the night', 'after an update'], 0),
   ('Call 3: What will happen?', ['The agent will visit the office.', 'The technical team will call within 30 minutes.', 'The customer gets a refund.'], 1)],
   note='Listen to three customer service calls and choose the correct answer.', audio='7.1'),
 'u7a3': E(quiz('3 · Odd one out', [
   ('a replacement · delayed · compensation · a goodwill gesture', ['a replacement', 'delayed', 'compensation', 'a goodwill gesture'], 1),
   ('look into · sort out · deal with · damaged', ['look into', 'sort out', 'deal with', 'damaged'], 3),
   ('a goodwill gesture · missing · faulty · delayed', ['a goodwill gesture', 'missing', 'faulty', 'delayed'], 0),
   ('escalate · look into · compensation · sort out', ['escalate', 'look into', 'compensation', 'sort out'], 2),
   ('a refund · faulty · a replacement · compensation', ['a refund', 'faulty', 'a replacement', 'compensation'], 1)],
   note='Choose the odd one out in each group. Then say why in class (activity 3, page 78).'), 'faulty · damaged · a refund · missing → <b>a refund</b> (a solution, not a problem)'),
 'u7a4': E(gap("4 · Leo's notes", [("I'll <b>find out the facts about</b> it with Diego today. → ___", ['look into']),
   ('Some boxes are also <b>broken</b>. → ___', ['damaged']), ('Offer them <b>their money back</b> or a replacement? → ___', ['a refund', 'refund', 'a full refund']),
   ('Maybe <b>a little present to keep them happy</b>: free samples. → ___', ['a goodwill gesture', 'goodwill gesture']),
   ("We'll <b>solve the problem</b> by Wednesday! → ___", ['sort it out', 'sort out'])],
   note='Replace the words in bold with words from the table on the left (page 78).'), 'The Korean flavours are <b>not there</b> → <b>missing</b>'),
 'u7a6': quiz('6 · Polite language and past tenses', [
   ("We use \"I'm afraid\" to give ___ news.", ['bad', 'good'], 0),
   ('After "Would you mind …?" we use ___.', ['to send', 'sending'], 1),
   ('"Could you possibly …?" is a ___ request.', ['polite', 'direct'], 0),
   ('The Past Continuous is the ___ action.', ['longer', 'shorter'], 0),
   ('The Past Simple is the action that ___.', ['continues', 'interrupts'], 1),
   ('We often use ___ before the Past Continuous.', ['when', 'while'], 1)],
   note='Read the sentences in the table on page 79. Then choose the correct option in each rule.'),
 'u7a7': E(gap('7 · Verbs in brackets', [('While Emma ___ (talk), the line went dead.', ['was talking']), ('Would you mind ___ (send) the invoice?', ['sending']),
   ('When I ___ (open) the box, I saw the problem.', ['opened']), ('We ___ (unpack) the boxes when we saw the labels.', ['were unpacking']),
   ('There ___ (seem) to be a problem.', ['seems']), ('I was wondering if you ___ (can) call me.', ['could'])],
   note='Complete the sentences with the correct form of the verbs in brackets.'), 'While we <b>were checking</b> (check) the order, it crashed.'),
 'u7a9': E(gap('9 · The steps of good service', [('Follow up a week later. → ___', ['5']), ('Listen without interrupting. → ___', ['1']),
   ('Offer a solution – and a choice if possible. → ___', ['4']), ('Apologise sincerely. → ___', ['2'])],
   note='Number the steps in the order the text gives them (1 = first, 5 = last).'), 'Explain what went wrong in simple words. → <b>3</b>'),
 'u7a10': E(quiz('10 · Turning angry customers into fans', [
   ('In paragraph B, what should agents do while the customer is talking?', ['offer a quick solution', 'check the computer', 'listen without interrupting'], 2),
   ('In paragraph C, which apology is better?', ['"We\'re sorry, we made a mistake."', '"We\'re sorry if you were unhappy."', '"We\'re sorry for any problems."'], 0),
   ('In paragraph D, why do good agents offer a choice?', ['It is cheaper for the company.', 'The customer feels in control.', 'The manager asks them to.'], 1),
   ('In paragraph E, what happens to a complaint without an answer?', ['It becomes a one-star review.', 'It disappears after a week.', 'It goes to the manager.'], 0)],
   note='Choose the correct answer: a, b or c.'), 'In paragraph A, after a problem is solved well, customers … → <b>can become more loyal.</b>'),
 'u7a11': gap('11 · Words from the text', [('faithful, buying from the same company again → ___', ['loyal']), ('reasons you give to avoid blame → ___', ['excuses']),
   ('honestly, really meaning it → ___', ['sincerely']), ('angry and impatient because you can\'t do something → ___', ['frustrated'])]),
 'u7a12': gap('12 · A call from Hanbit Foods', [("I'm afraid there ___ to be a problem with your first delivery.", ['seems']), ('We ___ unpacking the boxes this morning when we noticed the labels.', ['were']),
   ("I'm really ___, Yuna.", ['sorry']), ('Would you ___ sending me some photos?', ['mind']), ('I completely ___.', ['understand']),
   ('Could I ___ call you back by five?', ['possibly'])], note='seems · were · sorry · mind · understand · possibly', audio='7.2'),
 'u7L13': quiz('13 · Sounding sympathetic', [
   ("1. I'm really sorry about that.", ['a', 'b'], 1), ('2. I do apologise.', ['a', 'b'], 0), ('3. I completely understand.', ['a', 'b'], 1),
   ('4. That must be very frustrating.', ['a', 'b'], 0), ('5. Let me sort it out for you.', ['a', 'b'], 1),
   ('Which word is stressed in sentence 4?', ['must', 'very', 'that'], 1)],
   note='Listen. You hear each sentence twice (a and b). Which version sounds warm and sympathetic?', audio='7.3'),
 'u7a16': E(gap("21 · Leo's reply in the right order", [('"I am very sorry for the inconvenience …" → paragraph ___', ['2']),
   ('"Thank you again for your patience …" → paragraph ___', ['5']), ('"We have looked into the matter …" → paragraph ___', ['3']),
   ('"Thank you for letting us know about the problem …" → paragraph ___', ['1'])],
   note="The paragraphs of Leo's email on page 83 are in the wrong order. Number them 1–5."), '"The correct products will arrive by air …" → paragraph <b>4</b>'),
 'u7w22': E(quiz('22 · Informal → formal', [
   ('We checked what happened.', _F22, 1), ('Call me if you need anything.', _F22, 3), ('Sorry about the mess.', _F22, 0), ("Here's something free to say sorry: …", _F22, 2)],
   note="Leo's first draft was too informal. Which phrase from his email did he use instead?"), 'Thanks for telling us about … → <b>Thank you for letting us know about …</b>'),
 'u7a20': E(gap('17 · What went wrong?', [('Emma offered to send the Korean bars by air. → ___', ['5']), ('Ji-woo checked every box with Yuna. → ___', ['4']),
   ('The computer system crashed. → ___', ['1']), ('Leo phoned Yuna. → ___', ['6']), ('The customer in Lisbon called Diego. → ___', ['3'])],
   note='Listen and number the events in the order you hear them (1 = first, 6 = last).', audio='7.4'), 'The labels were swapped. → <b>2</b>'),
 'u7a21': E(quiz('18 · Choose the correct answer', [('How many containers was Nordhaven moving that day?', ['forty', 'four', 'two'], 0),
   ('When will the Korean bars arrive?', ['on Friday', 'on Wednesday', 'next week'], 1), ('Who pays for the air freight?', ['Verdeo', 'Hanbit', 'Nordhaven'], 2),
   ('Why does Yuna thank Leo?', ['He is honest.', 'He is fast.', 'He is funny.'], 0)], note='Listen again. Then do activity 19.', audio='7.4'), 'Where were the containers? → <b>in Santos</b>'),
 'u7a22': gap('19 · What they say', [('While they were ___, the computer system crashed.', ['loading']), ('Nobody ___.', ['noticed']),
   ("The mistake ___ in our system.", ['happened']), ('First, thank you for being so ___.', ['patient']),
   ("We've found ___ what went wrong.", ['out']), ("It's our job to ___ it.", ['fix'])]),
 'u7can': cando('In a nutshell · Unit 7', ['listen to a complaint and show that I understand.', 'apologise sincerely and sound sympathetic.', 'explain what went wrong with the Past Continuous and Past Simple.',
   'use polite language to make requests.', 'offer solutions such as a refund or a replacement.', 'reply to a complaint in writing.']),
}


def _ex(key, eg, drop=1, renum=False, note=None, order=None):
    """Worked example (EX in the book): the first item becomes 'eg' in the app; the other items are numbered from 1."""
    d = EX[key]
    items = d['items'][drop:]
    if order: items = [items[i] for i in order]
    if renum:
        for n, it_ in enumerate(items, 1): it_['q'] = re.sub(r'^\d+\. ', f'{n}. ', it_['q'])
    d['items'] = items
    d['eg'] = eg
    if note is not None: d['note'] = note

import re
_ex('u7a1b', 'Which company is the email from? → <b>Hanbit Foods.</b>', renum=True)
_ex('u7L2a', "Call 1: What is the problem? → <b>The machine hasn't arrived.</b>")
EX['u7L2a']['items'][0]['q'] = 'Call 1: What does the agent offer?'
_ex('u7a11', 'faithful, buying from the same company again → <b>loyal</b>')
_ex('u7a12', "I'm afraid there <b>seems</b> to be a problem with your first delivery.", note='possibly · mind · seems · sorry · were · understand')
_ex('u7L13', "I'm really sorry about that. → <b>b</b>", renum=True, note='Listen. You hear each sentence twice (a and b). Which version sounds warm and sympathetic?')
_ex('u7a22', 'While they were <b>loading</b>, the computer system crashed.')
_ex('u7a6', "We use <i>I'm afraid</i> to give (<b>bad</b> / good) news.")
# answers must not follow a predictable order
for k, ans in enumerate((1, 0, 0, 1)): EX['u7L13']['items'][k]['answer'] = ans
EX['u7L13']['items'][4]['q'] = 'Which word is stressed in sentence 3?'

OVERVIEW = {
 'lead': 'Students learn to handle complaints on the phone and in writing, sound sympathetic, explain what went wrong with the Past Continuous and Past Simple, use polite language and offer solutions.',
 'glance': [('Topic', 'Customer service: complaints, apologies and solutions'),
   ('Vocabulary', 'Problems and solutions: faulty, damaged, refund, replacement, look into, sort out, compensation …'),
   ('Grammar', "Polite language (I'm afraid …, Would you mind + -ing, I was wondering if …) · Past Continuous and Past Simple"),
   ('Functional language', 'Handling complaints with the LAST method: Listen, Apologise, Solve, Thank'), ('Pronunciation', 'Sounding sympathetic'),
   ('Reading', 'Turning angry customers into fans'),
   ('Listening', '7.1 Three complaints · 7.2 A call from Hanbit Foods · 7.3 Sounding sympathetic · 7.4 Connected, Episode 7'),
   ('Writing', 'A reply to a complaint (120–150 words)'), ('Real-world task', 'The complaints desk – role-play three complaints'),
   ('CEFR (B1+)', 'Can deal with a routine complaint politely; can explain in simple terms what went wrong and offer a solution; can write a short, clear reply to a complaint.')],
 'plan': [('Lesson 1', 'Opener (pp. 76–77) · Vocabulary (p. 78) · Grammar (p. 79)'), ('Lesson 2', 'Reading (p. 80) · Functional language and pronunciation (p. 81) · Connected, Episode 7: activities 16–17 (p. 82)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 83) · Real-world task (p. 84) · In a nutshell (p. 85)')],
 'short': 'Set the reading (p. 80) and the reply (activity 23) as homework. In the real-world task, each pair does one complaint only.',
 'before': ['Think of a real complaint you made (or received) – students love teacher stories.', 'Print Photocopiable 13 (complaint cards) for the real-world task.', 'Practise saying the sentences in 7.3 flat and then warm – you will model them.'],
 'warmer': ('Warmer · Complaint stories', '<p>Write three words on the board from a real complaint you made (e.g. <i>pizza · cold · free dessert</i>). Students ask yes/no questions to find the story. Then pairs tell each other about a time they complained. Was the problem solved well?</p>'),
}

PAGES = {
 '76': {'title': 'Opener · We have a problem', 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a call centre, customer service agents, headsets, complaints. Ask: <i>Would you like this job? Explain why / why not.</i></p>"),
   it('1b', 'Read the email', 'Individual · 3 min', 3, A('EX Hanbit Foods · 1 KO-2291  2 Portuguese  3 (next) Friday, 21 November') + X('FOCUS', 'Ask: <i>Is Yuna angry? How do you know?</i> (She is polite but clear: <i>I am afraid … We need …</i>) This prepares the polite language on p. 79.')),
   it('1c', 'Your complaints', 'Pairs · 4 min', 4, "<p>Students share a complaint they made. Collect the most common problems on the board (late, broken, wrong, rude staff …).</p>")]},
 '77': {'title': 'Opener · Three complaints', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 7.1', 6, "<p>Students look at A–C and predict the problems. Play the audio twice.</p>" + A('<b>Call 1</b> coffee machine hasn\'t arrived · new machine, free express delivery<br><b>Call 2</b> charged twice · refund in 3–5 days<br><b>Call 3</b> software stopped working · technical team calls within 30 minutes')),
   it('2b', 'Rate the agents', 'Pairs · 4 min', 4, "<p>Pairs give each agent a mark out of 10 and say why. Agent 3 shows empathy best (<i>That must be very frustrating</i>).</p>"),
   bx('st', 'Audioscript 7.1', "<p>Point out how the agents apologise (<i>I'm so sorry · I do apologise · I completely understand</i>) and how they always say what will happen next. This prepares the LAST method on p. 81.</p>")]},
 '78': {'title': 'Vocabulary · Problems and solutions', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Read the words aloud. Students sort them into <i>problems</i> and <i>solutions</i>. Check the stress: <i>compensation</i>, <i>replacement</i>, <i>inconvenience</i>.</p>"),
   it(3, 'Odd one out', 'Individual · 4 min', 4, A('EX a refund (a solution) · 1 delayed (a problem)  2 damaged (an adjective, not an action)  3 a goodwill gesture (a solution)  4 compensation (a solution, not an action)  5 faulty (a problem)') + X('TIP', 'Ask <i>And why?</i> after each group. Students sort the table into three groups: problems, solutions and actions.')),
   it(4, "Leo's notes", 'Individual · 5 min', 5, A('EX missing · 1 look into  2 damaged  3 a refund  4 a goodwill gesture  5 sort it out') + X('WATCH OUT', '<i>look into</i> and <i>sort out</i> are phrasal verbs. With a pronoun, <i>sort out</i> splits: <i>I\'ll sort it out</i> (not <i>sort out it</i>).')),
   it(5, 'Your story', 'Pairs · 5 min', 5, "<p>Students tell a complaint story using at least five words from the table. The partner says what the company should have done.</p>"),
   bx('bc', 'Business culture · Complaining across cultures', "<p>In some cultures customers complain directly and expect a fast solution; in others, people prefer not to complain at all – they simply don't come back. A silent customer is not always a happy customer. Ask: <i>How do people complain in your country?</i></p>")]},
 '79': {'title': 'Grammar · We were loading the container when …', 'items': [
   it(6, 'Polite language and past tenses', 'Individual → pairs · 6 min', 6, A('EX bad · 1 sending  2 polite  3 longer  4 interrupts  5 while') + X('CONCEPT CHECK', "<i>We were loading the container when the system crashed.</i> Which started first? (loading) Did the loading stop? (Yes – the crash interrupted it.)")),
   it(7, 'Verbs in brackets', 'Individual · 5 min', 5, A('EX were checking · 1 was talking  2 sending  3 opened  4 were unpacking  5 seems  6 could') + X('WATCH OUT', 'State verbs (<i>be, know, seem</i>) are not usually used in the continuous form: <i>the box was damaged</i>.')),
   it(8, 'What went wrong?', 'Pairs · 5 min', 5, "<p>Students use the prompts to explain a problem politely, e.g. <i>I'm afraid we were updating the website when it crashed, so your order wasn't saved.</i></p>"),
   bx('ul', 'Polite language', "<p>Drill the softeners with a friendly fall: <i>I'm afraid … · There seems to be … · Would you mind …? · I was wondering if …</i> Remind students that in English, directness can sound rude, especially in writing.</p>")]},
 '80': {'title': 'Reading · Turning angry customers into fans', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Have you ever become a loyal customer after a problem? What did the company do?</i></p>"),
   it(9, 'The steps in order', 'Individual · 4 min', 4, A('EX Explain 3 · 1 Follow up 5  2 Listen 1  3 Offer a solution 4  4 Apologise 2') + X('FOCUS', 'Compare the five steps with LAST on p. 81. Which step does LAST leave out? (Explain and follow up.)')),
   it(10, 'a, b or c', 'Individual · 5 min', 5, A('EX b · 1 c  2 a  3 b  4 a')),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX loyal · 1 excuses  2 sincerely  3 frustrated') + X('DISCUSSION', 'Use <b>Over to you</b>. Students rank the five steps from most to least important.'))]},
 '81': {'title': 'Functional language · I completely understand', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Introduce LAST: <b>L</b>isten, <b>A</b>pologise, <b>S</b>olve, <b>T</b>hank. Students find each step in the table.</p>"),
   it(12, 'A call from Hanbit Foods', 'Individual → pairs · 6 min · Audio 7.2', 6, A('EX seems · 1 were  2 sorry  3 mind  4 understand  5 possibly') + X('FOCUS', 'Ask: <i>Which LAST steps does Leo use?</i> (Listen, Apologise, Solve – he promises to call back. Thank comes in Episode 7.)')),
   it(13, 'Sounding sympathetic', 'Individual · 4 min · Audio 7.3', 4, A('EX b · 1 b  2 a  3 a  4 b · In the app: the stressed word in 3 is <i>very</i>') + X('TIP', 'Students say the sentences with a "flat" voice and then a "warm" voice. The partner guesses which.')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 7.3', 3, "<p>Pairs repeat the sentences, then react to short complaints from the teacher: <i>My hotel room was dirty.</i> – <i>Oh, I'm really sorry about that.</i></p>"),
   it(15, 'Role-play', 'Pairs · 8 min', 8, "<p>Students use the cards. The agent must use all four LAST steps; the customer gives one point for each.</p>" + X('MIXED ABILITY', 'Weaker students keep the table open; stronger customers can be more difficult!'))]},
 '82': {'title': 'Connected · Episode 7: The wrong delivery', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> Leo hired Ji-woo in Busan. After the trade fair, Yuna at Hanbit Foods placed a small first order of Verdeo's new Korean flavours, to try them in five stores. Now the first delivery has arrived in Seoul …</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Elicit possible problems: late, damaged, wrong products, wrong price. Students vote.</p>"),
   it(17, 'The events in order', 'Individual · 4 min · Audio 7.4', 4, A('EX The labels were swapped 2 · 1 Emma offered air freight 5  2 Ji-woo checked the boxes 4  3 The system crashed 1  4 Leo phoned Yuna 6  5 The Lisbon customer called Diego 3')),
   it(18, 'a, b or c', 'Individual · 5 min · Audio 7.4', 5, A('EX c (in Santos) · 1 a (forty)  2 b (on Wednesday)  3 c (Nordhaven)  4 a (he is honest)')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX loading · 1 noticed  2 happened  3 patient  4 out  5 fix')),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: Leo uses LAST – he thanks Yuna, explains honestly, solves the problem fast and adds a goodwill gesture with humour. Ask: <i>Would you buy from Verdeo again?</i></p>")]},
 '83': {'title': 'Writing · A reply to a complaint', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What makes you angrier: a slow reply or a bad reply?</i></p>"),
   it(21, 'The email in order', 'Individual · 3 min', 3, A('EX 4 (solution) · then from the top: 2 (apology)  5 (closing)  3 (explanation)  1 (thanks)') + X('FOCUS', 'Students name the five parts: thanks, apology, explanation, solution, closing. They use the same order in activity 23.')),
   it(22, 'Informal → formal', 'Individual · 4 min', 4, A('EX Thank you for letting us know about … · 1 We have looked into the matter.  2 Please do not hesitate to contact me.  3 I am very sorry for the inconvenience.  4 As a goodwill gesture, …') + X('TIP', 'Ask: <i>Which informal phrases would be fine in a phone call with a colleague?</i>')),
   it(23, 'Write a reply', 'Individual · 15 min', 15, "<p>Students reply to the customer's email. They write 120–150 words in five parts. Can be set as homework.</p>" + X('ASSESSMENT', 'Content (thanks, apology, explanation, solution) · Language (polite forms, past tenses) · Organisation · Tone (sincere, no excuses). Mark out of 5 each.') + X('MODEL ANSWER', "Dear Mr Alves, Thank you for your email and for letting us know about the problem with your hotel booking. I am very sorry for the inconvenience. We have looked into the matter: while our system was updating on 3 March, some bookings were saved twice, and yours was one of them. We have now refunded the second payment, and you will see it in your account within five days. As a goodwill gesture, we would like to offer you a free breakfast on your next stay. Thank you again for your patience. Please do not hesitate to contact me if you have any questions. Kind regards, Laura Pinto, Customer Care"))]},
 '84': {'title': 'Real-world task · The complaints desk', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Read the scenario. Students work in pairs: customer and agent. Hand out the complaint cards (Photocopiable 13).</p>"),
   it(24, 'Prepare', 'Pairs · 6 min', 6, "<p>Customers prepare the story (what happened, how they feel, what they want). Agents prepare useful phrases for each LAST step.</p>"),
   it(25, 'Role-play', 'Pairs · 12 min', 12, "<p>Three calls, four minutes each. Students change roles after each call.</p>" + X('MIXED ABILITY', 'Give weaker students the "polite customer" cards and stronger students the "angry customer" cards.')),
   it(26, 'Follow up', 'Individual · 4 min', 4, "<p>Agents write two or three sentences to one customer: check that the solution worked and offer more help. Customers read the message they get. Does it sound sincere?</p>"),
   it(27, 'Feedback', 'Pairs · 4 min', 4, "<p>Customers tick what their agent did in each call and say if they would buy from the company again – and why. Finish with the best and worst phrases heard by the teacher.</p>")]},
 '85': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> One student makes a complaint in one sentence; the partner answers with all four LAST steps.</p><p><b>Self-assessment.</b> Students complete the table honestly. In the app, they get tips for anything marked <i>Not yet</i>.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 13</b> (complaint cards) to repeat the task and <b>Photocopiable 14</b> (Polite or not? match-up) for grammar practice. The Unit 7 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 13 · Real-world task (SB p. 84)', 'Complaint cards', 'Cut out the cards. Customers take a card; agents use the LAST steps.',
   [('Customer A · polite', 'Your new laptop arrived yesterday, but the screen is cracked. You need it for a trip on Monday.', "I'm afraid … · I was wondering if …"),
    ('Customer B · angry', 'The hotel cancelled your room for a conference night. You found out at 11 p.m. at reception.', "This is the second time … · I'd like to speak to …"),
    ('Customer C · confused', 'You were charged €240 instead of €24 for a taxi booked through an app.', 'There seems to be a mistake …'),
    ('Agent card', 'Listen – Apologise – Solve – Thank. Explain what went wrong with the Past Continuous and Past Simple.', 'I completely understand. · While we were …, …')]),
 'b': ('Photocopiable 14 · Grammar (after SB p. 79)', 'Polite or not? match-up', 'Cut up the cards. Students match each direct sentence with its polite version.',
   [('Send me the invoice.', 'Would you mind sending me the invoice?'),
    ('Call me back.', 'I was wondering if you could call me back.'),
    ('Your order is wrong.', "I'm afraid there seems to be a problem with your order."),
    ('Check the address.', 'Could you possibly check the address?'),
    ('We lost your parcel.', "I'm afraid your parcel seems to be missing."),
    ('Wait.', 'Would you mind waiting a moment?'),
    ('You paid twice.', 'It seems you were charged twice.'),
    ('Tell me your number.', 'Could I have your order number, please?'),
    ('No.', "I'm afraid that won't be possible."),
    ('Answer by Friday.', "I'd be grateful if you could reply by Friday.")]),
}

TEST = {
 'title': 'Customer Service',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ["The printer is ___ – it doesn't work.",
    'Two boxes were ___ during transport.',
    "We'll give you a full ___ of €49.",
    "The screen is cracked, so we'll send you a ___ tomorrow.",
    "I'll look ___ it and call you back.",
    "Don't worry, we'll sort it ___.",
    'As a goodwill ___, delivery is free.',
    'I want to make a ___ about the service.'],
   'faulty · damaged · refund · replacement · into · out · gesture · complaint'),
 'B': ('Grammar', 'Underline the correct option in each sentence.', 10,
   ['The system crashed while we (were printing / printed) the labels.',
    'When I (was opening / opened) the box, I saw the problem.',
    'Would you mind (to wait / waiting)?',
    'I was wondering (if / that) you could help.',
    "I'm afraid there (is seeming / seems) to be a mistake.",
    'We (unpacked / were unpacking) the boxes when we noticed the labels.',
    'Could you (possibly / possible) call me back?',
    'Sorry, I (was talking / talked) to another customer when you called.',
    'The box (was / was being) already damaged.',
    "I'd be grateful if you (can / could) reply soon."],
   'were printing · opened · waiting · if · seems · were unpacking · possibly · was talking · was · could'),
 'C': ('Functional language', 'Complete the expressions.', 6,
   ["I'm really ___ about that.",
    'I completely ___.',
    'That must be very ___.',
    'Let me ___ it out for you.',
    'Thank you for your ___.',
    "It won't ___ again."],
   'sorry · understand · frustrating · sort · patience · happen'),
 'D': ('Reading', 'Read SB p. 80 again. True (T) or false (F)?', 6,
   ['Customers who complain still care.',
    'You should interrupt to offer a quick solution.',
    '"We\'re sorry if you were unhappy" is a good apology.',
    'Customers want excuses.',
    'Good agents follow up after a week.',
    'Silence never works.'],
   '1 T  2 F – listen without interrupting  3 F – it does not admit a mistake  4 F – they want to understand  5 T  6 T'),
 'E': ('Writing', 'Write a reply (120–150 words) to a customer whose online order arrived a week late and damaged.', 10),
 'writing_crit': [('Content', 'Thanks, apology, explanation, solution', 3), ('Language', 'Polite forms; past tenses', 3), ('Vocabulary', 'Problems and solutions', 2), ('Organisation', 'Clear parts; 120–150 words', 2)],
 'model': 'Dear Ms Park, Thank you for your email about order 5521, and I am very sorry for the inconvenience. We have looked into the matter. While our warehouse was moving to a new building last week, some orders were delayed, and yours was also damaged during transport. We will send you a replacement today by express delivery, and you will receive it tomorrow. You do not need to return the damaged items. As a goodwill gesture, we have added a 15% discount to your account. We have also changed our packing process so that this does not happen again. Thank you again for your patience. Please do not hesitate to contact me directly if you have any questions. Kind regards, Tom Reyes, Customer Care',
}
