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
  "g-passive": "The passive (present): am / is / are + past participle (is made, are sold).",
  "g-passp": "The passive (past): was / were + past participle (was sent, were posted).",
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
    ["Our factory ___ about two thousand boxes every day.", "makes", "is making", "make"],
    ["Leo usually ___ work at half past eight.", "starts", "is starting", "start"],
    ["___ Ana work in the factory?", "Does", "Is", "Do"],
    ["Marina ___ the team meeting every Monday.", "chairs", "is chairing", "chair"],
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
    ["Marta ___ the company in 2019.", "joined", "has joined", "joins"],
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
    ["Marta ___ at the company since 2019.", "has worked", "worked", "works"],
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
    ["Excuse me, could you tell me where ___?", "the nearest bank is", "is the nearest bank", "the nearest bank it is"],
    ["Do you know what time ___?", "the call starts", "does the call start", "starts the call"],
    ["Could you tell me ___ Mr Park is in the office today?", "if", "what", "that"],
    ["I'd like to know when ___.", "the order will arrive", "will the order arrive", "will arrive the order"],
    ["Do you know how much ___?", "it costs", "does it cost", "costs it"],
    ["Can you tell me who ___?", "I should speak to", "should I speak to", "should speak I to"],
    ["Where is the car park? → Could you tell me where ___?", ["the car park is"]],
    ["When does the shop close? → Do you know when ___?", ["the shop closes"]],
    ["Is the invoice correct? → Do you know ___ the invoice is correct?", ["if", "whether"]],
    ["What does AOB mean? → Could you tell me what ___?", ["aob means"]]
  ],
  "g-polite": [
    ["Would you mind ___ the door?", "closing", "to close", "close"],
    ["Could you ___ me the address, please?", "give", "giving", "to give"],
    ["I was wondering if you ___ lend me your charger.", "could", "are", "did"],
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
    ["Lunch ___ in the canteen every day.", "is served", "serves", "is serving"],
    ["Our products ___ in more than 3,000 shops.", "are sold", "sell", "are selling"],
    ["English ___ in all our meetings.", "is spoken", "speaks", "is speaking"],
    ["The invoices ___ by Rafael every month.", "are checked", "check", "is checked"],
    ["Every order ___ before it leaves the warehouse.", "is checked", "checks", "is checking"],
    ["Visitors ___ (not / allow) in the lab.", ["aren't allowed", "are not allowed"]],
    ["The meeting room ___ (clean) every evening.", ["is cleaned"]],
    ["The boxes ___ (store) in the warehouse.", ["are stored"]],
    ["The ingredients ___ (buy) from local farmers.", ["are bought"]]
  ],
  "g-passp": [
    ["The report ___ yesterday.", "was sent", "sent", "is sent"],
    ["The new office ___ last year.", "was opened", "has opened", "is open"],
    ["Two new stores ___ last month.", "were opened", "was opened", "opened"],
    ["The video ___ by 800,000 people in two days.", "was watched", "watched", "is watching"],
    ["The wrong boxes ___ at no cost to the customer.", "were collected", "was collected", "collected"],
    ["When ___ the campaign launched?", "was", "did", "were"],
    ["The samples ___ (give) out at subway stations last week.", ["were given"]],
    ["The contract ___ (sign) in March.", ["was signed"]],
    ["Verdeo ___ (found) in 2018.", ["was founded"]],
    ["The invitations ___ (send) two weeks before the party.", ["were sent"]]
  ],
  "g-modal": [
    ["How about ___ lunch after the meeting?", "having", "to have", "have"],
    ["Why don't we ___ a short break?", "take", "taking", "to take"],
    ["___ I open the window? It's hot in here.", "Shall", "Will", "Do"],
    ["Diego ___ be late. His train has a problem, but he isn't sure yet.", "might", "must", "has to"],
    ["You ___ come to the meeting. It's optional.", "don't have to", "mustn't", "can't"],
    ["I think we ___ test two designs. It's a good idea.", "should", "should to", "ought"],
    ["We could ___ (ask) the design team for help.", ["ask"]],
    ["How about ___ (ask) the Seoul team?", ["asking"]],
    ["Phones are not allowed. You ___ (must / not) use your phone in the factory.", ["mustn't", "must not"]],
    ["Why ___ we invite Hana? (a suggestion)", ["don't"]]
  ],
  "g-fut": [
    ["A: I can't open the file. B: Don't worry, I ___ it again.", "'ll send", "'m sending", "send"],
    ["Look at the traffic! We ___ late.", "'re going to be", "are being", "be"],
    ["I ___ Yuna at ten tomorrow. It's in my calendar.", "'m meeting", "meet", "meeting"],
    ["We've decided: we ___ a new office in Tokyo.", "'re going to open", "open", "opening"],
    ["I'm sure the customers ___ the new flavour.", "will love", "are loving", "love"],
    ["A: The phone is ringing. B: I ___ it.", "'ll get", "'m going to get", "'m getting"],
    ["Marina ___ (fly) to Seoul on Friday. Her ticket is booked.", ["is flying", "'s flying"]],
    ["I think sales ___ (go) up next year.", ["will go", "'ll go", "are going to go"]],
    ["We ___ (launch) the product in May. That's the plan.", ["are going to launch", "'re going to launch", "are launching", "'re launching"]],
    ["Wait, I ___ (help) you with those boxes.", ["will help", "'ll help"]]
  ],
  "g-c1": [
    ["If it rains tomorrow, we ___ the event indoors.", "'ll hold", "hold", "would hold"],
    ["I'll send you a message when the taxi ___.", "arrives", "will arrive", "arrived"],
    ["___ we leave now, we'll miss the train.", "Unless", "If", "When"],
    ["If the printer ___ work, I'll call IT.", "doesn't", "won't", "didn't"],
    ["What will you do if the flight ___ late?", "is", "will be", "would be"],
    ["We ___ the train unless we leave now.", "'ll miss", "miss", "missed"],
    ["If Leo ___ (have) time, he will visit the fish market.", ["has"]],
    ["If we leave now, we ___ (catch) the 9.15 train.", ["will catch", "'ll catch"]],
    ["She won't come unless you ___ (invite) her.", ["invite"]],
    ["When the guests ___ (arrive), I'll give them their badges.", ["arrive"]]
  ],
  "g-phr": [
    ["The plane took ___ on time.", "off", "up", "out"],
    ["The driver will pick ___ outside the hotel at eight.", "you up", "up you", "you on"],
    ["The taxi is booked for six, so we can set ___ before the traffic.", "off", "on", "in"],
    ["They'll drop your suitcase ___ at the hotel.", "off", "out", "down"],
    ["Can you drop me ___ at the station?", "off", "at", "in"],
    ["The meeting was called ___ because the CEO was ill.", "off", "out", "away"],
    ["Hold ___, please. I'll put you through.", "on", "at", "of"],
    ["Can we put the call ___ to Friday?", "back", "down", "out"],
    ["I'd like to check ___, please. I have a reservation.", ["in"]],
    ["I'll look ___ the problem and call you back.", ["into", "at"]]
  ],
  "g-pc": [
    ["While I ___ to a customer, my laptop switched off.", "was talking", "talk", "am talking"],
    ["They ___ the results when the fire alarm rang.", "were checking", "check", "are checking"],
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
    ["Monday is the ___ day of the week in our shop.", "most popular", "popularest", "more popular"],
    ["The new printer is quieter ___ the old one.", "than", "that", "as"],
    ["The train isn't as fast ___ the plane.", "as", "than", "like"],
    ["This bar is ___ cheaper than the imported brands. The difference is small.", "slightly", "much", "by far"],
    ["This is the ___ laptop in the shop: only 900 grams.", "lightest", "lighter", "most light"],
    ["The superlative of bad is ___.", "the worst", "the baddest", "the most bad"],
    ["This year's results are ___ (good) than last year's.", ["better"]],
    ["It's the ___ (expensive) product in the range.", ["most expensive"]],
    ["The 40 g bar is ___ (small) than the original.", ["smaller"]]
  ],
  "g-rep": [
    ["“I like the new office.” → He said he ___ the new office.", "liked", "like", "liking"],
    ["“We will call you.” → They said they ___ call me.", "would", "did", "were"],
    ["She ___ me that the bars were sold out.", "told", "said", "spoke"],
    ["He ___ that the price was too high.", "said", "told", "said me"],
    ["“I can't open the file.” → She told me she ___ open the file.", "couldn't", "can't to", "didn't can"],
    ["“I saw the video.” → She said she ___ the video.", "had seen", "has seen", "sees"],
    ["“I am busy.” → Leo said he ___ busy.", ["was"]],
    ["“We like the design.” → They said they ___ the design.", ["liked"]],
    ["“I will send the report.” → Marina said she ___ send the report.", ["would"]],
    ["“The box is damaged.” → The customer told us the box ___ damaged.", ["was"]]
  ],
  "g-c2": [
    ["If we ___ a bigger factory, we could produce more.", "had", "have", "would have"],
    ["If you ordered 30,000 bars, we ___ lower the price.", "could", "can", "will"],
    ["If I ___ the manager, I would change the timetable.", "were", "am", "would be"],
    ["What would you do if they ___ no?", "said", "say", "would say"],
    ["We ___ sign today if the price were lower.", "would", "will", "did"],
    ["The second conditional talks about a situation that is ___.", "imaginary or unlikely", "real and likely", "finished in the past"],
    ["If we ___ (have) more time, we would test every store.", ["had"]],
    ["If the hotel were cheaper, we ___ (stay) two nights.", ["would stay", "'d stay", "could stay"]],
    ["If I ___ (be) the CEO, I would hire more people.", ["were", "was"]],
    ["Would you move to Tokyo if they ___ (offer) you the job?", ["offered"]]
  ],
  "g-trend": [
    ["There was a ___ fall in visitors in August.", "sharp", "sharply", "sharpen"],
    ["Sales rose ___ in May.", "dramatically", "dramatic", "drama"],
    ["Costs fell ___ 5% last year.", "by", "of", "in"],
    ["Visitor numbers peaked ___ 3,000 in July.", "at", "in", "on"],
    ["There was a steady rise ___ online orders.", "in", "of", "at"],
    ["Online orders ___ steadily last year.", "grew", "growth", "grown"],
    ["Sales went from 5,000 ___ 20,000.", "to", "until", "at"],
    ["Costs fell slightly. → There was a ___ fall in costs.", ["slight"]],
    ["There was a steady increase in orders. → Orders increased ___.", ["steadily"]],
    ["Sales rose sharply. → There was a sharp ___ in sales.", ["rise", "increase"]]
  ],
  "g-ppc": [
    ["Diego ___ on the new warehouse plan since Monday.", "has been working", "is working", "works"],
    ["How long ___ English?", "have you been learning", "are you learning", "do you learn"],
    ["I ___ here for a year now.", "'ve been working", "'m working", "work"],
    ["I ___ three reports so far this week.", "have written", "have been writing", "am writing"],
    ["She's tired because she ___ candidates all day.", "has been interviewing", "interviews", "is interviewing"],
    ["They have been negotiating ___ nine o'clock.", "since", "for", "from"],
    ["Leo ___ (lead) the Korea team for two years.", ["has been leading", "'s been leading"]],
    ["How long ___ (she / manage) the stores?", ["has she been managing"]],
    ["We ___ (wait) for the contract since Monday.", ["have been waiting", "'ve been waiting"]],
    ["It ___ (rain) all morning.", ["has been raining", "'s been raining"]]
  ],
  "g-c3": [
    ["If we had booked earlier, we ___ a cheaper flight.", "would have got", "would get", "had got"],
    ["If she ___ the email, she would have come to the meeting.", "had read", "would read", "has read"],
    ["“If Leo hadn't gone to Busan, he wouldn't have met Ji-woo.” Did Leo go to Busan?", "Yes, he did.", "No, he didn't."],
    ["If I had read the email, I ___ it.", "would have answered", "would answer", "answered"],
    ["She would have got the job if she ___ for it.", "had applied", "applied", "would apply"],
    ["“If I had known, …” The verb after “if” is in the ___.", "Past Perfect", "Past Simple", "Present Perfect"],
    ["If they ___ (ask) me, I would have helped.", ["had asked"]],
    ["If I hadn't missed the flight, I ___ (meet) her.", ["would have met", "'d have met"]],
    ["We ___ (not / win) the contract if Leo hadn't asked that question.", ["wouldn't have won", "would not have won"]],
    ["If you ___ (tell) me, I would have changed the date.", ["had told"]]
  ],
  "w-formal": [
    ["More formal: “Sorry about the mess.”", "I am very sorry for the inconvenience.", "Sorry about that.", "Sorry for the trouble."],
    ["More formal: “Call me if you need anything.”", "Please do not hesitate to contact me.", "Call me if there's anything.", "Let me know if you need something."],
    ["More formal: “We checked what happened.”", "We have looked into the matter.", "We checked it.", "We had a look at it."],
    ["More formal: “Tell us by 20 May if you're coming.”", "Please let us know by 20 May whether you will be able to attend.", "Tell us by 20 May if you can come.", "Can you come? Let us know by 20 May."],
    ["More formal: “See you there!”", "We look forward to seeing you there.", "See you there.", "Hope to see you there."],
    ["More formal: “Thanks for your email.”", "Thank you for your email.", "Thanks for the email.", "Thanks for writing."],
    ["More formal: “Can you send me the price list?”", "Could you please send me the price list?", "Can you send me the price list?", "Please send me the price list."],
    ["More formal: “Is that all OK with you?”", "Could you please confirm that this is correct?", "Is that OK for you?", "Tell me if that's right."],
    ["Which ending is right for a formal email to a new customer?", "Kind regards,", "Cheers,", "See you,"],
    ["More formal: “I want to ask about your prices.”", "I am writing to enquire about your prices.", "I have a question about your prices.", "I'd like to ask about your prices."],
    ["More formal: “Sales were up loads.”", "Sales rose significantly.", "Sales went up a lot.", "Sales were much better."],
    ["More formal: “Let's do it again.”", "We recommend repeating the event.", "We should do it again.", "Let's do the event again."]
  ],
  "f-u1": [
    ["You meet someone at a conference. A good opening is:", "Hi, I don't think we've met. I'm Leo.", "Who are you?", "Give me your card."],
    ["___ do you do? – I'm a marketing manager.", "What", "How", "Who"],
    ["You need to leave a conversation at an event. You say:", "It was great talking to you.", "I must go.", "OK, that's all."],
    ["A new contact says: “Nice to meet you.” You answer:", "Nice to meet you too.", "Yes, I am.", "Me also nice."],
    ["Let's keep in ___.", "touch", "hand", "line"],
    ["Is this your first time ___ the conference?", "at", "on", "to"],
    ["At a conference: “So, what brings you ___?” (= to this event)", ["here"]],
    ["Here's my ___. My email is on it.", ["card", "business card"]]
  ],
  "f-u2": [
    ["___ you send me the price list, please?", "Could", "Would you mind", "Do you mind"],
    ["Would you mind ___ a moment?", "waiting", "wait", "to wait"],
    ["“Would you mind helping me?” – “___ I'd be happy to.”", "Not at all.", "Yes, I mind.", "Sorry, I can't."],
    ["I'm ___ I won't be able to come on Friday.", "afraid", "fear", "worry"],
    ["I don't know yet. Can I get ___ to you on that?", "back", "again", "return"],
    ["Would it be ___ to send it on Monday instead?", "possible", "able", "capable"],
    ["Just ___: did you get my message? (a polite follow-up)", ["checking"]],
    ["I was ___ if you could send me the report today.", ["wondering"]]
  ],
  "f-u3": [
    ["A visitor arrives at your office. You say: “Let me ___ you around.”", "show", "see", "look"],
    ["___ is the production area.", "This", "There", "These"],
    ["On your left, you can ___ the packing line.", "see", "look", "watch at"],
    ["If you'd like to ___ me, we'll go to the lab.", "follow", "come", "go"],
    ["This is ___ we test new flavours.", "where", "what", "who"],
    ["Ana is ___ charge of production.", "in", "on", "at"],
    ["Helena is responsible ___ recruitment and training.", ["for"]],
    ["Do you have ___ questions before we go on?", ["any"]]
  ],
  "f-u4": [
    ["Sorry to ___, but can I add something?", "interrupt", "break", "cut"],
    ["I see what you ___, but I don't agree.", "mean", "think", "tell"],
    ["So, to ___ up: we start in June and we meet again on Friday.", "sum", "add", "end"],
    ["What do you ___ about the new logo, Caio?", "think", "opinion", "mind"],
    ["Sorry, can I just come ___ here? I see it differently.", "in", "on", "up"],
    ["At the end of the meeting: “Right. Is there any other ___ before we finish?”", "business", "work", "theme"],
    ["That's a good ___. (= I agree with what you said)", ["point", "idea"]],
    ["Let's move ___ to the next item.", ["on"]]
  ],
  "f-u5": [
    ["I'm afraid I can't ___ the ten o'clock call.", "make", "do it", "go"],
    ["Would Monday morning ___ for you instead?", "work", "make", "go"],
    ["Sorry, did you ___ the 13th or the 30th?", "say", "tell", "speak"],
    ["Could you ___ that, please? – V-I-S-S-E-R.", "spell", "letter", "write me"],
    ["Sorry, you're breaking ___.", "up", "down", "off"],
    ["Can we ___ the call forward to two o'clock?", "bring", "take", "make"],
    ["I'll confirm the new time ___ email.", ["by", "via"]],
    ["Sorry, I was on ___. Can you hear me now?", ["mute"]]
  ],
  "f-u6": [
    ["How was your ___?", "flight", "fly", "flew"],
    ["Where are you ___?", "staying", "stay", "stayed"],
    ["Can you ___ a good hotel near the venue?", "recommend", "advice", "say"],
    ["Is this your first ___ at the fair?", "time", "moment", "once"],
    ["How's the fair ___ for you?", "going", "doing", "making"],
    ["I'd like to check ___, please. I have a reservation.", "in", "on", "up"],
    ["Here's my card – and a free ___ of our new bar.", ["sample"]],
    ["My suitcase hasn't arrived. Where is the lost ___ desk?", ["luggage", "baggage"]]
  ],
  "f-u7": [
    ["I'm really ___ about the delay.", "sorry", "apologise", "regret"],
    ["I completely ___.", "understand", "know it", "see it"],
    ["Three days without internet? That must be very ___.", "frustrating", "frustrated", "frustrate"],
    ["Don't worry. Let me ___ this out for you right now.", "sort", "make", "do"],
    ["I do ___ for the delay.", "apologise", "sorry", "excuse"],
    ["As a goodwill ___, we'd like to offer you free samples.", "gesture", "present", "thing"],
    ["I'll look ___ it and call you back by five.", ["into"]],
    ["Thank you for your ___ while we fixed the problem. (= for waiting calmly)", ["patience"]]
  ],
  "f-u8": [
    ["What this ___ for you is less food waste.", "means", "says", "makes"],
    ["The main ___ of the smaller bar is the lower price.", "benefit", "profit", "good"],
    ["It's just ___ tasty as the original.", "as", "so", "than"],
    ["One of its best ___ is the resealable pack.", "features", "characters", "pieces"],
    ["It's great value ___ money.", "for", "of", "with"],
    ["It's ___ far the lightest bag on the market.", "by", "so", "very"],
    ["It's made ___ recycled paper.", ["of", "from", "with"]],
    ["It's ideal ___ busy office workers.", ["for"]]
  ],
  "f-u9": [
    ["Online orders went up ___ 20% last month.", "by", "in", "with"],
    ["Almost two ___ of customers had seen the video.", "thirds", "third", "threes"],
    ["The campaign went better than we ___.", "expected", "waited", "attended"],
    ["Some customers ___ us it was a bit expensive.", "told", "said", "spoke"],
    ["Overall, the results ___ our target.", "exceeded", "won", "passed over"],
    ["Two new photos were ___ on our page yesterday.", "posted", "post", "posting"],
    ["One customer said she ___ find the bars in her local store.", ["couldn't", "could not"]],
    ["Word of ___ is the best advertising.", ["mouth"]]
  ],
  "f-u10": [
    ["What ___ we paid for the delivery?", "if", "about", "when"],
    ["What ___ a two-year contract at a lower price?", "about", "if", "for"],
    ["We could agree to that, as ___ as you sign for twelve months.", "long", "soon", "far"],
    ["A delivery in two days might be a bit ___ for us.", "difficult", "difficulty", "hardly"],
    ["Would you ___ a discount for a larger order?", "consider", "think", "look"],
    ["You want 100 and I can pay 80. Perhaps we could meet in the ___?", "middle", "half", "medium"],
    ["Let's split the ___. (= each side moves half of the way)", ["difference"]],
    ["I'm afraid 1,350 is our final ___.", ["offer", "price"]]
  ],
  "f-u11": [
    ["I'd like to ___ by looking at sales.", "start", "first", "beginning"],
    ["Let's ___ on to the results for Japan.", "move", "pass", "walk"],
    ["That ___ me to my last point.", "brings", "carries", "puts"],
    ["To ___ up, we had a great year.", "sum", "end", "close"],
    ["Please feel ___ to stop me if anything isn't clear.", "free", "open", "easy"],
    ["As you can ___ on this slide, sales peaked in May.", "see", "look", "watch"],
    ["I'll come ___ to that question later.", ["back"]],
    ["Thank you for ___. Are there any questions?", ["listening", "your attention"]]
  ],
  "f-u12": [
    ["One thing you could ___ is your time management.", "improve", "better", "good"],
    ["You've done a great ___ with the stores.", "job", "labour", "working"],
    ["I really ___ how you handled the complaint.", "liked", "wanted", "agreed"],
    ["Can I give you some ___?", "feedback", "feedbacks", "a feedback"],
    ["Next time, ___ delegating more.", "try", "you try to", "trying"],
    ["More presentations in English – let's make that your ___ for this year.", "goal", "point", "end"],
    ["Being late is my biggest ___. (the opposite of a strength)", ["weakness"]],
    ["Keep ___ the good work!", ["up"]]
  ]
};
