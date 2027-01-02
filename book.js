/* ===== CONTENIDO DEL LIBRO =====
   units[0..11] = las 12 unidades (las que tienen pages[] vacías salen como "Coming soon").
   units[12] = Start here (páginas iniciales) · units[13] = Extras (gramática y transcripciones).
   Para añadir un audio: pon el MP3 en la carpeta audio y escribe su ruta en "src", p. ej. "audio/1.1.mp3".
   Hotspots: x / y = posición del botón en % de la página; audio = pista; ex = ejercicio interactivo. */
const BOOK = {
 "title": "Business English in Practice",
 "level": "B1+",
 "author": "Victor Boada",
 "cover": "pages/p001.jpg",
 "coverSmall": "pages/cover-sm.jpg?v=1140cb28",
 "units": [
  {
   "short": "Unit 1",
   "title": "Professional Introductions & Networking",
   "goals": "introducing yourself · talking about your job · describing your experience · starting and ending conversations · writing a professional profile",
   "icon": "hands",
   "pages": [
    {
     "img": "pages/p008.jpg?v=1f6c2b96",
     "label": "p. 8 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 65.8,
       "ex": "u1a1b"
      }
     ],
     "hd": "be91b22a",
     "vec": "8d82e6d8"
    },
    {
     "img": "pages/p009.jpg?v=9230cd64",
     "label": "p. 9 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 62.8,
       "audio": "1.1",
       "lex": "u1L2a"
      }
     ],
     "hd": "a610f995",
     "vec": "0d317376"
    },
    {
     "img": "pages/p010.jpg?v=49bb8a4d",
     "label": "p. 10 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 51.1,
       "ex": "u1a3"
      },
      {
       "x": 96.4,
       "y": 51.1,
       "ex": "u1a4"
      }
     ],
     "hd": "39eebd9f",
     "vec": "9e4f5734"
    },
    {
     "img": "pages/p011.jpg?v=797ec7be",
     "label": "p. 11 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u1a6"
      },
      {
       "x": 3.6,
       "y": 53.3,
       "ex": "u1a7"
      }
     ],
     "hd": "06eb6a23",
     "vec": "3957b42a"
    },
    {
     "img": "pages/p012.jpg?v=76413f2d",
     "label": "p. 12 · Reading",
     "hotspots": [
      {
       "x": 96.4,
       "y": 28,
       "ex": "u1a9"
      },
      {
       "x": 96.4,
       "y": 44.6,
       "ex": "u1a10"
      },
      {
       "x": 96.4,
       "y": 68.1,
       "ex": "u1a11"
      }
     ],
     "hd": "64264737",
     "vec": "88128f52"
    },
    {
     "img": "pages/p013.jpg?v=0e1d5be2",
     "label": "p. 13 · Conversations & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 43.8,
       "audio": "1.2"
      },
      {
       "x": 3.6,
       "y": 48.4,
       "ex": "u1a12"
      },
      {
       "x": 96.4,
       "y": 43.8,
       "audio": "1.3",
       "lex": "u1L14"
      },
      {
       "x": 96.4,
       "y": 61.7,
       "audio": "1.3b",
       "lex": "u1L15"
      }
     ],
     "hd": "200a70e9",
     "vec": "4e0e0606"
    },
    {
     "img": "pages/p014.jpg?v=159f9869",
     "label": "p. 14 · Connected · Episode 1",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.8,
       "audio": "1.4"
      },
      {
       "x": 3.6,
       "y": 51.4,
       "ex": "u1a21"
      },
      {
       "x": 96.4,
       "y": 39.8,
       "audio": "1.4b",
       "lex": "u1L22"
      },
      {
       "x": 96.4,
       "y": 62.3,
       "ex": "u1a23"
      }
     ],
     "hd": "df493542",
     "vec": "f36b6171"
    },
    {
     "img": "pages/p015.jpg?v=0fc49e30",
     "label": "p. 15 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.9,
       "ex": "u1a16"
      }
     ],
     "hd": "29d3267f",
     "vec": "622d9e0c"
    },
    {
     "img": "pages/p016.jpg?v=b4e4daa1",
     "label": "p. 16 · Real-world task",
     "hd": "97b9d972",
     "vec": "12bd0dae",
     "hotspots": []
    },
    {
     "img": "pages/p017.jpg?v=9d8b23ee",
     "label": "p. 17 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.7,
       "ex": "u1can"
      }
     ],
     "hd": "7e740426",
     "vec": "f3f26509"
    }
   ],
   "tracks": [
    {
     "id": "1.1",
     "title": "Welcome session",
     "src": "audio/1.1.mp3?v=ea564185",
     "script": "RANIA: Hi, I'm Rania Aziz. I'm an accountant at an engineering company in Cairo. This is my first conference abroad, so I'm a bit nervous!\nLUCAS: Hello everyone. I'm Lucas Ferreira. I work in customer service for an airline – we're based in Lisbon.\nMEI: Good morning. My name's Mei Lin. I'm a product designer for a games studio in Taipei.\nDAVID: Hi there, I'm David Novak. I'm responsible for training at a hotel group in Prague. Nice to meet you all."
    },
    {
     "id": "1.2",
     "title": "At the coffee break",
     "src": "audio/1.2.mp3?v=1f3731d2",
     "script": "SARA: Excuse me, I don't think we've met. Is this seat free?\nAHMED: Yes, of course. Please, sit down.\nSARA: Thanks. I'm Sara, by the way.\nAHMED: Nice to meet you, Sara. I'm Ahmed. So, what do you do?\nSARA: I'm an accountant for a hotel chain in Madrid.\nAHMED: That sounds great! I've always wanted to work in tourism.\nSARA: Really? What about you?\nAHMED: I'm in IT. I look after the network for a university. … Oh, the next session is starting. It's been a pleasure meeting you.\nSARA: You too. Let's keep in touch."
    },
    {
     "id": "1.3",
     "title": "Sentence stress",
     "src": "audio/1.3.mp3?v=93c2d574",
     "script": "Nice to MEET you. · What do you DO? · Have you got a CARD? · It's been a PLEAsure."
    },
    {
     "id": "1.3b",
     "title": "Up or down?",
     "src": "audio/1.3b.mp3?v=dbf371c9",
     "script": "What brings you here? ↘ · Have you been to this event before? ↗ · How long have you worked there? ↘ · Oh, really? ↗"
    },
    {
     "id": "1.4",
     "title": "Connected · Ep. 1: Do you mind if I join you?",
     "src": "audio/1.4.mp3?v=f0766b9b",
     "script": "LEO: Hi, do you mind if I join you? I don't know anyone here yet.\nHANA: Of course not, please do. I'm Hana, by the way. Hana Kim.\nLEO: Nice to meet you, Hana. I'm Leo Martins.\nHANA: And this is Tom. We met about five minutes ago, so we're old friends now.\nTOM: [laughs] Hi, Leo. Good to meet you.\nLEO: You too. So, what brings you both to the summit?\nTOM: Well, I work in finance for a shipping company in Rotterdam. We're looking for ways to make our international payments faster, so I'm here for the fintech sessions.\nLEO: Oh, really? That's interesting. How long have you been with them?\nTOM: About four years now. Before that, I worked for a bank in London, but I wanted something more international.\nHANA: That's quite a change! I'm in HR. I'm a talent consultant – I help tech companies in Seoul to recruit people from abroad.\nLEO: That must be challenging. What's the hardest part?\nHANA: Honestly? Communication. Candidates often have excellent technical skills, but they sometimes find it hard to explain what they do in a simple way. What about you, Leo?\nLEO: I'm a marketing manager for a food-tech start-up in São Paulo. We make plant-based snacks, and we're planning to launch in Asia later this year.\nTOM: Plant-based snacks? So you're the reason the coffee break was so healthy this morning!\nLEO: [laughs] I wish! But yes, that's the idea. Actually, Hana, I'd love to hear more about recruiting in Korea. We'll need a local team soon.\nHANA: Sure. Have you got a card? Or we could connect online.\nLEO: Here's my card. My email's on the back.\nHANA: Great. I'll send you a message next week, then.\nTOM: Sorry to interrupt, but I think the next session is starting.\nLEO: Oh, so it is. Well, it's been really nice talking to you both.\nTOM: Likewise. Enjoy the rest of the summit.\nHANA: See you at the dinner, maybe!"
    },
    {
     "id": "1.4b",
     "title": "Connected · Ep. 1: Do you mind if I join you?",
     "src": "audio/1.4b.mp3?v=d45c5bd4",
     "script": "LEO: Hi, do you mind if I join you? I don't know anyone here yet.\nHANA: Of course not, please do. I'm Hana, by the way. Hana Kim.\nLEO: Nice to meet you, Hana. I'm Leo Martins.\nHANA: And this is Tom. We met about five minutes ago, so we're old friends now.\nTOM: [laughs] Hi, Leo. Good to meet you.\nLEO: You too. So, what brings you both to the summit?\nTOM: Well, I work in finance for a shipping company in Rotterdam. We're looking for ways to make our international payments faster, so I'm here for the fintech sessions.\nLEO: Oh, really? That's interesting. How long have you been with them?\nTOM: About four years now. Before that, I worked for a bank in London, but I wanted something more international.\nHANA: That's quite a change! I'm in HR. I'm a talent consultant – I help tech companies in Seoul to recruit people from abroad.\nLEO: That must be challenging. What's the hardest part?\nHANA: Honestly? Communication. Candidates often have excellent technical skills, but they sometimes find it hard to explain what they do in a simple way. What about you, Leo?\nLEO: I'm a marketing manager for a food-tech start-up in São Paulo. We make plant-based snacks, and we're planning to launch in Asia later this year.\nTOM: Plant-based snacks? So you're the reason the coffee break was so healthy this morning!\nLEO: [laughs] I wish! But yes, that's the idea. Actually, Hana, I'd love to hear more about recruiting in Korea. We'll need a local team soon.\nHANA: Sure. Have you got a card? Or we could connect online.\nLEO: Here's my card. My email's on the back.\nHANA: Great. I'll send you a message next week, then.\nTOM: Sorry to interrupt, but I think the next session is starting.\nLEO: Oh, so it is. Well, it's been really nice talking to you both.\nTOM: Likewise. Enjoy the rest of the summit.\nHANA: See you at the dinner, maybe!"
    }
   ],
   "exercises": {
    "u1a1b": {
     "title": "1b · Who …?",
     "note": "Write the name: Sofia, James, Mark or Kofi.",
     "type": "gap",
     "items": [
      {
       "q": "1. … is new to the job? ___",
       "answer": [
        "kofi"
       ]
      },
      {
       "q": "2. … repeats people's names? ___",
       "answer": [
        "kofi"
       ]
      },
      {
       "q": "3. … meets clients at conferences? ___",
       "answer": [
        "james"
       ]
      },
      {
       "q": "4. … has a client meeting today? ___",
       "answer": [
        "mark"
       ]
      },
      {
       "q": "5. … travels a lot for work? ___",
       "answer": [
        "sofia"
       ]
      }
     ],
     "eg": "has changed careers? → <b>James</b>"
    },
    "u1a3": {
     "title": "3 · Make collocations",
     "note": "a) a networking event · b) a good first impression · c) rapport with clients · d) your career goals · e) on a conversation · f) new responsibilities · g) contact details · h) relevant work experience",
     "type": "gap",
     "items": [
      {
       "q": "1. build ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "2. follow up ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "3. make ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "4. gain ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "5. take on ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "6. achieve ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "7. attend ___",
       "answer": [
        "a"
       ]
      }
     ],
     "eg": "exchange → <b>g</b> (contact details)"
    },
    "u1a4": {
     "title": "4 · Complete the sentences",
     "note": "Use expressions from the table above.",
     "type": "gap",
     "items": [
      {
       "q": "1. I know a lot about data analysis – it's my main ___.",
       "answer": [
        "area of expertise"
       ]
      },
      {
       "q": "2. Thanks for the meeting. I'll ___ on our discussion with a short email on Monday.",
       "answer": [
        "follow up"
       ]
      },
      {
       "q": "3. Small talk about hobbies helps you ___ with a new client.",
       "answer": [
        "build rapport",
        "establish rapport"
       ]
      },
      {
       "q": "4. Her ___ include planning events and managing the budget.",
       "answer": [
        "responsibilities"
       ]
      }
     ],
     "eg": "I've worked in retail for ten years, but I'd like to change my ___ and become a nurse. → <b>career path</b>"
    },
    "u1a7": {
     "title": "7 · Daniel's profile",
     "note": "Present Simple, Present Perfect or Past Simple.",
     "type": "gap",
     "items": [
      {
       "q": "1. He ___ (study) engineering in Munich from 2009 to 2014.",
       "answer": [
        "studied"
       ]
      },
      {
       "q": "2. He ___ (manage) projects in four countries so far.",
       "answer": [
        "has managed",
        "'s managed"
       ]
      },
      {
       "q": "3. He ___ (join) his current company in 2019.",
       "answer": [
        "joined"
       ]
      },
      {
       "q": "4. He ___ (live) in Hamburg since 2017.",
       "answer": [
        "has lived",
        "'s lived",
        "has been living"
       ]
      },
      {
       "q": "5. Every month, he ___ (visit) construction sites.",
       "answer": [
        "visits"
       ]
      },
      {
       "q": "6. In 2015, he ___ (spend) six months in Chile.",
       "answer": [
        "spent"
       ]
      },
      {
       "q": "7. ___ a presentation in Spanish? (he / ever / give)",
       "answer": [
        "has he ever given"
       ]
      }
     ],
     "eg": "Daniel ___ (work) as a project manager for a solar energy company. → <b>works</b>"
    },
    "u1a9": {
     "title": "9 · Reading for gist",
     "note": "Choose the best summary of Text 1.1.",
     "type": "quiz",
     "items": [
      {
       "q": "The best summary is …",
       "options": [
        "Priya gives a talk at a conference and sells her app to a hospital.",
        "A friendly chat in a coffee queue leads to a new business contract.",
        "Three people discuss the problems of hospital technology at the keynote."
       ],
       "answer": 1
      }
     ]
    },
    "u1a12": {
     "title": "12 · At the coffee break",
     "note": "Complete the dialogue. Then listen and check.",
     "type": "gap",
     "items": [
      {
       "q": "S: Thanks. I'm Sara, ___.",
       "answer": [
        "by the way"
       ]
      },
      {
       "q": "A: Nice to meet you, Sara. I'm Ahmed. So, ___?",
       "answer": [
        "what do you do"
       ]
      },
      {
       "q": "A: ___! I've always wanted to work in tourism.",
       "answer": [
        "that sounds great",
        "that's fascinating"
       ]
      },
      {
       "q": "A: Oh, the next session is starting. It's been a ___.",
       "answer": [
        "pleasure meeting you",
        "pleasure"
       ]
      },
      {
       "q": "S: You too. Let's ___.",
       "answer": [
        "keep in touch",
        "connect online"
       ]
      }
     ],
     "audio": "1.2",
     "eg": "S: Excuse me, I don't ___. Is this seat free? → <b>think we've met</b>"
    },
    "u1a21": {
     "title": "17 · Episode 1: the big picture",
     "note": "Listen to the episode. Choose the correct answer: a, b or c.",
     "type": "quiz",
     "items": [
      {
       "q": "1. How well do Hana and Tom know each other?",
       "options": [
        "They have just met.",
        "They are old colleagues.",
        "They are friends."
       ],
       "answer": 0
      },
      {
       "q": "2. Why does the conversation end?",
       "options": [
        "Hana has to make a call.",
        "Leo needs to leave.",
        "A session is starting."
       ],
       "answer": 2
      }
     ],
     "audio": "1.4",
     "eg": "Where does Tom work? → <b>in Rotterdam</b>"
    },
    "u1L2a": {
     "title": "2a · The welcome session",
     "note": "Listen. Complete the table: job, company / industry and city.",
     "type": "gap",
     "audio": "1.1",
     "items": [
      {
       "q": "Mei · Job → ___",
       "answer": [
        "product designer",
        "a product designer",
        "designer"
       ]
      },
      {
       "q": "Mei · Company / industry → ___",
       "answer": [
        "games studio",
        "a games studio",
        "games",
        "gaming"
       ]
      },
      {
       "q": "Mei · City → ___",
       "answer": [
        "Taipei"
       ]
      },
      {
       "q": "David · Job → ___",
       "answer": [
        "training",
        "responsible for training",
        "training manager"
       ]
      },
      {
       "q": "David · Company / industry → ___",
       "answer": [
        "hotel group",
        "a hotel group",
        "hotel",
        "hotels"
       ]
      },
      {
       "q": "David · City → ___",
       "answer": [
        "Prague"
       ]
      },
      {
       "q": "Lucas · Job → ___",
       "answer": [
        "customer service",
        "works in customer service"
       ]
      },
      {
       "q": "Lucas · Company / industry → ___",
       "answer": [
        "airline",
        "an airline"
       ]
      },
      {
       "q": "Lucas · City → ___",
       "answer": [
        "Lisbon"
       ]
      }
     ],
     "eg": "Rania · <b>accountant · engineering company · Cairo</b>"
    },
    "u1L14": {
     "title": "14 · Sentence stress",
     "note": "Listen. Which word is stressed?",
     "type": "quiz",
     "audio": "1.3",
     "items": [
      {
       "q": "What do you do?",
       "options": [
        "What",
        "you",
        "do"
       ],
       "answer": 2
      },
      {
       "q": "Have you got a card?",
       "options": [
        "Have",
        "got",
        "card"
       ],
       "answer": 2
      },
      {
       "q": "It's been a pleasure.",
       "options": [
        "It's",
        "been",
        "pleasure"
       ],
       "answer": 2
      }
     ],
     "eg": "Nice to meet you. → <b>meet</b>"
    },
    "u1L15": {
     "title": "15 · Up or down?",
     "note": "Listen. Does the voice go up ↗ or down ↘ at the end?",
     "type": "quiz",
     "audio": "1.3b",
     "items": [
      {
       "q": "Have you been to this event before?",
       "options": [
        "↗ up",
        "↘ down"
       ],
       "answer": 0
      },
      {
       "q": "How long have you worked there?",
       "options": [
        "↗ up",
        "↘ down"
       ],
       "answer": 1
      },
      {
       "q": "Oh, really?",
       "options": [
        "↗ up",
        "↘ down"
       ],
       "answer": 0
      }
     ],
     "eg": "What brings you here? → <b>↘ down</b>"
    },
    "u1L22": {
     "title": "18 · Leo, Hana and Tom",
     "note": "Listen again and complete the table below. Then do activity 19.",
     "type": "gap",
     "audio": "1.4b",
     "items": [
      {
       "q": "Hana · Job → ___",
       "answer": [
        "talent consultant",
        "a talent consultant",
        "hr",
        "hr consultant"
       ]
      },
      {
       "q": "Hana · Industry → ___",
       "answer": [
        "hr",
        "human resources",
        "recruitment",
        "recruiting",
        "tech recruitment",
        "hr / recruitment"
       ]
      },
      {
       "q": "Hana · Extra detail → ___",
       "answer": [
        "Seoul",
        "works in Seoul",
        "helps tech companies",
        "helps tech companies in Seoul",
        "recruits people from abroad",
        "helps companies recruit people from abroad",
        "communication",
        "hardest part is communication"
       ]
      },
      {
       "q": "Tom · Job → ___",
       "answer": [
        "finance",
        "works in finance",
        "in finance"
       ]
      },
      {
       "q": "Tom · Industry → ___",
       "answer": [
        "shipping",
        "shipping company",
        "a shipping company",
        "a shipping company in Rotterdam"
       ]
      },
      {
       "q": "Tom · Extra detail → ___",
       "answer": [
        "Rotterdam",
        "four years",
        "4 years",
        "about four years",
        "worked for a bank in London",
        "a bank in London",
        "bank in London",
        "worked for a bank",
        "fintech",
        "fintech sessions"
       ]
      }
     ],
     "eg": "Leo · <b>marketing manager · food tech · launching in Asia</b>"
    },
    "u1a6": {
     "title": "6 · Which tense?",
     "note": "Look at sentences a–f in your book.",
     "type": "quiz",
     "items": [
      {
       "q": "Which sentences connect the past and the present?",
       "options": [
        "a and b",
        "c and d",
        "e and f"
       ],
       "answer": 1
      },
      {
       "q": "Which describe finished actions at a specific time in the past?",
       "options": [
        "a and b",
        "c and d",
        "e and f"
       ],
       "answer": 2
      },
      {
       "q": "for eight years, so far → which tense?",
       "options": [
        "Present Simple",
        "Present Perfect",
        "Past Simple"
       ],
       "answer": 1
      },
      {
       "q": "in 2019, before that → which tense?",
       "options": [
        "Present Simple",
        "Present Perfect",
        "Past Simple"
       ],
       "answer": 2
      }
     ],
     "eg": "Which sentences describe a current job or a regular activity? → <b>a and b</b>"
    },
    "u1a10": {
     "title": "10 · Ten minutes before the keynote",
     "note": "Read again and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "What does Priya's app help nurses do?",
       "options": [
        "plan their shifts",
        "order medicine",
        "find patients"
       ],
       "answer": 0
      },
      {
       "q": "What is Fatima's job?",
       "options": [
        "software engineer",
        "nurse",
        "operations director at a hospital group"
       ],
       "answer": 2
      },
      {
       "q": "What did Daniel promise to send Priya?",
       "options": [
        "his business card",
        "an article about digital tools in the energy sector",
        "a contract"
       ],
       "answer": 1
      },
      {
       "q": "What happened two months after the forum?",
       "options": [
        "Priya's company signed its first contract outside India",
        "Daniel changed jobs",
        "Fatima visited Bangalore"
       ],
       "answer": 0
      }
     ],
     "eg": "Where is Daniel's company based? → <b>In Hamburg.</b>"
    },
    "u1a11": {
     "title": "11 · Find the words",
     "note": "Write the word or phrase from the text.",
     "type": "gap",
     "items": [
      {
       "q": "hearing something by accident → ___",
       "answer": [
        "overhearing"
       ]
      },
      {
       "q": "the main talk at a conference → ___",
       "answer": [
        "keynote",
        "the keynote"
       ]
      },
      {
       "q": "a formal business agreement → ___",
       "answer": [
        "contract",
        "a contract"
       ]
      }
     ],
     "eg": "becoming full of people → <b>filling up</b>"
    },
    "u1a16": {
     "title": "21 · Marta's profile",
     "note": "What is the purpose of each part?",
     "type": "quiz",
     "items": [
      {
       "q": "Teal: “I currently design online training programmes …”",
       "options": [
        "name, role and location",
        "current responsibilities",
        "past career history",
        "achievements",
        "interests and goals",
        "invitation to connect"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “My background is in education …”",
       "options": [
        "name, role and location",
        "current responsibilities",
        "past career history",
        "achievements",
        "interests and goals",
        "invitation to connect"
       ],
       "answer": 2
      },
      {
       "q": "Green: “Since then, I've created more than thirty digital courses …”",
       "options": [
        "name, role and location",
        "current responsibilities",
        "past career history",
        "achievements",
        "interests and goals",
        "invitation to connect"
       ],
       "answer": 3
      },
      {
       "q": "Orange: “I'm particularly interested in how technology can support remote teams …”",
       "options": [
        "name, role and location",
        "current responsibilities",
        "past career history",
        "achievements",
        "interests and goals",
        "invitation to connect"
       ],
       "answer": 4
      },
      {
       "q": "Grey: “I'm always happy to connect with people working in HR …”",
       "options": [
        "name, role and location",
        "current responsibilities",
        "past career history",
        "achievements",
        "interests and goals",
        "invitation to connect"
       ],
       "answer": 5
      }
     ],
     "eg": "Blue: “Hello, I'm Marta Ruiz, a learning and development coordinator based in Valencia …” → <b>name, role and location</b>"
    },
    "u1a23": {
     "title": "19 · Which expressions do they use?",
     "note": "Did the speakers in Episode 1 use these expressions?",
     "type": "quiz",
     "audio": "1.4",
     "items": [
      {
       "q": "May I introduce myself?",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 1
      },
      {
       "q": "What brings you to …?",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 0
      },
      {
       "q": "That must be challenging.",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 0
      },
      {
       "q": "I'd love to hear more about …",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 0
      },
      {
       "q": "Let's keep in touch.",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 1
      },
      {
       "q": "Sorry to interrupt, but …",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 0
      },
      {
       "q": "It's been really nice talking to you.",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 0
      }
     ],
     "eg": "Do you mind if I join you? → <b>✓ Yes, they use it</b>"
    },
    "u1can": {
     "title": "In a nutshell · Unit 1",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can introduce myself and my job clearly in a professional setting."
      },
      {
       "q": "I can describe my professional experience using the correct tenses."
      },
      {
       "q": "I can start, maintain and politely end a conversation with someone new."
      },
      {
       "q": "I can ask follow-up questions that show interest."
      },
      {
       "q": "I can choose polite language for formal and informal situations."
      },
      {
       "q": "I can write a short professional profile."
      }
     ]
    }
   },
   "card": "pages/card-u1.jpg?v=777f6f63",
   "card2": "pages/hd/card-u1.webp?v=817e5c02"
  },
  {
   "short": "Unit 2",
   "title": "Workplace Communication",
   "goals": "choosing the right channel · making polite requests · asking for information · writing a clear email · leaving and answering voicemails",
   "icon": "mail",
   "pages": [
    {
     "img": "pages/p018.jpg?v=a472e481",
     "label": "p. 18 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 79.9,
       "ex": "u2a1b"
      }
     ],
     "hd": "04813c25",
     "vec": "f6ac030e"
    },
    {
     "img": "pages/p019.jpg?v=163d805b",
     "label": "p. 19 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.8,
       "audio": "2.1",
       "lex": "u2L2a"
      }
     ],
     "hd": "d8ff3a2e",
     "vec": "961d7440"
    },
    {
     "img": "pages/p020.jpg?v=74f30445",
     "label": "p. 20 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.8,
       "ex": "u2a3"
      }
     ],
     "hd": "f14ef0c4",
     "vec": "cb24b9d7"
    },
    {
     "img": "pages/p021.jpg?v=a866a670",
     "label": "p. 21 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u2a6"
      },
      {
       "x": 3.6,
       "y": 59.5,
       "ex": "u2a7"
      }
     ],
     "hd": "53c81175",
     "vec": "26bdfe8b"
    },
    {
     "img": "pages/p022.jpg?v=28acb31c",
     "label": "p. 22 · Reading",
     "hotspots": [
      {
       "x": 96.4,
       "y": 20.9,
       "ex": "u2a9"
      },
      {
       "x": 96.4,
       "y": 45.3,
       "ex": "u2a10"
      },
      {
       "x": 96.4,
       "y": 67.2,
       "ex": "u2a11"
      }
     ],
     "hd": "86a787e2",
     "vec": "44a0f7a8"
    },
    {
     "img": "pages/p023.jpg?v=7dfb3264",
     "label": "p. 23 · Conversations & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 36.4,
       "audio": "2.2"
      },
      {
       "x": 3.6,
       "y": 41,
       "ex": "u2a12"
      },
      {
       "x": 96.4,
       "y": 36.4,
       "audio": "2.3",
       "lex": "u2L13"
      },
      {
       "x": 96.4,
       "y": 62.4,
       "audio": "2.3b"
      }
     ],
     "hd": "76f4be96",
     "vec": "4261406e"
    },
    {
     "img": "pages/p024.jpg?v=00315dea",
     "label": "p. 24 · Connected · Episode 2",
     "hotspots": [
      {
       "x": 3.6,
       "y": 32.9,
       "audio": "2.4"
      },
      {
       "x": 3.6,
       "y": 37.5,
       "ex": "u2a20"
      },
      {
       "x": 3.6,
       "y": 51,
       "audio": "2.4b"
      },
      {
       "x": 3.6,
       "y": 55.6,
       "ex": "u2L21"
      },
      {
       "x": 96.4,
       "y": 27.6,
       "ex": "u2a22"
      }
     ],
     "hd": "67881f55",
     "vec": "ea63cc84"
    },
    {
     "img": "pages/p025.jpg?v=f6da8653",
     "label": "p. 25 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 72.5,
       "ex": "u2a16"
      }
     ],
     "hd": "78d5ae82",
     "vec": "3f5e9653"
    },
    {
     "img": "pages/p026.jpg?v=79236093",
     "label": "p. 26 · Real-world task",
     "hd": "73454da8",
     "vec": "e6edec1c",
     "hotspots": []
    },
    {
     "img": "pages/p027.jpg?v=a45f7254",
     "label": "p. 27 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.6,
       "ex": "u2can"
      }
     ],
     "hd": "07b52c02",
     "vec": "3a472a3c"
    }
   ],
   "tracks": [
    {
     "id": "2.1",
     "title": "Tom's voicemail",
     "src": "audio/2.1.mp3?v=66d78050",
     "script": "TOM: Hi Leo, it's Tom Clarke from Nordhaven Shipping in Rotterdam – we met at the summit last month. I'm calling about your launch in Asia. Our sales team would like to send you a quote for shipping to Busan, but they need a couple of details first. Could you let me know how many containers you're planning for the first order, and roughly when you need them? If you could get back to me by Thursday, that'd be great. You can reach me on plus three one, one zero, five five five, zero one four seven. Or just send me an email. Thanks, Leo. Speak soon!"
    },
    {
     "id": "2.2",
     "title": "A call from Nordhaven",
     "src": "audio/2.2.mp3?v=85d80858",
     "script": "LEO: Verdeo Snacks, Leo Martins speaking.\nEMMA: Hello, Mr Martins. This is Emma Visser from Nordhaven Shipping. Tom Clarke gave me your number.\nLEO: Oh, hello. Please, call me Leo.\nEMMA: Thank you, Leo. I was wondering if you could help me. We're preparing a quote for your shipment to Busan.\nLEO: Of course. What do you need to know?\nEMMA: Could you tell me how many containers you need?\nLEO: Two for the first order.\nEMMA: Great. And do you know when the goods will be ready?\nLEO: I'm afraid I'm not sure yet. Can I get back to you on that?\nEMMA: No problem. Would you mind sending me an email when you know?\nLEO: Not at all. I'll do it by Friday.\nEMMA: Perfect. Thanks, Leo."
    },
    {
     "id": "2.3",
     "title": "Polite intonation",
     "src": "audio/2.3.mp3?v=0fc091da",
     "script": "Each sentence is said twice: once flat (bored) and once friendly (wide range). EX Could you send me the file? (a flat, b friendly) · 1 Would you mind waiting a moment? (a friendly, b flat) · 2 Sorry, could you repeat that? (a friendly, b flat) · 3 Thanks so much! (a flat, b friendly)"
    },
    {
     "id": "2.3b",
     "title": "Polite intonation",
     "src": "audio/2.3b.mp3?v=01678b53",
     "script": "Each sentence is said twice: once flat (bored) and once friendly (wide range). EX Could you send me the file? (a flat, b friendly) · 1 Would you mind waiting a moment? (a friendly, b flat) · 2 Sorry, could you repeat that? (a friendly, b flat) · 3 Thanks so much! (a flat, b friendly)"
    },
    {
     "id": "2.4",
     "title": "Connected · Ep. 2: You're on mute!",
     "src": "audio/2.4.mp3?v=4ef12766",
     "script": "HANA: Hi Leo! Can you hear me? … Leo? I think you're on mute.\nLEO: [laughs] Sorry! Is that better?\nHANA: Much better. Good morning – or good evening for me!\nLEO: Thanks for staying late, Hana. I know it's eight o'clock in Seoul.\nHANA: No problem. So, I've read your email. You'd like a marketing assistant, right?\nLEO: Exactly. Could you tell me how long the process usually takes?\nHANA: Usually about six weeks. Two weeks to find candidates, then the interviews.\nLEO: Six weeks … That's fine. Our launch is in September.\nHANA: OK. I was wondering if you could send me a short job description. Nothing long, just the main responsibilities.\nLEO: Sure. Would Wednesday be OK?\nHANA: Wednesday is perfect. And do you know if the person will work from the office or from home?\nLEO: Good question. Probably three days in the office. Can I get back to you on that?\nHANA: Of course. Oh – someone wants to join the call. It's Tom!\nTOM: Hi both! Sorry to interrupt. Hana, I saw your message about the logistics event. Would you mind sending me the link?\nHANA: Not at all. I'll put it in the chat now.\nTOM: Thanks. And Leo, did you get my voicemail?\nLEO: I did, Tom. Sorry, I haven't had time to reply. I'll email you the delivery dates tomorrow, I promise.\nTOM: No worries. Right, I'll let you two continue. Bye!\nHANA: Bye, Tom. So, Leo, let's touch base again next Friday?\nLEO: Perfect. Same time?\nHANA: Same time. And Leo – this time, check your microphone!\nLEO: [laughs] I will. Thanks, Hana. Bye!"
    },
    {
     "id": "2.4b",
     "title": "Connected · Ep. 2: You're on mute!",
     "src": "audio/2.4b.mp3?v=aa969344",
     "script": "HANA: Hi Leo! Can you hear me? … Leo? I think you're on mute.\nLEO: [laughs] Sorry! Is that better?\nHANA: Much better. Good morning – or good evening for me!\nLEO: Thanks for staying late, Hana. I know it's eight o'clock in Seoul.\nHANA: No problem. So, I've read your email. You'd like a marketing assistant, right?\nLEO: Exactly. Could you tell me how long the process usually takes?\nHANA: Usually about six weeks. Two weeks to find candidates, then the interviews.\nLEO: Six weeks … That's fine. Our launch is in September.\nHANA: OK. I was wondering if you could send me a short job description. Nothing long, just the main responsibilities.\nLEO: Sure. Would Wednesday be OK?\nHANA: Wednesday is perfect. And do you know if the person will work from the office or from home?\nLEO: Good question. Probably three days in the office. Can I get back to you on that?\nHANA: Of course. Oh – someone wants to join the call. It's Tom!\nTOM: Hi both! Sorry to interrupt. Hana, I saw your message about the logistics event. Would you mind sending me the link?\nHANA: Not at all. I'll put it in the chat now.\nTOM: Thanks. And Leo, did you get my voicemail?\nLEO: I did, Tom. Sorry, I haven't had time to reply. I'll email you the delivery dates tomorrow, I promise.\nTOM: No worries. Right, I'll let you two continue. Bye!\nHANA: Bye, Tom. So, Leo, let's touch base again next Friday?\nLEO: Perfect. Same time?\nHANA: Same time. And Leo – this time, check your microphone!\nLEO: [laughs] I will. Thanks, Hana. Bye!"
    }
   ],
   "exercises": {
    "u2a1b": {
     "title": "1b · What is each message about?",
     "note": "1 a document · 2 a meeting · 3 information about recruitment · 4 a call back. Write the number.",
     "type": "gap",
     "items": [
      {
       "q": "Message B ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "Message C ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "Message D ___",
       "answer": [
        "2"
       ]
      }
     ],
     "eg": "Message A → <b>3</b>"
    },
    "u2a3": {
     "title": "3 · Complete the messages",
     "note": "Use the correct form of expressions from the table above.",
     "type": "gap",
     "items": [
      {
       "q": "1. Sorry for the delay – I'll ___ to you by Thursday.",
       "answer": [
        "get back"
       ]
      },
      {
       "q": "2. Could you ___ me in the loop? I'd like to know how the launch is going.",
       "answer": [
        "keep"
       ]
      },
      {
       "q": "3. Emma hasn't sent the quote yet. I'll ___ her up this afternoon.",
       "answer": [
        "chase"
       ]
      },
      {
       "q": "4. The meeting is on Monday. I'll ___ on Sunday evening so nobody forgets.",
       "answer": [
        "send a reminder",
        "send everyone a reminder",
        "send a reminder to everyone"
       ]
      }
     ],
     "eg": "Hi Ana, I've ___ the new price list to this email. Let me know if anything is missing. → <b>attached</b>"
    },
    "u2a7": {
     "title": "7 · Make it more polite",
     "note": "Write the full question or request. Punctuation doesn't matter.",
     "type": "gap",
     "items": [
      {
       "q": "1. Has Tom sent the quote? → ___",
       "answer": [
        "do you know if tom has sent the quote",
        "could you tell me if tom has sent the quote",
        "could you tell me whether tom has sent the quote",
        "can you tell me if tom has sent the quote",
        "can you tell me whether tom has sent the quote",
        "do you know whether tom has sent the quote",
        "would you mind telling me if tom has sent the quote",
        "would you mind telling me whether tom has sent the quote",
        "i was wondering if tom has sent the quote",
        "i was wondering whether tom has sent the quote",
        "i'd like to know if tom has sent the quote",
        "i'd like to know whether tom has sent the quote",
        "i would like to know if tom has sent the quote",
        "i would like to know whether tom has sent the quote"
       ]
      },
      {
       "q": "2. When does the delivery arrive? → ___",
       "answer": [
        "do you know when the delivery arrives",
        "could you tell me when the delivery arrives",
        "can you tell me when the delivery arrives",
        "would you mind telling me when the delivery arrives",
        "i was wondering when the delivery arrives",
        "i'd like to know when the delivery arrives",
        "i would like to know when the delivery arrives"
       ]
      },
      {
       "q": "3. Call me back. → ___",
       "answer": [
        "could you call me back",
        "would you mind calling me back",
        "can you call me back",
        "would you call me back",
        "i was wondering if you could call me back",
        "could you call me back please",
        "would you mind calling me back please",
        "can you call me back please",
        "would you call me back please",
        "i was wondering if you could call me back please"
       ]
      },
      {
       "q": "4. Check the figures. → ___",
       "answer": [
        "would you mind checking the figures",
        "could you check the figures",
        "can you check the figures",
        "would you check the figures",
        "i was wondering if you could check the figures",
        "would you mind checking the figures please",
        "could you check the figures please",
        "can you check the figures please",
        "would you check the figures please",
        "i was wondering if you could check the figures please"
       ]
      },
      {
       "q": "5. Can you help me? → ___",
       "answer": [
        "i was wondering if you could help me",
        "could you help me",
        "would you mind helping me",
        "do you think you could help me",
        "i was wondering if you could help me please",
        "could you help me please",
        "would you mind helping me please",
        "do you think you could help me please"
       ]
      }
     ],
     "eg": "Where is the meeting room? → <b>Could you tell me where the meeting room is?</b>"
    },
    "u2a9": {
     "title": "9 · Which paragraph?",
     "type": "gap",
     "items": [
      {
       "q": "… compares one call with a lot of emails? → paragraph ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "… mentions messages late in the evening? → paragraph ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "… gives the number of messages per day? → paragraph ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "… says when to stop writing emails? → paragraph ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "… mentions celebrating success? → paragraph ___",
       "answer": [
        "5"
       ]
      }
     ],
     "note": "Which paragraph (1–6) …? Write the number.",
     "eg": "… lists three questions to ask yourself? → paragraph <b>6</b>"
    },
    "u2a10": {
     "title": "10 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Email is good for people in other time zones.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Chat messages are easy to find later.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "The writer thinks difficult feedback should be given by email.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "After a call, it is a good idea to send a summary.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "note": "Read Text 2.1 again.",
     "eg": "Most communication problems are caused by grammar mistakes. → <b>False</b>"
    },
    "u2a12": {
     "title": "12 · A call from Nordhaven",
     "type": "quiz",
     "items": [
      {
       "q": "EMMA: I was wondering ___ help me.",
       "options": [
        "if you could",
        "could you"
       ],
       "answer": 0
      },
      {
       "q": "EMMA: Could you tell me how many containers ___?",
       "options": [
        "do you need",
        "you need"
       ],
       "answer": 1
      },
      {
       "q": "EMMA: And do you know when ___ ready?",
       "options": [
        "the goods will be",
        "will the goods be"
       ],
       "answer": 0
      },
      {
       "q": "LEO: ___ I'm not sure yet.",
       "options": [
        "I fear",
        "I'm afraid"
       ],
       "answer": 1
      },
      {
       "q": "LEO: Can I ___ to you on that?",
       "options": [
        "come back",
        "get back"
       ],
       "answer": 1
      },
      {
       "q": "EMMA: ___. Would you mind … me an email?",
       "options": [
        "No problem",
        "No worry"
       ],
       "answer": 0
      },
      {
       "q": "EMMA: Would you mind ___ me an email when you know?",
       "options": [
        "sending",
        "to send"
       ],
       "answer": 0
      },
      {
       "q": "LEO: ___. I'll do it by Friday.",
       "options": [
        "Yes, I mind",
        "Not at all"
       ],
       "answer": 1
      }
     ],
     "note": "Choose the correct expression in each line. Then listen and check.",
     "audio": "2.2",
     "eg": "LEO: Verdeo Snacks, Leo Martins ___. → <b>speaking</b>"
    },
    "u2a20": {
     "title": "17 · Episode 2: Is it true?",
     "type": "quiz",
     "items": [
      {
       "q": "Hana has already read Leo's email.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Verdeo's launch is in September.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Hana wants a long, detailed job description.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Tom apologises for being late.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Tom has a question for Leo too.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      }
     ],
     "note": "Listen to the episode. Is it true? (In the book, tick the true sentences.)",
     "audio": "2.4",
     "eg": "It is evening in Seoul. → <b>Yes</b>"
    },
    "u2a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "You'd ___ a marketing assistant, right?",
       "answer": [
        "like"
       ]
      },
      {
       "q": "Could you tell me how long the process usually ___?",
       "answer": [
        "takes"
       ]
      },
      {
       "q": "Would Wednesday ___ OK?",
       "answer": [
        "be"
       ]
      },
      {
       "q": "Can I get ___ to you on that?",
       "answer": [
        "back"
       ]
      },
      {
       "q": "Let's touch ___ again next Friday?",
       "answer": [
        "base"
       ]
      }
     ],
     "note": "Then check your answers in the audioscript on page 157.",
     "eg": "Thanks for ___ late, Hana. → <b>staying</b>"
    },
    "u2L2a": {
     "title": "2a · Tom's voicemail",
     "note": "Listen to Tom's voicemail. Complete the notes.",
     "type": "gap",
     "audio": "2.1",
     "items": [
      {
       "q": "About → ___",
       "answer": [
        "Leo's launch in Asia",
        "launch in Asia",
        "the launch in Asia",
        "Asia launch",
        "launch in asia",
        "Leo's Asia launch",
        "a quote for shipping to Busan",
        "quote for shipping to Busan",
        "shipping to Busan",
        "a quote"
       ]
      },
      {
       "q": "Tom needs to know → ___",
       "answer": [
        "how many containers and when",
        "how many containers and when you need them",
        "how many containers and roughly when",
        "how many containers",
        "number of containers and when",
        "containers and when",
        "how many containers and the date"
       ]
      },
      {
       "q": "Deadline → ___",
       "answer": [
        "Thursday",
        "by Thursday",
        "on Thursday"
       ]
      }
     ]
    },
    "u2L13": {
     "title": "13 · Polite intonation",
     "type": "quiz",
     "items": [
      {
       "q": "1. Would you mind waiting a moment?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "2. Sorry, could you repeat that?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "3. Thanks so much!",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      }
     ],
     "note": "Listen to each sentence twice. Which version sounds friendly – a or b?",
     "audio": "2.3",
     "eg": "Could you send me the file? → <b>b</b>"
    },
    "u2L21": {
     "title": "18 · Correct the summary",
     "type": "gap",
     "items": [
      {
       "q": "The new marketing assistant will probably work \"two\" days a week in the office. → ___",
       "answer": [
        "three",
        "three days"
       ]
      },
      {
       "q": "The recruitment process usually lasts about \"four\" weeks. → ___",
       "answer": [
        "six",
        "six weeks"
       ]
      },
      {
       "q": "… he would like Hana to send him \"a report\". → ___",
       "answer": [
        "the link",
        "a link",
        "link",
        "the link to the event",
        "the link to the logistics event"
       ]
      },
      {
       "q": "Leo promises to email Tom \"the prices\" tomorrow. → ___",
       "answer": [
        "the delivery dates",
        "delivery dates",
        "the dates"
       ]
      },
      {
       "q": "… Hana tells Leo to check his \"camera\" next time. → ___",
       "answer": [
        "microphone",
        "his microphone",
        "mic",
        "the microphone"
       ]
      }
     ],
     "note": "Listen again. The summary has five more mistakes. Write the correct words. Then do activity 19.",
     "audio": "2.4b",
     "eg": "… Leo says he can send it on \"Friday\". → <b>Wednesday</b>"
    },
    "u2a6": {
     "title": "6 · Direct or polite?",
     "note": "Look at the table in your book.",
     "type": "quiz",
     "items": [
      {
       "q": "What happens to the word order in the polite questions?",
       "options": [
        "The subject comes before the verb, like in a statement",
        "The verb comes before the subject",
        "Nothing changes"
       ],
       "answer": 0
      },
      {
       "q": "What happens to does in the polite version?",
       "options": [
        "It stays",
        "It disappears and the verb takes -s (works)",
        "It becomes did"
       ],
       "answer": 1
      },
      {
       "q": "When do we use if?",
       "options": [
        "with yes/no questions",
        "with wh- questions",
        "with orders"
       ],
       "answer": 0
      },
      {
       "q": "Which form comes after Would you mind …?",
       "options": [
        "infinitive (wait)",
        "-ing form (waiting)",
        "to + infinitive (to wait)"
       ],
       "answer": 1
      }
     ]
    },
    "u2a11": {
     "title": "11 · Find the words",
     "type": "gap",
     "items": [
      {
       "q": "at once, without waiting (paragraph 3) → ___",
       "answer": [
        "immediately"
       ]
      },
      {
       "q": "when people understand something wrongly (paragraph 4) → ___",
       "answer": [
        "misunderstanding",
        "a misunderstanding"
       ]
      },
      {
       "q": "a written document you can check later (paragraph 6) → ___",
       "answer": [
        "record",
        "a record",
        "written record",
        "a written record"
       ]
      }
     ],
     "note": "Write the word from the text.",
     "eg": "a series of emails on one topic (paragraph 2) → <b>thread</b>"
    },
    "u2a16": {
     "title": "21 · Leo's email in the right order",
     "type": "gap",
     "items": [
      {
       "q": "\"If you need any more information …\" → paragraph ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "\"Thank you for your call yesterday …\" → paragraph ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "\"Ideally, candidates should speak Korean and English …\" → paragraph ___",
       "answer": [
        "3"
       ]
      }
     ],
     "note": "The paragraphs of Leo's email on page 25 are in the wrong order. Number them 1–4.",
     "eg": "\"As we discussed, we would like to hire …\" → paragraph <b>2</b>"
    },
    "u2can": {
     "title": "In a nutshell · Unit 2",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can choose the right channel for different messages."
      },
      {
       "q": "I can make polite requests and answer them."
      },
      {
       "q": "I can ask for information with indirect questions."
      },
      {
       "q": "I can leave and understand a voicemail."
      },
      {
       "q": "I can write a clear, polite request email."
      },
      {
       "q": "I can say no or ask for more time without sounding rude."
      }
     ]
    }
   },
   "card": "pages/card-u2.jpg?v=c3f61358",
   "card2": "pages/hd/card-u2.webp?v=ffd9d630"
  },
  {
   "short": "Unit 3",
   "title": "Company & Roles",
   "goals": "describing a company · explaining departments and roles · talking about current projects · giving a company tour · describing processes",
   "icon": "building",
   "pages": [
    {
     "img": "pages/p028.jpg?v=a34e4cbf",
     "label": "p. 28 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.8,
       "ex": "u3a1b"
      }
     ],
     "hd": "d2f3761b",
     "vec": "f4a85baf"
    },
    {
     "img": "pages/p029.jpg?v=9b526f5b",
     "label": "p. 29 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.9,
       "audio": "3.1",
       "lex": "u3L2a"
      }
     ],
     "hd": "715be2d3",
     "vec": "b790ad27"
    },
    {
     "img": "pages/p030.jpg?v=bd1b259d",
     "label": "p. 30 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 58.6,
       "ex": "u3a3"
      },
      {
       "x": 96.4,
       "y": 38.7,
       "ex": "u3a4"
      }
     ],
     "hd": "497897db",
     "vec": "6a007c44"
    },
    {
     "img": "pages/p031.jpg?v=961786f5",
     "label": "p. 31 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u3a6"
      },
      {
       "x": 3.6,
       "y": 52.2,
       "ex": "u3a7"
      }
     ],
     "hd": "85853f67",
     "vec": "40cf8f69"
    },
    {
     "img": "pages/p032.jpg?v=25964aab",
     "label": "p. 32 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 71.8,
       "ex": "u3a9"
      },
      {
       "x": 96.4,
       "y": 29.7,
       "ex": "u3a10"
      }
     ],
     "hd": "e434b890",
     "vec": "3f83a78a"
    },
    {
     "img": "pages/p033.jpg?v=d132d08a",
     "label": "p. 33 · Functional language",
     "hotspots": [
      {
       "x": 3.6,
       "y": 37.2,
       "ex": "u3a12"
      },
      {
       "x": 96.4,
       "y": 37.2,
       "audio": "3.2",
       "lex": "u3L14"
      },
      {
       "x": 96.4,
       "y": 52,
       "audio": "3.2b",
       "lex": "u3L15"
      }
     ],
     "hd": "e258cd0e",
     "vec": "4a0baf75"
    },
    {
     "img": "pages/p034.jpg?v=e27beb6e",
     "label": "p. 34 · Connected · Ep. 3",
     "hotspots": [
      {
       "x": 3.6,
       "y": 38.2,
       "audio": "3.3"
      },
      {
       "x": 3.6,
       "y": 42.8,
       "ex": "u3a20"
      },
      {
       "x": 3.6,
       "y": 59.9,
       "audio": "3.3b"
      },
      {
       "x": 3.6,
       "y": 64.5,
       "ex": "u3a21"
      },
      {
       "x": 96.4,
       "y": 31.2,
       "ex": "u3a22"
      }
     ],
     "hd": "4589c1fd",
     "vec": "75c73eee"
    },
    {
     "img": "pages/p035.jpg?v=4bda1ab0",
     "label": "p. 35 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.7,
       "ex": "u3a16"
      }
     ],
     "hd": "62aea955",
     "vec": "808b7394"
    },
    {
     "img": "pages/p036.jpg?v=e92a49cb",
     "label": "p. 36 · Real-world task",
     "hd": "97e042c9",
     "vec": "ef4c9297",
     "hotspots": []
    },
    {
     "img": "pages/p037.jpg?v=18c5bbbc",
     "label": "p. 37 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 69,
       "ex": "u3can"
      }
     ],
     "hd": "1aa34ad6",
     "vec": "77c1aae9"
    },
    {
     "img": "pages/p038.jpg?v=c5ab5681",
     "label": "p. 38 · Review 1 · Game",
     "hd": "1be8e7e6",
     "vec": "a653c6aa",
     "hotspots": []
    },
    {
     "img": "pages/p039.jpg?v=ef5ebf5e",
     "label": "p. 39 · Review 1 · Skills",
     "hd": "30435e01",
     "vec": "9e445894",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "r1a2"
      },
      {
       "x": 96.4,
       "y": 16.6,
       "audio": "R1"
      },
      {
       "x": 96.4,
       "y": 21.2,
       "ex": "r1a4"
      },
      {
       "x": 96.4,
       "y": 44.2,
       "ex": "r1a5"
      }
     ]
    },
    {
     "img": "pages/p040.jpg?v=53f72f11",
     "label": "p. 40 · Review 1 · Mediation",
     "hd": "9a41ba58",
     "vec": "35c3bbaf",
     "hotspots": []
    },
    {
     "img": "pages/p041.jpg?v=40024fd3",
     "label": "p. 41 · Review 1 · Culture",
     "hd": "3e2e33f4",
     "vec": "037b0eaf",
     "hotspots": []
    }
   ],
   "tracks": [
    {
     "id": "3.1",
     "title": "Who does what?",
     "src": "audio/3.1.mp3?v=86d7a4a4",
     "script": "HELENA: My name's Helena Duarte and I'm the HR manager. I'm responsible for recruitment and training. I usually interview candidates and I organise induction days for new staff. Right now we're hiring twenty new people for our second factory, so it's a very busy time!\nRAFAEL: I'm Rafael Costa. I work in the finance department as a finance assistant. I prepare invoices, I pay our suppliers and I check the monthly figures. This month I'm helping with the budget for the Asia launch, so I'm working closely with the marketing team.\nDIEGO: Hi, I'm Diego Alves, and I'm the logistics manager. I organise deliveries to supermarkets all over Brazil, and I deal with the transport and shipping companies. Currently, I'm planning our first exports to Korea with Nordhaven Shipping.\nANA: Hi, I'm Ana Ribeiro, and I'm a production supervisor here at Verdeo. I check that every production line runs safely and on time, and I manage a team of twelve people. At the moment we're testing a new line for protein bars, so I'm spending a lot of time on the factory floor."
    },
    {
     "id": "3.2",
     "title": "Word stress in job titles",
     "src": "audio/3.2.mp3?v=79cdb0e7",
     "script": "MANager · diRECtor · acCOUNtant · engiNEER · ANalyst · asSIStant · SUpervisor · reCEPtionist"
    },
    {
     "id": "3.2b",
     "title": "Word stress in job titles",
     "src": "audio/3.2b.mp3?v=fbc1c411",
     "script": "MANager · diRECtor · acCOUNtant · engiNEER · ANalyst · asSIStant · SUpervisor · reCEPtionist"
    },
    {
     "id": "3.3",
     "title": "Connected · Ep. 3: Welcome to Verdeo",
     "src": "audio/3.3.mp3?v=58b28c7c",
     "script": "LEO: Hana, Tom – welcome to Verdeo! How was the flight?\nHANA: Long! But I'm very happy to be here.\nTOM: Me too. This building is amazing, Leo.\nLEO: Thanks. We moved here two years ago, when the company started growing really fast. Come on, let me show you around. This way, please.\nLEO: So, on your left you can see the marketing area. This is where the magic happens! The team is working on the campaign for Korea at the moment – they're designing the new packaging.\nHANA: How many people work in marketing?\nLEO: Twenty-two. Most of them are under thirty. … OK, through here is the lab. All our new flavours are tested here first – by our own team, before customers see them.\nTOM: Do you get to taste them?\nLEO: [laughs] Every Friday. It's the best part of my job. … And this is the canteen. Lunch is free for everyone – the CEO thinks it's important that people from different departments eat together.\nHANA: That's interesting. Candidates in Seoul always ask about the company culture. Can I take some photos for them?\nLEO: Of course – but not in the lab or in production, I'm afraid. Food safety rules.\nHANA: No problem.\nLEO: Finally, the warehouse. Tom, I'd like you to meet Diego. He's in charge of logistics.\nDIEGO: Hi Tom! Great to meet you in person at last.\nTOM: You too, Diego. I've got lots of questions about the shipment.\nDIEGO: And I've got lots of answers. Coffee first?\nLEO: Good idea. Hana, shall we go and meet Helena from HR? She's waiting for us upstairs.\nHANA: Perfect. Lead the way!"
    },
    {
     "id": "3.3b",
     "title": "Connected · Ep. 3: Welcome to Verdeo",
     "src": "audio/3.3b.mp3?v=8cc9fd98",
     "script": "LEO: Hana, Tom – welcome to Verdeo! How was the flight?\nHANA: Long! But I'm very happy to be here.\nTOM: Me too. This building is amazing, Leo.\nLEO: Thanks. We moved here two years ago, when the company started growing really fast. Come on, let me show you around. This way, please.\nLEO: So, on your left you can see the marketing area. This is where the magic happens! The team is working on the campaign for Korea at the moment – they're designing the new packaging.\nHANA: How many people work in marketing?\nLEO: Twenty-two. Most of them are under thirty. … OK, through here is the lab. All our new flavours are tested here first – by our own team, before customers see them.\nTOM: Do you get to taste them?\nLEO: [laughs] Every Friday. It's the best part of my job. … And this is the canteen. Lunch is free for everyone – the CEO thinks it's important that people from different departments eat together.\nHANA: That's interesting. Candidates in Seoul always ask about the company culture. Can I take some photos for them?\nLEO: Of course – but not in the lab or in production, I'm afraid. Food safety rules.\nHANA: No problem.\nLEO: Finally, the warehouse. Tom, I'd like you to meet Diego. He's in charge of logistics.\nDIEGO: Hi Tom! Great to meet you in person at last.\nTOM: You too, Diego. I've got lots of questions about the shipment.\nDIEGO: And I've got lots of answers. Coffee first?\nLEO: Good idea. Hana, shall we go and meet Helena from HR? She's waiting for us upstairs.\nHANA: Perfect. Lead the way!"
    },
    {
     "id": "R1",
     "title": "Review 1 · A voicemail from HR",
     "src": "audio/R1.mp3?v=f806cdb1",
     "script": "HELENA: Hello, this is Helena Duarte from HR at Verdeo Snacks. I'm calling about your induction day. It's on Monday the second of June, and it starts at half past eight. Please go to reception on the ground floor and ask for me. Don't forget to bring your ID card and your bank details for the payroll. Your first meeting is with your new manager, Leo Martins, at ten o'clock. If you have any questions, just call me back on extension two-one-four. See you on Monday!"
    }
   ],
   "exercises": {
    "u3a1b": {
     "title": "1b · Verdeo Snacks at a glance",
     "note": "Use the fact box on page 28.",
     "type": "gap",
     "items": [
      {
       "q": "1. Number of employees: ___",
       "answer": [
        "240"
       ]
      },
      {
       "q": "2. It makes plant-based snack bars and ___.",
       "answer": [
        "crackers"
       ]
      },
      {
       "q": "3. Next step: a launch in ___.",
       "answer": [
        "south korea",
        "korea"
       ]
      }
     ],
     "eg": "When was the company founded? → <b>In 2018.</b>"
    },
    "u3a3": {
     "title": "3 · Which department?",
     "note": "Write the department.",
     "type": "gap",
     "items": [
      {
       "q": "1. Your laptop doesn't work. → ___",
       "answer": [
        "it"
       ]
      },
      {
       "q": "2. You want to apply for a job. → ___",
       "answer": [
        "hr",
        "human resources"
       ]
      },
      {
       "q": "3. An invoice hasn't been paid. → ___",
       "answer": [
        "finance"
       ]
      },
      {
       "q": "4. A delivery hasn't arrived. → ___",
       "answer": [
        "logistics"
       ]
      }
     ],
     "eg": "A customer says a product tastes strange. → <b>Quality</b>"
    },
    "u3a4": {
     "title": "4 · Who does what?",
     "note": "look after · be based in · report to · be responsible for · work closely with · be in charge of",
     "type": "gap",
     "items": [
      {
       "q": "1. The Operations Director ___ production, logistics and quality.",
       "answer": [
        "is in charge of",
        "is responsible for"
       ]
      },
      {
       "q": "2. The IT team ___ the company's computers and software.",
       "answer": [
        "looks after"
       ]
      },
      {
       "q": "3. Marketing ___ Sales on new campaigns.",
       "answer": [
        "works closely with"
       ]
      },
      {
       "q": "4. The head office ___ São Paulo.",
       "answer": [
        "is based in"
       ]
      },
      {
       "q": "5. The HR Manager ___ recruitment and training.",
       "answer": [
        "is responsible for",
        "is in charge of"
       ]
      }
     ],
     "eg": "Leo <b>reports to</b> the Commercial Director."
    },
    "u3a7": {
     "title": "7 · Present Simple or Continuous?",
     "type": "quiz",
     "items": [
      {
       "q": "This week he ___ Tom Clarke from Nordhaven Shipping.",
       "options": [
        "meets",
        "is meeting"
       ],
       "answer": 1
      },
      {
       "q": "Verdeo ___ plant-based snacks.",
       "options": [
        "is making",
        "makes"
       ],
       "answer": 1
      },
      {
       "q": "At the moment, the company ___ very fast.",
       "options": [
        "is growing",
        "grows"
       ],
       "answer": 0
      },
      {
       "q": "Leo ___ to Asia.",
       "options": [
        "doesn't usually travel",
        "isn't usually travelling"
       ],
       "answer": 0
      },
      {
       "q": "I ___ the Finance Director quite well.",
       "options": [
        "know",
        "am knowing"
       ],
       "answer": 0
      },
      {
       "q": "Sorry, Helena can't talk now. She ___ a candidate.",
       "options": [
        "interviews",
        "is interviewing"
       ],
       "answer": 1
      }
     ],
     "eg": "Diego <b><u>organises</u></b> deliveries to supermarkets every day.",
     "note": "Underline the correct option in each sentence."
    },
    "u3a9": {
     "title": "9 · How a Verdeo bar is made",
     "note": "Write the number of each step (1–6).",
     "type": "gap",
     "items": [
      {
       "q": "Ingredients are checked → step ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "The mixture is pressed → step ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "Bars are baked → step ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "Bars are packed → step ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "Boxes are delivered → step ___",
       "answer": [
        "6"
       ]
      }
     ],
     "eg": "Ingredients are bought → step <b>1</b>"
    },
    "u3a12": {
     "title": "12 · A company tour",
     "note": "questions · where · around · in charge of · left · meet · way",
     "type": "gap",
     "items": [
      {
       "q": "This ___, please.",
       "answer": [
        "way"
       ]
      },
      {
       "q": "On your ___ you can see our marketing team.",
       "answer": [
        "left"
       ]
      },
      {
       "q": "This is ___ we plan all our campaigns.",
       "answer": [
        "where"
       ]
      },
      {
       "q": "I'd like you to ___ Helena.",
       "answer": [
        "meet"
       ]
      },
      {
       "q": "She's ___ recruitment.",
       "answer": [
        "in charge of"
       ]
      },
      {
       "q": "Do you have any ___?",
       "answer": [
        "questions"
       ]
      }
     ],
     "eg": "Let me show you <b>around</b>."
    },
    "u3a20": {
     "title": "17 · The tour",
     "note": "Number the places in the order they visit them (1 = first, 4 = last).",
     "type": "gap",
     "audio": "3.3",
     "items": [
      {
       "q": "the lab → ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "the warehouse → ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "the marketing area → ___",
       "answer": [
        "1"
       ]
      }
     ],
     "eg": "the canteen → <b>3</b>"
    },
    "u3a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "New flavours are tested by customers in the lab.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "The marketing team is designing the packaging for Korea.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Hana wants to know about the company culture.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Helena is waiting for them in the canteen.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ],
     "note": "Listen again. True or false? Then do activity 19.",
     "audio": "3.3b",
     "eg": "Verdeo moved into this building two years ago. → <b>True</b>"
    },
    "u3a22": {
     "title": "19 · What Leo says",
     "type": "gap",
     "items": [
      {
       "q": "This is ___ the magic happens.",
       "answer": [
        "where"
       ]
      },
      {
       "q": "The team is ___ on the campaign for Korea at the moment.",
       "answer": [
        "working"
       ]
      },
      {
       "q": "All our new flavours ___ here first.",
       "answer": [
        "are tested"
       ]
      },
      {
       "q": "I'd like you to ___ Diego.",
       "answer": [
        "meet"
       ]
      },
      {
       "q": "He's in ___ of logistics.",
       "answer": [
        "charge"
       ]
      }
     ],
     "eg": "Let me <b>show</b> you around."
    },
    "r1a4": {
     "title": "Review 1 · 4 · Induction day",
     "note": "Listen to Helena's voicemail and complete the notes.",
     "type": "gap",
     "audio": "R1",
     "items": [
      {
       "q": "Start time: ___",
       "answer": [
        "830",
        "8:30",
        "half past eight",
        "830 am",
        "830am"
       ]
      },
      {
       "q": "Go to: ___",
       "answer": [
        "reception",
        "reception on the ground floor"
       ]
      },
      {
       "q": "Bring: ___",
       "answer": [
        "id card and bank details",
        "your id card and bank details",
        "id and bank details",
        "id card and bank details for the payroll"
       ]
      },
      {
       "q": "First meeting with: ___",
       "answer": [
        "leo martins",
        "leo"
       ]
      }
     ],
     "eg": "Date: <b>Monday 2 June</b>"
    },
    "r1a5": {
     "title": "Review 1 · 5 · Language check",
     "note": "Write the correct sentence. Punctuation doesn't matter.",
     "type": "gap",
     "items": [
      {
       "q": "1. Could you tell me where is the lab? → ___",
       "answer": [
        "could you tell me where the lab is",
        "can you tell me where the lab is"
       ]
      },
      {
       "q": "2. She is working in Finance for six years. → ___",
       "answer": [
        "she has worked in finance for six years",
        "she's worked in finance for six years",
        "she has been working in finance for six years",
        "she's been working in finance for six years"
       ]
      },
      {
       "q": "3. Would you mind to call me back? → ___",
       "answer": [
        "would you mind calling me back",
        "would you mind calling me back please"
       ]
      },
      {
       "q": "4. The bars are pack by machines. → ___",
       "answer": [
        "the bars are packed by machines",
        "the bars are packed by machine",
        "the bars are packed by a machine"
       ]
      },
      {
       "q": "5. We are needing a new assistant. → ___",
       "answer": [
        "we need a new assistant",
        "we are looking for a new assistant",
        "we're looking for a new assistant"
       ]
      },
      {
       "q": "6. Do you know does Tom speak Portuguese? → ___",
       "answer": [
        "do you know if tom speaks portuguese",
        "do you know whether tom speaks portuguese",
        "could you tell me if tom speaks portuguese",
        "could you tell me whether tom speaks portuguese"
       ]
      },
      {
       "q": "7. Diego is responsible of logistics. → ___",
       "answer": [
        "diego is responsible for logistics"
       ]
      },
      {
       "q": "8. What do you do at the moment? → What ___ at the moment?",
       "answer": [
        "are you doing",
        "are you working on"
       ]
      },
      {
       "q": "9. What is your work? → What ___?",
       "answer": [
        "do you do"
       ]
      }
     ],
     "eg": "I work here since 2019. → <b>I've worked here since 2019.</b>"
    },
    "u3L2a": {
     "title": "2a · Who does what?",
     "note": "Four Verdeo employees talk about their jobs. Listen and complete the table below.",
     "type": "gap",
     "audio": "3.1",
     "items": [
      {
       "q": "Rafael · Usual responsibilities → ___",
       "answer": [
        "prepares invoices and checks the figures",
        "prepares invoices, pays suppliers and checks the figures",
        "prepares invoices, pays suppliers and checks the monthly figures",
        "prepares invoices",
        "invoices",
        "invoices, suppliers and figures",
        "prepares invoices and pays suppliers"
       ]
      },
      {
       "q": "Rafael · Current project → ___",
       "answer": [
        "helping with the budget for the Asia launch",
        "budget for the Asia launch",
        "the budget for the Asia launch",
        "the Asia launch budget",
        "helping with the budget",
        "budget for Asia launch",
        "helping with the Asia launch budget"
       ]
      },
      {
       "q": "Helena · Usual responsibilities → ___",
       "answer": [
        "interviews candidates and organises induction days",
        "interviews candidates and organizes induction days",
        "recruitment and training",
        "interviewing candidates",
        "interviews candidates",
        "organises induction days",
        "recruitment",
        "interviews candidates and organises induction days for new staff"
       ]
      },
      {
       "q": "Helena · Current project → ___",
       "answer": [
        "hiring 20 new people",
        "hiring twenty new people",
        "hiring 20 people",
        "hiring twenty people",
        "hiring twenty new people for the second factory",
        "hiring 20 new people for the second factory"
       ]
      },
      {
       "q": "Diego · Usual responsibilities → ___",
       "answer": [
        "organises deliveries to supermarkets",
        "organises deliveries",
        "deliveries",
        "deliveries to supermarkets",
        "organises deliveries to supermarkets all over Brazil",
        "deals with transport and shipping companies",
        "organising deliveries"
       ]
      },
      {
       "q": "Diego · Current project → ___",
       "answer": [
        "planning the first exports to Korea",
        "planning first exports to Korea",
        "first exports to Korea",
        "exports to Korea",
        "planning exports to Korea",
        "the first exports to Korea",
        "planning our first exports to Korea"
       ]
      }
     ],
     "eg": "Ana · <b>checks the production lines</b> · <b>testing a new line for protein bars</b>"
    },
    "u3L14": {
     "title": "14 · Word stress in job titles",
     "note": "Listen. Which syllable is stressed?",
     "eg": "<b><u>man</u></b>ager → MAnager",
     "type": "quiz",
     "audio": "3.2",
     "items": [
      {
       "q": "director",
       "options": [
        "DIrector",
        "diRECtor",
        "direcTOR"
       ],
       "answer": 1
      },
      {
       "q": "accountant",
       "options": [
        "ACcountant",
        "acCOUNtant",
        "accounTANT"
       ],
       "answer": 1
      },
      {
       "q": "engineer",
       "options": [
        "ENgineer",
        "enGIneer",
        "engiNEER"
       ],
       "answer": 2
      },
      {
       "q": "analyst",
       "options": [
        "ANalyst",
        "aNAlyst",
        "anaLYST"
       ],
       "answer": 0
      },
      {
       "q": "assistant",
       "options": [
        "ASsistant",
        "asSIStant",
        "assisTANT"
       ],
       "answer": 1
      },
      {
       "q": "supervisor",
       "options": [
        "SUpervisor",
        "suPERvisor",
        "superVIsor"
       ],
       "answer": 0
      },
      {
       "q": "receptionist",
       "options": [
        "REceptionist",
        "reCEPtionist",
        "recepTIOnist"
       ],
       "answer": 1
      }
     ]
    },
    "u3L15": {
     "title": "15 · Stress patterns",
     "note": "Write the job titles in the correct column. Then listen again and repeat.",
     "type": "gap",
     "audio": "3.2b",
     "table": {
      "head": [
       "Ooo",
       "oOo",
       "ooO",
       "Oooo",
       "oOoo"
      ],
      "rows": 3,
      "ex": [
       0,
       0
      ],
      "cols": [
       [
        "manager",
        "analyst"
       ],
       [
        "director",
        "accountant",
        "assistant"
       ],
       [
        "engineer"
       ],
       [
        "supervisor"
       ],
       [
        "receptionist"
       ]
      ]
     },
     "items": []
    },
    "u3a6": {
     "title": "6 · Usually or at the moment?",
     "note": "Look at the sentences from track 3.1.",
     "type": "quiz",
     "items": [
      {
       "q": "Which tense describes routines and permanent situations?",
       "options": [
        "Present Simple",
        "Present Continuous"
       ],
       "answer": 0
      },
      {
       "q": "Which tense describes temporary situations and current projects?",
       "options": [
        "Present Simple",
        "Present Continuous"
       ],
       "answer": 1
      },
      {
       "q": "usually, every day → which tense?",
       "options": [
        "Present Simple",
        "Present Continuous"
       ],
       "answer": 0
      },
      {
       "q": "right now, this month, currently → which tense?",
       "options": [
        "Present Simple",
        "Present Continuous"
       ],
       "answer": 1
      }
     ]
    },
    "u3a10": {
     "title": "10 · How a Verdeo bar is made",
     "note": "Choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "What happens in the quality lab?",
       "options": [
        "The bars are baked",
        "The ingredients are cleaned and checked",
        "The boxes are labelled"
       ],
       "answer": 1
      },
      {
       "q": "What does Verdeo never add?",
       "options": [
        "agave syrup",
        "sugar or artificial colours",
        "dates"
       ],
       "answer": 1
      },
      {
       "q": "Who tastes the bars?",
       "options": [
        "customers in shops",
        "a member of the team, before each batch leaves",
        "the CEO"
       ],
       "answer": 1
      }
     ],
     "eg": "Where do the ingredients come from? → <b>from forty farmers in Minas Gerais and Paraná</b>"
    },
    "u3a16": {
     "title": "21 · Nordhaven's profile",
     "note": "What is the content of each part?",
     "type": "quiz",
     "items": [
      {
       "q": "Teal: “The company was founded in 1962 …”",
       "options": [
        "overview: what and where",
        "history",
        "products and services",
        "people and structure",
        "current projects",
        "values and contact"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “Today, we transport food, machinery and consumer goods …”",
       "options": [
        "overview: what and where",
        "history",
        "products and services",
        "people and structure",
        "current projects",
        "values and contact"
       ],
       "answer": 2
      },
      {
       "q": "Brown: “We have 850 employees in 12 offices …”",
       "options": [
        "overview: what and where",
        "history",
        "products and services",
        "people and structure",
        "current projects",
        "values and contact"
       ],
       "answer": 3
      },
      {
       "q": "Red: “At the moment, we are expanding our services in South Korea …”",
       "options": [
        "overview: what and where",
        "history",
        "products and services",
        "people and structure",
        "current projects",
        "values and contact"
       ],
       "answer": 4
      },
      {
       "q": "Grey: “Our values are simple … Contact us at …”",
       "options": [
        "overview: what and where",
        "history",
        "products and services",
        "people and structure",
        "current projects",
        "values and contact"
       ],
       "answer": 5
      }
     ],
     "eg": "Blue (part 1): “Nordhaven Shipping is a family-owned logistics company based in Rotterdam …” → <b>overview: what and where</b>"
    },
    "u3can": {
     "title": "In a nutshell · Unit 3",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can describe a company: what it does, where it is based and how big it is."
      },
      {
       "q": "I can explain departments, roles and who reports to whom."
      },
      {
       "q": "I can talk about routines and current projects."
      },
      {
       "q": "I can describe a process using the passive."
      },
      {
       "q": "I can show visitors around and introduce colleagues."
      },
      {
       "q": "I can write a short company profile."
      }
     ]
    },
    "r1a2": {
     "title": "Review 1 · 2 · Diego's email",
     "note": "Read Diego's email and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "What is happening to the goods at the moment?",
       "options": [
        "They are on the ship",
        "They are being packed",
        "They are in Busan"
       ],
       "answer": 1
      },
      {
       "q": "Which is NOT one of Diego's three questions?",
       "options": [
        "How long does the journey take?",
        "Do the containers need to be refrigerated?",
        "How much does the shipping cost?"
       ],
       "answer": 2
      },
      {
       "q": "Why should Tom email and not call?",
       "options": [
        "Diego is on holiday",
        "Diego is working from the second warehouse this week",
        "Diego doesn't like phone calls"
       ],
       "answer": 1
      }
     ],
     "eg": "What is in the first order? → <b>Two containers of snack bars – around 38,000 boxes.</b>"
    }
   },
   "card": "pages/card-u3.jpg?v=4326a664",
   "card2": "pages/hd/card-u3.webp?v=e75e1042"
  },
  {
   "short": "Unit 4",
   "title": "Meetings",
   "goals": "preparing an agenda · giving and asking for opinions · agreeing and disagreeing politely · interrupting · summarising action points",
   "icon": "table",
   "pages": [
    {
     "img": "pages/p042.jpg?v=6c7e45a5",
     "label": "p. 42 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 69.3,
       "ex": "u4a1b"
      }
     ],
     "hd": "e7f9622f",
     "vec": "958d7737"
    },
    {
     "img": "pages/p043.jpg?v=0e008ccb",
     "label": "p. 43 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.6,
       "audio": "4.1",
       "lex": "u4L2a"
      }
     ],
     "hd": "a3d8aaab",
     "vec": "79502784"
    },
    {
     "img": "pages/p044.jpg?v=5dab600d",
     "label": "p. 44 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 19.1,
       "ex": "u4a3"
      },
      {
       "x": 96.4,
       "y": 44.1,
       "ex": "u4a4"
      }
     ],
     "hd": "aa50a11d",
     "vec": "8db07576"
    },
    {
     "img": "pages/p045.jpg?v=94c19ee1",
     "label": "p. 45 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u4a6"
      },
      {
       "x": 3.6,
       "y": 50.9,
       "ex": "u4a7"
      }
     ],
     "hd": "ead21fa1",
     "vec": "b834d1f3"
    },
    {
     "img": "pages/p046.jpg?v=612a9eb8",
     "label": "p. 46 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 71.1,
       "ex": "u4a9"
      },
      {
       "x": 96.4,
       "y": 23.6,
       "ex": "u4a10"
      },
      {
       "x": 96.4,
       "y": 68.8,
       "ex": "u4a11"
      }
     ],
     "hd": "edd58ffb",
     "vec": "687db2a5"
    },
    {
     "img": "pages/p047.jpg?v=15faf9cb",
     "label": "p. 47 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 41.2,
       "audio": "4.2"
      },
      {
       "x": 3.6,
       "y": 45.8,
       "ex": "u4a12"
      },
      {
       "x": 96.4,
       "y": 41.2,
       "audio": "4.3"
      },
      {
       "x": 96.4,
       "y": 45.8,
       "ex": "u4L13"
      },
      {
       "x": 96.4,
       "y": 63.6,
       "audio": "4.3b"
      }
     ],
     "hd": "56744912",
     "vec": "ede3bc3e"
    },
    {
     "img": "pages/p048.jpg?v=69a9f165",
     "label": "p. 48 · Connected · Ep. 4",
     "hotspots": [
      {
       "x": 3.6,
       "y": 38.6,
       "audio": "4.4"
      },
      {
       "x": 3.6,
       "y": 43.2,
       "ex": "u4a20"
      },
      {
       "x": 3.6,
       "y": 59.9,
       "audio": "4.4b"
      },
      {
       "x": 3.6,
       "y": 64.5,
       "ex": "u4a21"
      },
      {
       "x": 96.4,
       "y": 31.9,
       "ex": "u4a22"
      }
     ],
     "hd": "43f90e45",
     "vec": "1bd15274"
    },
    {
     "img": "pages/p049.jpg?v=5e9563ee",
     "label": "p. 49 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.5,
       "ex": "u4a16"
      },
      {
       "x": 3.6,
       "y": 75.3,
       "ex": "u4w22"
      }
     ],
     "hd": "be278057",
     "vec": "25e4bf87"
    },
    {
     "img": "pages/p050.jpg?v=dee45ef0",
     "label": "p. 50 · Real-world task",
     "hd": "17524ed9",
     "vec": "22a61721",
     "hotspots": []
    },
    {
     "img": "pages/p051.jpg?v=10819ce9",
     "label": "p. 51 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.7,
       "ex": "u4can"
      }
     ],
     "hd": "3cd47062",
     "vec": "c5ed141c"
    }
   ],
   "tracks": [
    {
     "id": "4.1",
     "title": "Meetings at Verdeo",
     "src": "audio/4.1.mp3?v=3d2aa69c",
     "script": "ANA: I'm Ana, from Production. Every morning at seven we have a stand-up meeting on the factory floor – ten minutes, no chairs. It works well, but the problem is the noise from the machines. Sometimes the people at the back can't hear a thing.\nLEO: Hi, Leo here. In Marketing we have a team meeting every Friday morning. Twelve people, one hour. The problem is that the same three people talk all the time – and we never reach a decision!\nRAFAEL: Rafael, from Finance. Once a month I organise the budget review with all the department heads. It's important, but it always runs over time. Last month it took nearly three hours, because people didn't read the figures before the meeting.\nHELENA: I'm Helena, from HR. We have a lot of hybrid meetings now – every week, I'd say – with some people in the room and some people at home. The biggest problem is the sound. The people at home often can't hear the people in the room."
    },
    {
     "id": "4.2",
     "title": "Leo's team meeting",
     "src": "audio/4.2.mp3?v=24e24021",
     "script": "LEO: So, the packaging for Korea. What do you think, Bia?\nBIA: I think we should use green. It's our brand colour and –\nCAIO: Sorry. Can I just come in here? In Korea, green is everywhere on snacks.\nBIA: Could I just finish? Green shows that the bars are plant-based.\nCAIO: I see what you mean, but we need to stand out on the shelf.\nLEO: That's a good point. Why don't we test two designs with Korean customers?\nBIA: OK. So, to sum up: two designs, one online test, then we decide."
    },
    {
     "id": "4.3",
     "title": "Stress for contrast",
     "src": "audio/4.3.mp3?v=9c8c2fef",
     "script": "EX A: Is the launch in September? B: No, it's in NOVEMBER.\n1 A: So we need two influencers? B: No, we need THREE.\n2 A: Is Marina taking the minutes? B: No, RAFAEL is taking them.\n3 A: Should we test it in Seoul? B: No, we should test it ONLINE."
    },
    {
     "id": "4.3b",
     "title": "Stress for contrast",
     "src": "audio/4.3b.mp3?v=0d1b8741",
     "script": "EX A: Is the launch in September? B: No, it's in NOVEMBER.\n1 A: So we need two influencers? B: No, we need THREE.\n2 A: Is Marina taking the minutes? B: No, RAFAEL is taking them.\n3 A: Should we test it in Seoul? B: No, we should test it ONLINE."
    },
    {
     "id": "4.4",
     "title": "Connected · Ep. 4: Any other business?",
     "src": "audio/4.4.mp3?v=27eab839",
     "script": "MARINA: Good morning, everyone. Let's get started – we've got a lot to cover. Rafael is taking the minutes, and Hana is joining us from Seoul. Can you hear us, Hana?\nHANA: Loud and clear. Good evening from Seoul!\nMARINA: Great. First point: the launch. Leo, what do you think?\nLEO: Well, I think we should launch in all of Korea in September. The market is ready, and –\nRAFAEL: Sorry to interrupt, but that's a lot of money. The budget isn't enough for the whole country.\nLEO: I see what you mean, but if we wait, our competitors might get there first.\nMARINA: Hmm. I don't think we should rush. How about launching in Seoul first, in November? Then we can see how it goes.\nLEO: OK … Seoul in November. That could work.\nMARINA: Good. Second point: influencers. Rafael?\nRAFAEL: Leo wants three influencers. In my opinion, we should start with one. We don't know yet if it works in Korea.\nLEO: Could I just add something? One influencer for one month is fine – as a test.\nMARINA: Perfect. One influencer, one month, then we decide. Hana, the recruitment update?\nHANA: Yes. I've started the search for the marketing assistant. Good candidates take time in Seoul, so I'd like to do the interviews in October. Leo, could you join them?\nLEO: Absolutely.\nMARINA: Great. So, to sum up: we launch in Seoul in November, we test one influencer, and Hana does the interviews in October. Action points: Leo, the influencer proposal by Friday. Rafael, a new budget by Wednesday. Hana, the interviews. Is there any other business?\nLEO: Er, yes, actually. There's a big food trade fair in Busan in October. I think I should go. We could meet distributors and –\nMARINA: Busan? … Write me a one-page proposal. If the numbers work, you can go.\nLEO: Thank you!\nMARINA: Right, that's it. Thanks, everyone – and we finished on time!"
    },
    {
     "id": "4.4b",
     "title": "Connected · Ep. 4: Any other business?",
     "src": "audio/4.4b.mp3?v=a3b1e73b",
     "script": "MARINA: Good morning, everyone. Let's get started – we've got a lot to cover. Rafael is taking the minutes, and Hana is joining us from Seoul. Can you hear us, Hana?\nHANA: Loud and clear. Good evening from Seoul!\nMARINA: Great. First point: the launch. Leo, what do you think?\nLEO: Well, I think we should launch in all of Korea in September. The market is ready, and –\nRAFAEL: Sorry to interrupt, but that's a lot of money. The budget isn't enough for the whole country.\nLEO: I see what you mean, but if we wait, our competitors might get there first.\nMARINA: Hmm. I don't think we should rush. How about launching in Seoul first, in November? Then we can see how it goes.\nLEO: OK … Seoul in November. That could work.\nMARINA: Good. Second point: influencers. Rafael?\nRAFAEL: Leo wants three influencers. In my opinion, we should start with one. We don't know yet if it works in Korea.\nLEO: Could I just add something? One influencer for one month is fine – as a test.\nMARINA: Perfect. One influencer, one month, then we decide. Hana, the recruitment update?\nHANA: Yes. I've started the search for the marketing assistant. Good candidates take time in Seoul, so I'd like to do the interviews in October. Leo, could you join them?\nLEO: Absolutely.\nMARINA: Great. So, to sum up: we launch in Seoul in November, we test one influencer, and Hana does the interviews in October. Action points: Leo, the influencer proposal by Friday. Rafael, a new budget by Wednesday. Hana, the interviews. Is there any other business?\nLEO: Er, yes, actually. There's a big food trade fair in Busan in October. I think I should go. We could meet distributors and –\nMARINA: Busan? … Write me a one-page proposal. If the numbers work, you can go.\nLEO: Thank you!\nMARINA: Right, that's it. Thanks, everyone – and we finished on time!"
    }
   ],
   "exercises": {
    "u4a1b": {
     "title": "1b · The agenda",
     "type": "gap",
     "items": [
      {
       "q": "1. Who is chairing the meeting? ___",
       "answer": [
        "marina",
        "marina lopes"
       ]
      },
      {
       "q": "2. Who is taking the minutes? ___",
       "answer": [
        "rafael",
        "rafael costa"
       ]
      },
      {
       "q": "3. Where is the meeting? Room 3 and ___.",
       "answer": [
        "online"
       ]
      },
      {
       "q": "4. AOB means ___.",
       "answer": [
        "any other business"
       ]
      }
     ],
     "note": "Use the agenda on page 42.",
     "eg": "When is the meeting, and how long is it? → <b>On Tuesday 13 May. It lasts an hour.</b>"
    },
    "u4L2a": {
     "title": "2a · Meetings at Verdeo",
     "type": "gap",
     "note": "Listen to the four people and complete the table: type of meeting, how often and the problem.",
     "audio": "4.1",
     "eg": "A Ana · <b>stand-up meeting · every morning · noise from the machines</b>",
     "items": [
      {
       "q": "B Rafael · Type of meeting → ___",
       "answer": [
        "budget review",
        "the budget review",
        "a budget review",
        "budget meeting",
        "budget review meeting"
       ]
      },
      {
       "q": "B Rafael · How often? → ___",
       "answer": [
        "once a month",
        "every month",
        "monthly",
        "one time a month"
       ]
      },
      {
       "q": "B Rafael · Problem → ___",
       "answer": [
        "it runs over time",
        "runs over time",
        "it always runs over time",
        "it is too long",
        "it's too long",
        "too long",
        "it takes too long",
        "takes too long",
        "people don't read the figures",
        "people didn't read the figures",
        "it took nearly three hours",
        "nearly three hours"
       ]
      },
      {
       "q": "C Helena · Type of meeting → ___",
       "answer": [
        "hybrid meetings",
        "hybrid meeting",
        "hybrid",
        "a hybrid meeting"
       ]
      },
      {
       "q": "C Helena · How often? → ___",
       "answer": [
        "every week",
        "once a week",
        "weekly"
       ]
      },
      {
       "q": "C Helena · Problem → ___",
       "answer": [
        "the sound",
        "sound",
        "bad sound",
        "the sound is bad",
        "people at home can't hear",
        "people at home cannot hear",
        "the people at home can't hear",
        "they can't hear",
        "people can't hear"
       ]
      },
      {
       "q": "D Leo · Type of meeting → ___",
       "answer": [
        "team meeting",
        "a team meeting",
        "the team meeting",
        "marketing team meeting"
       ]
      },
      {
       "q": "D Leo · How often? → ___",
       "answer": [
        "every friday",
        "every friday morning",
        "on fridays",
        "once a week",
        "every week",
        "weekly"
       ]
      },
      {
       "q": "D Leo · Problem → ___",
       "answer": [
        "the same people talk",
        "the same three people talk",
        "same people talk",
        "same three people talk",
        "the same three people talk all the time",
        "the same people talk all the time",
        "no decision",
        "no decisions",
        "they never reach a decision",
        "never reach a decision",
        "we never reach a decision",
        "the same people talk and no decision",
        "the same three people talk and they never reach a decision"
       ]
      }
     ]
    },
    "u4a3": {
     "title": "3 · Meeting collocations",
     "type": "gap",
     "items": [
      {
       "q": "1. take → ___",
       "answer": [
        "the minutes",
        "c"
       ]
      },
      {
       "q": "2. reach → ___",
       "answer": [
        "an agreement",
        "e"
       ]
      },
      {
       "q": "3. raise → ___",
       "answer": [
        "an issue",
        "b"
       ]
      },
      {
       "q": "4. run → ___",
       "answer": [
        "over time",
        "h"
       ]
      },
      {
       "q": "5. meet → ___",
       "answer": [
        "a deadline",
        "a"
       ]
      },
      {
       "q": "6. stick to → ___",
       "answer": [
        "the agenda",
        "d"
       ]
      },
      {
       "q": "7. follow up on → ___",
       "answer": [
        "the action points",
        "action points",
        "f"
       ]
      }
     ],
     "note": "a deadline · an issue · the minutes · the agenda · an agreement · the action points · a meeting · over time",
     "eg": "chair → <b>a meeting</b>"
    },
    "u4a4": {
     "title": "4 · Rafael's message",
     "type": "gap",
     "items": [
      {
       "q": "We didn't r___ a decision on the budget.",
       "answer": [
        "reach"
       ]
      },
      {
       "q": "Marina wants to p___ it until next week.",
       "answer": [
        "postpone"
       ]
      },
      {
       "q": "I took the m___ – they're in the shared folder.",
       "answer": [
        "minutes"
       ]
      },
      {
       "q": "Please read your a___ points before Friday.",
       "answer": [
        "action"
       ]
      },
      {
       "q": "Next time, let's s___ to the agenda!",
       "answer": [
        "stick"
       ]
      }
     ],
     "note": "The first letter of each word is given. Write the whole word.",
     "eg": "Our meeting yesterday r___ over time again. → <b>ran</b>"
    },
    "u4a6": {
     "title": "6 · Opinions and suggestions",
     "type": "quiz",
     "items": [
      {
       "q": "Which modals show that something is possible but not certain?",
       "options": [
        "should and must",
        "might and could",
        "Why don't we"
       ],
       "answer": 1
      },
      {
       "q": "Which form is followed by -ing?",
       "options": [
        "Shall we",
        "How about",
        "Why don't we"
       ],
       "answer": 1
      },
      {
       "q": "Which form of the verb follows should, must, might and could?",
       "options": [
        "the infinitive with to",
        "the -ing form",
        "the infinitive without to"
       ],
       "answer": 2
      }
     ],
     "note": "Look at the sentences from Verdeo meetings on page 45.",
     "eg": "Which modal shows a strong opinion or something necessary? → <b>must</b>"
    },
    "u4a7": {
     "title": "7 · Find the mistake",
     "type": "gap",
     "items": [
      {
       "q": "How about to move the meeting to Thursday? → ___",
       "answer": [
        "moving",
        "how about moving",
        "how about moving the meeting to thursday"
       ]
      },
      {
       "q": "The launch must be in September, but we aren't sure yet. → ___",
       "answer": [
        "might",
        "could",
        "may",
        "might be",
        "could be",
        "may be"
       ]
      },
      {
       "q": "Why we don't start with the budget? → ___",
       "answer": [
        "why don't we",
        "why don't we start",
        "why don't we start with the budget",
        "why do not we"
       ]
      },
      {
       "q": "We mustn't decide today – there's no hurry. → ___",
       "answer": [
        "don't have to",
        "do not have to",
        "we don't have to",
        "needn't",
        "don't need to"
       ]
      },
      {
       "q": "Will I take the minutes today? → ___",
       "answer": [
        "shall",
        "shall i",
        "shall i take the minutes today"
       ]
      },
      {
       "q": "I think we can to try a 15-minute stand-up instead. → ___",
       "answer": [
        "can try",
        "could try",
        "can",
        "could",
        "i think we can try a 15-minute stand-up instead",
        "i think we could try a 15-minute stand-up instead"
       ]
      }
     ],
     "note": "Each sentence has one mistake. Write the correct word or words.",
     "eg": "We should to send the agenda the day before. → We <b>should send</b> the agenda the day before."
    },
    "u4a9": {
     "title": "9 · Fewer, shorter, better",
     "type": "gap",
     "items": [
      {
       "q": "Always end with tasks → paragraph ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "The problem → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "Everyone speaks → paragraph ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "No agenda, no meeting → paragraph ___",
       "answer": [
        "b"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–E).",
     "eg": "Keep it short → paragraph <b>C</b>"
    },
    "u4a10": {
     "title": "10 · How Verdeo fixed its meetings",
     "type": "quiz",
     "items": [
      {
       "q": "If there is no agenda, people can …",
       "options": [
        "cancel the meeting",
        "write one",
        "decline the invitation"
       ],
       "answer": 2
      },
      {
       "q": "Production teams stand up so that …",
       "options": [
        "nobody talks for too long",
        "they can see the machines",
        "the boss can speak first"
       ],
       "answer": 0
      },
      {
       "q": "The most senior person speaks last because …",
       "options": [
        "they are often late",
        "junior staff won't share ideas otherwise",
        "they take the minutes"
       ],
       "answer": 1
      },
      {
       "q": "Since the experiment, meeting time has …",
       "options": [
        "gone down by 40%",
        "gone up by 40%",
        "stayed the same"
       ],
       "answer": 0
      }
     ],
     "note": "Choose the correct answer: a, b or c.",
     "eg": "A year ago, the managers spent about … in meetings. → <b>fifteen hours a week</b>"
    },
    "u4a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "a period of time in a plan or calendar → ___",
       "answer": [
        "slot",
        "a slot"
       ]
      },
      {
       "q": "the right to give your opinion → ___",
       "answer": [
        "a voice",
        "voice"
       ]
      },
      {
       "q": "have value; be useful → be ___",
       "answer": [
        "worth it"
       ]
      }
     ],
     "eg": "say no to an invitation → <b>decline</b>"
    },
    "u4a12": {
     "title": "12 · Leo's team meeting",
     "type": "gap",
     "items": [
      {
       "q": "LEO: That's a good point. Why don't we test two designs with Korean customers? → ___",
       "answer": [
        "6"
       ]
      },
      {
       "q": "LEO: So, the packaging for Korea. What do you think, Bia? → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "BIA: OK. So, to sum up: two designs, one online test, then we decide. → ___",
       "answer": [
        "7"
       ]
      },
      {
       "q": "CAIO: Sorry. Can I just come in here? In Korea, green is everywhere on snacks. → ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "CAIO: I see what you mean, but we need to stand out on the shelf. → ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "BIA: I think we should use green. It's our brand colour and – → ___",
       "answer": [
        "2"
       ]
      }
     ],
     "note": "Number the lines in the correct order (1 = first, 7 = last). Then listen and check.",
     "audio": "4.2",
     "eg": "BIA: Could I just finish? Green shows that the bars are plant-based. → <b>4</b>"
    },
    "u4L13": {
     "title": "13 · Stress for contrast",
     "type": "quiz",
     "items": [
      {
       "q": "So we need two influencers? – No, we need three.",
       "options": [
        "need",
        "we",
        "three"
       ],
       "answer": 2
      },
      {
       "q": "Is Marina taking the minutes? – No, Rafael is taking them.",
       "options": [
        "Rafael",
        "taking",
        "them"
       ],
       "answer": 0
      },
      {
       "q": "Should we test it in Seoul? – No, we should test it online.",
       "options": [
        "should",
        "test",
        "online"
       ],
       "answer": 2
      }
     ],
     "note": "Listen. Which word is stressed in each answer?",
     "audio": "4.3",
     "eg": "Is the launch in September? – No, it's in <b>November</b>."
    },
    "u4a16": {
     "title": "21 · Rafael's follow-up email",
     "type": "quiz",
     "items": [
      {
       "q": "Thanks for a really useful meeting this morning. (1) ___.",
       "options": [
        "We decided to test",
        "Please let me know if I've missed anything",
        "Our next meeting is on",
        "Here's a quick summary",
        "We agreed to launch"
       ],
       "answer": 3
      },
      {
       "q": "(2) ___ in Seoul first, in November, rather than across the whole country.",
       "options": [
        "We decided to test",
        "Please let me know if I've missed anything",
        "Our next meeting is on",
        "Here's a quick summary",
        "We agreed to launch"
       ],
       "answer": 4
      },
      {
       "q": "(3) ___ one influencer for one month before spending any more.",
       "options": [
        "We decided to test",
        "Please let me know if I've missed anything",
        "Our next meeting is on",
        "Here's a quick summary",
        "We agreed to launch"
       ],
       "answer": 0
      },
      {
       "q": "(4) ___ Tuesday 20 May at 9.30.",
       "options": [
        "We decided to test",
        "Please let me know if I've missed anything",
        "Our next meeting is on",
        "Here's a quick summary",
        "We agreed to launch"
       ],
       "answer": 2
      },
      {
       "q": "(5) ___. Best, Rafael",
       "options": [
        "We decided to test",
        "Please let me know if I've missed anything",
        "Our next meeting is on",
        "Here's a quick summary",
        "We agreed to launch"
       ],
       "answer": 1
      }
     ],
     "note": "Choose the phrase from the box for each gap.",
     "eg": "Hi everyone, ___ this morning. → <b>Thanks for a really useful meeting</b>"
    },
    "u4a20": {
     "title": "17 · What do they decide?",
     "type": "quiz",
     "items": [
      {
       "q": "to launch in all of Korea in September",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "to test one influencer for a month",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "to stop the TV campaign in Brazil",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "to hire two marketing assistants",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "to interview candidates in October",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 0
      }
     ],
     "note": "Listen to the episode. What do they decide?",
     "audio": "4.4",
     "eg": "to launch in Seoul first, in November → <b>Yes, they decide this</b>"
    },
    "u4a21": {
     "title": "18 · Choose the correct answer",
     "type": "quiz",
     "items": [
      {
       "q": "What is Rafael's problem with Leo's plan?",
       "options": [
        "the budget",
        "the sound",
        "the time"
       ],
       "answer": 0
      },
      {
       "q": "What is Leo worried about?",
       "options": [
        "the costs",
        "the competitors",
        "the influencers"
       ],
       "answer": 1
      },
      {
       "q": "What does Marina ask Leo to write?",
       "options": [
        "the minutes",
        "a proposal",
        "an agenda"
       ],
       "answer": 1
      },
      {
       "q": "When is Rafael's new budget due?",
       "options": [
        "by Friday",
        "by Monday",
        "by Wednesday"
       ],
       "answer": 2
      },
      {
       "q": "How does the meeting end?",
       "options": [
        "on time",
        "late",
        "with a break"
       ],
       "answer": 0
      }
     ],
     "note": "Listen again. Then do activity 19.",
     "audio": "4.4b",
     "eg": "Who is taking the minutes? → <b>Rafael</b>"
    },
    "u4a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "Leo, what do you ___?",
       "answer": [
        "think"
       ]
      },
      {
       "q": "Sorry to ___, but that's a lot of money.",
       "answer": [
        "interrupt"
       ]
      },
      {
       "q": "I see what you ___, but …",
       "answer": [
        "mean"
       ]
      },
      {
       "q": "So, to ___ up: …",
       "answer": [
        "sum"
       ]
      },
      {
       "q": "Is there any other ___?",
       "answer": [
        "business"
       ]
      }
     ],
     "eg": "Let's <b>get</b> started. We've got a lot to cover."
    },
    "u4can": {
     "title": "In a nutshell · Unit 4",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can prepare and understand a meeting agenda."
      },
      {
       "q": "I can ask for and give opinions in a meeting."
      },
      {
       "q": "I can agree and disagree politely."
      },
      {
       "q": "I can interrupt and deal with interruptions."
      },
      {
       "q": "I can make suggestions with modals and other forms."
      },
      {
       "q": "I can summarise decisions and write action points."
      }
     ]
    },
    "u4w22": {
     "title": "22 · Informal → formal",
     "type": "quiz",
     "items": [
      {
       "q": "before we spend more money",
       "options": [
        "prepare a new budget by Wednesday",
        "before spending any more",
        "Leo: send the influencer proposal to Marina by Friday",
        "organise interviews"
       ],
       "answer": 1
      },
      {
       "q": "set up the interviews",
       "options": [
        "prepare a new budget by Wednesday",
        "before spending any more",
        "Leo: send the influencer proposal to Marina by Friday",
        "organise interviews"
       ],
       "answer": 3
      },
      {
       "q": "get the new budget ready by Wed",
       "options": [
        "prepare a new budget by Wednesday",
        "before spending any more",
        "Leo: send the influencer proposal to Marina by Friday",
        "organise interviews"
       ],
       "answer": 0
      },
      {
       "q": "Leo – influencer thing to Marina by Fri",
       "options": [
        "prepare a new budget by Wednesday",
        "before spending any more",
        "Leo: send the influencer proposal to Marina by Friday",
        "organise interviews"
       ],
       "answer": 2
      }
     ],
     "note": "Rafael's first notes were too informal. Which phrase from his email did he use instead?",
     "eg": "instead of the whole country → <b>rather than across the whole country</b>"
    }
   },
   "card": "pages/card-u4.jpg?v=38fce15a",
   "card2": "pages/hd/card-u4.webp?v=a2a20f4e"
  },
  {
   "short": "Unit 5",
   "title": "Phone & Video Calls",
   "goals": "arranging and changing appointments · dealing with technical problems · checking and clarifying · leaving messages",
   "icon": "video",
   "pages": [
    {
     "img": "pages/p052.jpg?v=36f707de",
     "label": "p. 52 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.3,
       "ex": "u5a1b"
      }
     ],
     "hd": "d47027bc",
     "vec": "d0e7dc80"
    },
    {
     "img": "pages/p053.jpg?v=cd55e6ee",
     "label": "p. 53 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.6,
       "audio": "5.1",
       "lex": "u5L2a"
      }
     ],
     "hd": "1e8c63d7",
     "vec": "0b124613"
    },
    {
     "img": "pages/p054.jpg?v=4f669080",
     "label": "p. 54 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 20.8,
       "ex": "u5a3"
      },
      {
       "x": 96.4,
       "y": 46.3,
       "ex": "u5a4"
      }
     ],
     "hd": "eb5766db",
     "vec": "d56161c7"
    },
    {
     "img": "pages/p055.jpg?v=40210aad",
     "label": "p. 55 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u5a6"
      },
      {
       "x": 3.6,
       "y": 48,
       "ex": "u5a7"
      }
     ],
     "hd": "1c1c7213",
     "vec": "bf001b02"
    },
    {
     "img": "pages/p056.jpg?v=249234ed",
     "label": "p. 56 · Reading",
     "hotspots": [
      {
       "x": 96.4,
       "y": 25,
       "ex": "u5a9"
      },
      {
       "x": 96.4,
       "y": 51.3,
       "ex": "u5a10"
      },
      {
       "x": 96.4,
       "y": 75.7,
       "ex": "u5a11"
      }
     ],
     "hd": "b1a525c7",
     "vec": "c59cc998"
    },
    {
     "img": "pages/p057.jpg?v=959be280",
     "label": "p. 57 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 45.7,
       "audio": "5.2"
      },
      {
       "x": 3.6,
       "y": 50.3,
       "ex": "u5a12"
      },
      {
       "x": 96.4,
       "y": 45.7,
       "audio": "5.3"
      },
      {
       "x": 96.4,
       "y": 50.3,
       "ex": "u5L13"
      },
      {
       "x": 96.4,
       "y": 56.5,
       "audio": "5.3b"
      },
      {
       "x": 96.4,
       "y": 61.1,
       "ex": "u5a14"
      }
     ],
     "hd": "7b6319f6",
     "vec": "af274ce1"
    },
    {
     "img": "pages/p058.jpg?v=d50171c6",
     "label": "p. 58 · Connected · Ep. 5",
     "hotspots": [
      {
       "x": 3.6,
       "y": 38.2,
       "audio": "5.4"
      },
      {
       "x": 3.6,
       "y": 42.8,
       "ex": "u5a20"
      },
      {
       "x": 3.6,
       "y": 65.7,
       "audio": "5.4b"
      },
      {
       "x": 3.6,
       "y": 70.3,
       "ex": "u5a21"
      },
      {
       "x": 96.4,
       "y": 31.2,
       "ex": "u5a22"
      }
     ],
     "hd": "d63bf572",
     "vec": "d885480c"
    },
    {
     "img": "pages/p059.jpg?v=66b7505a",
     "label": "p. 59 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 61.4,
       "ex": "u5a16"
      }
     ],
     "hd": "edf6e0ca",
     "vec": "0d063192"
    },
    {
     "img": "pages/p060.jpg?v=69915a5a",
     "label": "p. 60 · Real-world task",
     "hd": "01004666",
     "vec": "b6799728",
     "hotspots": []
    },
    {
     "img": "pages/p061.jpg?v=1069a57c",
     "label": "p. 61 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.5,
       "ex": "u5can"
      }
     ],
     "hd": "5517bfac",
     "vec": "b9345be7"
    }
   ],
   "tracks": [
    {
     "id": "5.1",
     "title": "Four short calls",
     "src": "audio/5.1.mp3?v=5d06c36b",
     "script": "CALL 1\nHANA: Leo, your screen has frozen. … Leo?\nLEO: … Can you hear me now?\nHANA: Yes, but the picture is very bad.\nLEO: Let me switch off my camera. Is that better?\nHANA: Much better, thanks.\nCALL 2\nVOICEMAIL: You've reached Leo Martins at Verdeo Snacks. Please leave a message after the tone.\nEMMA: Hi Leo, it's Emma Visser from Nordhaven again. I've tried to call you three times. Could you call me back, please? It's about the shipping dates. Thanks.\nCALL 3\nSARA: Hello? Sorry, I can't hear you very well – I'm in a café.\nCLIENT: I said, can we meet on Thursday?\nSARA: Sorry, it's really noisy here. Can I call you back in five minutes?\nCLIENT: Sure, no problem.\nCALL 4\nLEO: Hi Tom! Is this a good time?\nTOM: Leo! It's half past eight in the evening here.\nLEO: Oh no, I'm so sorry – I forgot the time difference.\nTOM: Don't worry. Let's talk tomorrow morning, my time."
    },
    {
     "id": "5.2",
     "title": "A message for Leo",
     "src": "audio/5.2.mp3?v=a69b1aff",
     "script": "RECEPTIONIST: Verdeo Snacks, good morning. How can I help you?\nEMMA: Good morning. Could I speak to Leo Martins, please?\nRECEPTIONIST: I'm afraid he's in a meeting. Can I take a message?\nEMMA: Yes, please. This is Emma Visser from Nordhaven Shipping.\nRECEPTIONIST: Could you spell your surname, please?\nEMMA: Sure. V-I-S-S-E-R. V for Victor.\nRECEPTIONIST: Thank you. And your number?\nEMMA: It's plus three one, one oh, five five five, oh one six two.\nRECEPTIONIST: Sorry, did you say oh one six two?\nEMMA: That's right. It's about the shipment to Busan. The ship now leaves on the fourteenth of October, not the fifteenth. So the containers have to be at the port by the eleventh.\nRECEPTIONIST: By the eleventh of October. OK.\nEMMA: And could he call me back today, before four p.m. Rotterdam time?\nRECEPTIONIST: Before four in Rotterdam – so that's eleven a.m. here. I'll give him the message.\nEMMA: Thanks so much. Bye."
    },
    {
     "id": "5.3",
     "title": "Numbers, dates and spelling",
     "src": "audio/5.3.mp3?v=3750b1d6",
     "script": "EX thirty · 1 fifteen · 2 the twenty-third · 3 V-I-S-S-E-R · 4 oh one six two · 5 J\n/eɪ/ A H J K · /iː/ B C D E G P T V · /e/ F L M N S X Z · /aɪ/ I Y · /əʊ/ O · /uː/ Q U W · /ɑː/ R"
    },
    {
     "id": "5.3b",
     "title": "Numbers, dates and spelling",
     "src": "audio/5.3b.mp3?v=b3feadb0",
     "script": "EX thirty · 1 fifteen · 2 the twenty-third · 3 V-I-S-S-E-R · 4 oh one six two · 5 J\n/eɪ/ A H J K · /iː/ B C D E G P T V · /e/ F L M N S X Z · /aɪ/ I Y · /əʊ/ O · /uː/ Q U W · /ɑː/ R"
    },
    {
     "id": "5.4",
     "title": "Connected · Ep. 5: Can we move the call?",
     "src": "audio/5.4.mp3?v=5abd7b71",
     "script": "HANA: Leo? Hi! … Leo, you're breaking up. Can you hear me?\nLEO: Hana? Sorry – is that better? I'm at home, and the Wi-Fi is terrible today.\nHANA: Better. Oh – now your screen has frozen.\nLEO: Hang on, I'll switch off my camera. … OK?\nHANA: Yes, I can hear you now.\nLEO: Great. Listen, Hana, I'm really sorry, but I'm afraid I can't make Thursday. Marina has moved the launch meeting to Thursday evening.\nHANA: Oh no. The candidates are all ready.\nLEO: I know. I'm flying to Busan on Friday night, so … would Monday work for you instead? We could meet them in person, in Busan. You're coming to the trade fair, right?\nHANA: Yes, I'm taking the train down on Sunday. In person is a great idea. Let me check … Monday the thirteenth. What time?\nLEO: How about ten?\nHANA: Sorry, did you say nine or ten?\nLEO: Ten. Ten a.m. The fair opens at nine, so ten is better.\nHANA: Ten a.m., Monday the thirteenth, at the fair. Perfect. I'll invite Ji-woo Park and Min-jun Lee.\nLEO: Could you spell that, please? The first name.\nHANA: Ji-woo: J-I, hyphen, W-O-O. Park: P-A-R-K.\nLEO: Got it. And where are you staying?\nHANA: At the Haeundae Grand. And you?\nLEO: The Haeundae Bay Hotel. B-A-Y.\nHANA: Oh, they're very close. … Leo, your battery icon is red.\nLEO: Oh no – it's going to die! OK, I'll send you the details by email. Bye, Hana!\nHANA: Bye! And Leo – do you know your way around Busan?\nLEO: Don't worry, I'm going to download a map. What could possibly go wrong?"
    },
    {
     "id": "5.4b",
     "title": "Connected · Ep. 5: Can we move the call?",
     "src": "audio/5.4b.mp3?v=4b93843c",
     "script": "HANA: Leo? Hi! … Leo, you're breaking up. Can you hear me?\nLEO: Hana? Sorry – is that better? I'm at home, and the Wi-Fi is terrible today.\nHANA: Better. Oh – now your screen has frozen.\nLEO: Hang on, I'll switch off my camera. … OK?\nHANA: Yes, I can hear you now.\nLEO: Great. Listen, Hana, I'm really sorry, but I'm afraid I can't make Thursday. Marina has moved the launch meeting to Thursday evening.\nHANA: Oh no. The candidates are all ready.\nLEO: I know. I'm flying to Busan on Friday night, so … would Monday work for you instead? We could meet them in person, in Busan. You're coming to the trade fair, right?\nHANA: Yes, I'm taking the train down on Sunday. In person is a great idea. Let me check … Monday the thirteenth. What time?\nLEO: How about ten?\nHANA: Sorry, did you say nine or ten?\nLEO: Ten. Ten a.m. The fair opens at nine, so ten is better.\nHANA: Ten a.m., Monday the thirteenth, at the fair. Perfect. I'll invite Ji-woo Park and Min-jun Lee.\nLEO: Could you spell that, please? The first name.\nHANA: Ji-woo: J-I, hyphen, W-O-O. Park: P-A-R-K.\nLEO: Got it. And where are you staying?\nHANA: At the Haeundae Grand. And you?\nLEO: The Haeundae Bay Hotel. B-A-Y.\nHANA: Oh, they're very close. … Leo, your battery icon is red.\nLEO: Oh no – it's going to die! OK, I'll send you the details by email. Bye, Hana!\nHANA: Bye! And Leo – do you know your way around Busan?\nLEO: Don't worry, I'm going to download a map. What could possibly go wrong?"
    }
   ],
   "exercises": {
    "u5a1b": {
     "title": "1b · Leo's week",
     "type": "gap",
     "items": [
      {
       "q": "Which meeting is face to face? → The launch meeting with ___.",
       "answer": [
        "marina",
        "marina lopes"
       ]
      },
      {
       "q": "Which call has Leo moved? → The ___ call.",
       "answer": [
        "supplier"
       ]
      },
      {
       "q": "When is it now? → On Friday at ___.",
       "answer": [
        "9",
        "9.00",
        "9:00",
        "900",
        "nine"
       ]
      },
      {
       "q": "What is Leo doing on Friday night? → He's flying to ___.",
       "answer": [
        "busan",
        "korea"
       ]
      }
     ],
     "note": "Use Leo's calendar on page 52.",
     "eg": "What time is Leo's video call with Hana, Seoul time? → <b>At 20.00 (8 p.m.).</b>"
    },
    "u5L2a": {
     "title": "2a · Four short calls",
     "type": "gap",
     "note": "Listen to four short calls and complete the table: the picture (A–D), the problem and what the people do.",
     "audio": "5.1",
     "eg": "Call 1 · <b>B · the video freezes · Leo switches off his camera</b>",
     "items": [
      {
       "q": "Call 2 · Picture → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "Call 2 · Problem → ___",
       "answer": [
        "leo doesn't answer",
        "leo does not answer",
        "leo doesn't answer the phone",
        "leo isn't there",
        "leo is not there",
        "no answer",
        "nobody answers",
        "he doesn't answer",
        "voicemail",
        "she gets his voicemail",
        "leo doesn't pick up"
       ]
      },
      {
       "q": "Call 2 · What do they do? → ___",
       "answer": [
        "emma leaves a message",
        "she leaves a message",
        "leaves a message",
        "leave a message",
        "emma leaves a voicemail",
        "she leaves a voicemail",
        "leaves a voicemail"
       ]
      },
      {
       "q": "Call 3 · Picture → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "Call 3 · Problem → ___",
       "answer": [
        "background noise",
        "noise",
        "it's noisy",
        "it is noisy",
        "it's really noisy",
        "the café is noisy",
        "the cafe is noisy",
        "background noise in a café",
        "background noise in a cafe",
        "she can't hear",
        "sara can't hear",
        "she is in a café",
        "she's in a café",
        "a lot of background noise",
        "too much noise"
       ]
      },
      {
       "q": "Call 3 · What do they do? → ___",
       "answer": [
        "sara calls back in five minutes",
        "she calls back in five minutes",
        "calls back in five minutes",
        "sara calls back",
        "she calls back",
        "call back in five minutes",
        "calls back",
        "she will call back in five minutes",
        "she'll call back in five minutes"
       ]
      },
      {
       "q": "Call 4 · Picture → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "Call 4 · Problem → ___",
       "answer": [
        "leo forgot the time difference",
        "the time difference",
        "time difference",
        "he forgot the time difference",
        "leo forgets the time difference",
        "it's late for tom",
        "it is late for tom",
        "it's half past eight in the evening for tom"
       ]
      },
      {
       "q": "Call 4 · What do they do? → ___",
       "answer": [
        "they talk tomorrow morning",
        "talk tomorrow morning",
        "they talk tomorrow",
        "they will talk tomorrow morning",
        "they'll talk tomorrow morning",
        "talk tomorrow",
        "they call tomorrow morning",
        "they speak tomorrow morning"
       ]
      }
     ]
    },
    "u5a3": {
     "title": "3 · Bring forward, put back or call off?",
     "type": "quiz",
     "items": [
      {
       "q": "The meeting was on Monday. Now it's on Thursday. They've ___.",
       "options": [
        "called it off",
        "put it back"
       ],
       "answer": 1
      },
      {
       "q": "There's no meeting this week. They've ___.",
       "options": [
        "brought it forward",
        "called it off"
       ],
       "answer": 1
      },
      {
       "q": "Can we ___ the call by an hour? I'm stuck in traffic.",
       "options": [
        "put back",
        "bring forward"
       ],
       "answer": 0
      },
      {
       "q": "Marina has to leave at three. Can we ___ the meeting to two?",
       "options": [
        "bring forward",
        "put back"
       ],
       "answer": 0
      }
     ],
     "note": "Underline the correct option in each sentence.",
     "eg": "The call was at 3 p.m. Now it's at 1 p.m. We've <b><u>brought it forward</u></b>."
    },
    "u5a4": {
     "title": "4 · A phone call",
     "type": "gap",
     "items": [
      {
       "q": "Hold ___, please.",
       "answer": [
        "on"
       ]
      },
      {
       "q": "Can he call you ___?",
       "answer": [
        "back"
       ]
      },
      {
       "q": "After that, I'm afraid I can't ___ him in.",
       "answer": [
        "fit"
       ]
      },
      {
       "q": "Sorry, you're breaking ___.",
       "answer": [
        "up"
       ]
      }
     ],
     "eg": "Could you put me <b>through</b> to Tom Clarke, please?"
    },
    "u5a6": {
     "title": "6 · Future forms",
     "type": "quiz",
     "items": [
      {
       "q": "Which sentence is a plan that Leo made earlier?",
       "options": [
        "b",
        "c",
        "e"
       ],
       "answer": 1
      },
      {
       "q": "Which sentence is a decision at the moment of speaking?",
       "options": [
        "a",
        "d",
        "e"
       ],
       "answer": 2
      },
      {
       "q": "Which prediction is based on what Leo can see now?",
       "options": [
        "d (going to)",
        "f (will)"
       ],
       "answer": 0
      }
     ],
     "note": "Look at the sentences from Leo's calls on page 55.",
     "eg": "Which sentences are about arrangements with a fixed time? → <b>a and b</b>"
    },
    "u5a7": {
     "title": "7 · Future forms",
     "type": "gap",
     "items": [
      {
       "q": "We ___ (have) a video call with the Seoul team at 8 a.m. tomorrow. It's in the calendar.",
       "answer": [
        "'re having",
        "are having",
        "we're having",
        "we are having"
       ]
      },
      {
       "q": "Look at the queue! We ___ (miss) the train.",
       "answer": [
        "'re going to miss",
        "are going to miss",
        "we're going to miss",
        "we are going to miss"
       ]
      },
      {
       "q": "A) I can't find the link. B) Don't worry, ___ (send) it again.",
       "answer": [
        "i'll send",
        "i will send",
        "'ll send",
        "will send"
       ]
      },
      {
       "q": "We've decided: we ___ (hire) two assistants next year.",
       "answer": [
        "'re going to hire",
        "are going to hire",
        "we're going to hire",
        "we are going to hire"
       ]
      },
      {
       "q": "Hana ___ (visit) the Busan office on Monday – her train ticket is booked.",
       "answer": [
        "'s visiting",
        "is visiting",
        "hana's visiting",
        "hana is visiting"
       ]
      },
      {
       "q": "I'm sure Hana ___ (like) the candidates.",
       "answer": [
        "'ll like",
        "will like",
        "she'll like"
       ]
      }
     ],
     "note": "Write the correct future form of the verb in brackets.",
     "eg": "A) The line is terrible. B) OK, ___ (call) you on your mobile. → <b>I'll call</b>"
    },
    "u5a9": {
     "title": "9 · Which tip?",
     "type": "gap",
     "items": [
      {
       "q": "You only want to tell the team that the report is ready. → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "A customer thinks the price is €15, not €50. → ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "Half the team arrives an hour late for a call. → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "A new colleague feels shy on camera. → ___",
       "answer": [
        "d"
       ]
      }
     ],
     "note": "Write the letter of the tip (A–E).",
     "eg": "A colleague in Singapore is always tired in your 9 a.m. meetings. → <b>A</b>"
    },
    "u5a10": {
     "title": "10 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Nordhaven always has meetings at the same time.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Cameras must be on for the whole meeting.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Calls are best for discussions and decisions.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "eg": "The team has offices in three countries. → <b>True</b>"
    },
    "u5a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "filmed and saved to watch later → ___",
       "answer": [
        "recorded"
       ]
      },
      {
       "q": "turn off → switch ___",
       "answer": [
        "off",
        "them off"
       ]
      },
      {
       "q": "a phone connection → a ___",
       "answer": [
        "line"
       ]
      }
     ],
     "eg": "the difficult or unpleasant part → the <b>pain</b>"
    },
    "u5a12": {
     "title": "12 · Message for Leo",
     "type": "gap",
     "items": [
      {
       "q": "Phone: +31 10 555 ___",
       "answer": [
        "0162"
       ]
      },
      {
       "q": "The ship leaves on ___ October.",
       "answer": [
        "14",
        "14th",
        "the 14th",
        "fourteenth"
       ]
      },
      {
       "q": "Containers at the port by: ___",
       "answer": [
        "11 october",
        "11th october",
        "the 11th",
        "11",
        "11th",
        "the eleventh",
        "october 11"
       ]
      },
      {
       "q": "Call back before: ___ São Paulo time",
       "answer": [
        "11 am",
        "11 a.m.",
        "11am",
        "11",
        "11.00",
        "11:00",
        "eleven"
       ]
      }
     ],
     "audio": "5.2",
     "eg": "Caller: Emma <b>Visser</b>"
    },
    "u5L13": {
     "title": "13 · What do you hear?",
     "type": "quiz",
     "items": [
      {
       "q": "1",
       "options": [
        "50",
        "15"
       ],
       "answer": 1
      },
      {
       "q": "2",
       "options": [
        "the 3rd",
        "the 23rd"
       ],
       "answer": 1
      },
      {
       "q": "3",
       "options": [
        "BISSER",
        "VISSER"
       ],
       "answer": 1
      },
      {
       "q": "4",
       "options": [
        "0162",
        "0612"
       ],
       "answer": 0
      },
      {
       "q": "5",
       "options": [
        "J",
        "G"
       ],
       "answer": 0
      }
     ],
     "note": "Listen and choose what you hear.",
     "audio": "5.3",
     "eg": "13 / 30 → <b>30</b>"
    },
    "u5a14": {
     "title": "14 · Letter sounds",
     "type": "quiz",
     "items": [
      {
       "q": "Which group is “B” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 1
      },
      {
       "q": "Which group is “C” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 1
      },
      {
       "q": "Which group is “E” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 1
      },
      {
       "q": "Which group is “F” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 2
      },
      {
       "q": "Which group is “G” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 1
      },
      {
       "q": "Which group is “I” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 3
      },
      {
       "q": "Which group is “J” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 0
      },
      {
       "q": "Which group is “K” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 0
      },
      {
       "q": "Which group is “M” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 2
      },
      {
       "q": "Which group is “O” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 4
      },
      {
       "q": "Which group is “Q” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 5
      },
      {
       "q": "Which group is “R” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 6
      },
      {
       "q": "Which group is “S” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 2
      },
      {
       "q": "Which group is “T” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 1
      },
      {
       "q": "Which group is “U” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 5
      },
      {
       "q": "Which group is “W” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 5
      },
      {
       "q": "Which group is “X” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 2
      },
      {
       "q": "Which group is “Y” in?",
       "options": [
        "/eɪ/ (A, H …)",
        "/iː/ (B, D …)",
        "/e/ (F, L …)",
        "/aɪ/ (I)",
        "/əʊ/ (O)",
        "/uː/ (Q, U …)",
        "/ɑː/ (R)"
       ],
       "answer": 3
      }
     ],
     "audio": "5.3b",
     "eg": "A → <b>/eɪ/</b> (like H)"
    },
    "u5a16": {
     "title": "21 · Leo's email",
     "type": "quiz",
     "items": [
      {
       "q": "Green: “Would Friday work for you instead? …”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 0
      },
      {
       "q": "Orange: “Could you let me know which option works better for you? …”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 3
      },
      {
       "q": "Brown: “Sorry again, and thanks for being so flexible!”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 1
      }
     ],
     "eg": "Blue: “I'm really sorry, but I'm afraid I can't do the interviews …” → <b>apologising and giving a reason</b>"
    },
    "u5a20": {
     "title": "17 · Can we move the call?",
     "type": "gap",
     "items": [
      {
       "q": "Leo's battery starts to die. → ___",
       "answer": [
        "6"
       ]
      },
      {
       "q": "Hana can't hear Leo well. → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "Hana checks the time. → ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "Leo asks where Hana is staying. → ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "Leo apologises about Thursday. → ___",
       "answer": [
        "3"
       ]
      }
     ],
     "note": "Listen and number the events in the order you hear them (1 = first, 6 = last).",
     "audio": "5.4",
     "eg": "Leo switches off his camera. → <b>2</b>"
    },
    "u5a21": {
     "title": "18 · Hana's notes",
     "type": "gap",
     "items": [
      {
       "q": "Place: ___, at the trade fair",
       "answer": [
        "busan"
       ]
      },
      {
       "q": "Time: ___ a.m.",
       "answer": [
        "10",
        "ten"
       ]
      },
      {
       "q": "Candidates: Ji-woo ___ and Min-jun Lee",
       "answer": [
        "park"
       ]
      },
      {
       "q": "Leo's hotel: Haeundae ___ Hotel",
       "answer": [
        "bay"
       ]
      }
     ],
     "audio": "5.4b",
     "eg": "New day: <b>Monday</b> the 13th",
     "note": "Then do activity 19."
    },
    "u5a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "I'm afraid I can't ___ Thursday.",
       "answer": [
        "make"
       ]
      },
      {
       "q": "Would Monday ___ for you instead?",
       "answer": [
        "work"
       ]
      },
      {
       "q": "Sorry, did you ___ nine or ten?",
       "answer": [
        "say"
       ]
      },
      {
       "q": "Could you ___ that, please?",
       "answer": [
        "spell"
       ]
      },
      {
       "q": "I'll ___ you the details by email.",
       "answer": [
        "send"
       ]
      }
     ],
     "eg": "Leo? You're <b>breaking</b> up. Can you hear me?"
    },
    "u5can": {
     "title": "In a nutshell · Unit 5",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can arrange, move and cancel calls and meetings."
      },
      {
       "q": "I can deal with technical problems on a call."
      },
      {
       "q": "I can check and clarify numbers, dates and spelling."
      },
      {
       "q": "I can take and leave a phone message."
      },
      {
       "q": "I can use future forms for plans, arrangements and decisions."
      },
      {
       "q": "I can write a polite email to move an appointment."
      }
     ]
    }
   },
   "card": "pages/card-u5.jpg?v=1a5c29e8",
   "card2": "pages/hd/card-u5.webp?v=9257a2aa"
  },
  {
   "short": "Unit 6",
   "title": "Business Travel & Events",
   "goals": "booking travel and hotels · dealing with travel problems · planning an event · small talk abroad · giving recommendations",
   "icon": "plane",
   "pages": [
    {
     "img": "pages/p062.jpg?v=f099b567",
     "label": "p. 62 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.4,
       "ex": "u6a1b"
      }
     ],
     "hd": "ed18504c",
     "vec": "77454ee9"
    },
    {
     "img": "pages/p063.jpg?v=d5b51635",
     "label": "p. 63 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.6,
       "audio": "6.1",
       "lex": "u6L2a"
      }
     ],
     "hd": "3d8cacb9",
     "vec": "8ca26c82"
    },
    {
     "img": "pages/p064.jpg?v=14a4bb4c",
     "label": "p. 64 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 18.7,
       "ex": "u6a3"
      },
      {
       "x": 96.4,
       "y": 39.3,
       "ex": "u6a4"
      },
      {
       "x": 96.4,
       "y": 61.7,
       "ex": "u6a4b"
      }
     ],
     "hd": "be906a32",
     "vec": "49faa096"
    },
    {
     "img": "pages/p065.jpg?v=7a3faa7c",
     "label": "p. 65 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u6a6"
      },
      {
       "x": 3.6,
       "y": 55.4,
       "ex": "u6a7"
      }
     ],
     "hd": "0c926fe9",
     "vec": "7b3fb997"
    },
    {
     "img": "pages/p066.jpg?v=7b2570f4",
     "label": "p. 66 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 74.1,
       "ex": "u6a9"
      },
      {
       "x": 96.4,
       "y": 25,
       "ex": "u6a10"
      },
      {
       "x": 96.4,
       "y": 46.8,
       "ex": "u6a11"
      }
     ],
     "hd": "81842c3e",
     "vec": "7bbe1eba"
    },
    {
     "img": "pages/p067.jpg?v=1fa4d5c1",
     "label": "p. 67 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 42.9,
       "audio": "6.2"
      },
      {
       "x": 3.6,
       "y": 47.5,
       "ex": "u6a12"
      },
      {
       "x": 96.4,
       "y": 42.9,
       "audio": "6.3",
       "lex": "u6L13"
      },
      {
       "x": 96.4,
       "y": 59.1,
       "audio": "6.3b"
      }
     ],
     "hd": "49850482",
     "vec": "3bdbbf89"
    },
    {
     "img": "pages/p068.jpg?v=bc55b29a",
     "label": "p. 68 · Connected · Ep. 6",
     "hotspots": [
      {
       "x": 3.6,
       "y": 38,
       "audio": "6.4"
      },
      {
       "x": 3.6,
       "y": 42.6,
       "ex": "u6a20"
      },
      {
       "x": 3.6,
       "y": 63,
       "audio": "6.4b"
      },
      {
       "x": 3.6,
       "y": 67.6,
       "ex": "u6a21"
      },
      {
       "x": 96.4,
       "y": 32.5,
       "ex": "u6a22"
      }
     ],
     "hd": "da7419d3",
     "vec": "85b616d4"
    },
    {
     "img": "pages/p069.jpg?v=31be3916",
     "label": "p. 69 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.8,
       "ex": "u6a16"
      }
     ],
     "hd": "ec9f8d33",
     "vec": "be376780"
    },
    {
     "img": "pages/p070.jpg?v=6bd5920b",
     "label": "p. 70 · Real-world task",
     "hd": "696dd9ff",
     "vec": "03db5405",
     "hotspots": []
    },
    {
     "img": "pages/p071.jpg?v=68112cdf",
     "label": "p. 71 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.1,
       "ex": "u6can"
      }
     ],
     "hd": "21cd1947",
     "vec": "87fde123"
    },
    {
     "img": "pages/p072.jpg?v=7c3fe376",
     "label": "p. 72 · Review 2 · Game",
     "hd": "72cd278e",
     "vec": "b515ab0a",
     "hotspots": []
    },
    {
     "img": "pages/p073.jpg?v=4b37d867",
     "label": "p. 73 · Review 2 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "r2a2"
      },
      {
       "x": 96.4,
       "y": 16.6,
       "audio": "R2"
      },
      {
       "x": 96.4,
       "y": 21.2,
       "ex": "r2a4"
      },
      {
       "x": 96.4,
       "y": 46.8,
       "ex": "r2a5"
      }
     ],
     "hd": "16aae37c",
     "vec": "aa299c6a"
    },
    {
     "img": "pages/p074.jpg?v=5e792a07",
     "label": "p. 74 · Review 2 · Mediation",
     "hd": "216791ef",
     "vec": "12f4cce9",
     "hotspots": []
    },
    {
     "img": "pages/p075.jpg?v=184b578e",
     "label": "p. 75 · Review 2 · Culture",
     "hd": "6e91a012",
     "vec": "68ae8f84",
     "hotspots": []
    }
   ],
   "tracks": [
    {
     "id": "6.1",
     "title": "Business travellers",
     "src": "audio/6.1.mp3?v=5d8906a5",
     "script": "SARA: I fly to Frankfurt every month for work. My tip? Always check in online the night before. If you check in online, you can choose a good seat and you don't have to queue at the airport.\nKENJI: When I visit clients in Mexico, I always take a small gift from my home city in Japan. If you bring a gift, people remember you. But never bring anything too expensive – it can make people uncomfortable.\nAMARA: I organise conferences all over West Africa, so I'm always on the road. The worst thing is a cancelled flight. If my flight is cancelled, I call the hotel first, not the airline. Hotels fill up fast during a big event!\nDAVID: I hate jet lag. When I fly to Asia, I set off on a morning flight and stay awake until ten p.m. local time. If you go to bed early, you wake up at three in the morning – every night for a week!"
    },
    {
     "id": "6.2",
     "title": "Small talk at the trade fair",
     "src": "audio/6.2.mp3?v=d37bd77b",
     "script": "YUNA: Hello! You're from Verdeo, aren't you? I'm Yuna Seo, from Hanbit Foods.\nLEO: Nice to meet you, Yuna. Leo Martins.\nYUNA: Is this your first time in Busan?\nLEO: It is, yes. I got in on Sunday night.\nYUNA: Where are you staying?\nLEO: Near Haeundae Beach. Can you recommend anywhere to eat?\nYUNA: If you like fish, you should try Jagalchi market. And if you like spicy food, you'll love dwaeji gukbap – it's a pork soup. It's a Busan speciality.\nLEO: That sounds great. I'll definitely try it. And how's the fair going for Hanbit?\nYUNA: Very busy! Actually, we're looking for new plant-based brands. If you have a minute, I'd love to hear about your bars.\nLEO: Of course. Here's my card – and a sample."
    },
    {
     "id": "6.3",
     "title": "Linking sounds",
     "src": "audio/6.3.mp3?v=d05a40fa",
     "script": "EX check in · 1 pick it up · 2 get on a plane · 3 look around\nEX We need to check in at six. 1 Can you pick it up at the airport? 2 Let's get on the plane. 3 If you have time, look around the old town."
    },
    {
     "id": "6.3b",
     "title": "Linking sounds",
     "src": "audio/6.3b.mp3?v=5d832ab3",
     "script": "EX check in · 1 pick it up · 2 get on a plane · 3 look around\nEX We need to check in at six. 1 Can you pick it up at the airport? 2 Let's get on the plane. 3 If you have time, look around the old town."
    },
    {
     "id": "6.4",
     "title": "Connected · Ep. 6: Lost in Busan",
     "src": "audio/6.4.mp3?v=61cc0b68",
     "script": "HANA: Leo! There you are! I called you ten times last night.\nLEO: Sorry, Hana. My phone died on the plane. And when I got to the baggage hall, my suitcase wasn't there. It's in Tokyo!\nHANA: Oh no! So how did you get to the hotel?\nLEO: I tried to walk. Big mistake. It was dark, it was raining and I had no map. In the end, a taxi driver picked me up – and he spoke Portuguese! He lived in São Paulo for two years.\nHANA: Only you, Leo. … And that's a nice shirt.\nLEO: Hotel shop. If the airline doesn't find my bag today, I'll have to buy a suit too.\nHANA: Don't worry. If they find it, they'll drop it off at your hotel. Now – are you ready? Ji-woo is waiting at the café.\n[At the café: the interview]\nLEO: So, Ji-woo, what will you do if a big event goes wrong on the day?\nJI-WOO: Stay calm first. Last year a pipe broke at our launch venue two hours before the guests arrived. I found a rooftop restaurant, messaged every guest with the new address and called the VIPs. We started only thirty minutes late.\nLEO: Impressive. And if you join Verdeo, what will you do in your first month?\nJI-WOO: I'll visit every shop near the big office buildings – and I'll take your bars with me.\n[After the interview]\nHANA: Well?\nLEO: If Min-jun is half as good as Ji-woo, we'll have a difficult decision.\nHANA: He isn't. He arrived an hour late and didn't apologise.\nLEO: Then I think we've found our marketing assistant.\n[Ji-woo comes back with a phone]\nJI-WOO: Sorry … Hello? … Leo, it's for you. It's your hotel. Your suitcase has arrived from Tokyo!\nLEO: Busan, I love you."
    },
    {
     "id": "6.4b",
     "title": "Connected · Ep. 6: Lost in Busan",
     "src": "audio/6.4b.mp3?v=515fa9f8",
     "script": "HANA: Leo! There you are! I called you ten times last night.\nLEO: Sorry, Hana. My phone died on the plane. And when I got to the baggage hall, my suitcase wasn't there. It's in Tokyo!\nHANA: Oh no! So how did you get to the hotel?\nLEO: I tried to walk. Big mistake. It was dark, it was raining and I had no map. In the end, a taxi driver picked me up – and he spoke Portuguese! He lived in São Paulo for two years.\nHANA: Only you, Leo. … And that's a nice shirt.\nLEO: Hotel shop. If the airline doesn't find my bag today, I'll have to buy a suit too.\nHANA: Don't worry. If they find it, they'll drop it off at your hotel. Now – are you ready? Ji-woo is waiting at the café.\n[At the café: the interview]\nLEO: So, Ji-woo, what will you do if a big event goes wrong on the day?\nJI-WOO: Stay calm first. Last year a pipe broke at our launch venue two hours before the guests arrived. I found a rooftop restaurant, messaged every guest with the new address and called the VIPs. We started only thirty minutes late.\nLEO: Impressive. And if you join Verdeo, what will you do in your first month?\nJI-WOO: I'll visit every shop near the big office buildings – and I'll take your bars with me.\n[After the interview]\nHANA: Well?\nLEO: If Min-jun is half as good as Ji-woo, we'll have a difficult decision.\nHANA: He isn't. He arrived an hour late and didn't apologise.\nLEO: Then I think we've found our marketing assistant.\n[Ji-woo comes back with a phone]\nJI-WOO: Sorry … Hello? … Leo, it's for you. It's your hotel. Your suitcase has arrived from Tokyo!\nLEO: Busan, I love you."
    },
    {
     "id": "R2",
     "title": "Review 2 · Ji-woo's voicemail",
     "src": "audio/R2.mp3?v=11d2a0ca",
     "script": "JI-WOO: Hi Leo, it's Ji-woo. Just a quick update on the launch party. I've booked the venue – the rooftop at the Lotte Hotel in Myeongdong – for Friday the twenty-eighth, from seven to ten p.m. We're expecting about a hundred and twenty guests. The catering company needs the final guest list by Monday, so could you send me your names before the weekend? Oh, and our CEO, Marina Lopes, will say a few words at half past seven. Call me back when you can. Bye!"
    }
   ],
   "exercises": {
    "u6a1b": {
     "title": "1b · Leo's itinerary",
     "type": "gap",
     "items": [
      {
       "q": "1. He is staying at the hotel for ___ nights.",
       "answer": [
        "4",
        "four"
       ]
      },
      {
       "q": "2. Verdeo's stand at the fair is ___.",
       "answer": [
        "b14",
        "b 14",
        "stand b14"
       ]
      },
      {
       "q": "3. The interviews are on Monday at ___.",
       "answer": [
        "10",
        "10.00",
        "10:00",
        "10 am",
        "10 a.m.",
        "ten"
       ]
      }
     ],
     "note": "Use Leo's itinerary on page 62.",
     "eg": "Where does Leo change planes? → <b>In Tokyo.</b>"
    },
    "u6L2a": {
     "title": "2a · Business travellers",
     "type": "gap",
     "note": "Listen to four business travellers and complete the table: the picture (A–D), where they travel and their tip.",
     "audio": "6.1",
     "eg": "1 Sara · <b>B · Frankfurt · check in online the night before</b>",
     "items": [
      {
       "q": "2 Kenji · Picture → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "2 Kenji · Where? → ___",
       "answer": [
        "mexico",
        "to mexico",
        "in mexico"
       ]
      },
      {
       "q": "2 Kenji · Tip → ___",
       "answer": [
        "take a small gift",
        "bring a small gift",
        "take a gift",
        "bring a gift",
        "a small gift",
        "a gift",
        "take a small gift from your city",
        "take a small gift from your home city",
        "bring a small gift from your city",
        "take a small gift not too expensive",
        "always take a small gift",
        "he takes a small gift"
       ]
      },
      {
       "q": "3 Amara · Picture → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "3 Amara · Where? → ___",
       "answer": [
        "west africa",
        "all over west africa",
        "africa",
        "in west africa"
       ]
      },
      {
       "q": "3 Amara · Tip → ___",
       "answer": [
        "call the hotel first",
        "call the hotel",
        "call the hotel first not the airline",
        "if a flight is cancelled call the hotel first",
        "if your flight is cancelled call the hotel first",
        "if my flight is cancelled i call the hotel first",
        "call the hotel before the airline",
        "she calls the hotel first"
       ]
      },
      {
       "q": "4 David · Picture → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "4 David · Where? → ___",
       "answer": [
        "asia",
        "to asia",
        "in asia"
       ]
      },
      {
       "q": "4 David · Tip → ___",
       "answer": [
        "take a morning flight and stay awake until 10 pm",
        "take a morning flight and stay awake until ten pm",
        "morning flight stay awake until 10 pm",
        "stay awake until 10 pm",
        "stay awake until ten pm",
        "stay awake until 10",
        "stay awake",
        "take a morning flight",
        "a morning flight",
        "morning flight",
        "take a morning flight and stay awake",
        "don't go to bed early",
        "do not go to bed early",
        "stay awake until 10 pm local time"
       ]
      }
     ]
    },
    "u6a3": {
     "title": "3 · Travel and events",
     "type": "gap",
     "items": [
      {
       "q": "1. connecting flight → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "2. jet lag → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "3. itinerary → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "4. venue → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "5. catering → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "6. guest list → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "7. stand → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a tiredness after flying · b where an event is · c a list of names · d you show it at the gate · e a space at a fair · f a second flight · g a plan of a trip · h food and drink",
     "eg": "boarding pass → <b>d</b>"
    },
    "u6a4": {
     "title": "4a · Leo's message",
     "type": "quiz",
     "items": [
      {
       "q": "So I'll miss my ___ flight in Tokyo.",
       "options": [
        "boarding",
        "connecting"
       ],
       "answer": 1
      },
      {
       "q": "I've got a boarding ___ for the next one.",
       "options": [
        "pass",
        "list"
       ],
       "answer": 0
      },
      {
       "q": "So I'll ___ in at the hotel around midnight.",
       "options": [
        "book",
        "check"
       ],
       "answer": 1
      },
      {
       "q": "Can you send me the ___ list for Monday's dinner?",
       "options": [
        "venue",
        "guest"
       ],
       "answer": 1
      },
      {
       "q": "PS I'll have terrible ___ tomorrow!",
       "options": [
        "jet lag",
        "itinerary"
       ],
       "answer": 0
      }
     ],
     "note": "Choose the correct word or expression.",
     "eg": "My flight is ___ – seven hours late. → <b>delayed</b>"
    },
    "u6a4b": {
     "title": "4b · At the lost luggage desk",
     "type": "gap",
     "items": [
      {
       "q": "AGENT: I'm sorry. Can I see your baggage ___, please?",
       "answer": [
        "tag"
       ]
      },
      {
       "q": "AGENT: It's still in Tokyo. Could you ___ in this form?",
       "answer": [
        "fill"
       ]
      },
      {
       "q": "LEO: Sure. How long will it ___?",
       "answer": [
        "take"
       ]
      },
      {
       "q": "AGENT: If it's on the morning flight, we'll ___ it to your hotel.",
       "answer": [
        "deliver"
       ]
      }
     ],
     "note": "take · deliver · hasn't · fill · tag",
     "eg": "LEO: Excuse me. My suitcase <b>hasn't</b> arrived."
    },
    "u6a6": {
     "title": "6 · The first conditional",
     "type": "quiz",
     "items": [
      {
       "q": "Which form do we use in the other part of the sentence?",
       "options": [
        "will / won't + infinitive",
        "the Present Continuous",
        "would + infinitive"
       ],
       "answer": 0
      },
      {
       "q": "\"Unless you check in online, you'll queue.\" Unless means …",
       "options": [
        "if",
        "if not",
        "when"
       ],
       "answer": 1
      },
      {
       "q": "\"When I arrive, I'll call you.\" The speaker is …",
       "options": [
        "sure he will arrive",
        "not sure he will arrive"
       ],
       "answer": 0
      }
     ],
     "note": "Look at the sentences on page 65.",
     "eg": "Which tense do we use after if? → <b>the Present Simple</b>"
    },
    "u6a7": {
     "title": "7 · First conditional and phrasal verbs",
     "type": "quiz",
     "items": [
      {
       "q": "I'll call you when I ___ at the hotel.",
       "options": [
        "arrive",
        "will arrive"
       ],
       "answer": 0
      },
      {
       "q": "___ you book today, the hotel will be full.",
       "options": [
        "If",
        "Unless"
       ],
       "answer": 1
      },
      {
       "q": "If you have time, you ___ the fish market.",
       "options": [
        "love",
        "will love"
       ],
       "answer": 1
      },
      {
       "q": "The plane took ___ at 23.40.",
       "options": [
        "out",
        "off"
       ],
       "answer": 1
      },
      {
       "q": "Can you pick ___ at the airport?",
       "options": [
        "me up",
        "up me"
       ],
       "answer": 0
      },
      {
       "q": "We need to set ___ early tomorrow.",
       "options": [
        "on",
        "off"
       ],
       "answer": 1
      }
     ],
     "note": "Underline the correct option in each sentence.",
     "eg": "If the flight <b><u>is</u></b> late, we'll miss the dinner."
    },
    "u6a9": {
     "title": "9 · Planning a launch event",
     "type": "gap",
     "items": [
      {
       "q": "The day after → paragraph ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "Book early → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "Keep it short → paragraph ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "Look after your guests → paragraph ___",
       "answer": [
        "c"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–E).",
     "eg": "Know why → paragraph <b>A</b>"
    },
    "u6a10": {
     "title": "10 · Five tips from the professionals",
     "type": "quiz",
     "items": [
      {
       "q": "What happens if you book a venue early?",
       "options": [
        "You get a better price.",
        "You can change the date.",
        "The catering is free."
       ],
       "answer": 0
      },
      {
       "q": "What should you send to guests from abroad?",
       "options": [
        "a gift",
        "an itinerary and tips for getting around",
        "a guest list"
       ],
       "answer": 1
      },
      {
       "q": "How long should speeches be?",
       "options": [
        "under ten minutes",
        "about twenty minutes",
        "one hour"
       ],
       "answer": 0
      },
      {
       "q": "What should you do within 48 hours?",
       "options": [
        "pay the venue",
        "thank the guests and send photos",
        "plan the next event"
       ],
       "answer": 1
      }
     ],
     "eg": "Why do you need one clear goal? → <b>If you don't know why, your guests won't know either.</b>"
    },
    "u6a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "special food that some guests need → dietary ___",
       "answer": [
        "needs"
       ]
      },
      {
       "q": "travel from place to place in a city → get ___",
       "answer": [
        "around"
       ]
      },
      {
       "q": "contact someone again after an event → follow ___",
       "answer": [
        "up"
       ]
      }
     ],
     "eg": "completely reserved → booked <b>up</b>"
    },
    "u6a12": {
     "title": "12 · Small talk at the trade fair",
     "type": "quiz",
     "items": [
      {
       "q": "YUNA: Where are you staying?",
       "options": [
        "Of course. Here's my card – and a sample.",
        "Near Haeundae Beach.",
        "Very busy!",
        "If you like fish, you should try Jagalchi market.",
        "About twenty minutes by taxi."
       ],
       "answer": 1
      },
      {
       "q": "LEO: Can you recommend anywhere to eat?",
       "options": [
        "Of course. Here's my card – and a sample.",
        "Near Haeundae Beach.",
        "Very busy!",
        "If you like fish, you should try Jagalchi market.",
        "About twenty minutes by taxi."
       ],
       "answer": 3
      },
      {
       "q": "LEO: And how's the fair going for Hanbit?",
       "options": [
        "Of course. Here's my card – and a sample.",
        "Near Haeundae Beach.",
        "Very busy!",
        "If you like fish, you should try Jagalchi market.",
        "About twenty minutes by taxi."
       ],
       "answer": 2
      },
      {
       "q": "YUNA: If you have a minute, I'd love to hear about your bars.",
       "options": [
        "Of course. Here's my card – and a sample.",
        "Near Haeundae Beach.",
        "Very busy!",
        "If you like fish, you should try Jagalchi market.",
        "About twenty minutes by taxi."
       ],
       "answer": 0
      }
     ],
     "note": "Match the questions with the answers. Then listen and check.",
     "audio": "6.2",
     "eg": "YUNA: Is this your first time in Busan? → <b>It is, yes. I got in on Sunday night.</b>"
    },
    "u6L13": {
     "title": "13 · Linking sounds",
     "type": "quiz",
     "items": [
      {
       "q": "pick it up – which sounds link?",
       "options": [
        "k + i and t + u",
        "p + i"
       ],
       "answer": 0
      },
      {
       "q": "get on a plane – which sounds link?",
       "options": [
        "t + o and n + a",
        "g + e"
       ],
       "answer": 0
      },
      {
       "q": "look around – which sounds link?",
       "options": [
        "k + a",
        "d + l"
       ],
       "answer": 0
      }
     ],
     "note": "A consonant at the end of a word links to a vowel at the start of the next word.",
     "audio": "6.3",
     "eg": "check in → <b>k + i</b>"
    },
    "u6a16": {
     "title": "21 · Bia's draft",
     "type": "quiz",
     "items": [
      {
       "q": "\"It's on Thu 5 June, 6–9, at our São Paulo office.\"",
       "options": [
        "The event will take place on Thursday 5 June from 6 to 9 p.m. at our São Paulo office.",
        "It will be on Thu 5 June, 6–9, at our office, OK?",
        "The event takes place on Thursday 5 June, I think."
       ],
       "answer": 0
      },
      {
       "q": "\"Our chef shows the new bars at 6.30, then there's food at 7.\"",
       "options": [
        "Our chef shows the bars, and then there is food.",
        "After a short welcome at 6.30, our chef will present the new bars. Dinner will be served at 7.",
        "At 6.30 the chef will presenting the bars, and dinner serves at 7."
       ],
       "answer": 1
      },
      {
       "q": "\"Tell us by 20 May if you're coming – and if you can't eat anything!\"",
       "options": [
        "Tell us by 20 May if you're coming, please.",
        "Please let us know by 20 May if you come and if you eat everything!",
        "Please let us know by 20 May whether you will be able to attend, and tell us about any dietary needs."
       ],
       "answer": 2
      },
      {
       "q": "\"See you there! Cheers, Bia\"",
       "options": [
        "We look forward to seeing you there. Kind regards, Bia",
        "See you there! Best, Bia",
        "We are looking forward to see you. Regards, Bia"
       ],
       "answer": 0
      }
     ],
     "note": "Choose the sentence in the style of the invitation on page 69. In the book, you write it yourself.",
     "eg": "\"Hey! Wanna come to our tasting day?\" → <b>We are delighted to invite you to our tasting day.</b>"
    },
    "u6a20": {
     "title": "17 · What happens to Leo?",
     "type": "quiz",
     "items": [
      {
       "q": "His suitcase went to Tokyo.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "A taxi driver who spoke Portuguese helped him.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "He took the metro to the hotel.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "He bought a suit at the fair.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "His suitcase arrives at the end.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      }
     ],
     "note": "Listen to the episode. Is it true?",
     "audio": "6.4",
     "eg": "His phone died on the plane. → <b>Yes</b>"
    },
    "u6a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Ji-woo solved a problem at a launch event.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "It was sunny when Leo arrived.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Min-jun arrived early for his interview.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Leo wants to hire Ji-woo.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "note": "Then do activity 19.",
     "audio": "6.4b",
     "eg": "Hana called Leo ten times. → <b>True</b>"
    },
    "u6a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "If the airline doesn't find my bag today, I'll ___ to buy a suit too.",
       "answer": [
        "have"
       ]
      },
      {
       "q": "If they find it, they'll drop it ___ at your hotel.",
       "answer": [
        "off"
       ]
      },
      {
       "q": "What will you do if a big event ___ wrong?",
       "answer": [
        "goes"
       ]
      },
      {
       "q": "If you join Verdeo, what ___ you do in your first month?",
       "answer": [
        "will"
       ]
      },
      {
       "q": "Your suitcase has ___ from Tokyo!",
       "answer": [
        "arrived"
       ]
      }
     ],
     "eg": "A taxi driver picked me <b>up</b>."
    },
    "u6can": {
     "title": "In a nutshell · Unit 6",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can book travel and hotels and ask for services."
      },
      {
       "q": "I can deal with travel problems."
      },
      {
       "q": "I can talk about possible future situations with the first conditional."
      },
      {
       "q": "I can make small talk with new contacts on safe topics."
      },
      {
       "q": "I can give and ask for recommendations."
      },
      {
       "q": "I can plan an event and write an invitation."
      }
     ]
    },
    "r2a2": {
     "title": "Review 2 · 2 · Marina's email",
     "type": "quiz",
     "items": [
      {
       "q": "How many guests are coming from abroad?",
       "options": [
        "120",
        "21",
        "30"
       ],
       "answer": 2
      },
      {
       "q": "What happens if the weather is good?",
       "options": [
        "The party will start earlier.",
        "Drinks will be on the roof terrace.",
        "They will invite more guests."
       ],
       "answer": 1
      },
      {
       "q": "When is Marina meeting Hanbit?",
       "options": [
        "on Thursday",
        "on Wednesday",
        "on Friday"
       ],
       "answer": 0
      }
     ],
     "note": "Read the email on page 73.",
     "eg": "Why did they move the date? → <b>The venue was booked up on the 21st.</b>"
    },
    "r2a4": {
     "title": "Review 2 · 4 · Ji-woo's voicemail",
     "type": "gap",
     "items": [
      {
       "q": "Date: Friday the ___",
       "answer": [
        "28th",
        "28",
        "twenty-eighth"
       ]
      },
      {
       "q": "Guests: about ___",
       "answer": [
        "120",
        "a hundred and twenty",
        "one hundred and twenty"
       ]
      },
      {
       "q": "Guest list needed by: ___",
       "answer": [
        "monday"
       ]
      },
      {
       "q": "Speaker at 7.30 p.m.: ___",
       "answer": [
        "marina",
        "marina lopes",
        "the ceo"
       ]
      }
     ],
     "note": "Listen to Ji-woo's voicemail and complete the notes.",
     "audio": "R2",
     "eg": "Venue: <b>the rooftop at the Lotte Hotel in Myeongdong</b>"
    },
    "r2a5": {
     "title": "Review 2 · 5 · Language check",
     "type": "gap",
     "items": [
      {
       "q": "Sorry, you're breaking ___. Can you hear me?",
       "answer": [
        "up"
       ]
      },
      {
       "q": "If you book early, you'll ___ a better price.",
       "answer": [
        "get",
        "find"
       ]
      },
      {
       "q": "I'm ___ Tom at the airport at ten. It's all arranged.",
       "answer": [
        "meeting"
       ]
      },
      {
       "q": "Can you pick me ___ at the station?",
       "answer": [
        "up"
       ]
      },
      {
       "q": "Sorry, could I just come ___ here? I have a quick question.",
       "answer": [
        "in"
       ]
      }
     ],
     "note": "Complete the sentences with one word.",
     "eg": "We didn't <b>reach</b> a decision – let's meet again on Monday."
    }
   },
   "card": "pages/card-u6.jpg?v=b9dc2db6",
   "card2": "pages/hd/card-u6.webp?v=7b0d3577"
  },
  {
   "short": "Unit 7",
   "title": "Customer Service",
   "goals": "handling complaints · apologising and offering solutions · explaining what went wrong · replying to a complaint in writing",
   "icon": "headset",
   "pages": [
    {
     "img": "pages/p076.jpg?v=1f4b81c5",
     "label": "p. 76 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 69,
       "ex": "u7a1b"
      }
     ],
     "hd": "9369170c",
     "vec": "81c64a34"
    },
    {
     "img": "pages/p077.jpg?v=d2e94a55",
     "label": "p. 77 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.6,
       "audio": "7.1",
       "lex": "u7L2a"
      }
     ],
     "hd": "09be0668",
     "vec": "dcda2251"
    },
    {
     "img": "pages/p078.jpg?v=d27cf115",
     "label": "p. 78 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 22.1,
       "ex": "u7a3"
      },
      {
       "x": 96.4,
       "y": 46.5,
       "ex": "u7a4"
      }
     ],
     "hd": "dc0a1b9a",
     "vec": "ef962631"
    },
    {
     "img": "pages/p079.jpg?v=ced43a22",
     "label": "p. 79 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u7a6"
      },
      {
       "x": 3.6,
       "y": 53.2,
       "ex": "u7a7"
      }
     ],
     "hd": "6a0927fa",
     "vec": "8c3129b8"
    },
    {
     "img": "pages/p080.jpg?v=cff73f97",
     "label": "p. 80 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 73.5,
       "ex": "u7a9"
      },
      {
       "x": 96.4,
       "y": 23.6,
       "ex": "u7a10"
      },
      {
       "x": 96.4,
       "y": 65.5,
       "ex": "u7a11"
      }
     ],
     "hd": "f20c9d82",
     "vec": "ad39eff6"
    },
    {
     "img": "pages/p081.jpg?v=ccc1c295",
     "label": "p. 81 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 37.5,
       "audio": "7.2"
      },
      {
       "x": 3.6,
       "y": 42.1,
       "ex": "u7a12"
      },
      {
       "x": 96.4,
       "y": 37.5,
       "audio": "7.3",
       "lex": "u7L13"
      },
      {
       "x": 96.4,
       "y": 63.6,
       "audio": "7.3b"
      }
     ],
     "hd": "bc52c0f4",
     "vec": "fbff7a22"
    },
    {
     "img": "pages/p082.jpg?v=1dba4028",
     "label": "p. 82 · Connected · Ep. 7",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.7,
       "audio": "7.4"
      },
      {
       "x": 3.6,
       "y": 45.3,
       "ex": "u7a20"
      },
      {
       "x": 3.6,
       "y": 63.9,
       "audio": "7.4b"
      },
      {
       "x": 3.6,
       "y": 68.5,
       "ex": "u7a21"
      },
      {
       "x": 96.4,
       "y": 34.6,
       "ex": "u7a22"
      }
     ],
     "hd": "3637538b",
     "vec": "877a42ec"
    },
    {
     "img": "pages/p083.jpg?v=ca117eb1",
     "label": "p. 83 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 65.9,
       "ex": "u7a16"
      },
      {
       "x": 3.6,
       "y": 69.7,
       "ex": "u7w22"
      }
     ],
     "hd": "85013233",
     "vec": "e86d2466"
    },
    {
     "img": "pages/p084.jpg?v=024f063a",
     "label": "p. 84 · Real-world task",
     "hd": "791d9341",
     "vec": "e87e2b18",
     "hotspots": []
    },
    {
     "img": "pages/p085.jpg?v=a464ddbe",
     "label": "p. 85 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.7,
       "ex": "u7can"
      }
     ],
     "hd": "095fde52",
     "vec": "1752b07a"
    }
   ],
   "tracks": [
    {
     "id": "7.1",
     "title": "Three complaints",
     "src": "audio/7.1.mp3?v=c0a2d2e8",
     "script": "CALL 1\nCUSTOMER: Hello. I ordered a coffee machine three weeks ago, and it still hasn't arrived. This is the third time I've called.\nAGENT: I'm so sorry about that. Could you give me your order number? … I see. I'm afraid it was sent to the wrong address. I'll send a new machine today, with free express delivery.\nCALL 2\nCUSTOMER: Hi. I've just received my invoice, and you've charged me twice for the same order.\nAGENT: Oh, I do apologise. Let me look into it … Yes, you're right. I'll refund the extra payment immediately. You'll see it in your account in three to five days. Thank you for telling us.\nCALL 3\nCUSTOMER: The new software stopped working while we were preparing a big presentation. My whole team can't work.\nAGENT: I completely understand – that must be very frustrating. I'm passing this to our technical team now, and they'll call you within thirty minutes."
    },
    {
     "id": "7.2",
     "title": "A call from Hanbit Foods",
     "src": "audio/7.2.mp3?v=13c4f959",
     "script": "YUNA: Leo, it's Yuna from Hanbit Foods. I'm afraid there seems to be a problem with your first delivery.\nLEO: Oh no. What's happened?\nYUNA: We were unpacking the boxes this morning when we noticed the labels. They're in Portuguese. And the flavours are wrong – there's no yuzu, no sesame. These are your Brazilian bars.\nLEO: I'm really sorry, Yuna. That's not what you ordered. Would you mind sending me some photos of the labels?\nYUNA: Of course. But our stores are expecting the Korean flavours next week.\nLEO: I completely understand. I'll find out what happened today. Could I possibly call you back by five o'clock with a solution?\nYUNA: Yes, please. I'll be in the office."
    },
    {
     "id": "7.3",
     "title": "Sounding sympathetic",
     "src": "",
     "script": "EX I'm really sorry about that. 1 I do apologise. 2 I completely understand. 3 That must be very frustrating. 4 Let me sort it out for you.\nYou hear each sentence twice (a and b). One version is flat and bored; the other is warm and sympathetic, with a fall at the end. Warm version: EX b · 1 b · 2 a · 3 a · 4 b."
    },
    {
     "id": "7.3b",
     "title": "Sounding sympathetic",
     "src": "audio/7.3b.mp3?v=aa4f7976",
     "script": "EX I'm really sorry about that. 1 I do apologise. 2 I completely understand. 3 That must be very frustrating. 4 Let me sort it out for you.\nYou hear each sentence twice (a and b). One version is flat and bored; the other is warm and sympathetic, with a fall at the end. Warm version: EX b · 1 b · 2 a · 3 a · 4 b."
    },
    {
     "id": "7.4",
     "title": "Connected · Ep. 7: The wrong delivery",
     "src": "",
     "script": "LEO: Diego, Emma, Ji-woo, thanks for joining so quickly. So, what happened?\nDIEGO: OK. On the third of October our team was loading the containers at the warehouse in Santos – two for Busan and one for a customer in Recife. While they were loading, the computer system crashed.\nEMMA: And when the system came back, two of the labels were swapped. Nobody noticed. We were moving forty containers that day.\nLEO: So Korea got the Recife order …\nDIEGO: … and Recife got the yuzu and sesame bars. Our customer in Recife called me an hour ago – she checked the papers and was very confused.\nJI-WOO: I went to Hanbit's warehouse this morning and checked every box with Yuna. They're all the Brazilian bars, so the stores can't use any of them.\nLEO: Thanks, Ji-woo. OK. It's only a small first order, but Hanbit's stores need the Korean bars by next Friday. What can we do?\nEMMA: The Recife container is still in the port. If you agree, we'll send the Korean bars to Seoul by air. They'll arrive on Wednesday.\nLEO: Who pays for the air freight?\nEMMA: We do. The mistake happened in our system. I'm really sorry, Leo.\nLEO: Thank you, Emma. That's very fair. Right – now I need to call Yuna.\n[Later: Leo phones Yuna]\nLEO: Yuna? It's Leo. First, thank you for being so patient. We've found out what went wrong: while our team was loading the containers, the system crashed and two labels were swapped.\nYUNA: I see. And the Korean flavours?\nLEO: They're coming by air. They'll be in your warehouse on Wednesday – two days before your stores need them. Ji-woo will be there to check every box with you. And of course we'll collect the wrong boxes at no cost to you.\nYUNA: That's good news. Thank you for being so honest, Leo. Many suppliers just make excuses.\nLEO: We made a mistake. It's our job to fix it. And Yuna – would you like the Brazilian bars for your office? They're very good with coffee.\nYUNA: Ha! I'll ask my team. Maybe my boss will like them."
    },
    {
     "id": "7.4b",
     "title": "Connected · Ep. 7: The wrong delivery",
     "src": "",
     "script": "LEO: Diego, Emma, Ji-woo, thanks for joining so quickly. So, what happened?\nDIEGO: OK. On the third of October our team was loading the containers at the warehouse in Santos – two for Busan and one for a customer in Recife. While they were loading, the computer system crashed.\nEMMA: And when the system came back, two of the labels were swapped. Nobody noticed. We were moving forty containers that day.\nLEO: So Korea got the Recife order …\nDIEGO: … and Recife got the yuzu and sesame bars. Our customer in Recife called me an hour ago – she checked the papers and was very confused.\nJI-WOO: I went to Hanbit's warehouse this morning and checked every box with Yuna. They're all the Brazilian bars, so the stores can't use any of them.\nLEO: Thanks, Ji-woo. OK. It's only a small first order, but Hanbit's stores need the Korean bars by next Friday. What can we do?\nEMMA: The Recife container is still in the port. If you agree, we'll send the Korean bars to Seoul by air. They'll arrive on Wednesday.\nLEO: Who pays for the air freight?\nEMMA: We do. The mistake happened in our system. I'm really sorry, Leo.\nLEO: Thank you, Emma. That's very fair. Right – now I need to call Yuna.\n[Later: Leo phones Yuna]\nLEO: Yuna? It's Leo. First, thank you for being so patient. We've found out what went wrong: while our team was loading the containers, the system crashed and two labels were swapped.\nYUNA: I see. And the Korean flavours?\nLEO: They're coming by air. They'll be in your warehouse on Wednesday – two days before your stores need them. Ji-woo will be there to check every box with you. And of course we'll collect the wrong boxes at no cost to you.\nYUNA: That's good news. Thank you for being so honest, Leo. Many suppliers just make excuses.\nLEO: We made a mistake. It's our job to fix it. And Yuna – would you like the Brazilian bars for your office? They're very good with coffee.\nYUNA: Ha! I'll ask my team. Maybe my boss will like them."
    }
   ],
   "exercises": {
    "u7a1b": {
     "title": "1b · The complaint",
     "type": "gap",
     "items": [
      {
       "q": "1. The order number is ___.",
       "answer": [
        "ko-2291",
        "ko 2291",
        "ko2291"
       ]
      },
      {
       "q": "2. The problem: the labels are in ___.",
       "answer": [
        "portuguese"
       ]
      },
      {
       "q": "3. The stores need the products by ___.",
       "answer": [
        "friday",
        "next friday",
        "friday 21 november",
        "21 november"
       ]
      }
     ],
     "note": "Use the email on page 76.",
     "eg": "Which company is the email from? → <b>Hanbit Foods.</b>"
    },
    "u7L2a": {
     "title": "2a · Three complaints",
     "type": "gap",
     "note": "Listen to three customer service calls and complete the table: the problem and the solution.",
     "audio": "7.1",
     "eg": "Call 1 · <b>the coffee machine hasn't arrived · a new machine today, with free express delivery</b>",
     "items": [
      {
       "q": "Call 2 · Problem → ___",
       "answer": [
        "charged twice",
        "the customer was charged twice",
        "they charged him twice",
        "they charged her twice",
        "he was charged twice",
        "she was charged twice",
        "a double payment",
        "double payment",
        "charged twice for the same order",
        "you've charged me twice",
        "paid twice",
        "the customer paid twice",
        "two payments",
        "charged two times"
       ]
      },
      {
       "q": "Call 2 · Solution → ___",
       "answer": [
        "a refund",
        "refund",
        "a refund in three to five days",
        "a refund in 3–5 days",
        "a refund in 3-5 days",
        "refund the extra payment",
        "the agent refunds the extra payment",
        "refund in three to five days",
        "refund in 3–5 days",
        "refund in 3-5 days",
        "they refund the extra payment",
        "refund of the extra payment",
        "the extra payment is refunded"
       ]
      },
      {
       "q": "Call 3 · Problem → ___",
       "answer": [
        "the software stopped working",
        "software stopped working",
        "the new software stopped working",
        "the software doesn't work",
        "the software isn't working",
        "the software is not working",
        "the software crashed",
        "the team can't work",
        "software problem",
        "the software stopped"
       ]
      },
      {
       "q": "Call 3 · Solution → ___",
       "answer": [
        "the technical team will call within thirty minutes",
        "the technical team will call within 30 minutes",
        "the technical team calls within 30 minutes",
        "the technical team calls within thirty minutes",
        "technical team calls within 30 minutes",
        "technical team will call within 30 minutes",
        "a call from the technical team within 30 minutes",
        "a call within 30 minutes",
        "they will call within 30 minutes",
        "they'll call within thirty minutes",
        "they'll call within 30 minutes",
        "the technical team will call",
        "a call from the technical team"
       ]
      }
     ]
    },
    "u7a3": {
     "title": "3 · Odd one out",
     "type": "quiz",
     "items": [
      {
       "q": "a replacement · delayed · compensation · a goodwill gesture",
       "options": [
        "a replacement",
        "delayed",
        "compensation",
        "a goodwill gesture"
       ],
       "answer": 1
      },
      {
       "q": "look into · sort out · deal with · damaged",
       "options": [
        "look into",
        "sort out",
        "deal with",
        "damaged"
       ],
       "answer": 3
      },
      {
       "q": "a goodwill gesture · missing · faulty · delayed",
       "options": [
        "a goodwill gesture",
        "missing",
        "faulty",
        "delayed"
       ],
       "answer": 0
      },
      {
       "q": "escalate · look into · compensation · sort out",
       "options": [
        "escalate",
        "look into",
        "compensation",
        "sort out"
       ],
       "answer": 2
      },
      {
       "q": "a refund · faulty · a replacement · compensation",
       "options": [
        "a refund",
        "faulty",
        "a replacement",
        "compensation"
       ],
       "answer": 1
      }
     ],
     "note": "Choose the odd one out in each group. Then say why in class (activity 3, page 78).",
     "eg": "faulty · damaged · a refund · missing → <b>a refund</b> (a solution, not a problem)"
    },
    "u7a4": {
     "title": "4 · Leo's notes",
     "type": "gap",
     "items": [
      {
       "q": "I'll <b>find out the facts about</b> it with Diego today. → ___",
       "answer": [
        "look into"
       ]
      },
      {
       "q": "Some boxes are also <b>broken</b>. → ___",
       "answer": [
        "damaged"
       ]
      },
      {
       "q": "Offer them <b>their money back</b> or a replacement? → ___",
       "answer": [
        "a refund",
        "refund",
        "a full refund"
       ]
      },
      {
       "q": "Maybe <b>a little present to keep them happy</b>: free samples. → ___",
       "answer": [
        "a goodwill gesture",
        "goodwill gesture"
       ]
      },
      {
       "q": "We'll <b>solve</b> the problem by Wednesday! → ___",
       "answer": [
        "sort out"
       ]
      }
     ],
     "note": "Replace the words in bold with words from the table on the left (page 78).",
     "eg": "The Korean flavours are <b>not there</b> → <b>missing</b>"
    },
    "u7a6": {
     "title": "6 · Polite language and past tenses",
     "type": "quiz",
     "items": [
      {
       "q": "After \"Would you mind …?\" we use ___.",
       "options": [
        "to send",
        "sending"
       ],
       "answer": 1
      },
      {
       "q": "\"Could you possibly …?\" is a ___ request.",
       "options": [
        "polite",
        "direct"
       ],
       "answer": 0
      },
      {
       "q": "The Past Continuous is the ___ action.",
       "options": [
        "longer",
        "shorter"
       ],
       "answer": 0
      },
      {
       "q": "The Past Simple is the action that ___.",
       "options": [
        "continues",
        "interrupts"
       ],
       "answer": 1
      },
      {
       "q": "We often use ___ before the Past Continuous.",
       "options": [
        "when",
        "while"
       ],
       "answer": 1
      }
     ],
     "note": "Read the sentences in the table on page 79. Then choose the correct option in each rule.",
     "eg": "We use <i>I'm afraid</i> to give (<b>bad</b> / good) news."
    },
    "u7a7": {
     "title": "7 · Verbs in brackets",
     "type": "gap",
     "items": [
      {
       "q": "While Emma ___ (talk), the line went dead.",
       "answer": [
        "was talking"
       ]
      },
      {
       "q": "Would you mind ___ (send) the invoice?",
       "answer": [
        "sending"
       ]
      },
      {
       "q": "When I ___ (open) the box, I saw the problem.",
       "answer": [
        "opened"
       ]
      },
      {
       "q": "We ___ (unpack) the boxes when we saw the labels.",
       "answer": [
        "were unpacking"
       ]
      },
      {
       "q": "There ___ (seem) to be a problem.",
       "answer": [
        "seems"
       ]
      },
      {
       "q": "I was wondering if you ___ (can) call me.",
       "answer": [
        "could"
       ]
      }
     ],
     "note": "Complete the sentences with the correct form of the verbs in brackets.",
     "eg": "While we <b>were checking</b> (check) the order, the system crashed."
    },
    "u7a9": {
     "title": "9 · The steps of good service",
     "type": "gap",
     "items": [
      {
       "q": "Follow up a week later. → ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "Listen without interrupting. → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "Offer a solution – and a choice if possible. → ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "Apologise sincerely. → ___",
       "answer": [
        "2"
       ]
      }
     ],
     "note": "Number the steps in the order the text gives them (1 = first, 5 = last).",
     "eg": "Explain what went wrong in simple words. → <b>3</b>"
    },
    "u7a10": {
     "title": "10 · Turning angry customers into fans",
     "type": "quiz",
     "items": [
      {
       "q": "In paragraph B, what should agents do while the customer is talking?",
       "options": [
        "offer a quick solution",
        "check the computer",
        "listen without interrupting"
       ],
       "answer": 2
      },
      {
       "q": "In paragraph C, which apology is better?",
       "options": [
        "\"We're sorry, we made a mistake.\"",
        "\"We're sorry if you were unhappy.\"",
        "\"We're sorry for any problems.\""
       ],
       "answer": 0
      },
      {
       "q": "In paragraph D, why do good agents offer a choice?",
       "options": [
        "It is cheaper for the company.",
        "The customer feels in control.",
        "The manager asks them to."
       ],
       "answer": 1
      },
      {
       "q": "In paragraph E, what happens to a complaint without an answer?",
       "options": [
        "It becomes a one-star review.",
        "It disappears after a week.",
        "It goes to the manager."
       ],
       "answer": 0
      }
     ],
     "note": "Choose the correct answer: a, b or c.",
     "eg": "In paragraph A, after a problem is solved well, customers … → <b>can become more loyal.</b>"
    },
    "u7a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "reasons you give to avoid blame → ___",
       "answer": [
        "excuses"
       ]
      },
      {
       "q": "honestly, really meaning it → ___",
       "answer": [
        "sincerely"
       ]
      },
      {
       "q": "angry and impatient because you can't do something → ___",
       "answer": [
        "frustrated"
       ]
      }
     ],
     "eg": "faithful, buying from the same company again → <b>loyal</b>"
    },
    "u7a12": {
     "title": "12 · A call from Hanbit Foods",
     "type": "gap",
     "items": [
      {
       "q": "We ___ unpacking the boxes this morning when we noticed the labels.",
       "answer": [
        "were"
       ]
      },
      {
       "q": "I'm really ___, Yuna.",
       "answer": [
        "sorry"
       ]
      },
      {
       "q": "Would you ___ sending me some photos?",
       "answer": [
        "mind"
       ]
      },
      {
       "q": "I completely ___.",
       "answer": [
        "understand"
       ]
      },
      {
       "q": "Could I ___ call you back by five?",
       "answer": [
        "possibly"
       ]
      }
     ],
     "note": "possibly · mind · seems · sorry · were · understand",
     "audio": "7.2",
     "eg": "I'm afraid there <b>seems</b> to be a problem with your first delivery."
    },
    "u7L13": {
     "title": "13 · Sounding sympathetic",
     "type": "quiz",
     "items": [
      {
       "q": "1. I do apologise.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "2. I completely understand.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "3. That must be very frustrating.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "4. Let me sort it out for you.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      }
     ],
     "note": "Listen. You hear each sentence twice (a and b). Which version sounds warm and sympathetic?",
     "audio": "7.3",
     "eg": "I'm really sorry about that. → <b>b</b>"
    },
    "u7a16": {
     "title": "21 · Leo's reply in the right order",
     "type": "gap",
     "items": [
      {
       "q": "\"I am very sorry for the inconvenience …\" → paragraph ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "\"Thank you again for your patience …\" → paragraph ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "\"We have looked into the matter …\" → paragraph ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "\"Thank you for letting us know about the problem …\" → paragraph ___",
       "answer": [
        "1"
       ]
      }
     ],
     "note": "The paragraphs of Leo's email on page 83 are in the wrong order. Number them 1–5.",
     "eg": "\"The correct products will arrive by air …\" → paragraph <b>4</b>"
    },
    "u7w22": {
     "title": "22 · Informal → formal",
     "type": "quiz",
     "items": [
      {
       "q": "We checked what happened.",
       "options": [
        "I am very sorry for the inconvenience.",
        "We have looked into the matter.",
        "As a goodwill gesture, …",
        "Please do not hesitate to contact me."
       ],
       "answer": 1
      },
      {
       "q": "Call me if you need anything.",
       "options": [
        "I am very sorry for the inconvenience.",
        "We have looked into the matter.",
        "As a goodwill gesture, …",
        "Please do not hesitate to contact me."
       ],
       "answer": 3
      },
      {
       "q": "Sorry about the mess.",
       "options": [
        "I am very sorry for the inconvenience.",
        "We have looked into the matter.",
        "As a goodwill gesture, …",
        "Please do not hesitate to contact me."
       ],
       "answer": 0
      },
      {
       "q": "Here's something free to say sorry: …",
       "options": [
        "I am very sorry for the inconvenience.",
        "We have looked into the matter.",
        "As a goodwill gesture, …",
        "Please do not hesitate to contact me."
       ],
       "answer": 2
      }
     ],
     "note": "Leo's first draft was too informal. Which phrase from his email did he use instead?",
     "eg": "Thanks for telling us about … → <b>Thank you for letting us know about …</b>"
    },
    "u7a20": {
     "title": "17 · What went wrong?",
     "type": "gap",
     "items": [
      {
       "q": "Emma offered to send the Korean bars by air. → ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "Ji-woo checked every box with Yuna. → ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "The computer system crashed. → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "Leo phoned Yuna. → ___",
       "answer": [
        "6"
       ]
      },
      {
       "q": "The customer in Recife called Diego. → ___",
       "answer": [
        "3"
       ]
      }
     ],
     "note": "Listen and number the events in the order you hear them (1 = first, 6 = last).",
     "audio": "7.4",
     "eg": "The labels were swapped. → <b>2</b>"
    },
    "u7a21": {
     "title": "18 · Choose the correct answer",
     "type": "quiz",
     "items": [
      {
       "q": "How many containers was Nordhaven moving that day?",
       "options": [
        "forty",
        "four",
        "two"
       ],
       "answer": 0
      },
      {
       "q": "When will the Korean bars arrive?",
       "options": [
        "on Friday",
        "on Wednesday",
        "next week"
       ],
       "answer": 1
      },
      {
       "q": "Who pays for the air freight?",
       "options": [
        "Verdeo",
        "Hanbit",
        "Nordhaven"
       ],
       "answer": 2
      },
      {
       "q": "Why does Yuna thank Leo?",
       "options": [
        "He is honest.",
        "He is fast.",
        "He is funny."
       ],
       "answer": 0
      }
     ],
     "note": "Listen again. Then do activity 19.",
     "audio": "7.4b",
     "eg": "Where were the containers? → <b>in Santos</b>"
    },
    "u7a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "Nobody ___.",
       "answer": [
        "noticed"
       ]
      },
      {
       "q": "The mistake ___ in our system.",
       "answer": [
        "happened"
       ]
      },
      {
       "q": "First, thank you for being so ___.",
       "answer": [
        "patient"
       ]
      },
      {
       "q": "We've found ___ what went wrong.",
       "answer": [
        "out"
       ]
      },
      {
       "q": "It's our job to ___ it.",
       "answer": [
        "fix"
       ]
      }
     ],
     "eg": "While they were <b>loading</b>, the computer system crashed."
    },
    "u7can": {
     "title": "In a nutshell · Unit 7",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can listen to a complaint and show that I understand."
      },
      {
       "q": "I can apologise sincerely and sound sympathetic."
      },
      {
       "q": "I can explain what went wrong with the Past Continuous and Past Simple."
      },
      {
       "q": "I can use polite language to make requests."
      },
      {
       "q": "I can offer solutions such as a refund or a replacement."
      },
      {
       "q": "I can reply to a complaint in writing."
      }
     ]
    }
   },
   "card": "pages/card-u7.jpg?v=8d6710df",
   "card2": "pages/hd/card-u7.webp?v=25a86406"
  },
  {
   "short": "Unit 8",
   "title": "Products & Services",
   "goals": "describing products · comparing options · explaining features and benefits · giving a product demo",
   "icon": "box",
   "pages": [
    {
     "img": "pages/p086.jpg?v=cafef9e4",
     "label": "p. 86 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 65.8,
       "ex": "u8a1b"
      }
     ],
     "hd": "bfa9aa12",
     "vec": "0b7c3dc4"
    },
    {
     "img": "pages/p087.jpg?v=e46c2ba1",
     "label": "p. 87 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.6,
       "audio": "8.1",
       "lex": "u8L2a"
      }
     ],
     "hd": "cb56e095",
     "vec": "c821c1d8"
    },
    {
     "img": "pages/p088.jpg?v=827b505b",
     "label": "p. 88 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 24.1,
       "ex": "u8a3"
      },
      {
       "x": 96.4,
       "y": 54.5,
       "ex": "u8a4"
      }
     ],
     "hd": "529fd651",
     "vec": "ccba1641"
    },
    {
     "img": "pages/p089.jpg?v=d6308cf2",
     "label": "p. 89 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 24.1,
       "ex": "u8a6"
      },
      {
       "x": 3.6,
       "y": 63.2,
       "ex": "u8a7"
      }
     ],
     "hd": "dca81f82",
     "vec": "61fbf0f0"
    },
    {
     "img": "pages/p090.jpg?v=4817cc01",
     "label": "p. 90 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.8,
       "ex": "u8a9"
      },
      {
       "x": 96.4,
       "y": 25,
       "ex": "u8a10"
      },
      {
       "x": 96.4,
       "y": 71,
       "ex": "u8a11"
      }
     ],
     "hd": "847574fd",
     "vec": "0f1b4a35"
    },
    {
     "img": "pages/p091.jpg?v=73bc51c7",
     "label": "p. 91 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 41.4,
       "audio": "8.2"
      },
      {
       "x": 3.6,
       "y": 46,
       "ex": "u8a12"
      },
      {
       "x": 96.4,
       "y": 41.4,
       "audio": "8.3",
       "lex": "u8L13"
      },
      {
       "x": 96.4,
       "y": 62.2,
       "audio": "8.3b"
      }
     ],
     "hd": "9840cb71",
     "vec": "5624e749"
    },
    {
     "img": "pages/p092.jpg?v=95f0ee53",
     "label": "p. 92 · Connected · Ep. 8",
     "hotspots": [
      {
       "x": 3.6,
       "y": 43.1,
       "audio": "8.4"
      },
      {
       "x": 3.6,
       "y": 47.7,
       "ex": "u8a20"
      },
      {
       "x": 3.6,
       "y": 69.9,
       "audio": "8.4b"
      },
      {
       "x": 3.6,
       "y": 74.5,
       "ex": "u8a21"
      },
      {
       "x": 96.4,
       "y": 38.3,
       "ex": "u8a22"
      }
     ],
     "hd": "4aa28c1b",
     "vec": "e8cead92"
    },
    {
     "img": "pages/p093.jpg?v=c96ecddd",
     "label": "p. 93 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 62.1,
       "ex": "u8a16"
      }
     ],
     "hd": "80e51784",
     "vec": "f49a9dcd"
    },
    {
     "img": "pages/p094.jpg?v=54d457f3",
     "label": "p. 94 · Real-world task",
     "hd": "40a78d63",
     "vec": "f7fbfc63",
     "hotspots": []
    },
    {
     "img": "pages/p095.jpg?v=b6ae1ef9",
     "label": "p. 95 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.7,
       "ex": "u8can"
      }
     ],
     "hd": "dbeae2ef",
     "vec": "7a5e06bf"
    }
   ],
   "tracks": [
    {
     "id": "8.1",
     "title": "Three products",
     "src": "",
     "script": "SPEAKER 1: This is our new office chair. It's slightly more expensive than the old model, but it's far more comfortable. You can adjust everything – the height, the back, the arms – which means you can sit well all day.\nSPEAKER 2: These headphones aren't as cheap as the basic ones, but the noise cancellation is much better. So you can work on a plane or in a busy office without any distractions. They're also the lightest headphones we've ever made.\nSPEAKER 3: Our cloud storage plan is the best value on the market. You get two terabytes for the price of one, and it's just as secure as the big names. So you never have to delete your photos again."
    },
    {
     "id": "8.2",
     "title": "Features and benefits",
     "src": "",
     "script": "JI-WOO: So, Yuna, these are our three Korean flavours: sesame and ginger, yuzu, and black rice.\nYUNA: Interesting. How are they different from the bars you sell in Brazil?\nJI-WOO: They're less sweet, because Korean customers told us they prefer that. And the bars are a bit smaller – forty grams instead of fifty.\nYUNA: Why smaller?\nJI-WOO: People here eat them between meals, so a smaller bar is the perfect snack. It also means we can keep the price under two thousand won.\nYUNA: That's important for us. And the shelf life?\nJI-WOO: Nine months. That's much longer than most fresh snacks, so your stores waste less food."
    },
    {
     "id": "8.3",
     "title": "Stress in compound nouns",
     "src": "",
     "script": "EX SHELF life · 1 PRICE point · 2 healthy SNACK · 3 TRADE fair · 4 CUSTOMER service · 5 new FLAVOUR\nEX The shelf life is nine months. 1 What's the price point? 2 It's a healthy snack. 3 We met at a trade fair. 4 Call customer service. 5 We have a new flavour."
    },
    {
     "id": "8.3b",
     "title": "Stress in compound nouns",
     "src": "",
     "script": "EX SHELF life · 1 PRICE point · 2 healthy SNACK · 3 TRADE fair · 4 CUSTOMER service · 5 new FLAVOUR\nEX The shelf life is nine months. 1 What's the price point? 2 It's a healthy snack. 3 We met at a trade fair. 4 Call customer service. 5 We have a new flavour."
    },
    {
     "id": "8.4",
     "title": "Connected · Ep. 8: The taste test",
     "src": "",
     "script": "YUNA: Thank you for coming, Leo, Ji-woo. The bars are selling well in my five test stores, but for a bigger order I need my boss. Our category manager, Mr Park, will join us in a minute. He's … not easy to impress.\nLEO: Then let's keep it simple. Ji-woo, would you like to start?\n[Mr Park comes in]\nMR PARK: Good afternoon. I have fifteen minutes. Tell me why Hanbit needs more of your snack bars.\nJI-WOO: Of course. This is our yuzu bar. Please try it.\nMR PARK: Hm. It's … good. It's fresher than I expected.\nJI-WOO: Thank you. It has ten grams of protein and no added sugar. What this means for your customers is a healthy snack that still tastes like a treat.\nMR PARK: Every company says \"healthy\". What makes you different?\nLEO: Two things. First, the flavours. We developed them in Seoul, with Korean customers. Second, the price. Our bar is slightly cheaper than the imported brands, but it's just as good – and it's by far the only one made for this market.\nMR PARK: \"By far the only one\"? Is that correct English, Mr Martins?\nLEO: Ha – no. It's the only one. Full stop.\nMR PARK: I like a man who admits his mistakes. And the packaging?\nJI-WOO: Recyclable paper, and the pack closes again. So people can eat half now and half later.\nMR PARK: Hm. Five stores isn't enough, Yuna. Put them in twenty. Three months. Then we'll see.\nYUNA: Yes, Mr Park.\nLEO: Thank you. You won't regret it.\nMR PARK: We'll see. And Mr Martins – the black rice one. Leave me a box."
    },
    {
     "id": "8.4b",
     "title": "Connected · Ep. 8: The taste test",
     "src": "",
     "script": "YUNA: Thank you for coming, Leo, Ji-woo. The bars are selling well in my five test stores, but for a bigger order I need my boss. Our category manager, Mr Park, will join us in a minute. He's … not easy to impress.\nLEO: Then let's keep it simple. Ji-woo, would you like to start?\n[Mr Park comes in]\nMR PARK: Good afternoon. I have fifteen minutes. Tell me why Hanbit needs more of your snack bars.\nJI-WOO: Of course. This is our yuzu bar. Please try it.\nMR PARK: Hm. It's … good. It's fresher than I expected.\nJI-WOO: Thank you. It has ten grams of protein and no added sugar. What this means for your customers is a healthy snack that still tastes like a treat.\nMR PARK: Every company says \"healthy\". What makes you different?\nLEO: Two things. First, the flavours. We developed them in Seoul, with Korean customers. Second, the price. Our bar is slightly cheaper than the imported brands, but it's just as good – and it's by far the only one made for this market.\nMR PARK: \"By far the only one\"? Is that correct English, Mr Martins?\nLEO: Ha – no. It's the only one. Full stop.\nMR PARK: I like a man who admits his mistakes. And the packaging?\nJI-WOO: Recyclable paper, and the pack closes again. So people can eat half now and half later.\nMR PARK: Hm. Five stores isn't enough, Yuna. Put them in twenty. Three months. Then we'll see.\nYUNA: Yes, Mr Park.\nLEO: Thank you. You won't regret it.\nMR PARK: We'll see. And Mr Martins – the black rice one. Leave me a box."
    }
   ],
   "exercises": {
    "u8a1b": {
     "title": "1b · The Verdeo Korea range",
     "type": "gap",
     "items": [
      {
       "q": "1. How much does each bar weigh? ___",
       "answer": [
        "40",
        "40 g",
        "40 grams",
        "forty",
        "forty grams"
       ]
      },
      {
       "q": "2. What is the shelf life? ___",
       "answer": [
        "9 months",
        "nine months",
        "9",
        "nine"
       ]
      },
      {
       "q": "3. What is the packaging made of? ___",
       "answer": [
        "recyclable paper",
        "paper"
       ]
      }
     ],
     "note": "Use the product card on page 86.",
     "eg": "How many flavours are there? → <b>Three.</b>"
    },
    "u8L2a": {
     "title": "2a · Three products",
     "type": "gap",
     "note": "Listen to three product descriptions and complete the table: the comparison and the benefit.",
     "audio": "8.1",
     "eg": "A Chair · the old model · <b>slightly more expensive · you can sit well all day</b>",
     "items": [
      {
       "q": "B Cloud plan · compared with the big names · Comparison → ___",
       "answer": [
        "just as secure",
        "as secure",
        "it's just as secure",
        "it is just as secure",
        "just as secure as the big names",
        "as secure as the big names",
        "the best value",
        "best value",
        "the best value on the market"
       ]
      },
      {
       "q": "B Cloud plan · Benefit → ___",
       "answer": [
        "you never have to delete your photos",
        "you never have to delete your photos again",
        "never delete your photos",
        "you don't have to delete your photos",
        "no need to delete your photos",
        "never have to delete photos",
        "you never have to delete photos",
        "you never delete your photos",
        "two terabytes for the price of one"
       ]
      },
      {
       "q": "C Headphones · compared with the basic ones · Comparison → ___",
       "answer": [
        "not as cheap",
        "they aren't as cheap",
        "they are not as cheap",
        "aren't as cheap",
        "more expensive",
        "not as cheap but the noise cancellation is much better",
        "the noise cancellation is much better",
        "much better noise cancellation",
        "noise cancellation is much better",
        "not as cheap as the basic ones"
       ]
      },
      {
       "q": "C Headphones · Benefit → ___",
       "answer": [
        "you can work without distractions",
        "work without distractions",
        "you can work without any distractions",
        "without distractions",
        "no distractions",
        "you can work on a plane or in a busy office",
        "you can work on a plane or in a busy office without any distractions",
        "you can work anywhere without distractions",
        "work without any distractions"
       ]
      }
     ]
    },
    "u8a3": {
     "title": "3 · Nouns and adjectives",
     "type": "quiz",
     "items": [
      {
       "q": "compact",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 1
      },
      {
       "q": "shelf life",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 0
      },
      {
       "q": "eco-friendly",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 1
      },
      {
       "q": "range",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 0
      },
      {
       "q": "benefit",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 0
      },
      {
       "q": "lightweight",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 1
      },
      {
       "q": "ingredients",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 0
      },
      {
       "q": "user-friendly",
       "options": [
        "Nouns",
        "Adjectives"
       ],
       "answer": 1
      }
     ],
     "note": "Write the words in the correct column: nouns (a / the …) or adjectives (It's …).",
     "eg": "feature → <b>Nouns</b> · durable → <b>Adjectives</b>"
    },
    "u8a4": {
     "title": "4 · A product review",
     "type": "gap",
     "items": [
      {
       "q": "The zips are very ___ – you can open them even with gloves on.",
       "answer": [
        "user-friendly",
        "user friendly"
       ]
      },
      {
       "q": "Great value for ___ at only €35.",
       "answer": [
        "money"
       ]
      },
      {
       "q": "My favourite ___ is the hidden pocket.",
       "answer": [
        "feature"
       ]
      },
      {
       "q": "The biggest ___ is that I never lose my keys now.",
       "answer": [
        "benefit"
       ]
      },
      {
       "q": "It's also ___: it's made from recycled bottles.",
       "answer": [
        "eco-friendly",
        "eco friendly"
       ]
      }
     ],
     "note": "Use the words in the table on the left (page 88).",
     "eg": "It's the most <b>durable</b> bag I've ever had – it's ten years old!"
    },
    "u8a6": {
     "title": "6 · Comparing",
     "type": "quiz",
     "items": [
      {
       "q": "Long adjectives form the comparative with ___.",
       "options": [
        "-er",
        "more"
       ],
       "answer": 1
      },
      {
       "q": "We form the superlative of a short adjective with ___.",
       "options": [
        "the most",
        "the + -est"
       ],
       "answer": 1
      },
      {
       "q": "___ shows a big difference.",
       "options": [
        "Much",
        "Slightly"
       ],
       "answer": 0
      },
      {
       "q": "\"It isn't as sweet as the original\" means it is ___.",
       "options": [
        "sweeter",
        "less sweet"
       ],
       "answer": 1
      },
      {
       "q": "The superlative of good is ___.",
       "options": [
        "the best",
        "the most good"
       ],
       "answer": 0
      }
     ],
     "note": "Read the sentences in the table on page 89. Then choose the correct option in each rule.",
     "eg": "Short adjectives form the comparative with (<b>-er</b> / more)."
    },
    "u8a7": {
     "title": "7 · Find the mistake",
     "type": "gap",
     "items": [
      {
       "q": "The new model is by far cheaper than the Pro. → ___",
       "answer": [
        "much cheaper",
        "far cheaper",
        "a lot cheaper",
        "much",
        "far",
        "a lot"
       ]
      },
      {
       "q": "It's the popularest flavour in Korea. → ___",
       "answer": [
        "most popular",
        "the most popular"
       ]
      },
      {
       "q": "This plan is slightly more cheaper than last year's. → ___",
       "answer": [
        "cheaper",
        "slightly cheaper"
       ]
      },
      {
       "q": "Our delivery is faster that theirs. → ___",
       "answer": [
        "than",
        "faster than"
       ]
      },
      {
       "q": "It's the lighter bag we've ever made. → ___",
       "answer": [
        "lightest",
        "the lightest"
       ]
      },
      {
       "q": "The basic model isn't as fast like the Pro. → ___",
       "answer": [
        "as",
        "as fast as"
       ]
      }
     ],
     "note": "Each sentence has one mistake. Write the correct word or words.",
     "eg": "This bar is <s>more healthy</s> than a chocolate bar. → <b>healthier</b>"
    },
    "u8a9": {
     "title": "9 · Don't sell the drill",
     "type": "gap",
     "items": [
      {
       "q": "… mentions how long people watch a demo? → paragraph ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "… uses a famous example from a professor? → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "… compares two sellers talking about the same feature? → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "… says you should not show every feature? → paragraph ___",
       "answer": [
        "c"
       ]
      }
     ],
     "note": "Which paragraph (A–D) …? Write the letter.",
     "eg": "… gives two phrases you can use to explain a benefit? → paragraph <b>C</b>"
    },
    "u8a10": {
     "title": "10 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "The second seller speaks the customer's language.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "A good demo shows every feature.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "The professor says customers want the drill.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "The first step of a good demo is to find out what the customer needs.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "You should show a clear benefit early.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "note": "Read the text on page 90 again.",
     "eg": "The two sellers talk about different features. → <b>False</b>"
    },
    "u8a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "people who watch something → ___",
       "answer": [
        "viewers"
       ]
      },
      {
       "q": "gets slower → slows ___",
       "answer": [
        "down"
       ]
      },
      {
       "q": "change into other words → ___",
       "answer": [
        "translate"
       ]
      }
     ],
     "eg": "a tool for making holes → <b>drill</b>"
    },
    "u8a12": {
     "title": "12 · Features and benefits",
     "type": "quiz",
     "items": [
      {
       "q": "And the bars are (1) ___ – forty grams instead of fifty.",
       "options": [
        "your stores waste less food",
        "a bit smaller",
        "we can keep the price under two thousand won",
        "That's much longer than",
        "a smaller bar is the perfect snack"
       ],
       "answer": 1
      },
      {
       "q": "People here eat them between meals, so (2) ___.",
       "options": [
        "your stores waste less food",
        "a bit smaller",
        "we can keep the price under two thousand won",
        "That's much longer than",
        "a smaller bar is the perfect snack"
       ],
       "answer": 4
      },
      {
       "q": "It also means (3) ___.",
       "options": [
        "your stores waste less food",
        "a bit smaller",
        "we can keep the price under two thousand won",
        "That's much longer than",
        "a smaller bar is the perfect snack"
       ],
       "answer": 2
      },
      {
       "q": "Nine months. (4) ___ most fresh snacks, …",
       "options": [
        "your stores waste less food",
        "a bit smaller",
        "we can keep the price under two thousand won",
        "That's much longer than",
        "a smaller bar is the perfect snack"
       ],
       "answer": 3
      },
      {
       "q": "… so (5) ___.",
       "options": [
        "your stores waste less food",
        "a bit smaller",
        "we can keep the price under two thousand won",
        "That's much longer than",
        "a smaller bar is the perfect snack"
       ],
       "answer": 0
      }
     ],
     "note": "Choose the phrase from the box for each gap. Then listen and check.",
     "audio": "8.2",
     "eg": "They're less sweet, ___. → <b>because Korean customers told us they prefer that</b>"
    },
    "u8L13": {
     "title": "13 · Stress in compound nouns",
     "type": "quiz",
     "items": [
      {
       "q": "price point",
       "options": [
        "price POINT",
        "PRICE point"
       ],
       "answer": 1
      },
      {
       "q": "healthy snack",
       "options": [
        "HEALTHY snack",
        "healthy SNACK"
       ],
       "answer": 1
      },
      {
       "q": "trade fair",
       "options": [
        "trade FAIR",
        "TRADE fair"
       ],
       "answer": 1
      },
      {
       "q": "customer service",
       "options": [
        "CUSTOMER service",
        "customer SERVICE"
       ],
       "answer": 0
      },
      {
       "q": "new flavour",
       "options": [
        "new FLAVOUR",
        "NEW flavour"
       ],
       "answer": 0
      }
     ],
     "note": "Listen and choose the stressed word in each phrase.",
     "audio": "8.3",
     "eg": "shelf life → <b>SHELF life</b>"
    },
    "u8a16": {
     "title": "21 · A product description",
     "type": "gap",
     "items": [
      {
       "q": "___ and no added sugar, it keeps you going between meals.",
       "answer": [
        "with 10 g of protein",
        "with 10g of protein",
        "with 10 grams of protein"
       ]
      },
      {
       "q": "___ fits in any pocket.",
       "answer": [
        "the 40 g size",
        "the 40g size"
       ]
      },
      {
       "q": "… and ___ means you can eat half now and half later.",
       "answer": [
        "the resealable paper pack"
       ]
      },
      {
       "q": "It's ___ most snack bars, but just as tasty.",
       "answer": [
        "less sweet than"
       ]
      },
      {
       "q": "___ – now in Hanbit stores and online.",
       "answer": [
        "try all three flavours",
        "try all three flavors"
       ]
      }
     ],
     "note": "the resealable paper pack · Try all three flavours · a light, fresh snack · With 10 g of protein · less sweet than · The 40 g size",
     "eg": "Meet the Verdeo Yuzu Bar – <b>a light, fresh snack</b> made for busy days in Seoul."
    },
    "u8a20": {
     "title": "17 · Who says it?",
     "type": "gap",
     "items": [
      {
       "q": "\"Recyclable paper, and the pack closes again.\" → ___",
       "answer": [
        "j",
        "ji-woo",
        "jiwoo"
       ]
      },
      {
       "q": "\"Every company says 'healthy'.\" → ___",
       "answer": [
        "p",
        "mr park",
        "park"
       ]
      },
      {
       "q": "\"Then let's keep it simple.\" → ___",
       "answer": [
        "l",
        "leo"
       ]
      },
      {
       "q": "\"Five stores isn't enough, Yuna.\" → ___",
       "answer": [
        "p",
        "mr park",
        "park"
       ]
      },
      {
       "q": "\"Yes, Mr Park.\" → ___",
       "answer": [
        "y",
        "yuna"
       ]
      },
      {
       "q": "\"You won't regret it.\" → ___",
       "answer": [
        "l",
        "leo"
       ]
      }
     ],
     "note": "Listen. Write Y (Yuna), L (Leo), J (Ji-woo) or P (Mr Park).",
     "audio": "8.4",
     "eg": "\"He's … not easy to impress.\" → <b>Y</b>"
    },
    "u8a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Mr Park likes people who admit mistakes.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Yuna is not at the meeting.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Hanbit already sells the bars in twenty stores.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Ji-woo starts the presentation.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "note": "Then do activity 19.",
     "audio": "8.4b",
     "eg": "Mr Park has thirty minutes. → <b>False</b>"
    },
    "u8a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "What this ___ for your customers is a healthy snack.",
       "answer": [
        "means"
       ]
      },
      {
       "q": "Our bar is ___ cheaper than the imported brands.",
       "answer": [
        "slightly"
       ]
      },
      {
       "q": "… but it's just as ___.",
       "answer": [
        "good",
        "tasty"
       ]
      },
      {
       "q": "It's the ___ one made for this market.",
       "answer": [
        "only"
       ]
      },
      {
       "q": "Leave me a ___.",
       "answer": [
        "box",
        "sample"
       ]
      }
     ],
     "eg": "It's <b>fresher</b> than I expected."
    },
    "u8can": {
     "title": "In a nutshell · Unit 8",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can describe a product and its features."
      },
      {
       "q": "I can compare products with comparatives, superlatives and (not) as … as."
      },
      {
       "q": "I can show big and small differences with much, slightly and by far."
      },
      {
       "q": "I can turn features into benefits for the customer."
      },
      {
       "q": "I can give a short product demo and answer questions."
      },
      {
       "q": "I can write a clear product description."
      }
     ]
    }
   },
   "card": "pages/card-u8.jpg?v=01e1b16e",
   "card2": "pages/hd/card-u8.webp?v=045b9709"
  },
  {
   "short": "Unit 9",
   "title": "Marketing & Sales",
   "goals": "describing a campaign · talking about results · reporting what customers said · pitching a product",
   "icon": "mega",
   "pages": [
    {
     "img": "pages/p096.jpg?v=6cb363fc",
     "label": "p. 96 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.3,
       "ex": "u9a1b"
      }
     ],
     "hd": "9d7afb89",
     "vec": "ef80726c"
    },
    {
     "img": "pages/p097.jpg?v=d17c7924",
     "label": "p. 97 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 64.2,
       "audio": "9.1",
       "lex": "u9L2a"
      }
     ],
     "hd": "3bfbcdff",
     "vec": "0e4105e1"
    },
    {
     "img": "pages/p098.jpg?v=06c5a557",
     "label": "p. 98 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 22.8,
       "ex": "u9a3"
      },
      {
       "x": 96.4,
       "y": 50.6,
       "ex": "u9a4"
      }
     ],
     "hd": "aeddeb0a",
     "vec": "e31a63c2"
    },
    {
     "img": "pages/p099.jpg?v=7e358309",
     "label": "p. 99 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u9a6"
      },
      {
       "x": 3.6,
       "y": 62.8,
       "ex": "u9a7"
      }
     ],
     "hd": "23fa5bf0",
     "vec": "60e93cfd"
    },
    {
     "img": "pages/p100.jpg?v=aa923458",
     "label": "p. 100 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.5,
       "ex": "u9a9"
      },
      {
       "x": 96.4,
       "y": 25.6,
       "ex": "u9a10"
      },
      {
       "x": 96.4,
       "y": 51.5,
       "ex": "u9a11"
      }
     ],
     "hd": "d63eb846",
     "vec": "1243ca77"
    },
    {
     "img": "pages/p101.jpg?v=f0b943fb",
     "label": "p. 101 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 42.7,
       "audio": "9.2"
      },
      {
       "x": 3.6,
       "y": 47.3,
       "ex": "u9a12"
      },
      {
       "x": 96.4,
       "y": 42.7,
       "audio": "9.3",
       "lex": "u9L13"
      },
      {
       "x": 96.4,
       "y": 58.3,
       "audio": "9.3b"
      }
     ],
     "hd": "1f42f79a",
     "vec": "bca498f1"
    },
    {
     "img": "pages/p102.jpg?v=f17e7949",
     "label": "p. 102 · Connected · Ep. 9",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.4,
       "audio": "9.4"
      },
      {
       "x": 3.6,
       "y": 45,
       "ex": "u9a20"
      },
      {
       "x": 3.6,
       "y": 65.1,
       "audio": "9.4b"
      },
      {
       "x": 3.6,
       "y": 69.7,
       "ex": "u9a21"
      },
      {
       "x": 96.4,
       "y": 35.9,
       "ex": "u9a22"
      }
     ],
     "hd": "d29d2930",
     "vec": "bae6ffc5"
    },
    {
     "img": "pages/p103.jpg?v=6c7b03ba",
     "label": "p. 103 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.9,
       "ex": "u9a16"
      }
     ],
     "hd": "ee59200f",
     "vec": "943d44aa"
    },
    {
     "img": "pages/p104.jpg?v=9359ba81",
     "label": "p. 104 · Real-world task",
     "hd": "80a15951",
     "vec": "b1f6f3ea",
     "hotspots": []
    },
    {
     "img": "pages/p105.jpg?v=99c46939",
     "label": "p. 105 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 69,
       "ex": "u9can"
      }
     ],
     "hd": "b65a660e",
     "vec": "487c19e3"
    },
    {
     "img": "pages/p106.jpg?v=8779575e",
     "label": "p. 106 · Review 3 · Game",
     "hd": "5cc95ffb",
     "vec": "d42c0548",
     "hotspots": []
    },
    {
     "img": "pages/p107.jpg?v=613e9885",
     "label": "p. 107 · Review 3 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "r3a2"
      },
      {
       "x": 96.4,
       "y": 16.6,
       "audio": "R3"
      },
      {
       "x": 96.4,
       "y": 21.2,
       "ex": "r3a4"
      },
      {
       "x": 96.4,
       "y": 46.4,
       "ex": "r3a5"
      }
     ],
     "hd": "d5719486",
     "vec": "f178991f"
    },
    {
     "img": "pages/p108.jpg?v=59a0f612",
     "label": "p. 108 · Review 3 · Mediation",
     "hd": "001f7b80",
     "vec": "e6e4ac12",
     "hotspots": []
    },
    {
     "img": "pages/p109.jpg?v=f2aaf8eb",
     "label": "p. 109 · Review 3 · Culture",
     "hd": "26331c71",
     "vec": "3d8d1083",
     "hotspots": []
    }
   ],
   "tracks": [
    {
     "id": "9.1",
     "title": "What customers said",
     "src": "",
     "script": "JI-WOO: We asked fifty customers in the test stores about the bars. Here are some of the comments.\nCUSTOMER 1: I bought one because I saw it on Minji's channel. It's really tasty.\nCUSTOMER 2: The yuzu one is my favourite. But the box is hard to open.\nCUSTOMER 3: It's a bit expensive. I'll buy it again if there's a discount.\nCUSTOMER 4: I didn't know it was Brazilian! I thought it was a Korean brand.\nCUSTOMER 5: Do you sell it in convenience stores? I'd buy one every day on my way to work."
    },
    {
     "id": "9.2",
     "title": "Reporting results",
     "src": "",
     "script": "MARINA: So, Leo, how did the influencer test go?\nLEO: Better than we expected. Three videos were posted in four weeks. They were watched 1.8 million times.\nMARINA: And sales?\nLEO: Sales went up by 65%. Almost two thirds of customers said they had seen the bars on Minji's channel.\nMARINA: Any negative comments?\nLEO: Some told us it was a bit expensive, and one customer said she couldn't find the bars in convenience stores."
    },
    {
     "id": "9.3",
     "title": "Numbers and percentages",
     "src": "",
     "script": "EX 1.8 million – one point eight million\n1 9.4% – nine point four per cent\n2 65% – sixty-five per cent\n3 12,500 – twelve thousand five hundred\n4 two thirds\n5 5:1 – five to one"
    },
    {
     "id": "9.3b",
     "title": "Numbers and percentages",
     "src": "",
     "script": "EX 1.8 million – one point eight million\n1 9.4% – nine point four per cent\n2 65% – sixty-five per cent\n3 12,500 – twelve thousand five hundred\n4 two thirds\n5 5:1 – five to one"
    },
    {
     "id": "9.4",
     "title": "Connected · Ep. 9: Going viral",
     "src": "",
     "script": "JI-WOO: Leo! Leo, look at this!\nLEO: What is it?\nJI-WOO: Minji's latest video. It was posted on Friday night – she's eating a yuzu bar on the subway and laughing. It's been watched eight hundred thousand times. Eight hundred thousand!\nLEO: In two days? That's amazing.\nJI-WOO: And look at the comments. Hundreds of people said they wanted to buy the bars. And Yuna called this morning. She said the bars had sold out in eleven stores.\nLEO: Sold out? So we need more stock – fast. … Wait, my phone.\n[Leo answers his phone]\nLEO: Hello, Leo Martins.\nMS HAN: Mr Martins, this is Seo-yeon Han from GoMart. I'm the director of new products.\nLEO: Ms Han, good morning.\nMS HAN: My daughter showed me a video yesterday. A woman eating a snack bar on the subway. My team told me it was your product.\nLEO: That's right. It was made in Brazil, but the flavours were created here in Seoul, together with Korean customers.\nMS HAN: GoMart has four thousand convenience stores. Can you come and tell me your story on Wednesday? Ten minutes.\nLEO: We'd be delighted. Thank you.\n[Leo ends the call]\nJI-WOO: GoMart? Four thousand stores?\nLEO: She said she wanted to hear our story. Not the product – the story. Ji-woo, what do customers say when they try the bars?\nJI-WOO: They say it tastes like home – but healthier.\nLEO: Then that's how we start."
    },
    {
     "id": "9.4b",
     "title": "Connected · Ep. 9: Going viral",
     "src": "",
     "script": "JI-WOO: Leo! Leo, look at this!\nLEO: What is it?\nJI-WOO: Minji's latest video. It was posted on Friday night – she's eating a yuzu bar on the subway and laughing. It's been watched eight hundred thousand times. Eight hundred thousand!\nLEO: In two days? That's amazing.\nJI-WOO: And look at the comments. Hundreds of people said they wanted to buy the bars. And Yuna called this morning. She said the bars had sold out in eleven stores.\nLEO: Sold out? So we need more stock – fast. … Wait, my phone.\n[Leo answers his phone]\nLEO: Hello, Leo Martins.\nMS HAN: Mr Martins, this is Seo-yeon Han from GoMart. I'm the director of new products.\nLEO: Ms Han, good morning.\nMS HAN: My daughter showed me a video yesterday. A woman eating a snack bar on the subway. My team told me it was your product.\nLEO: That's right. It was made in Brazil, but the flavours were created here in Seoul, together with Korean customers.\nMS HAN: GoMart has four thousand convenience stores. Can you come and tell me your story on Wednesday? Ten minutes.\nLEO: We'd be delighted. Thank you.\n[Leo ends the call]\nJI-WOO: GoMart? Four thousand stores?\nLEO: She said she wanted to hear our story. Not the product – the story. Ji-woo, what do customers say when they try the bars?\nJI-WOO: They say it tastes like home – but healthier.\nLEO: Then that's how we start."
    },
    {
     "id": "R3",
     "title": "Review 3 · A customer call",
     "src": "",
     "script": "AGENT: Good afternoon, Verdeo customer service. This is Sara. How can I help?\nCUSTOMER: Hello. I bought a box of your sesame bars at a Hanbit store yesterday, and two of the bars were broken.\nAGENT: I'm really sorry to hear that. Could you tell me the date on the box?\nCUSTOMER: Yes, it says best before the twelfth of June.\nAGENT: Thank you. I can send you two new boxes, any flavour you like, free of charge.\nCUSTOMER: Oh, that's very kind. Can I have the yuzu ones?\nAGENT: Of course. And would you mind telling me which store it was? We'd like to look into what happened.\nCUSTOMER: The Hanbit store near Gangnam Station.\nAGENT: Perfect. You'll receive the boxes within three days. Thank you for letting us know."
    }
   ],
   "exercises": {
    "u9a1b": {
     "title": "1b · The campaign dashboard",
     "type": "gap",
     "items": [
      {
       "q": "1. The videos were watched ___ million times.",
       "answer": [
        "1.8",
        "1,8"
       ]
      },
      {
       "q": "2. Sales went up by ___%.",
       "answer": [
        "65"
       ]
      },
      {
       "q": "3. The budget was $___.",
       "answer": [
        "12,500",
        "12500",
        "12.500"
       ]
      }
     ],
     "note": "Use the dashboard on page 96.",
     "eg": "How long did the campaign run? → <b>Four weeks.</b>"
    },
    "u9L2a": {
     "title": "2a · What customers said",
     "type": "gap",
     "items": [
      {
       "q": "1. Customer 2's favourite flavour is ___.",
       "answer": [
        "yuzu"
       ]
      },
      {
       "q": "2. Customer 2 says the box is hard to ___.",
       "answer": [
        "open"
       ]
      },
      {
       "q": "3. Customer 3 says the bars are a bit ___.",
       "answer": [
        "expensive"
       ]
      },
      {
       "q": "4. Customer 4 didn't know the bars were ___.",
       "answer": [
        "brazilian",
        "from brazil",
        "made in brazil"
       ]
      },
      {
       "q": "5. Customer 5 wants to buy the bars in ___ stores.",
       "answer": [
        "convenience"
       ]
      }
     ],
     "note": "Listen to five customers and complete the notes.",
     "audio": "9.1",
     "eg": "Customer 1 saw the bars on <b>Minji's</b> channel."
    },
    "u9a3": {
     "title": "3 · Word families",
     "type": "gap",
     "items": [
      {
       "q": "1. market · ___ · marketer",
       "answer": [
        "marketing"
       ]
      },
      {
       "q": "2. ___ · sale · seller",
       "answer": [
        "sell"
       ]
      },
      {
       "q": "3. influence · influence · ___",
       "answer": [
        "influencer"
       ]
      },
      {
       "q": "4. promote · ___ · promoter",
       "answer": [
        "promotion"
       ]
      },
      {
       "q": "5. invest · investment · ___",
       "answer": [
        "investor"
       ]
      }
     ],
     "note": "Verb · noun (thing) · noun (person). Complete the word families.",
     "eg": "advertise · advertisement · <b>advertiser</b>"
    },
    "u9a4": {
     "title": "4 · Ji-woo's post",
     "type": "gap",
     "items": [
      {
       "q": "Our t___ market: young office workers in Seoul.",
       "answer": [
        "target"
       ]
      },
      {
       "q": "We're giving out 5,000 free s___ at subway stations.",
       "answer": [
        "samples"
       ]
      },
      {
       "q": "… to build brand a___ fast.",
       "answer": [
        "awareness"
       ]
      },
      {
       "q": "Please share this post – w___ of mouth is everything!",
       "answer": [
        "word"
       ]
      },
      {
       "q": "Last month's posts had great e___: 9% likes, comments and shares.",
       "answer": [
        "engagement"
       ]
      }
     ],
     "note": "The first letter of each word is given. Write the whole word.",
     "eg": "Our summer c___ starts today! → <b>campaign</b>"
    },
    "u9a6": {
     "title": "6 · The passive and reported speech",
     "type": "quiz",
     "items": [
      {
       "q": "We use the passive when the ___ is more important.",
       "options": [
        "person",
        "action"
       ],
       "answer": 1
      },
      {
       "q": "In reported speech, \"will\" usually becomes ___.",
       "options": [
        "would",
        "was"
       ],
       "answer": 0
      },
      {
       "q": "\"I saw the video.\" → He said he ___ the video.",
       "options": [
        "saw",
        "had seen"
       ],
       "answer": 1
      },
      {
       "q": "After \"tell\", we need ___.",
       "options": [
        "no person",
        "a person"
       ],
       "answer": 1
      },
      {
       "q": "We use ___ without a person after it.",
       "options": [
        "said",
        "told"
       ],
       "answer": 0
      }
     ],
     "note": "Look at the table on page 99.",
     "eg": "We make the past passive with ___ + past participle. → <b>was or were</b>"
    },
    "u9a7": {
     "title": "7 · Rewrite the sentences",
     "type": "gap",
     "items": [
      {
       "q": "\"I love the yuzu bar,\" she said. → She said she ___ the yuzu bar.",
       "answer": [
        "loved"
       ]
      },
      {
       "q": "The team gave out 5,000 samples. → 5,000 samples ___.",
       "answer": [
        "were given out",
        "were given"
       ]
      },
      {
       "q": "\"I can't find the bars,\" he told me. → He told me he ___ the bars.",
       "answer": [
        "couldn't find",
        "could not find"
       ]
      },
      {
       "q": "Leo sent the report to Marina. → The report ___ to Marina.",
       "answer": [
        "was sent"
       ]
      },
      {
       "q": "\"I saw it on her channel,\" he said. → He said he ___ it on her channel.",
       "answer": [
        "had seen"
       ]
      },
      {
       "q": "A journalist saw the post. → The post ___ by a journalist.",
       "answer": [
        "was seen"
       ]
      }
     ],
     "note": "Use the past passive or reported speech.",
     "eg": "Minji posted three videos. → Three videos <b>were posted</b>."
    },
    "u9a9": {
     "title": "9 · The summary",
     "type": "gap",
     "items": [
      {
       "q": "It sent free ___ to office managers in Europe.",
       "answer": [
        "samples"
       ]
      },
      {
       "q": "… each with a card from the ___.",
       "answer": [
        "farmer"
       ]
      },
      {
       "q": "Many managers posted ___ of the cards online.",
       "answer": [
        "photos"
       ]
      },
      {
       "q": "Customers said they loved the ___.",
       "answer": [
        "story"
       ]
      },
      {
       "q": "The campaign showed that ___ is not everything.",
       "answer": [
        "reach"
       ]
      }
     ],
     "note": "Complete the summary with one word from the text on page 100.",
     "eg": "A small tea company from Kenya had a tiny marketing <b>budget</b>."
    },
    "u9a10": {
     "title": "10 · The small campaign that went big",
     "type": "gap",
     "items": [
      {
       "q": "In paragraph C, who explained why the campaign worked? ___",
       "answer": [
        "the marketing director",
        "marketing director",
        "the director"
       ]
      },
      {
       "q": "In paragraph B, what did the journalist ask? ___",
       "answer": [
        "if she could visit the farm",
        "to visit the farm",
        "could she visit the farm",
        "if she could visit"
       ]
      },
      {
       "q": "In paragraph D, what can money often not buy? ___",
       "answer": [
        "word of mouth"
       ]
      },
      {
       "q": "In paragraph B, how many managers ordered tea in the first month? ___",
       "answer": [
        "forty",
        "40"
       ]
      }
     ],
     "note": "Write no more than five words.",
     "eg": "In paragraph A, where were the office managers? → <b>In Berlin and Amsterdam.</b>"
    },
    "u9a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "a person who writes for newspapers (B) → ___",
       "answer": [
        "journalist"
       ]
      },
      {
       "q": "written by hand (A) → ___",
       "answer": [
        "handwritten"
       ]
      },
      {
       "q": "was better than (B) → ___",
       "answer": [
        "exceeded"
       ]
      }
     ],
     "eg": "very small (A) → <b>tiny</b>"
    },
    "u9a12": {
     "title": "12 · Reporting results",
     "type": "gap",
     "items": [
      {
       "q": "LEO: Some told us it was a bit expensive, and one customer said she couldn't find the bars … → ___",
       "answer": [
        "6"
       ]
      },
      {
       "q": "MARINA: So, Leo, how did the influencer test go? → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "LEO: Sales went up by 65%. Almost two thirds of customers said they had seen the bars … → ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "MARINA: Any negative comments? → ___",
       "answer": [
        "5"
       ]
      },
      {
       "q": "LEO: Better than we expected. Three videos were posted in four weeks. … → ___",
       "answer": [
        "2"
       ]
      }
     ],
     "note": "Number the lines of the conversation in the correct order (1 = first, 6 = last). Then listen and check.",
     "audio": "9.2",
     "eg": "MARINA: And sales? → <b>3</b>"
    },
    "u9L13": {
     "title": "13 · Numbers and percentages",
     "type": "gap",
     "items": [
      {
       "q": "1. ___",
       "answer": [
        "9.4%",
        "9.4 %",
        "9.4 percent",
        "9.4 per cent",
        "nine point four percent",
        "nine point four per cent"
       ]
      },
      {
       "q": "2. ___",
       "answer": [
        "65%",
        "65 %",
        "65 percent",
        "65 per cent",
        "sixty-five percent",
        "sixty-five per cent"
       ]
      },
      {
       "q": "3. ___",
       "answer": [
        "12,500",
        "12500",
        "12 500",
        "12.500",
        "twelve thousand five hundred"
       ]
      },
      {
       "q": "4. ___",
       "answer": [
        "2/3",
        "two thirds",
        "two-thirds"
       ]
      },
      {
       "q": "5. ___",
       "answer": [
        "5:1",
        "5 to 1",
        "five to one"
       ]
      }
     ],
     "note": "Listen and write the numbers you hear.",
     "audio": "9.3",
     "eg": "<b>1.8 million</b>"
    },
    "u9a16": {
     "title": "21 · Ji-woo's draft",
     "type": "quiz",
     "items": [
      {
       "q": "\"We gave out 5,000 bars at three stations.\"",
       "options": [
        "5,000 bars were given out at three stations.",
        "5,000 bars gave out at three stations.",
        "We were giving loads of bars at three stations."
       ],
       "answer": 0
      },
      {
       "q": "\"Loads more people bought them – sales up 20%!\"",
       "options": [
        "Sales were up loads, about 20%.",
        "Sales rose by 20%.",
        "People bought a lot more bars!"
       ],
       "answer": 1
      },
      {
       "q": "\"People said: 'The bar is too small.'\"",
       "options": [
        "Customers said me the bar is too small.",
        "People told the bar was too small.",
        "Customers told us that the bar was too small."
       ],
       "answer": 2
      },
      {
       "q": "\"Let's do it again at more stations!\"",
       "options": [
        "We recommend repeating the event at more stations.",
        "Let's repeat it at more stations.",
        "We recommend to repeat the event."
       ],
       "answer": 0
      }
     ],
     "note": "Choose the sentence in the style of the report on page 103. In the book, you write it yourself.",
     "eg": "\"We wanted office workers to know our bars.\" → <b>The aim of the event was to build brand awareness among office workers.</b>"
    },
    "u9a20": {
     "title": "17 · Ji-woo's notes",
     "type": "gap",
     "items": [
      {
       "q": "Views in two days: ___ million",
       "answer": [
        "3",
        "three"
       ]
      },
      {
       "q": "Sold out in ___ stores",
       "answer": [
        "11",
        "eleven"
       ]
      },
      {
       "q": "Ms Han, director of new ___",
       "answer": [
        "products"
       ]
      },
      {
       "q": "___ convenience stores",
       "answer": [
        "4,000",
        "4000",
        "four thousand",
        "4.000"
       ]
      },
      {
       "q": "Meeting on ___ – ten minutes",
       "answer": [
        "wednesday"
       ]
      }
     ],
     "note": "Listen to the episode and complete the notes.",
     "audio": "9.4",
     "eg": "Minji is eating a yuzu bar on the <b>subway</b>."
    },
    "u9a21": {
     "title": "18 · Tick the true sentences",
     "type": "quiz",
     "items": [
      {
       "q": "The video was posted on Monday.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Customers say the bars taste like home.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Leo says Korean customers helped with the flavours.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han asked for a long presentation.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Leo already knows Ms Han.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      }
     ],
     "note": "Is it true? Then do activity 19.",
     "audio": "9.4b",
     "eg": "Ms Han's daughter showed her the video. → <b>Yes</b>"
    },
    "u9a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "Hundreds of people said they ___ to buy the bars.",
       "answer": [
        "wanted"
       ]
      },
      {
       "q": "She said the bars ___ sold out in eleven stores.",
       "answer": [
        "had"
       ]
      },
      {
       "q": "My team ___ me it was your product.",
       "answer": [
        "told"
       ]
      },
      {
       "q": "The flavours were ___ here in Seoul.",
       "answer": [
        "created",
        "developed",
        "made",
        "designed"
       ]
      },
      {
       "q": "She said she wanted to ___ our story.",
       "answer": [
        "hear"
       ]
      }
     ],
     "eg": "It ___ posted on Friday night. → <b>was</b>"
    },
    "u9can": {
     "title": "In a nutshell · Unit 9",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can describe a marketing campaign and its aims."
      },
      {
       "q": "I can talk about results with numbers and percentages."
      },
      {
       "q": "I can use the past passive to describe what was done."
      },
      {
       "q": "I can report what customers and colleagues said."
      },
      {
       "q": "I can tell a story to make a sales pitch."
      },
      {
       "q": "I can write a short campaign report."
      }
     ]
    },
    "r3a2": {
     "title": "Review 3 · 2 · Jun's review",
     "type": "quiz",
     "items": [
      {
       "q": "How is it different from most bars?",
       "options": [
        "It is cheaper.",
        "It is bigger.",
        "It is much less sweet."
       ],
       "answer": 2
      },
      {
       "q": "What was the problem with the first box?",
       "options": [
        "It was late.",
        "It was damaged.",
        "It was the wrong flavour."
       ],
       "answer": 1
      },
      {
       "q": "Why isn't the review five stars?",
       "options": [
        "The pack is hard to open.",
        "The agent was rude.",
        "The price is high."
       ],
       "answer": 0
      }
     ],
     "note": "Read the review on page 107.",
     "eg": "Where did Jun first try the bar? → <b>At the office, from a colleague.</b>"
    },
    "r3a4": {
     "title": "Review 3 · 4 · A customer call",
     "type": "gap",
     "items": [
      {
       "q": "Best before: the twelfth of ___",
       "answer": [
        "june"
       ]
      },
      {
       "q": "Solution: two new ___, free of charge",
       "answer": [
        "boxes"
       ]
      },
      {
       "q": "Flavour chosen: ___",
       "answer": [
        "yuzu"
       ]
      },
      {
       "q": "Store: near ___ Station",
       "answer": [
        "gangnam"
       ]
      }
     ],
     "note": "Listen to the call and complete the notes.",
     "audio": "R3",
     "eg": "Problem: <b>two bars were broken</b>"
    },
    "r3a5": {
     "title": "Review 3 · 5 · Language check",
     "type": "gap",
     "items": [
      {
       "q": "Would you mind ___ (send) me the photos?",
       "answer": [
        "sending"
       ]
      },
      {
       "q": "It's ___ far the best product on the market.",
       "answer": [
        "by"
       ]
      },
      {
       "q": "It isn't as cheap ___ the basic model.",
       "answer": [
        "as"
       ]
      },
      {
       "q": "The campaign was ___ (l…) in May.",
       "answer": [
        "launched"
       ]
      },
      {
       "q": "She ___ me that she loved the new flavour.",
       "answer": [
        "told"
       ]
      }
     ],
     "note": "Complete the sentences with one word.",
     "eg": "I'm afraid there <b>seems</b> to be a problem with your order."
    }
   },
   "card": "pages/card-u9.jpg?v=bfe8686a",
   "card2": "pages/hd/card-u9.webp?v=4fd19d47"
  },
  {
   "short": "Unit 10",
   "title": "Negotiating",
   "goals": "preparing a negotiation · making proposals · bargaining and conceding · dealing with conflict · closing a deal",
   "icon": "hands",
   "pages": [
    {
     "img": "pages/p110.jpg?v=8057ca05",
     "label": "p. 110 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66,
       "ex": "u10a1b"
      }
     ],
     "hd": "ccbcba96",
     "vec": "f0d5198d"
    },
    {
     "img": "pages/p111.jpg?v=2ccc2e52",
     "label": "p. 111 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 62.8,
       "audio": "10.1",
       "lex": "u10L2a"
      }
     ],
     "hd": "83172a9e",
     "vec": "fa1d5f3c"
    },
    {
     "img": "pages/p112.jpg?v=dc5fdffb",
     "label": "p. 112 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 25.5,
       "ex": "u10a3"
      },
      {
       "x": 96.4,
       "y": 53.7,
       "ex": "u10a4"
      }
     ],
     "hd": "413cfafa",
     "vec": "5b53a657"
    },
    {
     "img": "pages/p113.jpg?v=209e55b8",
     "label": "p. 113 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u10a6"
      },
      {
       "x": 3.6,
       "y": 59.6,
       "ex": "u10a7"
      }
     ],
     "hd": "df824a6a",
     "vec": "3fd6a1ec"
    },
    {
     "img": "pages/p114.jpg?v=51e4949a",
     "label": "p. 114 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 65.5,
       "ex": "u10a9"
      },
      {
       "x": 96.4,
       "y": 22.9,
       "ex": "u10a10"
      },
      {
       "x": 96.4,
       "y": 71.7,
       "ex": "u10a11"
      }
     ],
     "hd": "dd81f0dc",
     "vec": "99134f32"
    },
    {
     "img": "pages/p115.jpg?v=7c646c23",
     "label": "p. 115 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 39.8,
       "audio": "10.2"
      },
      {
       "x": 3.6,
       "y": 44.4,
       "ex": "u10a12"
      },
      {
       "x": 96.4,
       "y": 39.8,
       "audio": "10.3",
       "lex": "u10L13"
      },
      {
       "x": 96.4,
       "y": 68.8,
       "audio": "10.3b"
      }
     ],
     "hd": "66b0eb3a",
     "vec": "68ecbe46"
    },
    {
     "img": "pages/p116.jpg?v=5e08c8d8",
     "label": "p. 116 · Connected · Ep. 10",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.9,
       "audio": "10.4"
      },
      {
       "x": 3.6,
       "y": 45.5,
       "ex": "u10a20"
      },
      {
       "x": 3.6,
       "y": 70,
       "audio": "10.4b"
      },
      {
       "x": 3.6,
       "y": 74.6,
       "ex": "u10a21"
      },
      {
       "x": 96.4,
       "y": 33.9,
       "ex": "u10a22"
      }
     ],
     "hd": "95653cbf",
     "vec": "0e96dfa0"
    },
    {
     "img": "pages/p117.jpg?v=21117a55",
     "label": "p. 117 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 58.7,
       "ex": "u10a16"
      },
      {
       "x": 3.6,
       "y": 72.3,
       "ex": "u10a17"
      }
     ],
     "hd": "b87686ff",
     "vec": "4ddaef29"
    },
    {
     "img": "pages/p118.jpg?v=3245847a",
     "label": "p. 118 · Real-world task",
     "hd": "63f7dc14",
     "vec": "be9e167b",
     "hotspots": []
    },
    {
     "img": "pages/p119.jpg?v=1bc60ba9",
     "label": "p. 119 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 69,
       "ex": "u10can"
      }
     ],
     "hd": "8145e9a5",
     "vec": "ed8fbfbb"
    }
   ],
   "tracks": [
    {
     "id": "10.1",
     "title": "Preparing the negotiation",
     "src": "",
     "script": "RAFAEL: OK, Leo. GoMart. What's our bottom line?\nLEO: Our cost is about 1,250 won per bar, including shipping. So I'd say 1,300 is the minimum.\nRAFAEL: Agreed. What do they want?\nLEO: Ms Han wants a low price, of course. And she'll probably ask for exclusivity in convenience stores.\nRAFAEL: And our alternative? If there's no deal?\nLEO: We stay with Hanbit. It's not bad – sales are growing every month.\nRAFAEL: Good. So we don't need this deal. That makes us stronger. What can we offer if they push on price?\nLEO: Faster delivery, a marketing budget for the launch, maybe longer payment terms.\nRAFAEL: Fine. But remember: never give without getting something back."
    },
    {
     "id": "10.2",
     "title": "Making proposals",
     "src": "",
     "script": "MS HAN: We've looked at your proposal. 1,500 won is too high. We'd like 1,200.\nLEO: I understand. But if we sold at 1,200, we'd lose money on every bar.\nMS HAN: Then what can you do?\nRAFAEL: What if we looked at the volume? If you ordered 30,000 bars a month, we could go down to 1,400.\nMS HAN: 30,000 is a lot for a new brand. What about 20,000 at 1,350?\nLEO: 1,350 might be possible, as long as you agree to a twelve-month contract.\nMS HAN: Twelve months … only if you give us exclusivity in convenience stores.\nRAFAEL: Exclusivity is a big step. We'd need to discuss it with our CEO."
    },
    {
     "id": "10.3",
     "title": "Tentative intonation",
     "src": "",
     "script": "You hear each sentence twice (a and b). One version is flat and direct; the other is soft and tentative, with a rising-falling voice.\nEX a (flat) We were hoping for something a little lower. b (tentative) We were hoping for something a little lower.\n1 a (tentative) That might be a bit difficult for us. b (flat) That might be a bit difficult for us.\n2 a (tentative) Would you consider a longer contract? b (flat) Would you consider a longer contract?\n3 a (flat) I'm not sure we could agree to that. b (tentative) I'm not sure we could agree to that.\n4 a (flat) Perhaps we could meet in the middle? b (tentative) Perhaps we could meet in the middle?"
    },
    {
     "id": "10.3b",
     "title": "Tentative intonation",
     "src": "",
     "script": "You hear each sentence twice (a and b). One version is flat and direct; the other is soft and tentative, with a rising-falling voice.\nEX a (flat) We were hoping for something a little lower. b (tentative) We were hoping for something a little lower.\n1 a (tentative) That might be a bit difficult for us. b (flat) That might be a bit difficult for us.\n2 a (tentative) Would you consider a longer contract? b (flat) Would you consider a longer contract?\n3 a (flat) I'm not sure we could agree to that. b (tentative) I'm not sure we could agree to that.\n4 a (flat) Perhaps we could meet in the middle? b (tentative) Perhaps we could meet in the middle?"
    },
    {
     "id": "10.4",
     "title": "Connected · Ep. 10: Final offer",
     "src": "",
     "script": "MS HAN: Good morning. Let's finish this today. Exclusivity: yes or no?\nLEO: We talked to Marina. We can offer exclusivity in convenience stores for twelve months – if you give our bars a place by the till in every store.\nMS HAN: By the till? That space is very expensive.\nRAFAEL: We know. But if the bars were by the till, sales would be much higher. That's good for you too.\nMS HAN: Hm. In five hundred stores, yes. Not four thousand.\nLEO: Two thousand.\nMS HAN: One thousand. And the price is 1,300.\nRAFAEL: I'm sorry, Ms Han. 1,300 is too low with exclusivity. 1,350 is our final offer.\nMS HAN: Then I don't think we have a deal.\nLEO: That's a pity. Can I ask what's really important for you here? Is it the price, or the risk?\nMS HAN: … The risk. If a new brand doesn't sell, my stores lose money.\nLEO: OK. So what if we shared the risk? If the bars don't sell in the first three months, we'll take back the unsold stock. At no cost to you.\nMS HAN: You would take back the stock?\nLEO: We would. We believe in this product.\nMS HAN: … 1,350, one thousand stores by the till, exclusivity for twelve months, and you take back unsold stock for three months.\nRAFAEL: Agreed.\nMS HAN: Then I think we have a deal, Mr Martins.\nLEO: Thank you, Ms Han. I'll send you a summary today.\nRAFAEL: \"Shared the risk\"? Leo, I was ready to walk away.\nLEO: I know. That's why I asked her a question first. Without that question, we'd be on the plane home now."
    },
    {
     "id": "10.4b",
     "title": "Connected · Ep. 10: Final offer",
     "src": "",
     "script": "MS HAN: Good morning. Let's finish this today. Exclusivity: yes or no?\nLEO: We talked to Marina. We can offer exclusivity in convenience stores for twelve months – if you give our bars a place by the till in every store.\nMS HAN: By the till? That space is very expensive.\nRAFAEL: We know. But if the bars were by the till, sales would be much higher. That's good for you too.\nMS HAN: Hm. In five hundred stores, yes. Not four thousand.\nLEO: Two thousand.\nMS HAN: One thousand. And the price is 1,300.\nRAFAEL: I'm sorry, Ms Han. 1,300 is too low with exclusivity. 1,350 is our final offer.\nMS HAN: Then I don't think we have a deal.\nLEO: That's a pity. Can I ask what's really important for you here? Is it the price, or the risk?\nMS HAN: … The risk. If a new brand doesn't sell, my stores lose money.\nLEO: OK. So what if we shared the risk? If the bars don't sell in the first three months, we'll take back the unsold stock. At no cost to you.\nMS HAN: You would take back the stock?\nLEO: We would. We believe in this product.\nMS HAN: … 1,350, one thousand stores by the till, exclusivity for twelve months, and you take back unsold stock for three months.\nRAFAEL: Agreed.\nMS HAN: Then I think we have a deal, Mr Martins.\nLEO: Thank you, Ms Han. I'll send you a summary today.\nRAFAEL: \"Shared the risk\"? Leo, I was ready to walk away.\nLEO: I know. That's why I asked her a question first. Without that question, we'd be on the plane home now."
    }
   ],
   "exercises": {
    "u10a1b": {
     "title": "1b · The negotiation plan",
     "type": "gap",
     "items": [
      {
       "q": "1. How much does one bar cost Verdeo? About ___ won.",
       "answer": [
        "1,250",
        "1250",
        "1.250"
       ]
      },
      {
       "q": "2. Who is Verdeo negotiating with? ___",
       "answer": [
        "GoMart",
        "Go Mart"
       ]
      }
     ],
     "note": "Use the plan on page 110. Questions 3–4 are your ideas: check them in activity 2a.",
     "eg": "What is Verdeo's first offer? → <b>1,500 won per bar.</b>"
    },
    "u10L2a": {
     "title": "2a · Preparing the negotiation",
     "type": "gap",
     "note": "Listen to Leo and Rafael preparing the negotiation and complete the notes.",
     "audio": "10.1",
     "eg": "Bottom line → <b>1,300 won per bar</b>",
     "items": [
      {
       "q": "GoMart will want → ___",
       "answer": [
        "a low price and exclusivity in convenience stores",
        "a low price and exclusivity",
        "low price and exclusivity",
        "a low price exclusivity in convenience stores",
        "low price and exclusivity in convenience stores",
        "a lower price and exclusivity",
        "exclusivity and a low price",
        "a low price",
        "exclusivity",
        "exclusivity in convenience stores",
        "a low price and exclusivity in the convenience stores"
       ]
      },
      {
       "q": "Our alternative → ___",
       "answer": [
        "stay with hanbit",
        "we stay with hanbit",
        "to stay with hanbit",
        "hanbit",
        "staying with hanbit",
        "stay with hanbit foods"
       ]
      },
      {
       "q": "We can offer → ___",
       "answer": [
        "faster delivery a marketing budget longer payment terms",
        "faster delivery a marketing budget and longer payment terms",
        "faster delivery marketing budget longer payment terms",
        "faster delivery a marketing budget for the launch longer payment terms",
        "faster delivery a marketing budget for the launch maybe longer payment terms",
        "faster delivery and a marketing budget",
        "faster delivery",
        "a marketing budget",
        "longer payment terms",
        "faster delivery marketing budget and longer payment terms"
       ]
      }
     ]
    },
    "u10a3": {
     "title": "3 · Negotiation expressions",
     "type": "gap",
     "items": [
      {
       "q": "1. split → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "2. meet → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "3. break → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "4. seal → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "5. offer → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "6. set → ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "7. lose → ___",
       "answer": [
        "b"
       ]
      }
     ],
     "note": "Match the verbs with the words. a the deal · b money · c in the middle · d an agreement · e a date · f the difference · g a discount · h the deadlock",
     "eg": "reach → <b>d</b> (an agreement)"
    },
    "u10a4": {
     "title": "4 · Rafael's notes",
     "type": "gap",
     "items": [
      {
       "q": "They want ___ in convenience stores.",
       "answer": [
        "exclusivity"
       ]
      },
      {
       "q": "We can't go below our bottom ___.",
       "answer": [
        "line"
       ]
      },
      {
       "q": "We made one ___: longer payment terms.",
       "answer": [
        "concession"
       ]
      },
      {
       "q": "Talks reached a ___ over price – nobody would move.",
       "answer": [
        "deadlock"
       ]
      },
      {
       "q": "Tomorrow: find a ___-win deal!",
       "answer": [
        "win"
       ]
      }
     ],
     "eg": "Their first offer was too low, so we made a ___-offer. → <b>counter</b>"
    },
    "u10a6": {
     "title": "6 · First or second conditional?",
     "type": "quiz",
     "items": [
      {
       "q": "In \"If we sold at 1,200\", the situation is …",
       "options": [
        "real",
        "imaginary"
       ],
       "answer": 1
      },
      {
       "q": "In the second conditional, if is followed by the …",
       "options": [
        "Past Simple",
        "Present Simple"
       ],
       "answer": 0
      },
      {
       "q": "In the other part of the sentence, we use …",
       "options": [
        "will",
        "would or could"
       ],
       "answer": 1
      },
      {
       "q": "Negotiators often use the second conditional because it sounds …",
       "options": [
        "more direct",
        "softer"
       ],
       "answer": 1
      },
      {
       "q": "\"Unless\" means …",
       "options": [
        "if not",
        "if"
       ],
       "answer": 0
      }
     ],
     "note": "Look at the table on page 113.",
     "eg": "In the first sentence, the situation is … → <b>real and possible</b>"
    },
    "u10a7": {
     "title": "7 · Join the sentences",
     "type": "quiz",
     "items": [
      {
       "q": "1. You must lower the price. If not, we won't sign the contract. (unless)",
       "options": [
        "We won't sign the contract unless you don't lower the price.",
        "We won't sign the contract unless you lower the price."
       ],
       "answer": 1
      },
      {
       "q": "2. Our factory isn't bigger. That's why we can't produce 50,000 bars a month. (if)",
       "options": [
        "If our factory were bigger, we could produce 50,000 bars a month.",
        "If our factory would be bigger, we could produce 50,000 bars a month.",
        "If our factory is bigger, we could produce 50,000 bars a month."
       ],
       "answer": 0
      },
      {
       "q": "3. You pay within 45 days. Then we can offer a 3% discount. (as long as)",
       "options": [
        "We can offer a 3% discount as long as you will pay within 45 days.",
        "We can offer a 3% discount as long as you pay within 45 days."
       ],
       "answer": 1
      },
      {
       "q": "4. We don't have more time. So we won't test the product in every store. (if)",
       "options": [
        "If we had more time, we would test the product in every store.",
        "If we would have more time, we tested the product in every store.",
        "If we have more time, we would test the product in every store."
       ],
       "answer": 0
      }
     ],
     "note": "Choose the correct sentence. Then write the sentences in activity 7 of the book (page 113).",
     "eg": "You sign today. We'll include free delivery. (provided that) → <b>We'll include free delivery provided that you sign today.</b>"
    },
    "u10a9": {
     "title": "9 · Four rules of win-win negotiation",
     "type": "gap",
     "items": [
      {
       "q": "1. A position is … → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "2. An interest is … → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "3. If you understand their interest, … → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. If you give something for nothing, … → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "5. A good relationship with the other side … → ___",
       "answer": [
        "b"
       ]
      }
     ],
     "note": "Match the beginnings with the endings. a you can often find a solution for both sides · b is often worth more than one extra per cent · c the other side will simply ask for more · d what people say they want · e you won't accept a bad offer out of fear · f the reason why they want something",
     "eg": "A strong BATNA means … → <b>e</b>"
    },
    "u10a10": {
     "title": "10 · Choose the correct answer",
     "type": "quiz",
     "items": [
      {
       "q": "In paragraph 2, which of these is not an example the writer gives?",
       "options": [
        "a smaller pack",
        "a longer contract",
        "a lower price"
       ],
       "answer": 2
      },
      {
       "q": "In paragraph 3, which is the better way to make a concession?",
       "options": [
        "\"If you increased the volume, we could lower the price.\"",
        "\"OK, we'll lower the price.\"",
        "\"We'll lower the price, and you can order less.\""
       ],
       "answer": 0
      },
      {
       "q": "In paragraph 4, why is a good relationship important?",
       "options": [
        "It makes the negotiation faster.",
        "They will give you a better price.",
        "You will probably work with them for years."
       ],
       "answer": 2
      },
      {
       "q": "In paragraph 2, \"We need a lower price\" is …",
       "options": [
        "a position",
        "an interest",
        "a BATNA"
       ],
       "answer": 0
      }
     ],
     "eg": "In paragraph 1, your BATNA is … → <b>what you will do if there is no deal</b>"
    },
    "u10a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "the profits made on each product (2) → ___",
       "answer": [
        "margins",
        "margin"
       ]
      },
      {
       "q": "full of new, clever ideas (2) → ___",
       "answer": [
        "creative"
       ]
      },
      {
       "q": "with strong feelings (4) → ___",
       "answer": [
        "emotional"
       ]
      }
     ],
     "eg": "the feeling of being sure about yourself (1) → <b>confidence</b>"
    },
    "u10a12": {
     "title": "12 · Making proposals",
     "type": "quiz",
     "items": [
      {
       "q": "RAFAEL: ___ we looked at the volume?",
       "options": [
        "What about",
        "What if"
       ],
       "answer": 1
      },
      {
       "q": "RAFAEL: If you ordered 30,000 bars a month, we ___ go down to 1,400.",
       "options": [
        "will",
        "could"
       ],
       "answer": 1
      },
      {
       "q": "MS HAN: 30,000 is a lot for a new brand. ___ 20,000 at 1,350?",
       "options": [
        "What about",
        "What if"
       ],
       "answer": 0
      },
      {
       "q": "LEO: 1,350 might be possible, ___ you agree to a twelve-month contract.",
       "options": [
        "unless",
        "as long as"
       ],
       "answer": 1
      },
      {
       "q": "MS HAN: Twelve months … only ___ you give us exclusivity in convenience stores.",
       "options": [
        "if",
        "unless"
       ],
       "answer": 0
      },
      {
       "q": "RAFAEL: Exclusivity is a big step. We'd need to ___ it with our CEO.",
       "options": [
        "discuss",
        "discuss about"
       ],
       "answer": 0
      }
     ],
     "note": "Choose the correct expression in each line. Then listen and check.",
     "audio": "10.2",
     "eg": "LEO: But if we ___ at 1,200, we'd lose money on every bar. → <b>sold</b>"
    },
    "u10L13": {
     "title": "13 · Tentative intonation",
     "type": "quiz",
     "items": [
      {
       "q": "1. That might be a bit difficult for us.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "2. Would you consider a longer contract?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "3. I'm not sure we could agree to that.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "4. Perhaps we could meet in the middle?",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      }
     ],
     "note": "Listen. You hear each sentence twice (a and b). Which version sounds polite and tentative?",
     "audio": "10.3",
     "eg": "We were hoping for something a little lower. → <b>b</b>"
    },
    "u10a16": {
     "title": "21 · A deal summary email",
     "type": "gap",
     "items": [
      {
       "q": "teal → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "amber → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "brown → ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "grey → ___",
       "answer": [
        "b"
       ]
      }
     ],
     "note": "a conditions · b request for confirmation · c thanks · d what we agreed · e next steps",
     "eg": "blue → <b>c</b> (thanks)"
    },
    "u10a17": {
     "title": "22 · Informal → formal",
     "type": "quiz",
     "items": [
      {
       "q": "Is that all OK with you?",
       "options": [
        "Could you please confirm that this summary is correct?",
        "I am writing to confirm what we agreed.",
        "Thank you for a very productive meeting today."
       ],
       "answer": 0
      },
      {
       "q": "We'll get the paperwork to you by Friday.",
       "options": [
        "If bars remain unsold after 90 days, Verdeo will take back the stock at the original price.",
        "Our lawyers will send you the contract by Friday 6 March.",
        "Could you please confirm that this summary is correct?"
       ],
       "answer": 1
      },
      {
       "q": "Just a quick note about what we said.",
       "options": [
        "Our lawyers will send you the contract by Friday 6 March.",
        "Thank you for a very productive meeting today.",
        "I am writing to confirm what we agreed."
       ],
       "answer": 2
      },
      {
       "q": "If the bars don't sell, we'll take them back.",
       "options": [
        "If bars remain unsold after 90 days, Verdeo will take back the stock at the original price.",
        "I am writing to confirm what we agreed.",
        "Our lawyers will send you the contract by Friday 6 March."
       ],
       "answer": 0
      }
     ],
     "note": "Which phrase in the email on page 117 means the same?",
     "eg": "Thanks for a great meeting today. → <b>Thank you for a very productive meeting today.</b>"
    },
    "u10a20": {
     "title": "17 · Correct the summary",
     "type": "gap",
     "items": [
      {
       "q": "Leo and Rafael have talked to \"their lawyers\". → ___",
       "answer": [
        "Marina",
        "their CEO",
        "the CEO",
        "Marina, their CEO",
        "Marina, the CEO"
       ]
      },
      {
       "q": "Ms Han explains that \"the price\" is her real worry. → ___",
       "answer": [
        "the risk",
        "risk"
       ]
      },
      {
       "q": "… any bars that don't sell in \"the first year\" → ___",
       "answer": [
        "the first three months",
        "first three months",
        "three months",
        "the first 3 months",
        "first 3 months",
        "3 months"
       ]
      },
      {
       "q": "… \"for a small fee\" → ___",
       "answer": [
        "at no cost",
        "no cost",
        "for free",
        "free",
        "at no cost to GoMart",
        "for nothing"
       ]
      },
      {
       "q": "Leo promises to send her a summary \"next week\". → ___",
       "answer": [
        "today",
        "the same day",
        "that day"
       ]
      }
     ],
     "note": "Listen to the episode and correct the mistakes in the summary on page 116.",
     "audio": "10.4",
     "eg": "exclusivity for \"six\" months → <b>twelve</b>"
    },
    "u10a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "In the end, the price is 1,300 won.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "They agree on 1,000 stores.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Rafael was ready to walk away.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han first offers 2,000 stores.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ],
     "note": "Then do activity 19.",
     "audio": "10.4b",
     "eg": "The space by the till is cheap. → <b>False</b>"
    },
    "u10a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "1,350 is our ___ offer.",
       "answer": [
        "final"
       ]
      },
      {
       "q": "Can I ask what's really ___ for you here?",
       "answer": [
        "important"
       ]
      },
      {
       "q": "So what ___ we shared the risk?",
       "answer": [
        "if"
       ]
      },
      {
       "q": "If the bars don't sell, we'll take ___ the unsold stock.",
       "answer": [
        "back"
       ]
      },
      {
       "q": "Without that question, we'd ___ on the plane home now.",
       "answer": [
        "be"
       ]
      }
     ],
     "eg": "If the bars were by the till, sales ___ be much higher. → <b>would</b>"
    },
    "u10can": {
     "title": "In a nutshell · Unit 10",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can prepare a negotiation: my bottom line, interests and alternative."
      },
      {
       "q": "I can make proposals and counter-offers."
      },
      {
       "q": "I can use first and second conditionals to bargain."
      },
      {
       "q": "I can make concessions and get something back."
      },
      {
       "q": "I can deal with deadlock politely, with tentative language."
      },
      {
       "q": "I can close a deal and summarise it in writing."
      }
     ]
    }
   },
   "card": "pages/card-u10.jpg?v=b28015a7",
   "card2": "pages/hd/card-u10.webp?v=ceefb645"
  },
  {
   "short": "Unit 11",
   "title": "Presentations",
   "goals": "structuring a presentation · signposting · describing trends and graphs · handling questions · presenting online",
   "icon": "chart",
   "pages": [
    {
     "img": "pages/p120.jpg?v=80b518dc",
     "label": "p. 120 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.4,
       "ex": "u11a1b"
      }
     ],
     "hd": "f2ca081f",
     "vec": "8e036a42"
    },
    {
     "img": "pages/p121.jpg?v=b282678f",
     "label": "p. 121 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 62.8,
       "audio": "11.1",
       "lex": "u11L2a"
      }
     ],
     "hd": "5b8828c2",
     "vec": "83567315"
    },
    {
     "img": "pages/p122.jpg?v=7244e463",
     "label": "p. 122 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 28.2,
       "ex": "u11a3"
      },
      {
       "x": 96.4,
       "y": 61.8,
       "ex": "u11a4"
      }
     ],
     "hd": "d330603e",
     "vec": "4b15c39a"
    },
    {
     "img": "pages/p123.jpg?v=9682dfc3",
     "label": "p. 123 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u11a6"
      },
      {
       "x": 3.6,
       "y": 57.7,
       "ex": "u11a7"
      }
     ],
     "hd": "1e5f968e",
     "vec": "ae8c7c6b"
    },
    {
     "img": "pages/p124.jpg?v=e39471a7",
     "label": "p. 124 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.7,
       "ex": "u11a9"
      },
      {
       "x": 96.4,
       "y": 29,
       "ex": "u11a10"
      },
      {
       "x": 96.4,
       "y": 62.7,
       "ex": "u11a11"
      }
     ],
     "hd": "eb270926",
     "vec": "fe54ac3d"
    },
    {
     "img": "pages/p125.jpg?v=f94e9467",
     "label": "p. 125 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 41.4,
       "audio": "11.2"
      },
      {
       "x": 3.6,
       "y": 46,
       "ex": "u11a12"
      },
      {
       "x": 96.4,
       "y": 41.4,
       "audio": "11.3",
       "lex": "u11L13"
      },
      {
       "x": 96.4,
       "y": 64.6,
       "audio": "11.3b"
      }
     ],
     "hd": "4b3ca1a7",
     "vec": "41f7fc16"
    },
    {
     "img": "pages/p126.jpg?v=72486b12",
     "label": "p. 126 · Connected · Ep. 11",
     "hotspots": [
      {
       "x": 3.6,
       "y": 41.1,
       "audio": "11.4"
      },
      {
       "x": 3.6,
       "y": 45.7,
       "ex": "u11a20"
      },
      {
       "x": 3.6,
       "y": 65.5,
       "audio": "11.4b"
      },
      {
       "x": 3.6,
       "y": 70.1,
       "ex": "u11a21"
      },
      {
       "x": 96.4,
       "y": 35.2,
       "ex": "u11a22"
      }
     ],
     "hd": "f63e297b",
     "vec": "74a586bf"
    },
    {
     "img": "pages/p127.jpg?v=f78354e5",
     "label": "p. 127 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.1,
       "ex": "u11a16"
      },
      {
       "x": 3.6,
       "y": 72.4,
       "ex": "u11a17"
      }
     ],
     "hd": "4821b498",
     "vec": "d3760acd"
    },
    {
     "img": "pages/p128.jpg?v=b1ae8b1e",
     "label": "p. 128 · Real-world task",
     "hd": "dec609bb",
     "vec": "7092ee44",
     "hotspots": []
    },
    {
     "img": "pages/p129.jpg?v=5b60e209",
     "label": "p. 129 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 69,
       "ex": "u11can"
      }
     ],
     "hd": "c354f75c",
     "vec": "42c52dc2"
    }
   ],
   "tracks": [
    {
     "id": "11.1",
     "title": "Describing graphs",
     "src": "",
     "script": "SPEAKER 1: As you can see, the number of users rose steadily from January to June and peaked in July at 120,000.\nSPEAKER 2: Costs fluctuated during the first half of the year, but then they fell sharply in the third quarter.\nSPEAKER 3: Our market share stood at 2% last year. It has increased slightly to 2.5% this year and has now levelled off.\nSPEAKER 4: There was a dramatic increase in online orders in November, from 5,000 to almost 20,000."
    },
    {
     "id": "11.2",
     "title": "Signposting",
     "src": "",
     "script": "LEO: Good morning, everyone, and thanks for joining. Today I'd like to talk about our first six months in Korea. I've divided my presentation into three parts. First, I'll show you the sales figures. Then I'll talk about our partners, Hanbit and GoMart. Finally, I'll look at the plan for next year. Please feel free to ask questions at the end.\nLEO: So, let's start with sales. … That brings me to the end of the first part. Let's move on to our partners. … To sum up, then: strong sales, two good partners and a clear plan. Thank you. I'm happy to take any questions."
    },
    {
     "id": "11.3",
     "title": "Pausing and emphasis",
     "src": "",
     "script": "In our first six months | sales rose steadily | and in May | they reached | ninety-two THOUSAND bars. | That's a rise | of more than | a THOUSAND per cent.\nPause at each mark. Stress the key word in each chunk."
    },
    {
     "id": "11.3b",
     "title": "Pausing and emphasis",
     "src": "",
     "script": "In our first six months | sales rose steadily | and in May | they reached | ninety-two THOUSAND bars. | That's a rise | of more than | a THOUSAND per cent.\nPause at each mark. Stress the key word in each chunk."
    },
    {
     "id": "11.4",
     "title": "Connected · Ep. 11: The launch pitch",
     "src": "",
     "script": "MARINA: Everyone, Seoul is on the line. Leo, whenever you're ready.\nLEO: Thank you, Marina. Good evening from Seoul – and good morning, São Paulo. Let me share my screen. Can everyone see the first slide?\nRAFAEL: Yes, we can see it.\nLEO: Great. I'd like to tell you three things today: where we are, why it worked, and what's next. First, where we are. As you can see, sales started slowly in December, with only 8,000 bars. Then, after the influencer campaign, they rose dramatically. In May, with GoMart, they peaked at 92,000. That's a rise of more than a thousand per cent in six months.\nMARINA: Impressive. And costs?\nLEO: I'm coming to that. Costs have risen too, but much more slowly. Our shipping costs have actually fallen slightly since we started tracking every container online.\nRAFAEL: Leo, can I ask the hard question?\nLEO: Of course, Rafael.\nRAFAEL: In May you had the GoMart launch and a big campaign. What happens in the summer, when there's no campaign? Won't sales fall?\nLEO: That's a good question. And you're right – we expect sales to fall slightly in July and August. Our forecast is around 70,000 a month. But look at this: 40% of our buyers are repeat customers, and that number has risen steadily every month. So the base is real.\nRAFAEL: Hm. 70,000 at a lower marketing cost … that's still profitable.\nLEO: Which brings me to my third point: what's next. Japan has the same trends as Korea, and three distributors have already contacted us. So I'd like to propose one thing: an Asia office here in Seoul, to launch in Japan next year.\nMARINA: Thank you, Leo. Very clear. Can you stay on the call for five minutes after this? Just you and me.\nLEO: Of course.\n[After the call, in the Seoul office]\nJI-WOO: Leo! You did it! Why does Marina want to talk to you alone?\nLEO: I have no idea, Ji-woo. No idea at all."
    },
    {
     "id": "11.4b",
     "title": "Connected · Ep. 11: The launch pitch",
     "src": "",
     "script": "MARINA: Everyone, Seoul is on the line. Leo, whenever you're ready.\nLEO: Thank you, Marina. Good evening from Seoul – and good morning, São Paulo. Let me share my screen. Can everyone see the first slide?\nRAFAEL: Yes, we can see it.\nLEO: Great. I'd like to tell you three things today: where we are, why it worked, and what's next. First, where we are. As you can see, sales started slowly in December, with only 8,000 bars. Then, after the influencer campaign, they rose dramatically. In May, with GoMart, they peaked at 92,000. That's a rise of more than a thousand per cent in six months.\nMARINA: Impressive. And costs?\nLEO: I'm coming to that. Costs have risen too, but much more slowly. Our shipping costs have actually fallen slightly since we started tracking every container online.\nRAFAEL: Leo, can I ask the hard question?\nLEO: Of course, Rafael.\nRAFAEL: In May you had the GoMart launch and a big campaign. What happens in the summer, when there's no campaign? Won't sales fall?\nLEO: That's a good question. And you're right – we expect sales to fall slightly in July and August. Our forecast is around 70,000 a month. But look at this: 40% of our buyers are repeat customers, and that number has risen steadily every month. So the base is real.\nRAFAEL: Hm. 70,000 at a lower marketing cost … that's still profitable.\nLEO: Which brings me to my third point: what's next. Japan has the same trends as Korea, and three distributors have already contacted us. So I'd like to propose one thing: an Asia office here in Seoul, to launch in Japan next year.\nMARINA: Thank you, Leo. Very clear. Can you stay on the call for five minutes after this? Just you and me.\nLEO: Of course.\n[After the call, in the Seoul office]\nJI-WOO: Leo! You did it! Why does Marina want to talk to you alone?\nLEO: I have no idea, Ji-woo. No idea at all."
    }
   ],
   "exercises": {
    "u11a1b": {
     "title": "1b · The slide",
     "type": "gap",
     "items": [
      {
       "q": "1. The peak was in ___.",
       "answer": [
        "may"
       ]
      },
      {
       "q": "2. Peak sales: ___ bars.",
       "answer": [
        "92,000",
        "92000",
        "92.000"
       ]
      },
      {
       "q": "3. Repeat customers: ___%",
       "answer": [
        "40"
       ]
      }
     ],
     "note": "Use the slide on page 120.",
     "eg": "How many bars were sold in December? → <b>8,000.</b>"
    },
    "u11L2a": {
     "title": "2a · Describing graphs",
     "type": "quiz",
     "items": [
      {
       "q": "Speaker 3: which graph?",
       "options": [
        "A · Costs",
        "B · Online orders",
        "C · Users",
        "D · Market share"
       ],
       "answer": 3
      },
      {
       "q": "Speaker 2: which graph?",
       "options": [
        "A · Costs",
        "B · Online orders",
        "C · Users",
        "D · Market share"
       ],
       "answer": 0
      },
      {
       "q": "Speaker 4: which graph?",
       "options": [
        "A · Costs",
        "B · Online orders",
        "C · Users",
        "D · Market share"
       ],
       "answer": 1
      }
     ],
     "note": "Listen to four people describing graphs and match each speaker with a graph.",
     "audio": "11.1",
     "eg": "Speaker 1 → <b>C</b> (Users)"
    },
    "u11a3": {
     "title": "3 · Trends",
     "type": "gap",
     "items": [
      {
       "q": "1. fall / decrease → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "2. peak → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "3. level off → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "4. fluctuate → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "5. dramatically → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "6. steadily → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "7. slightly → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "Match the words with the data. a 80 → 92 → 85: the top is 92 · b 40 → 60 → 35 → 70 → 45 · c from 10 to 15 · d +2% every month · e from 50.0 to 50.4 · f from 15 to 10 · g 20 → 30 → 40 → 40 → 40 · h from 10 to 90 in one month",
     "eg": "rise / increase → <b>c</b> (from 10 to 15)"
    },
    "u11a4": {
     "title": "4 · Replace the words in bold",
     "type": "gap",
     "items": [
      {
       "q": "They hit their highest level in May, at 90,000. → ___",
       "answer": [
        "peaked"
       ]
      },
      {
       "q": "In June they fell by a small amount – just 2%. → ___",
       "answer": [
        "slightly"
       ]
      },
      {
       "q": "Then they stayed at the same level, at about 88,000. → ___",
       "answer": [
        "levelled off",
        "leveled off"
       ]
      },
      {
       "q": "Prices went up one month and down the next. → ___",
       "answer": [
        "fluctuated"
       ]
      },
      {
       "q": "Online orders increased very fast and by a lot – from 5,000 to 20,000. → ___",
       "answer": [
        "dramatically",
        "sharply"
       ]
      }
     ],
     "note": "Use words from the table on page 122.",
     "eg": "Sales went up steadily from January to April. → <b>rose</b>"
    },
    "u11a6": {
     "title": "6 · Trends and tenses for results",
     "type": "quiz",
     "items": [
      {
       "q": "In \"a sharp rise\", sharp is an …",
       "options": [
        "adverb",
        "adjective"
       ],
       "answer": 1
      },
      {
       "q": "In \"There was a slight fall\", fall is a …",
       "options": [
        "noun",
        "verb"
       ],
       "answer": 0
      },
      {
       "q": "For a finished period (last year, in May), we use the …",
       "options": [
        "Past Simple",
        "Present Perfect"
       ],
       "answer": 0
      },
      {
       "q": "For a period that continues to now (this year, since May), we use the …",
       "options": [
        "Past Simple",
        "Present Perfect"
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 123.",
     "eg": "In \"Sales rose sharply\", rose is a … → <b>verb</b>"
    },
    "u11a7": {
     "title": "7 · Find the mistake",
     "type": "gap",
     "items": [
      {
       "q": "There was a dramatically increase in orders. → ___",
       "answer": [
        "dramatic",
        "a dramatic increase",
        "a dramatic"
       ]
      },
      {
       "q": "Since January, sales rose by 15%. → ___",
       "answer": [
        "have risen",
        "sales have risen",
        "has risen"
       ]
      },
      {
       "q": "Prices increased of 10% in March. → ___",
       "answer": [
        "by",
        "increased by"
       ]
      },
      {
       "q": "In May, sales have peaked at 92,000. → ___",
       "answer": [
        "peaked",
        "sales peaked"
       ]
      },
      {
       "q": "Our market share has stood at 2% last year. → ___",
       "answer": [
        "stood",
        "was"
       ]
      }
     ],
     "note": "Write the correct word or words.",
     "eg": "Costs rose steady last year. → Costs rose <b>steadily</b> last year."
    },
    "u11a9": {
     "title": "9 · Death by PowerPoint",
     "type": "quiz",
     "items": [
      {
       "q": "The best summary is …",
       "options": [
        "Online presentations are harder than presentations in a room, so speakers need more slides.",
        "A good presentation has a clear structure, simple slides and a speaker who guides the audience.",
        "Most business presentations fail because speakers don't practise enough at home."
       ],
       "answer": 1
      }
     ],
     "note": "Read the text and choose the best summary."
    },
    "u11a10": {
     "title": "10 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Online, you should look at the screen.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "You tell the audience your main points three times.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "You should explain what a graph shows.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Nobody will ask the hardest question.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "A slide should have a lot of words.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ],
     "eg": "\"Death by PowerPoint\" wastes a lot of time. → <b>True</b>"
    },
    "u11a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "the text you read from (C) → ___",
       "answer": [
        "script"
       ]
      },
      {
       "q": "help, give strength to (C) → ___",
       "answer": [
        "support"
       ]
      },
      {
       "q": "get ready (D) → ___",
       "answer": [
        "prepare"
       ]
      }
     ],
     "eg": "words that show where you are in a talk (B) → <b>signposts</b>"
    },
    "u11a12": {
     "title": "12 · Signposting",
     "type": "quiz",
     "items": [
      {
       "q": "… Finally, I'll look at the plan for next year. (1) ___.",
       "options": [
        "Please feel free to ask questions at the end",
        "To sum up, then",
        "Let's move on to our partners"
       ],
       "answer": 0
      },
      {
       "q": "So, (2) ___. …",
       "options": [
        "That brings me to the end of the first part",
        "let's start with sales",
        "To sum up, then"
       ],
       "answer": 1
      },
      {
       "q": "… (3) ___.",
       "options": [
        "Let's move on to our partners",
        "Please feel free to ask questions at the end",
        "That brings me to the end of the first part"
       ],
       "answer": 2
      },
      {
       "q": "(4) ___. …",
       "options": [
        "let's start with sales",
        "Let's move on to our partners",
        "To sum up, then"
       ],
       "answer": 1
      },
      {
       "q": "(5) ___: strong sales, two good partners and a clear plan.",
       "options": [
        "To sum up, then",
        "That brings me to the end of the first part",
        "let's start with sales"
       ],
       "answer": 0
      }
     ],
     "note": "Choose the phrase for each gap. Then listen and check.",
     "audio": "11.2",
     "eg": "Today I'd like to talk about our first six months in Korea. ___ → <b>I've divided my presentation into three parts.</b>"
    },
    "u11L13": {
     "title": "13 · Pausing and emphasis",
     "type": "quiz",
     "items": [
      {
       "q": "“That's a rise of more than a thousand per cent.” Where are the pauses?",
       "options": [
        "That's | a rise of | more than a thousand | per cent.",
        "That's a rise | of more than | a thousand per cent.",
        "That's a rise of more | than a | thousand per cent."
       ],
       "answer": 1
      },
      {
       "q": "Which word is stressed in that sentence?",
       "options": [
        "rise",
        "more",
        "thousand"
       ],
       "answer": 2
      }
     ],
     "note": "Listen. Mark the pauses ( | ) and the stressed words.",
     "audio": "11.3",
     "eg": "“… they reached | ninety-two thousand bars.” Which word is stressed? → <b>thousand</b>"
    },
    "u11a16": {
     "title": "21 · Leo's speaker notes",
     "type": "quiz",
     "items": [
      {
       "q": "(1) ___, they rose dramatically, and in May they peaked at 92,000.",
       "options": [
        "That brings me to",
        "After the influencer campaign",
        "That's a rise of"
       ],
       "answer": 1
      },
      {
       "q": "(2) ___ more than a thousand per cent in six months.",
       "options": [
        "That's a rise of",
        "There are three reasons for this",
        "After the influencer campaign"
       ],
       "answer": 0
      },
      {
       "q": "(3) ___: our Korean flavours, Minji's video and the GoMart launch.",
       "options": [
        "That brings me to",
        "That's a rise of",
        "There are three reasons for this"
       ],
       "answer": 2
      },
      {
       "q": "(4) ___ my last slide: Japan.",
       "options": [
        "There are three reasons for this",
        "That brings me to",
        "After the influencer campaign"
       ],
       "answer": 1
      }
     ],
     "note": "Choose the phrase from the box for each gap.",
     "eg": "___, sales started slowly in December. → <b>As you can see</b>"
    },
    "u11a17": {
     "title": "22 · In the speaker notes",
     "type": "quiz",
     "items": [
      {
       "q": "another verb + adverb",
       "options": [
        "rose dramatically",
        "in December",
        "more than"
       ],
       "answer": 0
      },
      {
       "q": "a verb + at + a number",
       "options": [
        "started slowly",
        "peaked at 92,000",
        "a thousand per cent"
       ],
       "answer": 1
      },
      {
       "q": "the three reasons for the rise",
       "options": [
        "December, May and June",
        "our Korean flavours, Minji's video and the GoMart launch",
        "sales, costs and Japan"
       ],
       "answer": 1
      }
     ],
     "note": "Find these in the speaker notes on page 127.",
     "eg": "a verb + adverb → <b>started slowly</b>"
    },
    "u11a20": {
     "title": "17 · The launch pitch",
     "type": "gap",
     "items": [
      {
       "q": "Leo talks about shipping costs. → ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "Marina asks Leo to stay on the call. → ___",
       "answer": [
        "6"
       ]
      },
      {
       "q": "Leo shares his screen. → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "Leo describes the sales figures. → ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "Leo gives the summer forecast. → ___",
       "answer": [
        "4"
       ]
      }
     ],
     "note": "Number the events in the order you hear them (1 = first, 6 = last).",
     "audio": "11.4",
     "eg": "Leo proposes an Asia office in Seoul. → <b>5</b>"
    },
    "u11a21": {
     "title": "18 · Who says it?",
     "type": "quiz",
     "items": [
      {
       "q": "\"Seoul is on the line.\"",
       "options": [
        "Leo",
        "Marina",
        "Rafael",
        "Ji-woo"
       ],
       "answer": 1
      },
      {
       "q": "\"No idea at all.\"",
       "options": [
        "Leo",
        "Marina",
        "Rafael",
        "Ji-woo"
       ],
       "answer": 0
      },
      {
       "q": "\"Yes, we can see it.\"",
       "options": [
        "Leo",
        "Marina",
        "Rafael",
        "Ji-woo"
       ],
       "answer": 2
      },
      {
       "q": "\"Very clear.\"",
       "options": [
        "Leo",
        "Marina",
        "Rafael",
        "Ji-woo"
       ],
       "answer": 1
      },
      {
       "q": "\"Why does Marina want to talk to you alone?\"",
       "options": [
        "Leo",
        "Marina",
        "Rafael",
        "Ji-woo"
       ],
       "answer": 3
      }
     ],
     "note": "Then do activity 19.",
     "audio": "11.4b",
     "eg": "\"Won't sales fall?\" → <b>Rafael</b>"
    },
    "u11a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "I'd like to tell you ___ things today.",
       "answer": [
        "three"
       ]
      },
      {
       "q": "Then, after the influencer campaign, they rose ___.",
       "answer": [
        "dramatically"
       ]
      },
      {
       "q": "I'm ___ to that.",
       "answer": [
        "coming"
       ]
      },
      {
       "q": "That's a good ___.",
       "answer": [
        "question"
       ]
      },
      {
       "q": "Which ___ me to my third point.",
       "answer": [
        "brings"
       ]
      }
     ],
     "eg": "Can everyone see the first ___? → <b>slide</b>"
    },
    "u11can": {
     "title": "In a nutshell · Unit 11",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can structure a presentation with a clear beginning, middle and end."
      },
      {
       "q": "I can use signposting language to guide my audience."
      },
      {
       "q": "I can describe trends and graphs with verbs, nouns, adjectives and adverbs."
      },
      {
       "q": "I can choose the right tense for results."
      },
      {
       "q": "I can handle questions politely after a presentation."
      },
      {
       "q": "I can present effectively online."
      }
     ]
    }
   },
   "card": "pages/card-u11.jpg?v=37e0f46f",
   "card2": "pages/hd/card-u11.webp?v=13fd8a16"
  },
  {
   "short": "Unit 12",
   "title": "Leadership & Career Development",
   "goals": "describing leadership styles · giving feedback · setting goals · job interviews · planning your career",
   "icon": "compass",
   "pages": [
    {
     "img": "pages/p130.jpg?v=5d4d7465",
     "label": "p. 130 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.7,
       "ex": "u12a1b"
      }
     ],
     "hd": "e68b713b",
     "vec": "ba3534c1"
    },
    {
     "img": "pages/p131.jpg?v=f19e617c",
     "label": "p. 131 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 68.2,
       "audio": "12.1",
       "lex": "u12L2a"
      }
     ],
     "hd": "16cc2416",
     "vec": "18398364"
    },
    {
     "img": "pages/p132.jpg?v=eb9c6655",
     "label": "p. 132 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 22.8,
       "ex": "u12a3"
      },
      {
       "x": 96.4,
       "y": 56.6,
       "ex": "u12a4"
      }
     ],
     "hd": "ff02ebe9",
     "vec": "a98de664"
    },
    {
     "img": "pages/p133.jpg?v=702d2fc3",
     "label": "p. 133 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "u12a6"
      },
      {
       "x": 3.6,
       "y": 57.3,
       "ex": "u12a7"
      }
     ],
     "hd": "a40f627f",
     "vec": "432dacc4"
    },
    {
     "img": "pages/p134.jpg?v=7e4965ed",
     "label": "p. 134 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 71.4,
       "ex": "u12a9"
      },
      {
       "x": 96.4,
       "y": 31.7,
       "ex": "u12a10"
      },
      {
       "x": 96.4,
       "y": 63.2,
       "ex": "u12a11"
      }
     ],
     "hd": "79a6c024",
     "vec": "2cb2b492"
    },
    {
     "img": "pages/p135.jpg?v=8555f67b",
     "label": "p. 135 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 38.3,
       "audio": "12.2"
      },
      {
       "x": 3.6,
       "y": 42.9,
       "ex": "u12a12"
      },
      {
       "x": 96.4,
       "y": 38.3,
       "audio": "12.3",
       "lex": "u12L13"
      },
      {
       "x": 96.4,
       "y": 68,
       "audio": "12.3b"
      }
     ],
     "hd": "368a29bb",
     "vec": "67921d6d"
    },
    {
     "img": "pages/p136.jpg?v=7bf006de",
     "label": "p. 136 · Connected · Ep. 12",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.4,
       "audio": "12.4"
      },
      {
       "x": 3.6,
       "y": 45,
       "ex": "u12a20"
      },
      {
       "x": 96.4,
       "y": 35.9,
       "audio": "12.4b"
      },
      {
       "x": 96.4,
       "y": 40.5,
       "ex": "u12a21"
      },
      {
       "x": 96.4,
       "y": 60.8,
       "ex": "u12a22"
      }
     ],
     "hd": "49a3cd0a",
     "vec": "31c9cdfa"
    },
    {
     "img": "pages/p137.jpg?v=d936c6f8",
     "label": "p. 137 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.8,
       "ex": "u12a16"
      },
      {
       "x": 3.6,
       "y": 78.8,
       "ex": "u12a17"
      }
     ],
     "hd": "7b71c195",
     "vec": "7f0496ae"
    },
    {
     "img": "pages/p138.jpg?v=d9fcabbc",
     "label": "p. 138 · Real-world task",
     "hd": "cde623ee",
     "vec": "1b1c0f2a",
     "hotspots": []
    },
    {
     "img": "pages/p139.jpg?v=449bb85f",
     "label": "p. 139 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 70.1,
       "ex": "u12can"
      }
     ],
     "hd": "303ea48d",
     "vec": "d15c2658"
    },
    {
     "img": "pages/p140.jpg?v=8e9afb18",
     "label": "p. 140 · Review 4 · Game",
     "hd": "e9ffbb5f",
     "vec": "ef0bb2ef",
     "hotspots": []
    },
    {
     "img": "pages/p141.jpg?v=aaa9e8d4",
     "label": "p. 141 · Review 4 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 16.6,
       "ex": "r4a2"
      },
      {
       "x": 96.4,
       "y": 16.6,
       "audio": "R4"
      },
      {
       "x": 96.4,
       "y": 21.2,
       "ex": "r4a4"
      },
      {
       "x": 96.4,
       "y": 48.4,
       "ex": "r4a5"
      }
     ],
     "hd": "116240ed",
     "vec": "8933f866"
    },
    {
     "img": "pages/p142.jpg?v=a765e59d",
     "label": "p. 142 · Review 4 · Mediation",
     "hd": "2a7da3fb",
     "vec": "21345e06",
     "hotspots": []
    },
    {
     "img": "pages/p143.jpg?v=b06e8566",
     "label": "p. 143 · Review 4 · Culture",
     "hd": "c48d0e6e",
     "vec": "c1572389",
     "hotspots": []
    }
   ],
   "tracks": [
    {
     "id": "12.1",
     "title": "My best boss",
     "src": "",
     "script": "SPEAKER 1: My best boss was a woman called Ruth. She never told me exactly what to do. She asked me what I thought, and then she let me decide. She made me feel trusted.\nSPEAKER 2: Mine was a hotel manager in Lisbon. He gave feedback every Friday – always one good thing and one thing to improve. I hated it at first, but I learned so much.\nSPEAKER 3: For me, it was my first manager. She encouraged me to apply for a job abroad. I was scared, but she kept saying, \"You're ready.\" She was right – and thanks to her, I'm working in Singapore today."
    },
    {
     "id": "12.2",
     "title": "Giving feedback",
     "src": "",
     "script": "LEO: Ji-woo, have you got ten minutes? I'd like to give you some feedback on the GoMart launch.\nJI-WOO: Sure. Should I be worried?\nLEO: Not at all. First, the store displays were excellent. GoMart said they were the best they'd seen this year. You've been managing fifty stores on your own – that's amazing.\nJI-WOO: Thank you!\nLEO: One thing you could improve is asking for help earlier. You've been working until midnight all week. Next time, tell me, and we'll get you more help.\nJI-WOO: You're right. I didn't want to look like I couldn't do it.\nLEO: I understand. But asking for help isn't a weakness. So, what would you like to do next?\nJI-WOO: I'd love to manage a campaign on my own.\nLEO: Then let's make that your goal for next quarter."
    },
    {
     "id": "12.3",
     "title": "Sounding confident",
     "src": "",
     "script": "You hear each sentence twice (a and b). One version is unsure, with rising intonation; the other is confident, with a clear fall at the end.\nEX a (confident) I'm very interested in this position. b (unsure) I'm very interested in this position.\n1 a (unsure) I've been leading a team of twelve people. b (confident) I've been leading a team of twelve people.\n2 a (unsure) My greatest strength is solving problems. b (confident) My greatest strength is solving problems.\n3 a (confident) I'm ready to take on a new challenge. b (unsure) I'm ready to take on a new challenge.\n4 a (unsure) I'd be happy to relocate. b (confident) I'd be happy to relocate."
    },
    {
     "id": "12.3b",
     "title": "Sounding confident",
     "src": "",
     "script": "You hear each sentence twice (a and b). One version is unsure, with rising intonation; the other is confident, with a clear fall at the end.\nEX a (confident) I'm very interested in this position. b (unsure) I'm very interested in this position.\n1 a (unsure) I've been leading a team of twelve people. b (confident) I've been leading a team of twelve people.\n2 a (unsure) My greatest strength is solving problems. b (confident) My greatest strength is solving problems.\n3 a (confident) I'm ready to take on a new challenge. b (unsure) I'm ready to take on a new challenge.\n4 a (unsure) I'd be happy to relocate. b (confident) I'd be happy to relocate."
    },
    {
     "id": "12.4",
     "title": "Connected · Ep. 12: One year later",
     "src": "",
     "script": "MARINA: So, Leo. One year as Head of Asia. How does it feel?\nLEO: Honestly? Like five years. We've been working non-stop since the GoMart deal. But it's the best job I've ever had.\nMARINA: The numbers agree with you. And the team?\nLEO: Twenty-two people now. Hana has been building the team since January. She's been interviewing all week for the Japan launch.\nHANA: And I've found our new Marketing Manager for Japan.\nMARINA: Really? Who?\nHANA: Someone you know. Ji-woo. Her interview yesterday was the best I've ever seen. I asked her to describe a difficult situation, and she talked about the wrong delivery: the situation, her task, what she did and the result. A perfect STAR answer.\nLEO: She's been doing half of that job for months already.\nMARINA: Then let's make it official. Ji-woo? Have you got a minute?\nJI-WOO: Yes? … Is something wrong?\nMARINA: The opposite. We'd like to offer you the Japan job.\nJI-WOO: Really? I … thank you! I won't let you down.\nMARINA: One piece of feedback before you start. Delegate more. If you'd asked for help last year, you wouldn't have been so tired.\nJI-WOO: Leo told me the same thing. I've been practising.\nMARINA: Good. You know, Leo, if you hadn't hired Ji-woo in Busan, we wouldn't have found our Japan manager.\nLEO: And if my suitcase hadn't gone to Tokyo, I wouldn't have bought this shirt.\nHANA: You're still wearing that shirt?\nLEO: It's my lucky shirt. And today, I think we all got lucky."
    },
    {
     "id": "12.4b",
     "title": "Connected · Ep. 12: One year later",
     "src": "",
     "script": "MARINA: So, Leo. One year as Head of Asia. How does it feel?\nLEO: Honestly? Like five years. We've been working non-stop since the GoMart deal. But it's the best job I've ever had.\nMARINA: The numbers agree with you. And the team?\nLEO: Twenty-two people now. Hana has been building the team since January. She's been interviewing all week for the Japan launch.\nHANA: And I've found our new Marketing Manager for Japan.\nMARINA: Really? Who?\nHANA: Someone you know. Ji-woo. Her interview yesterday was the best I've ever seen. I asked her to describe a difficult situation, and she talked about the wrong delivery: the situation, her task, what she did and the result. A perfect STAR answer.\nLEO: She's been doing half of that job for months already.\nMARINA: Then let's make it official. Ji-woo? Have you got a minute?\nJI-WOO: Yes? … Is something wrong?\nMARINA: The opposite. We'd like to offer you the Japan job.\nJI-WOO: Really? I … thank you! I won't let you down.\nMARINA: One piece of feedback before you start. Delegate more. If you'd asked for help last year, you wouldn't have been so tired.\nJI-WOO: Leo told me the same thing. I've been practising.\nMARINA: Good. You know, Leo, if you hadn't hired Ji-woo in Busan, we wouldn't have found our Japan manager.\nLEO: And if my suitcase hadn't gone to Tokyo, I wouldn't have bought this shirt.\nHANA: You're still wearing that shirt?\nLEO: It's my lucky shirt. And today, I think we all got lucky."
    },
    {
     "id": "R4",
     "title": "Review 4 · Hana's welcome talk",
     "src": "",
     "script": "HANA: Good morning, everyone, and a special welcome to our six new colleagues, who start today. I'm Hana Kim, Head of People for Verdeo Asia, and I'd like to say a few words about our plans. First, our team. We're twenty-two people today, and we plan to be thirty by December. Second, our goals. Sales in Korea rose by more than a thousand per cent last year. This year, we're opening in Japan. Finally, how we work. I hope everyone here feels free to ask questions and to disagree. And if you ever need feedback – or a map of Seoul – Leo is happy to help."
    }
   ],
   "exercises": {
    "u12a1b": {
     "title": "1b · The profile",
     "type": "gap",
     "items": [
      {
       "q": "1. Based in: ___",
       "answer": [
        "seoul"
       ]
      },
      {
       "q": "2. He has been working for Verdeo for ___ years.",
       "answer": [
        "5",
        "five"
       ]
      },
      {
       "q": "3. Team: ___ people",
       "answer": [
        "22",
        "twenty-two"
       ]
      }
     ],
     "note": "Use the profile on page 130.",
     "eg": "What is Leo's job now? → <b>Head of Asia.</b>"
    },
    "u12L2a": {
     "title": "2a · My best boss",
     "type": "gap",
     "note": "Listen to three people talking about their best boss and complete the table: what the boss did and the result.",
     "audio": "12.1",
     "eg": "1 Ruth · <b>let her decide · she felt trusted</b>",
     "items": [
      {
       "q": "2 Hotel manager · What did the boss do? → ___",
       "answer": [
        "gave feedback every friday",
        "he gave feedback every friday",
        "feedback every friday",
        "gave feedback",
        "he gave feedback",
        "gave feedback every friday one good thing and one thing to improve",
        "gave feedback every week",
        "feedback every week",
        "gave regular feedback"
       ]
      },
      {
       "q": "2 Hotel manager · Result → ___",
       "answer": [
        "she learned a lot",
        "she learned so much",
        "he learned a lot",
        "he learned so much",
        "learned a lot",
        "learned so much",
        "i learned so much",
        "the speaker learned a lot",
        "the speaker learned so much",
        "she hated it at first but learned a lot",
        "she hated it at first but she learned so much",
        "hated it at first then learned a lot",
        "they learned a lot",
        "they learned so much"
       ]
      },
      {
       "q": "3 First manager · What did the boss do? → ___",
       "answer": [
        "encouraged her to apply for a job abroad",
        "she encouraged her to apply for a job abroad",
        "encouraged her to apply for a job in another country",
        "encouraged her",
        "encouraged her to work abroad",
        "encouraged her to apply",
        "told her she was ready",
        "encouraged me to apply for a job abroad",
        "said you're ready"
       ]
      },
      {
       "q": "3 First manager · Result → ___",
       "answer": [
        "she works in singapore",
        "she is working in singapore",
        "she's working in singapore",
        "she works in singapore today",
        "she now works in singapore",
        "working in singapore",
        "works in singapore",
        "a job in singapore",
        "she got a job abroad",
        "she works abroad",
        "she is working abroad",
        "she's working in singapore today",
        "now works in singapore"
       ]
      }
     ]
    },
    "u12a3": {
     "title": "3 · Underline the correct word or expression",
     "type": "quiz",
     "items": [
      {
       "q": "Good managers ___ their teams, so people can make their own decisions.",
       "options": [
        "relocate",
        "empower"
       ],
       "answer": 1
      },
      {
       "q": "A simple \"thank you\" can ___ people more than money.",
       "options": [
        "motivate",
        "delegate"
       ],
       "answer": 0
      },
      {
       "q": "Every Friday, my manager ___ on our work.",
       "options": [
        "gives feedback",
        "sets a goal"
       ],
       "answer": 0
      },
      {
       "q": "At the start of the year, we each ___ and then check it in December.",
       "options": [
        "empower",
        "set a goal"
       ],
       "answer": 1
      },
      {
       "q": "Be honest about your ___: \"I'm great with numbers, but I need to work on deadlines.\"",
       "options": [
        "strengths and weaknesses",
        "work-life balance"
       ],
       "answer": 0
      }
     ],
     "eg": "Ruth's ___ is very open – she always asks for our ideas. → <b>leadership style</b>"
    },
    "u12a4": {
     "title": "4 · Ji-woo's goals",
     "type": "gap",
     "items": [
      {
       "q": "Learn to ___ – I can't do everything!",
       "answer": [
        "delegate"
       ]
      },
      {
       "q": "Ask Leo to be my ___.",
       "answer": [
        "mentor"
       ]
      },
      {
       "q": "Ask for ___ feedback every month.",
       "answer": [
        "constructive"
       ]
      },
      {
       "q": "Be ready to ___ to Tokyo.",
       "answer": [
        "relocate"
       ]
      },
      {
       "q": "Better work-life ___: no emails after 9 p.m.!",
       "answer": [
        "balance"
       ]
      }
     ],
     "note": "Use words from the table on page 132.",
     "eg": "Get a ___ to manager within a year. → <b>promotion</b>"
    },
    "u12a6": {
     "title": "6 · Present Perfect Continuous and third conditional",
     "type": "quiz",
     "items": [
      {
       "q": "We make the Present Perfect Continuous with … + -ing.",
       "options": [
        "had been",
        "have been"
       ],
       "answer": 1
      },
      {
       "q": "\"If Leo hadn't gone to Busan, …\" Leo … to Busan.",
       "options": [
        "didn't go",
        "went"
       ],
       "answer": 1
      },
      {
       "q": "After if in the third conditional, we use the …",
       "options": [
        "Past Perfect",
        "Past Simple"
       ],
       "answer": 0
      },
      {
       "q": "In the other part of the sentence, we use …",
       "options": [
        "would + infinitive",
        "would have + past participle"
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 133.",
     "eg": "\"I've been working here for a year.\" I … here. → <b>still work</b>"
    },
    "u12a7": {
     "title": "7 · Verbs in brackets",
     "type": "gap",
     "items": [
      {
       "q": "How long ___ (you / look) for a new job?",
       "answer": [
        "have you been looking"
       ]
      },
      {
       "q": "We ___ (call) twenty customers so far today.",
       "answer": [
        "have called",
        "'ve called"
       ]
      },
      {
       "q": "Hana ___ (prepare) for the Tokyo launch since January.",
       "answer": [
        "has been preparing",
        "'s been preparing"
       ]
      },
      {
       "q": "If we ___ (not sign) the GoMart deal, we wouldn't have hired so many people.",
       "answer": [
        "hadn't signed",
        "had not signed"
       ]
      },
      {
       "q": "If you had left earlier, you ___ (catch) the train.",
       "answer": [
        "would have caught",
        "'d have caught"
       ]
      },
      {
       "q": "If I ___ (read) the email, I would have answered it.",
       "answer": [
        "had read",
        "'d read"
       ]
      }
     ],
     "note": "Complete the sentences with the correct form of the verbs in brackets.",
     "eg": "Ji-woo <b>has been working</b> (work) late every night this week."
    },
    "u12a9": {
     "title": "9 · What makes a good leader?",
     "type": "gap",
     "items": [
      {
       "q": "Culture → paragraph ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "Feeling safe → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "Three things good leaders do → paragraph ___",
       "answer": [
        "c"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–D).",
     "eg": "Old ideas → paragraph <b>A</b>"
    },
    "u12a10": {
     "title": "10 · What makes a good leader?",
     "type": "quiz",
     "items": [
      {
       "q": "In paragraph B, what was the most important factor in successful teams?",
       "options": [
        "high salaries",
        "psychological safety",
        "long hours"
       ],
       "answer": 1
      },
      {
       "q": "In paragraph C, what does delegate mean?",
       "options": [
        "doing everything yourself",
        "giving feedback once a year",
        "trusting people to do work their own way"
       ],
       "answer": 2
      },
      {
       "q": "In paragraph C, how often do good leaders give feedback?",
       "options": [
        "regularly",
        "once a year",
        "only when there is a problem"
       ],
       "answer": 0
      },
      {
       "q": "In paragraph D, what do the best international leaders learn to do?",
       "options": [
        "use one style everywhere",
        "adapt",
        "avoid feedback"
       ],
       "answer": 1
      }
     ],
     "eg": "In paragraph A, what did people use to think about leaders? → <b>They were born, not made.</b>"
    },
    "u12a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "protected, not in danger (B) → ___",
       "answer": [
        "safe"
       ]
      },
      {
       "q": "develop, become better (C) → ___",
       "answer": [
        "grow"
       ]
      },
      {
       "q": "working well and quickly (D) → ___",
       "answer": [
        "efficient"
       ]
      }
     ],
     "eg": "a reason that helps something happen (B) → <b>factor</b>"
    },
    "u12a12": {
     "title": "12 · Giving feedback",
     "type": "gap",
     "items": [
      {
       "q": "Sure. Should I be w___?",
       "answer": [
        "worried"
       ]
      },
      {
       "q": "You've been m___ fifty stores on your own.",
       "answer": [
        "managing"
       ]
      },
      {
       "q": "One thing you could improve is asking for help e___.",
       "answer": [
        "earlier"
       ]
      },
      {
       "q": "But asking for help isn't a w___.",
       "answer": [
        "weakness"
       ]
      },
      {
       "q": "Then let's make that your g___ for next quarter.",
       "answer": [
        "goal"
       ]
      }
     ],
     "note": "The first letter of each word is given. Write the whole word.",
     "audio": "12.2",
     "eg": "I'd like to give you some f___ on the GoMart launch. → <b>feedback</b>"
    },
    "u12L13": {
     "title": "13 · Sounding confident",
     "type": "quiz",
     "items": [
      {
       "q": "1. I've been leading a team of twelve people.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "2. My greatest strength is solving problems.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "3. I'm ready to take on a new challenge.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "4. I'd be happy to relocate.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      }
     ],
     "note": "Listen. You hear each sentence twice (a and b). Which version sounds confident?",
     "audio": "12.3",
     "eg": "I'm very interested in this position. → <b>a</b>"
    },
    "u12a16": {
     "title": "21 · A cover letter",
     "type": "quiz",
     "items": [
      {
       "q": "Teal: “For the past year and a half, I have been working as …”",
       "options": [
        "closing",
        "experience",
        "reason for writing",
        "strengths and fit"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “I am particularly good at solving problems under pressure …”",
       "options": [
        "closing",
        "experience",
        "reason for writing",
        "strengths and fit"
       ],
       "answer": 3
      },
      {
       "q": "Brown: “I would welcome the opportunity to discuss my application …”",
       "options": [
        "closing",
        "experience",
        "reason for writing",
        "strengths and fit"
       ],
       "answer": 0
      }
     ],
     "eg": "Blue: “I am writing to apply for the position of …” → <b>reason for writing</b>"
    },
    "u12a17": {
     "title": "22 · Ji-woo's letter",
     "type": "gap",
     "items": [
      {
       "q": "the same tense for her campaigns → ___",
       "answer": [
        "have been managing",
        "I have been managing"
       ]
      },
      {
       "q": "her best result, with a number → ___",
       "answer": [
        "increased sales by 40%",
        "increased sales by 40 %",
        "sales increased by 40%",
        "which increased sales by 40%"
       ]
      },
      {
       "q": "a word for \"move to another city for work\" → ___",
       "answer": [
        "relocate"
       ]
      }
     ],
     "note": "Find the words in the letter on page 137.",
     "eg": "the Present Perfect Continuous for her job → <b>have been working</b>"
    },
    "u12a20": {
     "title": "17 · One year later",
     "type": "quiz",
     "items": [
      {
       "q": "How many people are in the team now?",
       "options": [
        "twelve",
        "twenty-two",
        "fifty"
       ],
       "answer": 1
      },
      {
       "q": "What job does Ji-woo get?",
       "options": [
        "Head of People",
        "Marketing Manager for Japan",
        "Head of Asia"
       ],
       "answer": 1
      },
      {
       "q": "Who offers Ji-woo the job?",
       "options": [
        "Leo",
        "Hana",
        "Marina"
       ],
       "answer": 2
      },
      {
       "q": "Why is Leo still wearing the shirt?",
       "options": [
        "It's his lucky shirt.",
        "It was a present.",
        "It's comfortable."
       ],
       "answer": 0
      }
     ],
     "note": "Listen to the episode. Choose the correct answer.",
     "audio": "12.4",
     "eg": "How does Leo say his first year as Head of Asia felt? → <b>like five years</b>"
    },
    "u12a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Hana has been building the team since June.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Ji-woo's interview answer followed the STAR method.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Marina tells Ji-woo to delegate more.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Ji-woo's interview was last week.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ],
     "audio": "12.4b",
     "eg": "Leo thinks it is the best job he has ever had. → <b>True</b>"
    },
    "u12a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "She's been ___ all week for the Japan launch.",
       "answer": [
        "interviewing"
       ]
      },
      {
       "q": "She's been doing half of that job for ___ already.",
       "answer": [
        "months"
       ]
      },
      {
       "q": "I won't let you ___.",
       "answer": [
        "down"
       ]
      },
      {
       "q": "If you'd asked for help last year, you ___ have been so tired.",
       "answer": [
        "wouldn't",
        "would not"
       ]
      },
      {
       "q": "If you hadn't hired Ji-woo, we wouldn't have ___ our Japan manager.",
       "answer": [
        "found"
       ]
      }
     ],
     "eg": "We've been working non-___ since the GoMart deal. → <b>stop</b>"
    },
    "u12can": {
     "title": "In a nutshell · Unit 12",
     "note": "How well can you do these things now? Tap one answer for each.",
     "type": "cando",
     "items": [
      {
       "q": "I can describe leadership styles."
      },
      {
       "q": "I can give and receive constructive feedback."
      },
      {
       "q": "I can talk about my experience with the Present Perfect Continuous."
      },
      {
       "q": "I can imagine a different past with the third conditional."
      },
      {
       "q": "I can answer interview questions with the STAR method."
      },
      {
       "q": "I can write a cover letter."
      }
     ]
    },
    "r4a2": {
     "title": "Review 4 · 2 · The job advert",
     "type": "quiz",
     "items": [
      {
       "q": "How big is the team?",
       "options": [
        "twelve people",
        "four people",
        "twenty-two people"
       ],
       "answer": 1
      },
      {
       "q": "Is Japanese necessary?",
       "options": [
        "No, it is a plus.",
        "Yes, it is a must."
       ],
       "answer": 0
      },
      {
       "q": "Where will the interviews take place?",
       "options": [
        "online",
        "in São Paulo",
        "in Seoul"
       ],
       "answer": 2
      }
     ],
     "note": "Read the job advert on page 141.",
     "eg": "Which country is Verdeo launching in next? → <b>Japan.</b>"
    },
    "r4a4": {
     "title": "Review 4 · 4 · Hana's welcome talk",
     "type": "gap",
     "items": [
      {
       "q": "Team now: ___ people",
       "answer": [
        "22",
        "twenty-two"
       ]
      },
      {
       "q": "Team in December: ___",
       "answer": [
        "30",
        "thirty"
       ]
      },
      {
       "q": "Sales growth last year: more than ___%",
       "answer": [
        "1000",
        "1,000",
        "a thousand",
        "one thousand"
       ]
      },
      {
       "q": "New market this year: ___",
       "answer": [
        "japan"
       ]
      }
     ],
     "note": "Listen to Hana's talk and complete the notes.",
     "audio": "R4",
     "eg": "Hana's job: <b>Head of People</b>"
    },
    "r4a5": {
     "title": "Review 4 · 5 · Language check",
     "type": "gap",
     "items": [
      {
       "q": "If I ___ you, I would accept the offer.",
       "answer": [
        "were"
       ]
      },
      {
       "q": "Sales rose ___ 20% in March.",
       "answer": [
        "by"
       ]
      },
      {
       "q": "Let's move ___ to the next slide.",
       "answer": [
        "on"
       ]
      },
      {
       "q": "I've been ___ (work) here for a year now.",
       "answer": [
        "working"
       ]
      },
      {
       "q": "If I had missed that flight, I ___ have met her.",
       "answer": [
        "wouldn't",
        "would not"
       ]
      }
     ],
     "note": "Complete the sentences with one word.",
     "eg": "If you order 20,000 bars, we'll <b>give</b> you a discount."
    }
   },
   "card": "pages/card-u12.jpg?v=d53f86f5",
   "card2": "pages/hd/card-u12.webp?v=dad6266f"
  },
  {
   "short": "Start here",
   "title": "How this book works",
   "kind": "intro",
   "pages": [
    {
     "img": "pages/p001.jpg?v=cf564316",
     "label": "Cover",
     "hd": "67fb546e",
     "vec": "226b4f42"
    },
    {
     "img": "pages/p002.jpg?v=05e0c898",
     "label": "Credits & digital book",
     "hd": "de7da64f",
     "vec": "fafbddb1",
     "hotspots": []
    },
    {
     "img": "pages/p003.jpg?v=216dcb96",
     "label": "How this book works",
     "hd": "a327fcb2",
     "vec": "3ad955ca",
     "hotspots": []
    },
    {
     "img": "pages/p004.jpg?v=6ed9a709",
     "label": "Meet the team",
     "hd": "91a5009d",
     "vec": "e72b416d",
     "hotspots": []
    },
    {
     "img": "pages/p005.jpg?v=3fb7ceed",
     "label": "Contents · Units 1–4",
     "hd": "bdfa6289",
     "vec": "46d42b9d",
     "hotspots": []
    },
    {
     "img": "pages/p006.jpg?v=c36f0b00",
     "label": "Contents · Units 5–8",
     "hd": "7390f841",
     "vec": "697dcf3d",
     "hotspots": []
    },
    {
     "img": "pages/p007.jpg?v=6d809823",
     "label": "Contents · Units 9–12",
     "hd": "8dbf24c7",
     "vec": "4091306d",
     "hotspots": []
    }
   ],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Extras",
   "title": "Grammar overview, wordlist & audioscripts",
   "kind": "extras",
   "pages": [
    {
     "img": "pages/p144.jpg?v=ddba8e2b",
     "label": "p. 144 · Grammar overview",
     "hd": "03ee3839",
     "vec": "ebfad20e",
     "hotspots": []
    },
    {
     "img": "pages/p145.jpg?v=9b7c70af",
     "label": "p. 145 · Grammar overview",
     "hd": "9372cede",
     "vec": "70ff9c9b",
     "hotspots": []
    },
    {
     "img": "pages/p146.jpg?v=c3c3aa0c",
     "label": "p. 146 · Grammar overview",
     "hd": "719e0911",
     "vec": "9cb794b1",
     "hotspots": []
    },
    {
     "img": "pages/p147.jpg?v=58e90b89",
     "label": "p. 147 · Grammar overview",
     "hd": "ddfa2f27",
     "vec": "044c69f1",
     "hotspots": []
    },
    {
     "img": "pages/p148.jpg?v=ad1ddff4",
     "label": "p. 148 · Grammar overview",
     "hd": "2b55146d",
     "vec": "080aee3e",
     "hotspots": []
    },
    {
     "img": "pages/p149.jpg?v=da195ade",
     "label": "p. 149 · Grammar overview",
     "hd": "82e1ba76",
     "vec": "bddd4647",
     "hotspots": []
    },
    {
     "img": "pages/p150.jpg?v=32ce9322",
     "label": "p. 150 · Grammar overview",
     "hd": "cafb97ba",
     "vec": "cf0accf7",
     "hotspots": []
    },
    {
     "img": "pages/p151.jpg?v=8857bbcc",
     "label": "p. 151 · Wordlist",
     "hd": "be8dd6af",
     "vec": "50b9506d",
     "hotspots": []
    },
    {
     "img": "pages/p152.jpg?v=3672d17c",
     "label": "p. 152 · Wordlist",
     "hd": "e3bae4a8",
     "vec": "611b785d",
     "hotspots": []
    },
    {
     "img": "pages/p153.jpg?v=5eace30f",
     "label": "p. 153 · Wordlist",
     "hd": "1c31566e",
     "vec": "23f0da5b",
     "hotspots": []
    },
    {
     "img": "pages/p154.jpg?v=9e656b7a",
     "label": "p. 154 · Wordlist",
     "hd": "4b65fe42",
     "vec": "e95e9f94",
     "hotspots": []
    },
    {
     "img": "pages/p155.jpg?v=fc1a6933",
     "label": "p. 155 · Wordlist",
     "hd": "bf30f9d2",
     "vec": "d9b888d2",
     "hotspots": []
    },
    {
     "img": "pages/p156.jpg?v=034a30a5",
     "label": "p. 156 · Audioscripts",
     "hd": "f979dc8b",
     "vec": "67b84f29",
     "hotspots": []
    },
    {
     "img": "pages/p157.jpg?v=18a89b00",
     "label": "p. 157 · Audioscripts",
     "hd": "875e2536",
     "vec": "f72e5fcc",
     "hotspots": []
    },
    {
     "img": "pages/p158.jpg?v=df1bd186",
     "label": "p. 158 · Audioscripts",
     "hd": "dd187c1f",
     "vec": "95a621ec",
     "hotspots": []
    },
    {
     "img": "pages/p159.jpg?v=f0b15c7b",
     "label": "p. 159 · Audioscripts",
     "hd": "f14d0942",
     "vec": "93eb11bb",
     "hotspots": []
    },
    {
     "img": "pages/p160.jpg?v=170effab",
     "label": "p. 160 · Audioscripts",
     "hd": "2cc146f6",
     "vec": "7ba41059",
     "hotspots": []
    },
    {
     "img": "pages/p161.jpg?v=ea862759",
     "label": "p. 161 · Audioscripts",
     "hd": "27d7ba54",
     "vec": "98d356e3",
     "hotspots": []
    },
    {
     "img": "pages/p162.jpg?v=b963e858",
     "label": "p. 162 · Audioscripts",
     "hd": "f910a7c2",
     "vec": "bbe5f8bb",
     "hotspots": []
    },
    {
     "img": "pages/p163.jpg?v=6badfc38",
     "label": "p. 163 · Audioscripts",
     "hd": "7625d563",
     "vec": "ac5e50ae",
     "hotspots": []
    },
    {
     "img": "pages/p164.jpg?v=d7be69fb",
     "label": "p. 164 · Audioscripts",
     "hd": "96be22c4",
     "vec": "1c57fd48",
     "hotspots": []
    },
    {
     "img": "pages/p165.jpg?v=842077fc",
     "label": "p. 165 · Audioscripts",
     "hd": "7204920a",
     "vec": "2d89e700",
     "hotspots": []
    },
    {
     "img": "pages/p166.jpg?v=de838865",
     "label": "p. 166 · Audioscripts",
     "hd": "aa758d6d",
     "vec": "053ff25c",
     "hotspots": []
    },
    {
     "img": "pages/p167.jpg?v=cffec2cf",
     "label": "p. 167 · Audioscripts",
     "hd": "48614655",
     "vec": "6f029be6",
     "hotspots": []
    }
   ],
   "tracks": [],
   "exercises": {}
  }
 ],
 "coverSmall2": "pages/hd/cover-sm.webp?v=4c25022a",
 "tbCoverSmall2": "pages/hd/tb-cover-sm.webp?v=b337eeb9"
};
