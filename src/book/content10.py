"""Unit 10 · app data and Teacher's Book notes."""
from content4 import gap, quiz, cando, TF, A, X, it, bx

YN = ['Yes', 'No']

def E(d, eg):
    d['eg'] = eg
    return d

TRACKS = [
 {'id': '10.1', 'title': 'Preparing the negotiation', 'src': '', 'script':
  "RAFAEL: OK, Leo. GoMart. What's our bottom line?\n"
  "LEO: Our cost is about 1,250 won per bar, including shipping. So I'd say 1,300 is the minimum.\n"
  "RAFAEL: Agreed. What do they want?\n"
  "LEO: Ms Han wants a low price, of course. And she'll probably ask for exclusivity in convenience stores.\n"
  "RAFAEL: And our alternative? If there's no deal?\n"
  "LEO: We stay with Hanbit. It's not bad – sales are growing every month.\n"
  "RAFAEL: Good. So we don't need this deal. That makes us stronger. What can we offer if they push on price?\n"
  "LEO: Faster delivery, a marketing budget for the launch, maybe longer payment terms.\n"
  "RAFAEL: Fine. But remember: never give without getting something back."},
 {'id': '10.2', 'title': 'Making proposals', 'src': '', 'script':
  "MS HAN: We've looked at your proposal. 1,500 won is too high. We'd like 1,200.\n"
  "LEO: I understand. But if we sold at 1,200, we'd lose money on every bar.\n"
  "MS HAN: Then what can you do?\n"
  "RAFAEL: What if we looked at the volume? If you ordered 30,000 bars a month, we could go down to 1,400.\n"
  "MS HAN: 30,000 is a lot for a new brand. What about 20,000 at 1,350?\n"
  "LEO: 1,350 might be possible, as long as you agree to a twelve-month contract.\n"
  "MS HAN: Twelve months … only if you give us exclusivity in convenience stores.\n"
  "RAFAEL: Exclusivity is a big step. We'd need to discuss it with our CEO."},
 {'id': '10.3', 'title': 'Tentative intonation', 'src': '', 'script':
  "You hear each sentence twice (a and b). One version is flat and direct; the other is soft and tentative, with a rising-falling voice.\n"
  "EX a (flat) We were hoping for something a little lower. b (tentative) We were hoping for something a little lower.\n"
  "1 a (tentative) That might be a bit difficult for us. b (flat) That might be a bit difficult for us.\n"
  "2 a (tentative) Would you consider a longer contract? b (flat) Would you consider a longer contract?\n"
  "3 a (flat) I'm not sure we could agree to that. b (tentative) I'm not sure we could agree to that.\n"
  "4 a (flat) Perhaps we could meet in the middle? b (tentative) Perhaps we could meet in the middle?"},
 {'id': '10.4', 'title': 'Connected · Ep. 10: Final offer', 'src': '', 'script':
  "MS HAN: Good morning. Let's finish this today. Exclusivity: yes or no?\n"
  "LEO: We talked to Marina. We can offer exclusivity in convenience stores for twelve months – if you give our bars a place by the till in every store.\n"
  "MS HAN: By the till? That space is very expensive.\n"
  "RAFAEL: We know. But if the bars were by the till, sales would be much higher. That's good for you too.\n"
  "MS HAN: Hm. In five hundred stores, yes. Not four thousand.\n"
  "LEO: Two thousand.\n"
  "MS HAN: One thousand. And the price is 1,300.\n"
  "RAFAEL: I'm sorry, Ms Han. 1,300 is too low with exclusivity. 1,350 is our final offer.\n"
  "MS HAN: Then I don't think we have a deal.\n"
  "LEO: That's a pity. Can I ask what's really important for you here? Is it the price, or the risk?\n"
  "MS HAN: … The risk. If a new brand doesn't sell, my stores lose money.\n"
  "LEO: OK. So what if we shared the risk? If the bars don't sell in the first three months, we'll take back the unsold stock. At no cost to you.\n"
  "MS HAN: You would take back the stock?\n"
  "LEO: We would. We believe in this product.\n"
  "MS HAN: … 1,350, one thousand stores by the till, exclusivity for twelve months, and you take back unsold stock for three months.\n"
  "RAFAEL: Agreed.\n"
  "MS HAN: Then I think we have a deal, Mr Martins.\n"
  "LEO: Thank you, Ms Han. I'll send you a summary today.\n"
  "RAFAEL: \"Shared the risk\"? Leo, I was ready to walk away.\n"
  "LEO: I know. That's why I asked her a question first. Without that question, we'd be on the plane home now."},
]

EX = {
 'u10a1b': E(gap('1b · The negotiation plan', [('1. How much does one bar cost Verdeo? About ___ won.', ['1,250', '1250', '1.250']), ('2. Who is Verdeo negotiating with? ___', ['GoMart', 'Go Mart'])],
   note='Use the plan on page 110. Questions 3–4 are your ideas: check them in activity 2a.'), "What is Verdeo's first offer? → <b>1,500 won per bar.</b>"),
 'u10L2a': E(quiz('2a · Preparing the negotiation', [
   ('What will GoMart want?', ['free samples and a lower volume', 'a low price and exclusivity in convenience stores', 'faster delivery only'], 1),
   ("What is Verdeo's alternative if there's no deal?", ['stop selling in Korea', 'find another chain', 'stay with Hanbit'], 2),
   ('What can Verdeo offer?', ['faster delivery, a marketing budget, longer payment terms', 'a lower price and free bars', 'exclusivity in supermarkets'], 0),
   ('Why does Rafael say they are stronger?', ['Their price is low.', "They don't need the deal.", 'Ms Han likes them.'], 1)],
   note='Listen to Rafael and Leo and choose the correct answer.', audio='10.1'), "Verdeo's bottom line → <b>1,300 won per bar</b>"),
 'u10a3': E(gap('3 · Negotiating', [('1. volume → ___', ['g']), ('2. bottom line → ___', ['a']), ('3. concession → ___', ['f']),
   ('4. counter-offer → ___', ['b']), ('5. deadlock → ___', ['h']), ('6. compromise → ___', ['d']), ('7. walk away → ___', ['e'])],
   note='a the lowest you can accept · b a new offer in reply · c the conditions of an agreement · d both sides accept less · e stop without a deal · f something you agree to give · g the amount in an order · h nobody will change position'),
   'terms → <b>c</b> (the conditions of an agreement)'),
 'u10a4': E(gap("4 · Rafael's notes", [('They want ___ in convenience stores.', ['exclusivity']),
   ("We can't go below our bottom ___.", ['line']), ('We made one ___: longer payment terms.', ['concession']),
   ('Talks reached a ___ over price.', ['deadlock']), ('Tomorrow: find a ___-win deal!', ['win'])]),
   'Their first offer was too low, so we made a ___-offer. → <b>counter</b>'),
 'u10a6': E(quiz('6 · First or second conditional?', [
   ('In "If we sold at 1,200", the situation is …', ['real', 'imaginary'], 1),
   ('In the second conditional, if is followed by the …', ['Past Simple', 'Present Simple'], 0),
   ('In the other part of the sentence, we use …', ['will', 'would or could'], 1),
   ('Negotiators often use the second conditional because it sounds …', ['more direct', 'softer'], 1),
   ('"Unless" means …', ['if not', 'if'], 0)],
   note='Look at the table on page 113.'), 'In the first sentence, the situation is … → <b>real and possible</b>'),
 'u10a7': E(quiz('7 · Choose the correct form', [
   ('If you order today, we ___ deliver on Monday.', ['would', 'will'], 1),
   ('What would you do if they ___ no?', ['said', 'say'], 0),
   ("If I ___ you, I'd accept the offer.", ['am', 'were'], 1),
   ("We won't agree ___ the price is right.", ['if', 'unless'], 1),
   ('If we had more time, we ___ test the product first.', ['would', 'will'], 0),
   ('We can deliver weekly as ___ as you pay within 30 days.', ['long', 'soon'], 0)]), 'If we ___ a longer contract, we could lower the price. → <b>signed</b>'),
 'u10a9': E(gap('9 · Four rules of win-win negotiation', [('People and problems → rule ___', ['4']), ('Interests, not positions → rule ___', ['2']), ('Never give without getting → rule ___', ['3'])],
   note='Write the number of the rule (1–4).'), 'Know your alternative → rule <b>1</b>'),
 'u10a10': E(quiz('10 · Four rules of win-win negotiation', [
   ('In rule 3, what should every concession have?', ['a price', 'no conditions', 'a deadline'], 0),
   ('In rule 1, why is a strong BATNA useful?', ['You can ask for more money.', "You won't accept a bad offer because you're afraid.", 'It makes negotiations shorter.'], 1),
   ('In rule 4, how should you treat the people in a negotiation?', ['hard on people, soft on problems', 'You should not talk to them.', 'hard on the problem, soft on the people'], 2),
   ('In rule 2, "Our margins are very small" is …', ['a position', 'an interest'], 1)]), 'In rule 1, what is a BATNA? → <b>What you will do if there is no deal.</b>'),
 'u10a11': E(gap('11 · Words from the text', [('the profit made on each product (2) → ___', ['margins']),
   ('full of new, clever ideas (2) → ___', ['creative']), ('with strong feelings (4) → ___', ['emotional'])]), 'the feeling of being sure about yourself (1) → <b>confidence</b>'),
 'u10a12': E(gap('12 · Making proposals', [('What ___ we looked at the volume?', ['if']),
   ('If you ___ 30,000 bars a month, we could go down to 1,400.', ['ordered']), ('1,350 might be possible, as ___ as you agree to a twelve-month contract.', ['long']),
   ('Twelve months … only ___ you give us exclusivity in convenience stores.', ['if']), ("Exclusivity is a big step. We'd ___ to discuss it with our CEO.", ['need'])], note='need · if · long · ordered · if', audio='10.2'),
   "But if we sold at 1,200, we'd ___ money on every bar. → <b>lose</b>"),
 'u10L13': E(quiz('13 · Tentative intonation', [
   ('1. That might be a bit difficult for us.', ['a', 'b'], 0), ('2. Would you consider a longer contract?', ['a', 'b'], 0),
   ("3. I'm not sure we could agree to that.", ['a', 'b'], 1), ('4. Perhaps we could meet in the middle?', ['a', 'b'], 1)],
   note='Listen. You hear each sentence twice (a and b). Which version sounds polite and tentative?', audio='10.3'), 'We were hoping for something a little lower. → <b>b</b>'),
 'u10a16': E(gap('21 · A deal summary email', [('teal → ___', ['d']), ('amber → ___', ['a']), ('purple → ___', ['e']), ('grey → ___', ['b'])],
   note='a conditions · b request for confirmation · c thanks · d what we agreed · e next steps'), 'blue → <b>c</b> (thanks)'),
 'u10a20': E(quiz('17 · Final offer', [
   ('Ms Han agrees to 4,000 stores by the till.', YN, 1), ('Rafael says 1,350 is the final offer.', YN, 0),
   ('Ms Han is worried about the risk.', YN, 0), ('Verdeo will take back unsold stock.', YN, 0), ("They don't reach a deal.", YN, 1)], audio='10.4'), 'Verdeo offers exclusivity for twelve months. → <b>Yes</b>'),
 'u10a21': E(quiz('18 · True or false?', [('They agree on 1,000 stores.', TF, 0),
   ('The final price is 1,300 won.', TF, 1), ('Rafael was ready to walk away.', TF, 0), ('Leo asked a question before making a new offer.', TF, 0)], audio='10.4'), 'The space by the till is cheap. → <b>False</b>'),
 'u10a22': E(gap('19 · What they say', [('1,350 is our ___ offer.', ['final']),
   ("Can I ask what's really ___ for you here?", ['important']), ('So what ___ we shared the risk?', ['if']),
   ("If the bars don't sell, we'll take ___ the unsold stock.", ['back']), ("Without that question, we'd ___ on the plane home now.", ['be'])]), 'If the bars were by the till, sales ___ be much higher. → <b>would</b>'),
 'u10can': cando('In a nutshell · Unit 10', ['prepare a negotiation: my bottom line, interests and alternative.', 'make proposals and counter-offers.', 'use first and second conditionals to bargain.',
   'make concessions and get something back.', 'deal with deadlock politely, with tentative language.', 'close a deal and summarise it in writing.']),
}

OVERVIEW = {
 'lead': 'Students learn to prepare a negotiation, make proposals and counter-offers, bargain with first and second conditionals, make concessions, deal with deadlock using tentative language and close a deal.',
 'glance': [('Topic', 'Negotiating deals with partners and customers'),
   ('Vocabulary', 'Negotiation: terms, volume, bottom line, concession, counter-offer, deadlock, compromise, walk away …'),
   ('Grammar', 'Second conditional · first vs second conditional · as long as, unless'),
   ('Functional language', 'Making proposals; bargaining and conceding; closing a deal'), ('Pronunciation', 'Tentative intonation'),
   ('Reading', 'Four rules of win-win negotiation'),
   ('Listening', '10.1 Preparing the negotiation · 10.2 Making proposals · 10.3 Tentative intonation · 10.4 Connected, Episode 10'),
   ('Writing', 'A deal summary email (120–150 words)'), ('Real-world task', 'Negotiate a supply deal'),
   ('CEFR (B1+)', 'Can take part in a simple negotiation on a familiar matter, making and responding to proposals; can use conditional sentences to keep offers polite; can summarise the main points of an agreement in writing.')],
 'plan': [('Lesson 1', 'Opener (pp. 110–111) · Vocabulary (p. 112) · Grammar (p. 113)'), ('Lesson 2', 'Reading (p. 114) · Functional language and pronunciation (p. 115) · Connected, Episode 10: activities 16–17 (p. 116)'),
   ('Lesson 3', 'Connected: activities 18–20 · Writing (p. 117) · Real-world task (p. 118) · In a nutshell (p. 119)')],
 'short': 'Set the reading (p. 114) and the deal summary (activity 23) as homework. Shorten the real-world task to one round.',
 'before': ['Print Photocopiable 19 (supplier and buyer role cards) for the real-world task.', 'Think of an everyday negotiation you had (buying a car, a flat, a salary) to tell the class.', 'Have a timer ready – negotiations need deadlines!'],
 'warmer': ('Warmer · Everyday deals', '<p>Ask: <i>When did you last negotiate something – at a market, with a landlord, with your children?</i> Pairs share. Who got the better deal? How?</p>'),
}

PAGES = {
 '110': {'title': "Opener · Let's make a deal", 'items': [
   it('1a', 'Look at the photo', 'Pairs · 3 min', 3, "<p>Elicit: a negotiation, two teams, a contract, a handshake. Ask: <i>Who looks more confident? Why?</i></p>"),
   it('1b', 'Read the plan', 'Individual · 3 min', 3, A('EX 1,500 won per bar · 1 about 1,250 won  2 GoMart  3–4 open answers – students check in 2a') + X('FOCUS', 'Pre-teach <i>bottom line</i> and <i>exclusivity</i>. Ask: <i>Why is our first offer higher than our bottom line?</i>')),
   it('1c', 'Your experience', 'Pairs · 4 min', 4, "<p>Students talk about a negotiation they had. Collect tips on the board.</p>")]},
 '111': {'title': 'Opener · Before the meeting', 'items': [
   it('2a', 'Listen and complete', 'Individual · 6 min · Audio 10.1', 6, A('EX bottom line 1,300 won per bar · GoMart will want: a low price and exclusivity in convenience stores · alternative: stay with Hanbit · we can offer: faster delivery, a marketing budget, longer payment terms')),
   it('2b', 'Discuss', 'Pairs · 4 min', 4, "<p>Ask: <i>Why is a good alternative so important?</i> (You don't need the deal, so you can say no.) This prepares the reading.</p>")]},
 '112': {'title': 'Vocabulary · Negotiation', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Go through the table. Students act out <i>walk away</i>, <i>deadlock</i> and <i>seal the deal</i>.</p>"),
   it(3, 'Match', 'Individual · 4 min', 4, A('EX terms c · 1 g  2 a  3 f  4 b  5 h  6 d  7 e')),
   it(4, "Rafael's notes", 'Individual · 5 min', 5, A('EX counter · 1 exclusivity  2 line  3 concession  4 deadlock  5 win')),
   it(5, 'A deal', 'Pairs · 5 min', 5, "<p>Students describe a deal (buying a car, renting a flat) with five words from the table.</p>"),
   bx('bc', "Business culture · When yes doesn't mean yes", "<p>In some cultures, <i>yes</i> can mean <i>I hear you</i> or <i>I understand</i>, not <i>I agree</i>. People may avoid saying no directly to protect the relationship. Check agreement with open questions and a written summary.</p>")]},
 '113': {'title': 'Grammar · If we sold at 1,200, …', 'items': [
   it(6, 'First or second conditional?', 'Individual → pairs · 6 min', 6, A('EX real and possible · 1 imaginary  2 Past Simple  3 would or could  4 softer  5 if not') + X('CONCEPT CHECK', "<i>If we sold at 1,200, we'd lose money.</i> Are they selling at 1,200? (No.) Will they? (Probably not – it's imaginary.)")),
   it(7, 'Choose the correct form', 'Individual · 5 min', 5, A('EX signed · 1 will  2 said  3 were  4 unless  5 would  6 long')),
   it(8, 'Bargain', 'Pairs · 5 min', 5, "<p>Students bargain over the items on the card with first and second conditionals. Each proposal must ask for something back.</p>"),
   bx('ul', 'Softening', "<p>The second conditional makes proposals softer: <i>If you ordered more, we could …</i> sounds more open than <i>If you order more, we'll …</i>. Add <i>might, could, perhaps</i> for even softer language.</p>")]},
 '114': {'title': 'Reading · Four rules of win-win negotiation', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>What is a win-win deal? Can both sides really win?</i></p>"),
   it(9, 'Rules', 'Individual · 4 min', 4, A('EX Know your alternative 1 · 1 People and problems 4  2 Interests, not positions 2  3 Never give without getting 3')),
   it(10, 'Answer the questions', 'Individual · 5 min', 5, A("EX what you will do if there is no deal · 1 a price  2 You won't accept a bad offer because you're afraid.  3 hard on the problem, soft on the people  4 an interest")),
   it(11, 'Find the words', 'Individual · 4 min', 4, A('EX confidence · 1 margins  2 creative  3 emotional'))]},
 '115': {'title': 'Functional language · What if we …?', 'items': [
   it('', '', '', 0, "<p><b>Useful language.</b> Go through the table. Ask students to find the phrases that ask for something back.</p>"),
   it(12, 'Making proposals', 'Individual → pairs · 6 min · Audio 10.2', 6, A('EX lose · 1 if  2 ordered  3 long  4 if  5 need')),
   it(13, 'Tentative intonation', 'Individual · 4 min · Audio 10.3', 4, A('EX b · 1 a  2 a  3 b  4 b') + X('TIP', 'Students say <i>We want a lower price</i> and then <i>We were hoping for something a little lower</i>. Which would make them say yes?')),
   it(14, 'Repeat', 'Pairs · 3 min · Audio 10.3', 3, "<p>Pairs soften direct sentences from the teacher: <i>That's too expensive.</i> → <i>That might be a bit expensive for us.</i></p>"),
   it(15, 'Mini-negotiation', 'Pairs · 8 min', 8, "<p>Students negotiate a used bike or a holiday flat with the cards. They must make two proposals and one concession.</p>")]},
 '116': {'title': 'Connected · Episode 10: Final offer', 'items': [
   it('', '', '', 0, "<p><b>The story so far.</b> After Minji's video went viral, GoMart's Ms Han invited Leo to pitch. Rafael has flown in from São Paulo, and now he and Leo are negotiating the contract for 4,000 convenience stores.</p>"),
   it(16, 'Predict', 'Pairs · 3 min', 3, "<p>Students predict the result: deal, no deal, or a surprise?</p>"),
   it(17, 'Final offer', 'Individual · 4 min · Audio 10.4', 4, A('EX ✓ · Yes: 2, 3, 4 · No: 1 (1,000 stores), 5 (they reach a deal)')),
   it(18, 'True or false?', 'Individual · 5 min · Audio 10.4', 5, A('EX F – very expensive · 1 T  2 F – 1,350  3 T  4 T')),
   it(19, 'What they say', 'Individual · 4 min', 4, A('EX would · 1 final  2 important  3 if  4 back  5 be') + X('LANGUAGE NOTE', "<i>Without that question, we'd be on the plane home now</i>: <i>would</i> for an imaginary situation, with no <i>if</i>-clause.")),
   it(20, 'Discuss', 'Groups · 5 min', 5, "<p>Possible ideas: Leo asked about the real interest (risk) and found a creative solution; both sides gave something.</p>")]},
 '117': {'title': 'Writing · A deal summary', 'items': [
   it('', '', '', 0, "<p><b>Lead-in.</b> Ask: <i>Why should you summarise a deal in writing on the same day?</i> (No misunderstandings – especially across cultures.)</p>"),
   it(21, 'Match the colours', 'Individual · 3 min', 3, A('EX blue c · teal d · amber a · purple e · grey b')),
   it(22, 'Conditions', 'Pairs · 4 min', 4, A('Verdeo will take back the stock at the original price provided that the bars remain unsold after 90 days.')),
   it(23, 'Write a summary', 'Individual · 15 min', 15, "<p>Students write 120–150 words from the notes. Can be set as homework.</p>" + X('MODEL ANSWER', "Dear Ms Rossi, Thank you for a very productive meeting today. Here is a summary of what we agreed. Price: €4.20 per unit. Volume: 5,000 units a month for 18 months. Delivery: every two weeks to your Milan warehouse. Payment: within 45 days. As long as monthly orders stay above 5,000 units, we will cover the cost of in-store displays. Our legal team will send you the contract by Friday 14 March. Could you please confirm that this summary is correct? Kind regards, Pedro Lima"))]},
 '118': {'title': 'Real-world task · Negotiate a supply deal', 'items': [
   it('', '', '', 0, "<p><b>Set up.</b> Pairs: supplier and buyer. Hand out the role cards (Photocopiable 19). Give ten minutes for the negotiation.</p>"),
   it(24, 'Prepare', 'Individual · 8 min', 8, "<p>Students note their bottom line, their interests, their alternative and three things they can offer.</p>"),
   it(25, 'Negotiate', 'Pairs · 10 min', 10, "<p>Stop all negotiations after ten minutes – deadlines create pressure!</p>"),
   it(26, 'Compare', 'Whole class · 7 min', 7, "<p>Pairs write their deal on the board. Who got the best deal? Was it win-win?</p>")]},
 '119': {'title': 'In a nutshell · Review and self-assessment', 'items': [
   it('', '', '', 0, "<p><b>Language review.</b> Students make one proposal and one concession about their lesson time or homework!</p><p><b>Self-assessment.</b> Students complete the table honestly.</p>"),
   bx('st', 'Revision and testing', "<p>Use <b>Photocopiable 19</b> (role cards) to repeat the task and <b>Photocopiable 20</b> (Conditional match-up) for grammar practice. The Unit 10 test follows the photocopiables.</p>")]},
}

PHOTOCOPIABLES = {
 'a': ('Photocopiable 19 · Real-world task (SB p. 118)', 'Negotiation role cards', 'Cut out the cards. Give each pair one supplier card and one buyer card.',
   [('Supplier · Coffee roaster', 'You sell coffee beans to a café chain. Your price: €18/kg. Bottom line: €15. Alternative: a supermarket offered €14.', 'If you ordered more, we could … · as long as …'),
    ('Buyer · Café chain', 'You need 500 kg a month. Budget: €14–16/kg. You want delivery every week and 60-day payment.', "We were hoping for … · What if we …?"),
    ('Supplier · Software', 'Licence: €40 per user per month. Bottom line: €32. You want a 2-year contract.', "That might be possible, provided that …"),
    ('Buyer · Bank', '300 users. Budget: €30–35. You want free training and 1-year contract.', "I'm not sure we could agree to that.")]),
 'b': ('Photocopiable 20 · Grammar (after SB p. 113)', 'Conditional match-up', 'Cut up the cards. Students match the two halves and say if each is first or second conditional.',
   [('If you order today,', "we'll deliver on Monday."), ('If we sold at that price,', "we'd lose money."), ('If I were you,', "I'd accept the offer."),
    ("We won't sign", 'unless the price is right.'), ('If you ordered 30,000 bars,', 'we could go down to 1,400.'), ('We can deliver weekly', 'as long as you pay in 30 days.'),
    ('What would you do', 'if they said no?'), ('If they agree,', "we'll sign next week."), ('If we had more time,', "we'd test it first."), ('If you increase the volume,', 'we can lower the price.')]),
}

TEST = {
 'title': 'Negotiating',
 'A': ('Vocabulary', 'Complete with one word in each gap.', 8,
   ["Let's go through the ___ of the contract.", 'The price depends on the ___.', 'Our bottom ___ is 1,300 won.', 'We made a ___ on delivery.',
    'They rejected our price and made a ___-offer.', 'If the price is too low, we\'ll walk ___.', 'We reached a ___ – both sides gave something.', 'We sealed the ___ with a handshake.'],
   'terms · volume · line · concession · counter · away · compromise · deal'),
 'B': ('Grammar', 'Choose the correct form.', 10,
   ['If you (order / ordered) today, we\'ll deliver tomorrow.', "If we sold cheaper, we ('ll / 'd) lose money.", 'If I (were / am) you, I\'d say yes.', 'What would you do if they (refuse / refused)?',
    "We won't sign (unless / if) the price is right.", 'If they (agree / agreed), we\'ll start in May.', 'As long (as / that) you pay in 30 days, we can do it.',
    'If we (had / have) more time, we\'d test it.', "If you increase the volume, we (can / could) lower the price.", 'If it (was / is) possible, we would deliver weekly.'],
   "order · 'd · were · refused · unless · agree · as · had · can · was"),
 'C': ('Functional language', 'Complete the negotiating expressions.', 6,
   ['What ___ we delivered every two weeks?', 'We were ___ for something a little lower.', "That's our final ___.", 'Perhaps we could meet in the ___?', "I'm afraid that would be ___ for us.", 'So, to ___ up what we agreed …'],
   'if · hoping · offer · middle · difficult · sum'),
 'D': ('Reading', 'Read SB p. 114 again. True (T) or false (F)?', 6,
   ['BATNA is your first offer.', 'A strong BATNA gives you confidence.', 'A position is why people want something.',
    'Understanding interests helps find creative solutions.', 'Every concession should be free.', 'A good relationship can be worth more than one percent.'],
   '1 F – your best alternative if there is no deal  2 T  3 F – that is an interest  4 T  5 F – it should have a price  6 T'),
 'E': ('Writing', 'Write a deal summary email (120–150 words) after a negotiation with a new supplier: what you agreed, the conditions and the next steps.', 10),
 'writing_crit': [('Content', 'Thanks, agreement, conditions, next steps', 3), ('Language', 'Conditionals; as long as, unless', 3), ('Vocabulary', 'Negotiation vocabulary', 2), ('Organisation', 'Clear parts; request for confirmation', 2)],
 'model': "Dear Mr Kim, Thank you for an excellent meeting today. I am writing to confirm what we agreed. Price: $2.10 per unit for the first 12 months. Volume: at least 8,000 units per month. Delivery: weekly, to our Busan warehouse. Payment: within 30 days of each invoice. If monthly orders go above 12,000 units, the price will fall to $1.95. We will not change the price unless raw material costs rise by more than 10%. Our team will send you the draft contract by Monday 3 March. Could you please confirm that this summary is correct? Best regards, Ana Silva",
}
