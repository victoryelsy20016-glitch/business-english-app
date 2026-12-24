/* ===== LANGUAGE ANALYTICS · banco de ejercicios de refuerzo =====
   Preguntas extra para cada punto de SKILL_LIST (skills.js). No están en el libro: la app las usa en
   "Extra practice" (práctica de un punto) y en "Review your mistakes" (repaso espaciado de los fallos).
   Dos formatos:
     ["Pregunta con ___", "correcta", "incorrecta", "incorrecta"]   → opciones (la app las mezcla; la correcta va siempre la primera aquí)
     ["Pregunta con ___ (pista)", ["respuesta", "otra respuesta válida"]] → el alumno escribe
   NO cambies el orden de las preguntas ya publicadas ni borres ninguna: cada una se guarda por su posición.
   Para añadir más, ponlas al final de su lista.
   El vocabulario (v-u1 … v-u12) no está aquí: la app lo saca de las tarjetas de words.js.
   BANK_TIP: recordatorio de una línea que se enseña al fallar. */
const BANK_TIP = {
  "g-prs": "Present Simple: habits, routines and facts. He / she / it + -s. Questions and negatives with do / does.",
  "g-prc": "Present Continuous: am / is / are + -ing for now, this week or this month.",
  "g-ps": "Past Simple: a finished time (yesterday, last week, in 2019). Questions and negatives with did.",
  "g-pp": "Present Perfect: have / has + past participle. No finished time. For + a period, since + a starting point.",
  "g-indq": "Indirect questions: after “Could you tell me …” the word order is subject + verb, with no do / does / did.",
  "g-polite": "Would you mind + -ing · Could you + infinitive · I was wondering if you could …",
  "g-passive": "The passive: be + past participle (is made, was sent, were posted).",
  "g-modal": "How about + -ing · Why don't we / Shall we / should / could / might + infinitive without to.",
  "g-fut": "will = a decision now or a prediction · going to = a plan or what you can see coming · Present Continuous = an arrangement in the diary.",
  "g-c1": "First conditional: if / unless / when + Present Simple, will + infinitive.",
  "g-phr": "Phrasal verbs: learn the verb and its particle together. A pronoun goes in the middle: pick me up.",
  "g-pc": "Past Continuous (was / were + -ing) = the longer action. Past Simple = the short action that interrupts it.",
  "g-comp": "Short adjectives: -er than, the -est. Long adjectives: more … than, the most …. As + adjective + as.",
  "g-rep": "Reported speech: the tense moves back (is → was, will → would, saw → had seen). Say something · tell somebody something.",
  "g-c2": "Second conditional: if + Past Simple, would / could + infinitive. For imaginary or unlikely situations.",
  "g-trend": "Adjective + noun (a sharp rise) or verb + adverb (rose sharply). Rise by 10% · peak at 92,000 · a fall in costs.",
  "g-ppc": "Present Perfect Continuous: have / has been + -ing for an activity that started in the past and continues now.",
  "g-c3": "Third conditional: if + Past Perfect, would have + past participle. For an imaginary past.",
  "w-formal": "Formal writing: full forms, complete sentences, polite fixed phrases. No slang, no exclamation marks."
};
const BANK = {
  "g-prs": [
    ["Verdeo ___ about two million bars every year.", "makes", "is making", "make"],
    ["Leo usually ___ work at half past eight.", "starts", "is starting", "start"],
    ["___ Ana work in the factory?", "Does", "Is", "Do"],
    ["Rafael ___ the budget meeting every Monday.", "chairs", "is chairing", "chair"],
    ["We ___ on Saturdays. The office is closed.", "don't work", "aren't working", "doesn't work"],
    ["How often ___ you travel for work?", "do", "are", "does"],
    ["Helena ___ (not / work) on Fridays.", ["doesn't work", "does not work"]],
    ["Our Seoul office ___ (open) at nine every day.", ["opens"]],
    ["Where ___ (Diego / work)?", ["does diego work"]],
    ["Marina ___ (have) a team meeting every Friday.", ["has"]]
  ],
  "g-prc": [
    ["Leo can't talk now. He ___ a client.", "is calling", "calls", "call"],
    ["This month, Bia ___ on the Korea campaign.", "is working", "works", "work"],
    ["Look! The delivery van ___ now.", "is arriving", "arrives", "arrive"],
    ["Why ___ a suit today? – I have an interview.", "are you wearing", "do you wear", "you wear"],
    ["We ___ any new staff at the moment.", "aren't hiring", "don't hire", "not hiring"],
    ["Sales ___ fast this quarter.", "are growing", "grows", "is growing"],
    ["Hana ___ (visit) the Busan office this week.", ["is visiting", "'s visiting"]],
    ["Please be quiet. I ___ (try) to finish this report.", ["am trying", "'m trying"]],
    ["___ (you / use) this meeting room right now?", ["are you using"]],
    ["They ___ (build) a new factory near Santos this year.", ["are building", "'re building"]]
  ],
  "g-ps": [
    ["Leo ___ Verdeo in 2019.", "joined", "has joined", "joins"],
    ["We ___ the contract last Friday.", "signed", "have signed", "sign"],
    ["___ you see the email yesterday?", "Did", "Have", "Do"],
    ["She ___ to the meeting yesterday because she was ill.", "didn't come", "hasn't come", "doesn't come"],
    ["When ___ the company open its Seoul office?", "did", "has", "was"],
    ["Marina ___ in Lisbon two years ago.", "worked", "has worked", "works"],
    ["I ___ (send) the invoice on Monday.", ["sent"]],
    ["They ___ (not / reach) a decision yesterday.", ["didn't reach", "did not reach"]],
    ["Where ___ (you / meet) Yuna?", ["did you meet"]],
    ["Sales ___ (go) up by 10% last month.", ["went"]]
  ],
  "g-pp": [
    ["Leo ___ at Verdeo since 2019.", "has worked", "worked", "works"],
    ["I have never ___ a presentation in English.", "given", "gave", "give"],
    ["We ___ the report yet.", "haven't finished", "didn't finish", "don't finish"],
    ["She has worked here ___ three years.", "for", "since", "from"],
    ["They have known each other ___ 2020.", "since", "for", "from"],
    ["Rafael has just ___ the figures.", "sent", "send", "sending"],
    ["I ___ (already / read) your email.", ["have already read", "'ve already read"]],
    ["___ (you / ever / work) abroad?", ["have you ever worked"]],
    ["Hana ___ (not / arrive) yet.", ["hasn't arrived", "has not arrived"]],
    ["How long ___ (you / know) Leo?", ["have you known"]]
  ],
  "g-indq": [
    ["Could you tell me where ___?", "the meeting room is", "is the meeting room", "the meeting room it is"],
    ["Do you know what time ___?", "the call starts", "does the call start", "starts the call"],
    ["Could you tell me ___ Mr Park is in the office today?", "if", "what", "that"],
    ["I'd like to know when ___.", "the order will arrive", "will the order arrive", "will arrive the order"],
    ["Do you know how much ___?", "it costs", "does it cost", "costs it"],
    ["Can you tell me who ___?", "I should speak to", "should I speak to", "should speak I to"],
    ["Where is the canteen? → Could you tell me where ___?", ["the canteen is"]],
    ["When does the shop close? → Do you know when ___?", ["the shop closes"]],
    ["Is the report ready? → Do you know ___ the report is ready?", ["if", "whether"]],
    ["What does AOB mean? → Could you tell me what ___?", ["aob means"]]
  ],
  "g-polite": [
    ["Would you mind ___ the door?", "closing", "to close", "close"],
    ["Could you ___ me the file, please?", "send", "sending", "to send"],
    ["I was wondering if you ___ help me.", "could", "are", "did"],
    ["Which is the most polite?", "Would you mind waiting a moment?", "Wait a moment.", "You have to wait."],
    ["Would it be possible ___ the meeting to Friday?", "to move", "moving", "move"],
    ["There ___ to be a mistake on the invoice.", "seems", "seem", "is seeming"],
    ["Would you mind ___ (call) me back later?", ["calling"]],
    ["Could you possibly ___ (check) the figures again?", ["check"]],
    ["I was wondering if I ___ (can) leave early today.", ["could"]],
    ["Do you think you could ___ (send) it by Friday?", ["send"]]
  ],
  "g-passive": [
    ["The bars ___ in São Paulo.", "are made", "make", "are making"],
    ["The report ___ yesterday.", "was sent", "sent", "is sent"],
    ["The new office ___ last year.", "was opened", "has opened", "is open"],
    ["English ___ in all our meetings.", "is spoken", "speaks", "is speaking"],
    ["The invoices ___ by Rafael every month.", "are checked", "check", "is checked"],
    ["Three videos ___ in four weeks.", "were posted", "was posted", "posted"],
    ["The samples ___ (give) out at subway stations last week.", ["were given"]],
    ["The meeting room ___ (clean) every evening.", ["is cleaned"]],
    ["The contract ___ (sign) in March.", ["was signed"]],
    ["Verdeo ___ (found) in 2012.", ["was founded"]]
  ],
  "g-modal": [
    ["How about ___ the meeting to Thursday?", "moving", "to move", "move"],
    ["Why don't we ___ with the budget?", "start", "starting", "to start"],
    ["___ I take the minutes today?", "Shall", "Will", "Do"],
    ["The launch ___ be in September, but we aren't sure yet.", "might", "must", "has to"],
    ["You ___ come to the meeting. It's optional.", "don't have to", "mustn't", "can't"],
    ["I think we ___ test two designs. It's a good idea.", "should", "should to", "ought"],
    ["We could ___ (try) a 15-minute stand-up.", ["try"]],
    ["How about ___ (ask) the Seoul team?", ["asking"]],
    ["Phones are not allowed. You ___ (must / not) use your phone in the factory.", ["mustn't", "must not"]],
    ["Why ___ we invite Hana? (a suggestion)", ["don't"]]
  ],
  "g-fut": [
    ["A: I can't open the file. B: Don't worry, I ___ it again.", "'ll send", "'m sending", "send"],
    ["Look at the traffic! We ___ late.", "'re going to be", "are being", "be"],
    ["I ___ Yuna at ten tomorrow. It's in my calendar.", "'m meeting", "'ll meet", "meet"],
    ["We've decided: we ___ a new office in Tokyo.", "'re going to open", "'ll open", "open"],
    ["I'm sure the customers ___ the new flavour.", "will love", "are loving", "love"],
    ["A: The phone is ringing. B: I ___ it.", "'ll get", "'m going to get", "'m getting"],
    ["Marina ___ (fly) to Seoul on Friday. Her ticket is booked.", ["is flying", "'s flying"]],
    ["I think sales ___ (go) up next year.", ["will go", "'ll go", "are going to go"]],
    ["We ___ (launch) the product in May. That's the plan.", ["are going to launch", "'re going to launch", "are launching", "'re launching"]],
    ["Wait, I ___ (help) you with those boxes.", ["will help", "'ll help"]]
  ],
  "g-c1": [
    ["If it rains tomorrow, we ___ the event indoors.", "'ll hold", "hold", "would hold"],
    ["I'll call you when I ___ at the hotel.", "arrive", "will arrive", "arrived"],
    ["___ you book today, the hotel will be full.", "Unless", "If", "When"],
    ["If the airline ___ my bag, I'll buy a suit.", "doesn't find", "won't find", "didn't find"],
    ["What will you do if the flight ___ late?", "is", "will be", "would be"],
    ["We ___ the train unless we leave now.", "'ll miss", "miss", "missed"],
    ["If Leo ___ (have) time, he will visit the fish market.", ["has"]],
    ["If we leave now, we ___ (catch) the 9.15 train.", ["will catch", "'ll catch"]],
    ["She won't come unless you ___ (invite) her.", ["invite"]],
    ["When the guests ___ (arrive), I'll give them their badges.", ["arrive"]]
  ],
  "g-phr": [
    ["The plane took ___ on time.", "off", "up", "out"],
    ["Can you pick ___ at the airport?", "me up", "up me", "me on"],
    ["We need to set ___ early tomorrow.", "off", "on", "in"],
    ["They'll drop your suitcase ___ at the hotel.", "off", "out", "down"],
    ["Please fill ___ this form.", "in", "at", "off"],
    ["The meeting was called ___ because the CEO was ill.", "off", "out", "away"],
    ["Hold ___, please. I'll put you through.", "on", "at", "of"],
    ["Can we put the call ___ to Friday?", "back", "down", "out"],
    ["What time did you check ___ at the hotel?", ["in"]],
    ["I'll look ___ the problem and call you back.", ["into"]]
  ],
  "g-pc": [
    ["While Emma ___, the line went dead.", "was talking", "talks", "is talking"],
    ["We ___ the boxes when we saw the labels.", "were unpacking", "unpack", "are unpacking"],
    ["I was writing an email when the computer ___.", "crashed", "was crashing", "crashes"],
    ["The team ___ a presentation when the software stopped working.", "was preparing", "prepares", "is preparing"],
    ["It ___ when Leo arrived in Busan.", "was raining", "rains", "is raining"],
    ["While they ___ for the taxi, Leo called the hotel.", "were waiting", "wait", "are waiting"],
    ["Yuna ___ (check) the order when she noticed the mistake.", ["was checking"]],
    ["While we ___ (have) lunch, Ms Han phoned.", ["were having"]],
    ["I was reading the report when Rafael ___ (come) in.", ["came"]],
    ["They ___ (not / listen) when Marina gave the instructions.", ["weren't listening", "were not listening"]]
  ],
  "g-comp": [
    ["The new model is ___ than the old one.", "cheaper", "more cheap", "cheapest"],
    ["It's the ___ flavour in Korea.", "most popular", "popularest", "more popular"],
    ["Our delivery is faster ___ theirs.", "than", "that", "as"],
    ["The basic plan isn't as fast ___ the Pro plan.", "as", "than", "like"],
    ["This bar is ___ cheaper than the imported brands. The difference is small.", "slightly", "much", "by far"],
    ["It's the ___ bag we've ever made.", "lightest", "lighter", "most light"],
    ["The superlative of bad is ___.", "the worst", "the baddest", "the most bad"],
    ["This year's results are ___ (good) than last year's.", ["better"]],
    ["It's the ___ (expensive) product in the range.", ["most expensive"]],
    ["The 40 g bar is ___ (small) than the original.", ["smaller"]]
  ],
  "g-rep": [
    ["“I love the yuzu bar.” → She said she ___ the yuzu bar.", "loved", "love", "loving"],
    ["“We will call you.” → They said they ___ call me.", "would", "did", "were"],
    ["She ___ me that the bars were sold out.", "told", "said", "spoke"],
    ["He ___ that the price was too high.", "said", "told", "said me"],
    ["“I can't find the bars.” → He told me he ___ find the bars.", "couldn't", "can't to", "didn't can"],
    ["“I saw the video.” → She said she ___ the video.", "had seen", "has seen", "sees"],
    ["“I am busy.” → Leo said he ___ busy.", ["was"]],
    ["“We like the design.” → They said they ___ the design.", ["liked"]],
    ["“I will send the report.” → Marina said she ___ send the report.", ["would"]],
    ["“The box is damaged.” → The customer told us the box ___ damaged.", ["was"]]
  ],
  "g-c2": [
    ["If we ___ a bigger factory, we could produce more.", "had", "have", "would have"],
    ["If you ordered 30,000 bars, we ___ lower the price.", "could", "can", "will"],
    ["If I ___ you, I would accept the offer.", "were", "am", "would be"],
    ["What would you do if they ___ no?", "said", "say", "would say"],
    ["We ___ sign today if the price were lower.", "would", "will", "did"],
    ["The second conditional talks about a situation that is ___.", "imaginary or unlikely", "real and likely", "finished in the past"],
    ["If we ___ (have) more time, we would test every store.", ["had"]],
    ["If the price were lower, we ___ (buy) more.", ["would buy", "'d buy", "could buy"]],
    ["If I ___ (be) the CEO, I would hire more people.", ["were", "was"]],
    ["Would you move to Tokyo if they ___ (offer) you the job?", ["offered"]]
  ],
  "g-trend": [
    ["There was a ___ rise in sales.", "sharp", "sharply", "sharpen"],
    ["Sales rose ___ in May.", "dramatically", "dramatic", "drama"],
    ["Prices increased ___ 10% in March.", "by", "of", "in"],
    ["Sales peaked ___ 92,000 in May.", "at", "in", "on"],
    ["There was a slight fall ___ costs.", "in", "of", "at"],
    ["Online orders ___ steadily last year.", "grew", "growth", "grown"],
    ["Sales went from 5,000 ___ 20,000.", "to", "until", "at"],
    ["Costs fell slightly. → There was a ___ fall in costs.", ["slight"]],
    ["There was a steady increase in orders. → Orders increased ___.", ["steadily"]],
    ["Sales rose sharply. → There was a sharp ___ in sales.", ["rise", "increase"]]
  ],
  "g-ppc": [
    ["Hana ___ for the launch since January.", "has been preparing", "is preparing", "prepares"],
    ["How long ___ for a new job?", "have you been looking", "are you looking", "do you look"],
    ["I ___ here for a year now.", "'ve been working", "'m working", "work"],
    ["We ___ twenty customers so far today.", "have called", "have been calling", "are calling"],
    ["She's tired because she ___ candidates all day.", "has been interviewing", "interviews", "is interview"],
    ["They have been negotiating ___ nine o'clock.", "since", "for", "from"],
    ["Leo ___ (lead) the Korea team for two years.", ["has been leading", "'s been leading"]],
    ["How long ___ (she / manage) the stores?", ["has she been managing"]],
    ["We ___ (wait) for the contract since Monday.", ["have been waiting", "'ve been waiting"]],
    ["It ___ (rain) all morning.", ["has been raining", "'s been raining"]]
  ],
  "g-c3": [
    ["If you had left earlier, you ___ the train.", "would have caught", "would catch", "had caught"],
    ["If we ___ the deal, we wouldn't have hired so many people.", "hadn't signed", "didn't sign", "wouldn't sign"],
    ["“If Leo hadn't gone to Busan, he wouldn't have met Ji-woo.” Did Leo go to Busan?", "Yes, he did.", "No, he didn't."],
    ["If I had read the email, I ___ it.", "would have answered", "would answer", "answered"],
    ["She would have got the job if she ___ for it.", "had applied", "applied", "would apply"],
    ["After “if” in the third conditional, we use the ___.", "Past Perfect", "Past Simple", "Present Perfect"],
    ["If they ___ (ask) me, I would have helped.", ["had asked"]],
    ["If I hadn't missed the flight, I ___ (meet) her.", ["would have met", "'d have met"]],
    ["We ___ (not / win) the contract if Rafael hadn't asked that question.", ["wouldn't have won", "would not have won"]],
    ["If you ___ (tell) me, I would have changed the date.", ["had told"]]
  ],
  "w-formal": [
    ["More formal: “Sorry about the mess.”", "I am very sorry for the inconvenience.", "Sorry for all that!", "Oops, our mistake."],
    ["More formal: “Call me if you need anything.”", "Please do not hesitate to contact me.", "Give me a ring any time.", "Just shout if you need me."],
    ["More formal: “We checked what happened.”", "We have looked into the matter.", "We had a quick look.", "We found out stuff."],
    ["More formal: “Tell us by 20 May if you're coming.”", "Please let us know by 20 May whether you will be able to attend.", "Tell us by 20 May, OK?", "Are you coming? Say by 20 May."],
    ["More formal: “See you there!”", "We look forward to seeing you there.", "Can't wait!", "See ya."],
    ["More formal: “Thanks for your email.”", "Thank you for your email.", "Cheers for the mail.", "Got your mail, thanks!"],
    ["More formal: “Can you send me the price list?”", "Could you please send me the price list?", "Send me the price list.", "I want the price list."],
    ["More formal: “Is that all OK with you?”", "Could you please confirm that this is correct?", "All good?", "OK for you, right?"],
    ["Which ending is right for a formal email to a new customer?", "Kind regards,", "Cheers,", "Love,"],
    ["More formal: “I want to ask about your prices.”", "I am writing to enquire about your prices.", "Quick question about prices.", "Tell me your prices."],
    ["More formal: “Sales were up loads.”", "Sales rose significantly.", "Sales went up a lot, wow.", "Sales were crazy."],
    ["More formal: “Let's do it again.”", "We recommend repeating the event.", "Do it again!", "Same again, yes?"]
  ],
  "f-u1": [
    ["You meet someone at a conference. A good opening is:", "Hi, I don't think we've met. I'm Leo.", "Who are you?", "Give me your card."],
    ["___ do you do? – I'm a marketing manager.", "What", "How", "Who"],
    ["A polite way to end a conversation:", "It was great talking to you.", "I'm bored now.", "Stop talking, please."],
    ["Nice to meet you. – ___", "Nice to meet you too.", "Yes, I am.", "Me also nice."],
    ["Let's keep in ___.", "touch", "hand", "line"],
    ["Is this your first time ___ the conference?", "at", "on", "to"],
    ["So, what brings you ___? (= to this event)", ["here"]],
    ["Here's my ___. My email is on it.", ["card", "business card"]]
  ],
  "f-u2": [
    ["Could I ___ to Ms Costa, please?", "speak", "say", "tell"],
    ["I'm ___ she's in a meeting.", "afraid", "fear", "worry"],
    ["Can I ___ a message?", "take", "make", "do"],
    ["Could you ___ me through to the sales team?", "put", "pass", "push"],
    ["Who's ___, please?", "calling", "talk", "phone"],
    ["I'll ___ her know you called.", "let", "make", "say"],
    ["I'm calling ___ the invoice. (= that is the reason)", ["about"]],
    ["Could you ask him to call me ___?", ["back"]]
  ],
  "f-u3": [
    ["Welcome to Verdeo. Let me ___ you around.", "show", "see", "look"],
    ["___ is the production area.", "This", "There", "These"],
    ["On your left, you can ___ the packing line.", "see", "look", "watch at"],
    ["If you'd like to ___ me, we'll go to the lab.", "follow", "come", "go"],
    ["This is ___ we test new flavours.", "where", "what", "who"],
    ["Ana is ___ charge of production.", "in", "on", "at"],
    ["Diego is responsible ___ logistics.", ["for"]],
    ["Do you have ___ questions before we go on?", ["any"]]
  ],
  "f-u4": [
    ["Sorry to ___, but can I add something?", "interrupt", "break", "cut"],
    ["I see what you ___, but I don't agree.", "mean", "think", "tell"],
    ["So, to ___ up: two designs and one test.", "sum", "add", "end"],
    ["What do you ___, Bia?", "think", "opinion", "mean"],
    ["Can I just come ___ here?", "in", "on", "up"],
    ["Is there any other ___?", "business", "work", "theme"],
    ["That's a good ___. (= I agree with what you said)", ["point", "idea"]],
    ["Let's move ___ to the next item.", ["on"]]
  ],
  "f-u5": [
    ["I'm afraid I can't ___ Thursday.", "make", "do it", "go"],
    ["Would Friday ___ for you instead?", "work", "make", "go"],
    ["Sorry, did you ___ nine or ten?", "say", "tell", "speak"],
    ["Could you ___ that, please? – V-I-S-S-E-R.", "spell", "letter", "write me"],
    ["Sorry, you're breaking ___.", "up", "down", "off"],
    ["Can we ___ the call forward to two o'clock?", "bring", "take", "make"],
    ["I'll send you the details ___ email.", ["by"]],
    ["Sorry, I was on ___. Can you hear me now?", ["mute"]]
  ],
  "f-u6": [
    ["How was your ___?", "flight", "fly", "flew"],
    ["Where are you ___?", "staying", "stay", "stayed"],
    ["Can you ___ anywhere to eat?", "recommend", "advice", "say"],
    ["Is this your first ___ in Busan?", "time", "moment", "once"],
    ["How's the fair ___ for you?", "going", "doing", "making"],
    ["I'd like to check ___, please. I have a reservation.", "in", "on", "up"],
    ["Here's my card – and a free ___ of our new bar.", ["sample"]],
    ["My suitcase hasn't arrived. Where is the lost ___ desk?", ["luggage", "baggage"]]
  ],
  "f-u7": [
    ["I'm really ___ about that.", "sorry", "apologise", "regret"],
    ["I completely ___.", "understand", "know it", "see it"],
    ["That must be very ___.", "frustrating", "frustrated", "frustrate"],
    ["Let me ___ it out for you.", "sort", "make", "do"],
    ["I do ___ for the delay.", "apologise", "sorry", "excuse"],
    ["As a goodwill ___, we'd like to offer you free samples.", "gesture", "present", "thing"],
    ["I'll look ___ it and call you back by five.", ["into"]],
    ["Thank you for your ___. (= for waiting calmly)", ["patience"]]
  ],
  "f-u8": [
    ["What this ___ for you is less food waste.", "means", "says", "makes"],
    ["The main ___ of the smaller bar is the lower price.", "benefit", "profit", "good"],
    ["It's just ___ tasty as the original.", "as", "so", "than"],
    ["One of its best ___ is the resealable pack.", "features", "characters", "pieces"],
    ["It's great value ___ money.", "for", "of", "with"],
    ["___ most snacks, it has no added sugar.", "Unlike", "Different", "Not as"],
    ["It's made ___ recycled paper.", ["of", "from", "with"]],
    ["It's ideal ___ busy office workers.", ["for"]]
  ],
  "f-u9": [
    ["Sales went up ___ 65%.", "by", "in", "with"],
    ["Almost two ___ of customers had seen the video.", "thirds", "third", "threes"],
    ["The campaign went better than we ___.", "expected", "waited", "attended"],
    ["Some customers ___ us it was a bit expensive.", "told", "said", "spoke"],
    ["Overall, the results ___ our target.", "exceeded", "won", "passed over"],
    ["Three videos were ___ in four weeks.", "posted", "post", "posting"],
    ["One customer said she ___ find the bars in her local store.", ["couldn't", "could not"]],
    ["Word of ___ is the best advertising.", ["mouth"]]
  ],
  "f-u10": [
    ["What ___ we shared the risk?", "if", "about", "when"],
    ["What ___ 20,000 bars at 1,350?", "about", "if", "for"],
    ["We could agree to that, as ___ as you sign for twelve months.", "long", "soon", "far"],
    ["That might be a bit ___ for us.", "difficult", "difficulty", "hardly"],
    ["Would you ___ a longer contract?", "consider", "think", "mind"],
    ["Perhaps we could meet in the ___?", "middle", "half", "medium"],
    ["Let's split the ___. (= each side moves half of the way)", ["difference"]],
    ["I'm afraid 1,350 is our final ___.", ["offer", "price"]]
  ],
  "f-u11": [
    ["I'd like to ___ by looking at sales.", "start", "first", "open"],
    ["Let's ___ on to our partners.", "move", "pass", "walk"],
    ["That ___ me to my last point.", "brings", "carries", "puts"],
    ["To ___ up, we had a great year.", "sum", "end", "close"],
    ["Please feel ___ to ask questions at the end.", "free", "open", "easy"],
    ["As you can ___ on this slide, sales peaked in May.", "see", "look", "watch"],
    ["I'll come ___ to that question later.", ["back"]],
    ["Thank you for ___. Are there any questions?", ["listening", "your attention"]]
  ],
  "f-u12": [
    ["One thing you could ___ is asking for help earlier.", "improve", "better", "good"],
    ["You've done a great ___ with the stores.", "job", "labour", "working"],
    ["I really ___ how you handled the complaint.", "liked", "wanted", "agreed"],
    ["Can I give you some ___?", "feedback", "feedbacks", "a feedback"],
    ["Next time, ___ delegating more.", "try", "you try to", "trying"],
    ["Let's make that your ___ for next quarter.", "goal", "point", "end"],
    ["Asking for help isn't a ___. (the opposite of a strength)", ["weakness"]],
    ["Keep ___ the good work!", ["up"]]
  ]
};
