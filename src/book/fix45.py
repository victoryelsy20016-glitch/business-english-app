"""Units 4–5: changes to the app data and the Teacher's notes after v296.
Units 4 and 5 were first built from content4.py / content5.py, but later corrections were made straight in book.js and
teacher.js, so those files are now the source. Every change here replaces a whole exercise or a whole note, so
integrate45.py can run any number of times."""
import re

def gap(title, items, note=None, audio=None, eg=None):
    d = {'title': title, 'type': 'gap', 'items': [{'q': q, 'answer': a} for q, a in items]}
    if note: d['note'] = note
    if audio: d['audio'] = audio
    if eg: d['eg'] = eg
    return d

def quiz(title, items, note=None, audio=None, eg=None):
    d = {'title': title, 'type': 'quiz', 'items': [{'q': q, 'options': o, 'answer': a} for q, o, a in items]}
    if note: d['note'] = note
    if audio: d['audio'] = audio
    if eg: d['eg'] = eg
    return d

TF = ['True', 'False']
P = ' → paragraph ___'

# ---- v297 · Unit 4 variety: 7 find the mistake (G3) · 9 headings mixed · 10 a/b/c (L6) · 12 order the lines (F2)
#      · 17 EX · 18 a/b/c (E2) · 21 phrases from the box (W5) · 22 informal → formal (W4)
_W5 = ['We decided to test', "Please let me know if I've missed anything", 'Our next meeting is on', "Here's a quick summary", 'We agreed to launch']
_W4 = ['prepare a new budget by Wednesday', 'before spending any more', 'Leo: send the influencer proposal to Marina by Friday', 'organise interviews']
U4 = {
 'u4a4': gap("4 · Rafael's message", [("We didn't r___ a decision on the budget.", ['reach']), ('Marina wants to p___ it until next week.', ['postpone']),
   ("I took the m___ – they're in the shared folder.", ['minutes']), ('Please read your a___ points before Friday.', ['action']), ("Next time, let's s___ to the agenda!", ['stick'])],
   note='The first letter of each word is given. Write the whole word.', eg='Our meeting yesterday r___ over time again. → <b>ran</b>'),
 'u4a7': gap('7 · Find the mistake', [
   ('How about to move the meeting to Thursday? → ___', ['moving', 'how about moving', 'how about moving the meeting to thursday']),
   ("The launch must be in September, but we aren't sure yet. → ___", ['might', 'could', 'may', 'might be', 'could be', 'may be']),
   ("Why we don't start with the budget? → ___", ["why don't we", "why don't we start", "why don't we start with the budget", 'why do not we']),
   ("We mustn't decide today – there's no hurry. → ___", ["don't have to", 'do not have to', "we don't have to", "needn't", "don't need to"]),
   ('Will I take the minutes today? → ___', ['shall', 'shall i', 'shall i take the minutes today']),
   ('I think we can to try a 15-minute stand-up instead. → ___', ['can try', 'could try', 'can', 'could', 'i think we can try a 15-minute stand-up instead', 'i think we could try a 15-minute stand-up instead'])],
   note='Each sentence has one mistake. Write the correct word or words.', eg='We should to send the agenda the day before. → We <b>should send</b> the agenda the day before.'),
 'u4a9': gap('9 · Fewer, shorter, better', [('Always end with tasks' + P, ['e']), ('The problem' + P, ['a']), ('Everyone speaks' + P, ['d']), ('No agenda, no meeting' + P, ['b'])],
   note='Write the letter of the paragraph (A–E).', eg='Keep it short → paragraph <b>C</b>'),
 'u4a10': quiz('10 · How Verdeo fixed its meetings', [
   ('If there is no agenda, people can …', ['cancel the meeting', 'write one', 'decline the invitation'], 2),
   ('Production teams stand up so that …', ['nobody talks for too long', 'they can see the machines', 'the boss can speak first'], 0),
   ('The most senior person speaks last because …', ['they are often late', "junior staff won't share ideas otherwise", 'they take the minutes'], 1),
   ('Since the experiment, meeting time has …', ['gone down by 40%', 'gone up by 40%', 'stayed the same'], 0)],
   note='Choose the correct answer: a, b or c.', eg='A year ago, the managers spent about … in meetings. → <b>fifteen hours a week</b>'),
 'u4a12': gap("12 · Leo's team meeting", [("LEO: That's a good point. Why don't we test two designs with Korean customers? → ___", ['6']),
   ('LEO: So, the packaging for Korea. What do you think, Bia? → ___', ['1']), ('BIA: OK. So, to sum up: two designs, one online test, then we decide. → ___', ['7']),
   ('CAIO: Sorry. Can I just come in here? In Korea, green is everywhere on snacks. → ___', ['3']), ('CAIO: I see what you mean, but we need to stand out on the shelf. → ___', ['5']),
   ("BIA: I think we should use green. It's our brand colour and – → ___", ['2'])],
   note='Number the lines in the correct order (1 = first, 7 = last). Then listen and check.', audio='4.2', eg='BIA: Could I just finish? Green shows that the bars are plant-based. → <b>4</b>'),
 'u4a16': quiz("21 · Rafael's follow-up email", [("Thanks for a really useful meeting this morning. (1) ___.", _W5, 3),
   ('(2) ___ in Seoul first, in November, rather than across the whole country.', _W5, 4), ('(3) ___ one influencer for one month before spending any more.', _W5, 0),
   ('(4) ___ Tuesday 20 May at 9.30.', _W5, 2), ('(5) ___. Best, Rafael', _W5, 1)],
   note='Choose the phrase from the box for each gap.', eg='Hi everyone, ___ this morning. → <b>Thanks for a really useful meeting</b>'),
 'u4w22': quiz('22 · Informal → formal', [('before we spend more money', _W4, 1), ('set up the interviews', _W4, 3), ('get the new budget ready by Wed', _W4, 0),
   ('Leo – influencer thing to Marina by Fri', _W4, 2)],
   note="Rafael's first notes were too informal. Which phrase from his email did he use instead?", eg='instead of the whole country → <b>rather than across the whole country</b>'),
 'u4a20': quiz('17 · What do they decide?', [('to launch in all of Korea in September', ['Yes, they decide this', 'No'], 1), ('to test one influencer for a month', ['Yes, they decide this', 'No'], 0),
   ('to stop the TV campaign in Brazil', ['Yes, they decide this', 'No'], 1), ('to hire two marketing assistants', ['Yes, they decide this', 'No'], 1),
   ('to interview candidates in October', ['Yes, they decide this', 'No'], 0)],
   note='Listen to the episode. What do they decide?', audio='4.4', eg='to launch in Seoul first, in November → <b>Yes, they decide this</b>'),
 'u4a21': quiz('18 · Choose the correct answer', [("What is Rafael's problem with Leo's plan?", ['the budget', 'the sound', 'the time'], 0),
   ('What is Leo worried about?', ['the costs', 'the competitors', 'the influencers'], 1), ('What does Marina ask Leo to write?', ['the minutes', 'a proposal', 'an agenda'], 1),
   ("When is Rafael's new budget due?", ['by Friday', 'by Monday', 'by Wednesday'], 2), ('How does the meeting end?', ['on time', 'late', 'with a break'], 0)],
   note='Listen again. Then do activity 19.', audio='4.4b', eg='Who is taking the minutes? → <b>Rafael</b>'),
}

# ---- v299 · Unit 5: 7 verbs in brackets (G2) · 17 order the events (E3)
U5 = {
 # v302 · note on p. 54: the options are in the sentence, so the task is "underline"; answers no longer alternate
 'u5a3': quiz('3 · Bring forward, put back or call off?', [
   ("The meeting was on Monday. Now it's on Thursday. They've ___.", ['called it off', 'put it back'], 1),
   ("There's no meeting this week. They've ___.", ['brought it forward', 'called it off'], 1),
   ("Can we ___ the call by an hour? I'm stuck in traffic.", ['put back', 'bring forward'], 0),
   ('Marina has to leave at three. Can we ___ the meeting to two?', ['bring forward', 'put back'], 0)],
   note='Underline the correct option in each sentence.', eg="The call was at 3 p.m. Now it's at 1 p.m. We've <b><u>brought it forward</u></b>."),
 'u5a7': gap('7 · Future forms', [("We ___ (have) a video call with the Seoul team at 8 a.m. tomorrow. It's in the calendar.", ["'re having", 'are having', "we're having", 'we are having']),
   ('Look at the queue! We ___ (miss) the train.', ["'re going to miss", 'are going to miss', "we're going to miss", 'we are going to miss']),
   ("A) I can't find the link. B) Don't worry, ___ (send) it again.", ["i'll send", 'i will send', "'ll send", 'will send']),
   ("We've decided: we ___ (hire) two assistants next year.", ["'re going to hire", 'are going to hire', "we're going to hire", 'we are going to hire']),
   ('Hana ___ (visit) the Busan office on Monday – her train ticket is booked.', ["'s visiting", 'is visiting', "hana's visiting", 'hana is visiting']),
   ("I'm sure Hana ___ (like) the candidates.", ["'ll like", 'will like', "she'll like"])],
   note='Write the correct future form of the verb in brackets.', eg="A) The line is terrible. B) OK, ___ (call) you on your mobile. → <b>I'll call</b>"),
 'u5a20': gap('17 · Can we move the call?', [("Leo's battery starts to die. → ___", ['6']), ("Hana can't hear Leo well. → ___", ['1']), ('Hana checks the time. → ___', ['4']),
   ('Leo asks where Hana is staying. → ___', ['5']), ('Leo apologises about Thursday. → ___', ['3'])],
   note='Listen and number the events in the order you hear them (1 = first, 6 = last).', audio='5.4', eg='Leo switches off his camera. → <b>2</b>'),
}

EX = {4: U4, 5: U5}

def fix_ex(E, unit):
    E.update(EX[unit])
    return E

# ---- Teacher's notes: (unit, page, activity) → (title, meta or None, body) ----
def A(t, extra=''): return f'<div class="ans"><b class="k">ANSWERS</b>{t}</div>' + extra
def X(k, t): return f'<div class="xt"><b class="k">{k}</b>{t}</div>'
TB = {
 ('4', '44', '4'): ("Rafael's message", None, A('EX ran · 1 reach  2 postpone  3 minutes  4 action  5 stick', X('TIP', 'Each dash is one missing letter: <i>r _ _ _ _</i> = <i>reach</i>, not <i>make</i>. <i>put off</i> means the same as <i>postpone</i>, but it does not fit the letters.'))),
 ('4', '45', '7'): ('Find the mistake', 'Individual · 6 min', A("EX should to send → should send · 1 to move → moving  2 must → might / could  3 Why we don't → Why don't we  4 mustn't → don't have to  5 Will → Shall  6 can to try → can / could try",
     X('WATCH OUT', "Item 4: <i>mustn't</i> = don't do it; <i>don't have to</i> = it isn't necessary. Item 5: <i>Shall I …?</i> is an offer; <i>Will I …?</i> is not used for offers."))),
 ('4', '46', '9'): ('Headings', None, A('EX C · 1 E  2 A  3 D  4 B')),
 ('4', '46', '10'): ('Choose the correct answer', None, A('EX b · 1 c  2 a  3 b  4 a')),
 ('4', '47', '12'): ("Leo's team meeting", None, A('EX 4 · 1 6  2 1  3 7  4 3  5 5  6 2',
     X('FOCUS', "Students underline the expressions for interrupting (<i>Can I just come in here?</i>), dealing with interruptions (<i>Could I just finish?</i>) and disagreeing politely (<i>I see what you mean, but …</i>). Ask: <i>How does Leo stop the disagreement?</i> (He makes a suggestion: <i>Why don't we …?</i>)"))),
 ('4', '48', '17'): ('What do they decide?', None, A('EX ✓ to launch in Seoul first, in November · 2 ✓ to test one influencer for a month · 5 ✓ to interview candidates in October (1, 3 and 4 ✗)')),
 ('4', '48', '18'): ('Choose the correct answer', 'Individual · 5 min · Audio 4.4b', A('EX b · 1 a  2 b  3 b  4 c  5 a')),
 ('4', '49', '21'): ('Complete the email', 'Individual · 4 min', A("EX Thanks for a really useful meeting · 1 Here's a quick summary  2 We agreed to launch  3 We decided to test  4 Our next meeting is on  5 Please let me know if I've missed anything")),
 ('4', '49', '22'): ('Informal → formal', 'Individual · 4 min', A('EX rather than across the whole country · 1 before spending any more  2 organise interviews  3 prepare a new budget by Wednesday  4 Leo: send the influencer proposal to Marina by Friday',
     X('FOCUS', 'Decisions: <i>We agreed to …, We decided to …</i> – Past Simple, because the decisions are finished. Action points: name + verb + deadline (<i>Leo: send … by Friday</i>).'))),
 ('5', '55', '7'): ('Future forms', 'Individual · 6 min', A("EX I'll call · 1 're having  2 're going to miss  3 I'll send  4 're going to hire  5 is visiting  6 will like",
     X('WATCH OUT', 'Present Continuous for arrangements (1, 5: a time in the calendar, a booked ticket) · <i>going to</i> for plans already decided and for predictions from what we can see (2, 4) · <i>will</i> for decisions now, offers and opinions (EX, 3, 6).'))),
 ('5', '58', '17'): ('Order the events', 'Individual · 4 min · Audio 5.4', A('EX 2 · 1 6  2 1  3 4  4 5  5 3')),
}

def fix_teach(T):
    for (u, pg, n), (title, meta, body) in TB.items():
        for it in T[u]['pages'][pg]['items']:
            if str(it.get('n')) == n:
                it['title'] = title; it['body'] = body
                if meta: it['meta'] = meta; it['mins'] = int(re.search(r'(\d+) min', meta).group(1))
    return T
