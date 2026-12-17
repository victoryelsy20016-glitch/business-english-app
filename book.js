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
 "coverSmall": "pages/cover-sm.jpg?v=b1p",
 "units": [
  {
   "short": "Unit 1",
   "title": "Professional Introductions & Networking",
   "goals": "introducing yourself · talking about your job · describing your experience · starting and ending conversations · writing a professional profile",
   "icon": "hands",
   "pages": [
    {
     "img": "pages/p008.jpg?v=f7cfc5be",
     "label": "p. 8 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u1a1b"
      }
     ],
     "hd": "da82d056",
     "vec": "51e78084"
    },
    {
     "img": "pages/p009.jpg?v=c29b52df",
     "label": "p. 9 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "1.1",
       "lex": "u1L2a"
      }
     ],
     "hd": "5242813e",
     "vec": "430d0c22"
    },
    {
     "img": "pages/p010.jpg?v=251878d4",
     "label": "p. 10 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.3,
       "ex": "u1a3"
      },
      {
       "x": 96.4,
       "y": 46.3,
       "ex": "u1a4"
      }
     ],
     "hd": "23140fad",
     "vec": "b52eee25"
    },
    {
     "img": "pages/p011.jpg?v=e081c38e",
     "label": "p. 11 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u1a6"
      },
      {
       "x": 3.6,
       "y": 51,
       "ex": "u1a7"
      }
     ],
     "hd": "e0cfd12b",
     "vec": "a2557a27"
    },
    {
     "img": "pages/p012.jpg?v=3c4f2056",
     "label": "p. 12 · Reading",
     "hotspots": [
      {
       "x": 96.4,
       "y": 27.8,
       "ex": "u1a9"
      },
      {
       "x": 96.4,
       "y": 43.2,
       "ex": "u1a10"
      },
      {
       "x": 96.4,
       "y": 62.2,
       "ex": "u1a11"
      }
     ],
     "hd": "fb58018a",
     "vec": "8091a854"
    },
    {
     "img": "pages/p013.jpg?v=990326ef",
     "label": "p. 13 · Conversations & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 41.4,
       "audio": "1.2"
      },
      {
       "x": 3.6,
       "y": 46,
       "ex": "u1a12"
      },
      {
       "x": 96.4,
       "y": 41.4,
       "audio": "1.3",
       "lex": "u1L14"
      },
      {
       "x": 96.4,
       "y": 59.6,
       "audio": "1.3b",
       "lex": "u1L15"
      }
     ],
     "hd": "8e151080",
     "vec": "b8ada7a4"
    },
    {
     "img": "pages/p014.jpg?v=a485c1e8",
     "label": "p. 14 · Connected · Episode 1",
     "hotspots": [
      {
       "x": 3.6,
       "y": 48.7,
       "audio": "1.4"
      },
      {
       "x": 3.6,
       "y": 53.3,
       "ex": "u1a21"
      },
      {
       "x": 3.6,
       "y": 76,
       "audio": "1.4b",
       "lex": "u1L22"
      },
      {
       "x": 96.4,
       "y": 42.7,
       "ex": "u1a23"
      }
     ],
     "hd": "bec19de2",
     "vec": "7b152536"
    },
    {
     "img": "pages/p015.jpg?v=073c0c06",
     "label": "p. 15 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49.4,
       "ex": "u1a16"
      }
     ],
     "hd": "40700cd9",
     "vec": "ffa1f79a"
    },
    {
     "img": "pages/p016.jpg?v=c23fbe20",
     "label": "p. 16 · Real-world task",
     "hd": "b18741d2",
     "vec": "e75366b1"
    },
    {
     "img": "pages/p017.jpg?v=e49cad7d",
     "label": "p. 17 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 61.5,
       "ex": "u1can"
      }
     ],
     "hd": "3e2d2f2d",
     "vec": "ad5e7036"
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
     "src": "audio/1.4.mp3?v=8ef72048",
     "script": "LEO: Hi, do you mind if I join you? I don't know anyone here yet.\nHANA: Of course not, please do. I'm Hana, by the way. Hana Kim.\nLEO: Nice to meet you, Hana. I'm Leo Martins.\nHANA: And this is Tom. We met about five minutes ago, so we're old friends now.\nTOM: [laughs] Hi, Leo. Good to meet you.\nLEO: You too. So, what brings you both to the summit?\nTOM: Well, I work in finance for a shipping company in Rotterdam. We're looking for ways to make our international payments faster, so I'm here for the fintech sessions.\nLEO: Oh, really? That's interesting. How long have you been with them?\nTOM: About four years now. Before that, I worked for a bank in London, but I wanted something more international.\nHANA: That's quite a change! I'm in HR. I'm a talent consultant – I help tech companies in Seoul to recruit people from abroad.\nLEO: That must be challenging. What's the hardest part?\nHANA: Honestly? Communication. Candidates often have excellent technical skills, but they sometimes find it hard to explain what they do in a simple way. What about you, Leo?\nLEO: I'm a marketing manager for a food-tech start-up in São Paulo. We make plant-based snacks, and we're planning to launch in Asia later this year.\nTOM: Plant-based snacks? So you're the reason the coffee break was so healthy this morning!\nLEO: [laughs] I wish! But yes, that's the idea. Actually, Hana, I'd love to hear more about recruiting in Korea. We'll need a local team soon.\nHANA: Sure. Have you got a card? Or we could connect online.\nLEO: Here's my card. My email's on the back.\nHANA: Great. I'll send you a message next week, then.\nTOM: Sorry to interrupt, but I think the next session is starting.\nLEO: Oh, so it is. Well, it's been really nice talking to you both.\nTOM: Likewise. Enjoy the rest of the summit.\nHANA: See you at the dinner, maybe!"
    },
    {
     "id": "1.4b",
     "title": "Connected · Ep. 1: Do you mind if I join you?",
     "src": "audio/1.4b.mp3?v=ff9baea4",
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
       "q": "1. … has changed careers? ___",
       "answer": [
        "james"
       ]
      },
      {
       "q": "2. … is new to the job? ___",
       "answer": [
        "kofi"
       ]
      },
      {
       "q": "3. … repeats people's names? ___",
       "answer": [
        "kofi"
       ]
      },
      {
       "q": "4. … meets clients at conferences? ___",
       "answer": [
        "james"
       ]
      },
      {
       "q": "5. … has a client meeting today? ___",
       "answer": [
        "mark"
       ]
      },
      {
       "q": "6. … travels a lot for work? ___",
       "answer": [
        "sofia"
       ]
      }
     ]
    },
    "u1a3": {
     "title": "3 · Make collocations",
     "note": "a) a networking event · b) useful connections · c) rapport with clients · d) your career goals · e) on a conversation · f) new responsibilities · g) contact details · h) relevant work experience",
     "type": "gap",
     "items": [
      {
       "q": "1 exchange ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "2 build ___",
       "answer": [
        "c",
        "b"
       ]
      },
      {
       "q": "3 follow up ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "4 make ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "5 gain ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "6 take on ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "7 achieve ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "8 attend ___",
       "answer": [
        "a"
       ]
      }
     ]
    },
    "u1a4": {
     "title": "4 · Complete the sentences",
     "note": "Use expressions from the table above.",
     "type": "gap",
     "items": [
      {
       "q": "1. I've worked in retail for ten years, but I'd like to change my ___ and become a nurse.",
       "answer": [
        "career path"
       ]
      },
      {
       "q": "2. I know a lot about data analysis – it's my main ___.",
       "answer": [
        "area of expertise"
       ]
      },
      {
       "q": "3. Thanks for the meeting. I'll ___ on our discussion with a short email on Monday.",
       "answer": [
        "follow up"
       ]
      },
      {
       "q": "4. Small talk about hobbies helps you ___ with a new client.",
       "answer": [
        "build rapport",
        "establish rapport"
       ]
      },
      {
       "q": "5. Her ___ include planning events and managing the budget.",
       "answer": [
        "responsibilities"
       ]
      }
     ]
    },
    "u1a7": {
     "title": "7 · Daniel's profile",
     "note": "Present Simple, Present Perfect or Past Simple.",
     "type": "gap",
     "items": [
      {
       "q": "1. Daniel ___ (work) as a project manager for a solar energy company.",
       "answer": [
        "works",
        "is working"
       ]
      },
      {
       "q": "2. He ___ (study) engineering in Munich from 2009 to 2014.",
       "answer": [
        "studied"
       ]
      },
      {
       "q": "3. He ___ (manage) projects in four countries so far.",
       "answer": [
        "has managed",
        "'s managed"
       ]
      },
      {
       "q": "4. He ___ (join) his current company in 2019.",
       "answer": [
        "joined"
       ]
      },
      {
       "q": "5. He ___ (live) in Hamburg since 2017.",
       "answer": [
        "has lived",
        "'s lived",
        "has been living"
       ]
      },
      {
       "q": "6. Every month, he ___ (visit) construction sites.",
       "answer": [
        "visits"
       ]
      },
      {
       "q": "7. In 2015, he ___ (spend) six months in Chile.",
       "answer": [
        "spent"
       ]
      },
      {
       "q": "8. ___ you ever given a presentation in English?",
       "answer": [
        "have"
       ]
      }
     ]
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
       "q": "S: Excuse me, I don't ___. Is this seat free?",
       "answer": [
        "think we've met",
        "think we have met"
       ]
      },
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
     "audio": "1.2"
    },
    "u1a21": {
     "title": "17 · Episode 1: the big picture",
     "note": "Listen and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "1. Where did Hana and Tom meet?",
       "options": [
        "in London",
        "at the summit",
        "in Seoul"
       ],
       "answer": 1
      },
      {
       "q": "2. How well do Hana and Tom know each other?",
       "options": [
        "old colleagues",
        "they met a few minutes ago",
        "they are friends"
       ],
       "answer": 1
      },
      {
       "q": "3. Why does the conversation end?",
       "options": [
        "Hana has to make a call",
        "a session is starting",
        "Leo needs to leave"
       ],
       "answer": 1
      }
     ],
     "audio": "1.4"
    },
    "u1L2a": {
     "title": "2a · The welcome session",
     "note": "Listen. Complete the table: job, company / industry and city.",
     "type": "gap",
     "audio": "1.1",
     "items": [
      {
       "q": "Rania · Job → ___",
       "answer": [
        "accountant",
        "an accountant"
       ]
      },
      {
       "q": "Rania · Company / industry → ___",
       "answer": [
        "engineering company",
        "an engineering company",
        "engineering"
       ]
      },
      {
       "q": "Rania · City → ___",
       "answer": [
        "Cairo"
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
      },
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
      }
     ]
    },
    "u1L14": {
     "title": "14 · Sentence stress",
     "note": "Listen. Which word is stressed?",
     "type": "quiz",
     "audio": "1.3",
     "items": [
      {
       "q": "Nice to meet you.",
       "options": [
        "Nice",
        "meet",
        "you"
       ],
       "answer": 1
      },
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
     ]
    },
    "u1L15": {
     "title": "15 · Up or down?",
     "note": "Listen. Does the voice go up ↗ or down ↘ at the end?",
     "type": "quiz",
     "audio": "1.3b",
     "items": [
      {
       "q": "What brings you here?",
       "options": [
        "↗ up",
        "↘ down"
       ],
       "answer": 1
      },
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
     ]
    },
    "u1L22": {
     "title": "18 · Leo, Hana and Tom",
     "note": "Listen again and complete the table below.",
     "type": "gap",
     "audio": "1.4b",
     "items": [
      {
       "q": "Leo · Job → ___",
       "answer": [
        "marketing manager",
        "a marketing manager",
        "marketing"
       ]
      },
      {
       "q": "Leo · Industry → ___",
       "answer": [
        "food-tech",
        "food tech",
        "food-tech start-up",
        "a food-tech start-up",
        "food tech start-up",
        "plant-based snacks",
        "snacks",
        "food",
        "food industry"
       ]
      },
      {
       "q": "Leo · Extra detail → ___",
       "answer": [
        "launching in Asia",
        "launching in Asia later this year",
        "launch in Asia",
        "planning to launch in Asia",
        "plans to launch in Asia",
        "São Paulo",
        "sao paulo",
        "lives in São Paulo",
        "makes plant-based snacks"
       ]
      },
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
     ]
    },
    "u1a6": {
     "title": "6 · Which tense?",
     "note": "Look at sentences a–f in your book.",
     "type": "quiz",
     "items": [
      {
       "q": "Which sentences describe a current job or a regular activity?",
       "options": [
        "a and b",
        "c and d",
        "e and f"
       ],
       "answer": 0
      },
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
     ]
    },
    "u1a10": {
     "title": "10 · Ten minutes before the keynote",
     "note": "Read again and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "Where is Daniel's company based?",
       "options": [
        "Lisbon",
        "Hamburg",
        "Munich"
       ],
       "answer": 1
      },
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
     ]
    },
    "u1a11": {
     "title": "11 · Find the words",
     "note": "Write the word or phrase from the text.",
     "type": "gap",
     "items": [
      {
       "q": "becoming full of people → filling ___",
       "answer": [
        "up",
        "up fast"
       ]
      },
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
     ]
    },
    "u1a16": {
     "title": "21 · Marta's profile",
     "note": "What is the purpose of each part?",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Hello, I'm Marta Ruiz, a learning and development coordinator based in Valencia …”",
       "options": [
        "name, role and location",
        "current responsibilities",
        "past career history",
        "achievements",
        "interests and goals",
        "invitation to connect"
       ],
       "answer": 0
      },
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
       "q": "Purple: “Since then, I've created more than thirty digital courses …”",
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
       "q": "Red: “I'm particularly interested in how technology can support remote teams …”",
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
     ]
    },
    "u1a23": {
     "title": "19 · Which expressions do they use?",
     "note": "Did the speakers in Episode 1 use these expressions?",
     "type": "quiz",
     "audio": "1.4",
     "items": [
      {
       "q": "Do you mind if I join you?",
       "options": [
        "✓ Yes, they use it",
        "✗ No"
       ],
       "answer": 0
      },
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
     ]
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
   "card": "pages/card-u1.jpg"
  },
  {
   "short": "Unit 2",
   "title": "Workplace Communication",
   "goals": "choosing the right channel · making polite requests · asking for information · writing a clear email · leaving and answering voicemails",
   "icon": "mail",
   "pages": [
    {
     "img": "pages/p018.jpg?v=29d043c9",
     "label": "p. 18 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u2a1b"
      }
     ],
     "hd": "60b70b20",
     "vec": "fc9fed2b"
    },
    {
     "img": "pages/p019.jpg?v=7c5aa309",
     "label": "p. 19 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "2.1",
       "lex": "u2L2a"
      }
     ],
     "hd": "1c6a790b",
     "vec": "e6182d3b"
    },
    {
     "img": "pages/p020.jpg?v=c7068d2f",
     "label": "p. 20 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.3,
       "ex": "u2a3"
      }
     ],
     "hd": "bc0bd2b5",
     "vec": "9802832e"
    },
    {
     "img": "pages/p021.jpg?v=c378b9ed",
     "label": "p. 21 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u2a6"
      },
      {
       "x": 3.6,
       "y": 57,
       "ex": "u2a7"
      }
     ],
     "hd": "167fbc45",
     "vec": "924d2a6f"
    },
    {
     "img": "pages/p022.jpg?v=32080715",
     "label": "p. 22 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 79,
       "ex": "u2a9"
      },
      {
       "x": 96.4,
       "y": 25.1,
       "ex": "u2a10"
      },
      {
       "x": 96.4,
       "y": 50,
       "ex": "u2a11"
      }
     ],
     "hd": "fa8ec8fb",
     "vec": "a29af377"
    },
    {
     "img": "pages/p023.jpg?v=7412094e",
     "label": "p. 23 · Conversations & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 34,
       "audio": "2.2"
      },
      {
       "x": 3.6,
       "y": 38.6,
       "ex": "u2a12"
      },
      {
       "x": 96.4,
       "y": 34,
       "audio": "2.3",
       "lex": "u2L13"
      },
      {
       "x": 96.4,
       "y": 59.9,
       "audio": "2.3b"
      }
     ],
     "hd": "e3d9fd43",
     "vec": "36a79090"
    },
    {
     "img": "pages/p024.jpg?v=587e0d0e",
     "label": "p. 24 · Connected · Episode 2",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.3,
       "audio": "2.4"
      },
      {
       "x": 3.6,
       "y": 44.9,
       "ex": "u2a20"
      },
      {
       "x": 3.6,
       "y": 69.9,
       "audio": "2.4b",
       "lex": "u2L21"
      },
      {
       "x": 96.4,
       "y": 35.8,
       "ex": "u2a22"
      }
     ],
     "hd": "db19e47a",
     "vec": "432d7bef"
    },
    {
     "img": "pages/p025.jpg?v=e60f8b6c",
     "label": "p. 25 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 58,
       "ex": "u2a16"
      }
     ],
     "hd": "069b707f",
     "vec": "9f083dca"
    },
    {
     "img": "pages/p026.jpg?v=33f91758",
     "label": "p. 26 · Real-world task",
     "hd": "830ef677",
     "vec": "03f5f865"
    },
    {
     "img": "pages/p027.jpg?v=27d930f5",
     "label": "p. 27 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.4,
       "ex": "u2can"
      }
     ],
     "hd": "62e416b7",
     "vec": "8d4146d1"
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
     "src": "audio/2.2.mp3?v=eb060280",
     "script": "LEO: Verdeo Snacks, Leo Martins speaking.\nEMMA: Hello, Mr Martins. This is Emma Visser from Nordhaven Shipping. Tom Clarke gave me your number.\nLEO: Oh, hello. Please, call me Leo.\nEMMA: Thank you, Leo. I was wondering if you could help me. We're preparing a quote for your shipment to Busan.\nLEO: Of course. What do you need to know?\nEMMA: Could you tell me how many containers you need?\nLEO: Two for the first order.\nEMMA: Great. And do you know when the goods will be ready?\nLEO: I'm afraid I'm not sure yet. Can I get back to you on that?\nEMMA: No problem. Would you mind sending me an email when you know?\nLEO: Not at all. I'll do it by Friday.\nEMMA: Perfect. Thanks, Leo."
    },
    {
     "id": "2.3",
     "title": "Polite intonation",
     "src": "audio/2.3.mp3?v=0fc091da",
     "script": "Each request is said twice: once flat (bored) and once friendly (wide range). 1 Could you send me the file? (a flat, b friendly) · 2 Would you mind waiting a moment? (a friendly, b flat) · 3 Sorry, could you repeat that? (a friendly, b flat) · 4 Thanks so much! (a flat, b friendly)"
    },
    {
     "id": "2.3b",
     "title": "Polite intonation",
     "src": "audio/2.3b.mp3?v=01678b53",
     "script": "Each request is said twice: once flat (bored) and once friendly (wide range). 1 Could you send me the file? (a flat, b friendly) · 2 Would you mind waiting a moment? (a friendly, b flat) · 3 Sorry, could you repeat that? (a friendly, b flat) · 4 Thanks so much! (a flat, b friendly)"
    },
    {
     "id": "2.4",
     "title": "Connected · Ep. 2: You're on mute!",
     "src": "audio/2.4.mp3?v=e6a2fb49",
     "script": "HANA: Hi Leo! Can you hear me? … Leo? I think you're on mute.\nLEO: [laughs] Sorry! Is that better?\nHANA: Much better. Good morning – or good evening for me!\nLEO: Thanks for staying late, Hana. I know it's eight o'clock in Seoul.\nHANA: No problem. So, I've read your email. You'd like a marketing assistant, right?\nLEO: Exactly. Could you tell me how long the process usually takes?\nHANA: Usually about six weeks. Two weeks to find candidates, then the interviews.\nLEO: Six weeks … That's fine. Our launch is in September.\nHANA: OK. I was wondering if you could send me a short job description. Nothing long, just the main responsibilities.\nLEO: Sure. Would Wednesday be OK?\nHANA: Wednesday is perfect. And do you know if the person will work from the office or from home?\nLEO: Good question. Probably three days in the office. Can I get back to you on that?\nHANA: Of course. Oh – someone wants to join the call. It's Tom!\nTOM: Hi both! Sorry to interrupt. Hana, I saw your message about the logistics event. Would you mind sending me the link?\nHANA: Not at all. I'll put it in the chat now.\nTOM: Thanks. And Leo, did you get my voicemail?\nLEO: I did, Tom. Sorry, I haven't had time to reply. I'll email you the delivery dates tomorrow, I promise.\nTOM: No worries. Right, I'll let you two continue. Bye!\nHANA: Bye, Tom. So, Leo, let's touch base again next Friday?\nLEO: Perfect. Same time?\nHANA: Same time. And Leo – this time, check your microphone!\nLEO: [laughs] I will. Thanks, Hana. Bye!"
    },
    {
     "id": "2.4b",
     "title": "Connected · Ep. 2: You're on mute!",
     "src": "audio/2.4b.mp3?v=bc48022b",
     "script": "HANA: Hi Leo! Can you hear me? … Leo? I think you're on mute.\nLEO: [laughs] Sorry! Is that better?\nHANA: Much better. Good morning – or good evening for me!\nLEO: Thanks for staying late, Hana. I know it's eight o'clock in Seoul.\nHANA: No problem. So, I've read your email. You'd like a marketing assistant, right?\nLEO: Exactly. Could you tell me how long the process usually takes?\nHANA: Usually about six weeks. Two weeks to find candidates, then the interviews.\nLEO: Six weeks … That's fine. Our launch is in September.\nHANA: OK. I was wondering if you could send me a short job description. Nothing long, just the main responsibilities.\nLEO: Sure. Would Wednesday be OK?\nHANA: Wednesday is perfect. And do you know if the person will work from the office or from home?\nLEO: Good question. Probably three days in the office. Can I get back to you on that?\nHANA: Of course. Oh – someone wants to join the call. It's Tom!\nTOM: Hi both! Sorry to interrupt. Hana, I saw your message about the logistics event. Would you mind sending me the link?\nHANA: Not at all. I'll put it in the chat now.\nTOM: Thanks. And Leo, did you get my voicemail?\nLEO: I did, Tom. Sorry, I haven't had time to reply. I'll email you the delivery dates tomorrow, I promise.\nTOM: No worries. Right, I'll let you two continue. Bye!\nHANA: Bye, Tom. So, Leo, let's touch base again next Friday?\nLEO: Perfect. Same time?\nHANA: Same time. And Leo – this time, check your microphone!\nLEO: [laughs] I will. Thanks, Hana. Bye!"
    }
   ],
   "exercises": {
    "u2a1b": {
     "title": "1b · What does each message ask for?",
     "note": "1 information about recruitment · 2 a document · 3 a call back · 4 a reminder about a meeting. Write the number.",
     "type": "gap",
     "items": [
      {
       "q": "Message A ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "Message B ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "Message C ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "Message D ___",
       "answer": [
        "4"
       ]
      }
     ]
    },
    "u2a3": {
     "title": "3 · Complete the messages",
     "note": "Use the correct form of expressions from the table above.",
     "type": "gap",
     "items": [
      {
       "q": "1. Hi Ana, I've ___ the new price list. Let me know if anything is missing.",
       "answer": [
        "attached"
       ]
      },
      {
       "q": "2. Sorry for the delay – I'll ___ to you by Thursday.",
       "answer": [
        "get back"
       ]
      },
      {
       "q": "3. Could you ___ me in the loop? I'd like to know how the launch is going.",
       "answer": [
        "keep"
       ]
      },
      {
       "q": "4. Emma hasn't sent the quote yet. I'll ___ her up this afternoon.",
       "answer": [
        "chase"
       ]
      },
      {
       "q": "5. The meeting is on Monday. I'll ___ on Sunday evening so nobody forgets.",
       "answer": [
        "send a reminder",
        "send everyone a reminder",
        "send a reminder to everyone"
       ]
      }
     ]
    },
    "u2a7": {
     "title": "7 · Make it more polite",
     "note": "Write the full question or request. Punctuation doesn't matter.",
     "type": "gap",
     "items": [
      {
       "q": "1. Where is the meeting room? → ___",
       "answer": [
        "could you tell me where the meeting room is",
        "can you tell me where the meeting room is",
        "do you know where the meeting room is",
        "would you mind telling me where the meeting room is",
        "i was wondering where the meeting room is",
        "i'd like to know where the meeting room is",
        "i would like to know where the meeting room is"
       ]
      },
      {
       "q": "2. Has Tom sent the quote? → ___",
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
       "q": "3. When does the delivery arrive? → ___",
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
       "q": "4. Call me back. → ___",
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
       "q": "5. Check the figures. → ___",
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
       "q": "6. Can you help me? → ___",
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
     ]
    },
    "u2a9": {
     "title": "9 · Reading for gist",
     "note": "Which sentence is the best summary of Text 2.1?",
     "type": "quiz",
     "items": [
      {
       "q": "The best summary is …",
       "options": [
        "Email is always better than chat.",
        "Each channel is good for different kinds of messages.",
        "People send too many messages at work."
       ],
       "answer": 1
      }
     ]
    },
    "u2a10": {
     "title": "10 · True or false?",
     "note": "Read Text 2.1 again.",
     "type": "quiz",
     "items": [
      {
       "q": "1. Most communication problems are caused by grammar mistakes.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "2. Email is good for people in other time zones.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "3. Chat messages are easy to find later.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "4. After a call, it is a good idea to send a summary.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "5. The writer thinks difficult feedback should be given by email.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ]
    },
    "u2a12": {
     "title": "12 · A call from Nordhaven",
     "note": "Complete the call. Then listen and check.",
     "type": "gap",
     "items": [
      {
       "q": "E: Thank you, Leo. (1) ___ help me.",
       "answer": [
        "i was wondering if you could"
       ]
      },
      {
       "q": "E: (2) ___ how many containers you need?",
       "answer": [
        "could you tell me"
       ]
      },
      {
       "q": "E: Great. And (3) ___ when the goods will be ready?",
       "answer": [
        "do you know"
       ]
      },
      {
       "q": "L: (4) ___ I'm not sure yet.",
       "answer": [
        "i'm afraid",
        "i am afraid"
       ]
      },
      {
       "q": "E: (5) ___. Would you mind sending me an email when you know?",
       "answer": [
        "no problem"
       ]
      },
      {
       "q": "L: (6) ___. I'll do it by Friday.",
       "answer": [
        "not at all"
       ]
      }
     ],
     "audio": "2.2"
    },
    "u2a20": {
     "title": "17 · Episode 2: You're on mute!",
     "note": "Listen and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "1. Leo thanks Hana for …",
       "options": [
        "staying late",
        "sending the link",
        "reading his email"
       ],
       "answer": 0
      },
      {
       "q": "2. The recruitment process usually takes about …",
       "options": [
        "two weeks",
        "six weeks",
        "three months"
       ],
       "answer": 1
      },
      {
       "q": "3. Tom joins the call because he wants …",
       "options": [
        "a link",
        "a job",
        "the delivery dates"
       ],
       "answer": 0
      }
     ],
     "audio": "2.4"
    },
    "u2a22": {
     "title": "19 · Who says it?",
     "note": "Write L (Leo), H (Hana) or T (Tom).",
     "type": "gap",
     "items": [
      {
       "q": "1. Could you tell me how long the process usually takes? ___",
       "answer": [
        "l"
       ]
      },
      {
       "q": "2. I was wondering if you could send me a short job description. ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "3. Can I get back to you on that? ___",
       "answer": [
        "l"
       ]
      },
      {
       "q": "4. Would you mind sending me the link? ___",
       "answer": [
        "t"
       ]
      },
      {
       "q": "5. Not at all. I'll put it in the chat now. ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "6. Let's touch base again next Friday. ___",
       "answer": [
        "h"
       ]
      }
     ]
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
     "title": "13–14 · Polite intonation",
     "note": "Listen. Which version sounds friendly?",
     "type": "quiz",
     "audio": "2.3",
     "items": [
      {
       "q": "1. Could you send me the file?",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "2. Would you mind waiting a moment?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "3. Sorry, could you repeat that?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "4. Thanks so much!",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "A friendly voice …",
       "options": [
        "stays flat",
        "goes up and down more",
        "is very fast"
       ],
       "answer": 1
      }
     ]
    },
    "u2L21": {
     "title": "18 · Hana's notes",
     "note": "Listen again and complete Hana's notes.",
     "type": "gap",
     "audio": "2.4b",
     "items": [
      {
       "q": "Leo sends the job description on → ___",
       "answer": [
        "Wednesday",
        "on Wednesday"
       ]
      },
      {
       "q": "Office or home? → ___",
       "answer": [
        "probably three days in the office",
        "three days in the office",
        "3 days in the office",
        "three days office",
        "three days at the office",
        "office three days",
        "probably three days"
       ]
      },
      {
       "q": "Next call → ___",
       "answer": [
        "next Friday",
        "next Friday, same time",
        "next Friday same time",
        "Friday",
        "Friday, same time",
        "next friday at the same time"
       ]
      }
     ]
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
     "note": "Example: a series of emails on one topic (paragraph 2) = thread. Write the word from the text.",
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
     ]
    },
    "u2a16": {
     "title": "21 · Leo's email",
     "note": "What is the purpose of each part?",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Subject: Marketing assistant – candidate profiles by 15 May?”",
       "options": [
        "a clear subject line",
        "greeting and closing",
        "context: why you are writing",
        "the request and the deadline",
        "details of the request",
        "offer of help"
       ],
       "answer": 0
      },
      {
       "q": "Grey: “Dear Hana,” … “Best regards, Leo Martins”",
       "options": [
        "a clear subject line",
        "greeting and closing",
        "context: why you are writing",
        "the request and the deadline",
        "details of the request",
        "offer of help"
       ],
       "answer": 1
      },
      {
       "q": "Teal: “Thank you for your call yesterday …”",
       "options": [
        "a clear subject line",
        "greeting and closing",
        "context: why you are writing",
        "the request and the deadline",
        "details of the request",
        "offer of help"
       ],
       "answer": 2
      },
      {
       "q": "Amber: “… Could you send me three or four candidate profiles by 15 May?”",
       "options": [
        "a clear subject line",
        "greeting and closing",
        "context: why you are writing",
        "the request and the deadline",
        "details of the request",
        "offer of help"
       ],
       "answer": 3
      },
      {
       "q": "Purple: “Ideally, candidates should speak Korean and English …”",
       "options": [
        "a clear subject line",
        "greeting and closing",
        "context: why you are writing",
        "the request and the deadline",
        "details of the request",
        "offer of help"
       ],
       "answer": 4
      },
      {
       "q": "Red: “If you need any more information, please let me know.”",
       "options": [
        "a clear subject line",
        "greeting and closing",
        "context: why you are writing",
        "the request and the deadline",
        "details of the request",
        "offer of help"
       ],
       "answer": 5
      }
     ]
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
   "card": "pages/card-u2.jpg"
  },
  {
   "short": "Unit 3",
   "title": "Company & Roles",
   "goals": "describing a company · explaining departments and roles · talking about current projects · giving a company tour · describing processes",
   "icon": "building",
   "pages": [
    {
     "img": "pages/p028.jpg?v=70c08d45",
     "label": "p. 28 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u3a1b"
      }
     ],
     "hd": "60fc6273",
     "vec": "27121355"
    },
    {
     "img": "pages/p029.jpg?v=9a9d20f0",
     "label": "p. 29 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "3.1",
       "lex": "u3L2a"
      }
     ],
     "hd": "580583f4",
     "vec": "c9e2bdb9"
    },
    {
     "img": "pages/p030.jpg?v=d0ebfe47",
     "label": "p. 30 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 53.7,
       "ex": "u3a3"
      },
      {
       "x": 96.4,
       "y": 34.4,
       "ex": "u3a4"
      }
     ],
     "hd": "1dd3b8bf",
     "vec": "243c4d05"
    },
    {
     "img": "pages/p031.jpg?v=a04c48e3",
     "label": "p. 31 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u3a6"
      },
      {
       "x": 3.6,
       "y": 49.2,
       "ex": "u3a7"
      }
     ],
     "hd": "8c536495",
     "vec": "6027bcbd"
    },
    {
     "img": "pages/p032.jpg?v=83092208",
     "label": "p. 32 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.2,
       "ex": "u3a9"
      },
      {
       "x": 96.4,
       "y": 27.1,
       "ex": "u3a10"
      }
     ],
     "hd": "a6ceef64",
     "vec": "f9710e03"
    },
    {
     "img": "pages/p033.jpg?v=c8c455ad",
     "label": "p. 33 · Functional language",
     "hotspots": [
      {
       "x": 3.6,
       "y": 34.8,
       "ex": "u3a12"
      },
      {
       "x": 96.4,
       "y": 34.8,
       "audio": "3.2",
       "lex": "u3L14"
      },
      {
       "x": 96.4,
       "y": 49.5,
       "audio": "3.2b",
       "lex": "u3L15"
      }
     ],
     "hd": "89001242",
     "vec": "967716ba"
    },
    {
     "img": "pages/p034.jpg?v=c0418a59",
     "label": "p. 34 · Connected · Ep. 3",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.9,
       "audio": "3.3"
      },
      {
       "x": 3.6,
       "y": 52.5,
       "ex": "u3a20"
      },
      {
       "x": 3.6,
       "y": 62,
       "audio": "3.3b"
      },
      {
       "x": 3.6,
       "y": 66.6,
       "ex": "u3a21"
      },
      {
       "x": 96.4,
       "y": 41.8,
       "ex": "u3a22"
      }
     ],
     "hd": "9178e91a",
     "vec": "c905b010"
    },
    {
     "img": "pages/p035.jpg?v=fd531834",
     "label": "p. 35 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 56.5,
       "ex": "u3a16"
      }
     ],
     "hd": "d4c1d8fc",
     "vec": "e8370eff"
    },
    {
     "img": "pages/p036.jpg?v=e0940f4f",
     "label": "p. 36 · Real-world task",
     "hd": "4cec7701",
     "vec": "d9fe8aaf"
    },
    {
     "img": "pages/p037.jpg?v=7b68669e",
     "label": "p. 37 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 62.7,
       "ex": "u3can"
      }
     ],
     "hd": "5d78a417",
     "vec": "00ca943b"
    },
    {
     "img": "pages/p038.jpg?v=a9d74fa9",
     "label": "p. 38 · Review 1 · Game",
     "hd": "c9d4887c",
     "vec": "6cfa70d1"
    },
    {
     "img": "pages/p039.jpg?v=7f1783a8",
     "label": "p. 39 · Review 1 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "r1a2"
      },
      {
       "x": 96.4,
       "y": 13.4,
       "audio": "R1"
      },
      {
       "x": 96.4,
       "y": 18,
       "ex": "r1a4"
      },
      {
       "x": 96.4,
       "y": 41.3,
       "ex": "r1a5"
      }
     ],
     "hd": "dcdfd711",
     "vec": "23445b77"
    },
    {
     "img": "pages/p040.jpg?v=1b8a6c48",
     "label": "p. 40 · Review 1 · Mediation",
     "hd": "e56cee26",
     "vec": "c98889e3"
    },
    {
     "img": "pages/p041.jpg?v=f38d1e88",
     "label": "p. 41 · Review 1 · Culture",
     "hd": "1469f9fa",
     "vec": "0b5e99c6"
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
     "src": "audio/3.3.mp3?v=160711f2",
     "script": "LEO: Hana, Tom – welcome to Verdeo! How was the flight?\nHANA: Long! But I'm very happy to be here.\nTOM: Me too. This building is amazing, Leo.\nLEO: Thanks. We moved here two years ago, when the company started growing really fast. Come on, let me show you around. This way, please.\nLEO: So, on your left you can see the marketing area. This is where the magic happens! The team is working on the campaign for Korea at the moment – they're designing the new packaging.\nHANA: How many people work in marketing?\nLEO: Twenty-two. Most of them are under thirty. … OK, through here is the lab. All our new flavours are tested here first – by our own team, before customers see them.\nTOM: Do you get to taste them?\nLEO: [laughs] Every Friday. It's the best part of my job. … And this is the canteen. Lunch is free for everyone – the CEO thinks it's important that people from different departments eat together.\nHANA: That's interesting. Candidates in Seoul always ask about the company culture. Can I take some photos for them?\nLEO: Of course – but not in the lab or in production, I'm afraid. Food safety rules.\nHANA: No problem.\nLEO: Finally, the warehouse. Tom, I'd like you to meet Diego. He's in charge of logistics.\nDIEGO: Hi Tom! Great to meet you in person at last.\nTOM: You too, Diego. I've got lots of questions about the shipment.\nDIEGO: And I've got lots of answers. Coffee first?\nLEO: Good idea. Hana, shall we go and meet Helena from HR? She's waiting for us upstairs.\nHANA: Perfect. Lead the way!"
    },
    {
     "id": "3.3b",
     "title": "Connected · Ep. 3: Welcome to Verdeo",
     "src": "audio/3.3b.mp3?v=d1d48dd4",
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
     "eg": "How old is the company? → <b>It was founded in 2018, so it's eight years old.</b>"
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
        "makes",
        "is making"
       ],
       "answer": 0
      },
      {
       "q": "At the moment, the company ___ very fast.",
       "options": [
        "grows",
        "is growing"
       ],
       "answer": 1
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
     "eg": "Diego <b>organises</b> deliveries to supermarkets every day."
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
       "q": "I'd like you to ___ Rafael.",
       "answer": [
        "meet"
       ]
      },
      {
       "q": "He's ___ the Asia budget.",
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
     "eg": "Let me show you (1) <b>around</b>."
    },
    "u3a20": {
     "title": "17 · The tour",
     "note": "Number the places in the order they visit them (1–4).",
     "type": "gap",
     "audio": "3.3",
     "items": [
      {
       "q": "the marketing area → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "the lab → ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "the canteen → ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "the warehouse → ___",
       "answer": [
        "4"
       ]
      }
     ]
    },
    "u3a21": {
     "title": "18 · True or false?",
     "note": "Listen again. True or false?",
     "type": "gap",
     "audio": "3.3b",
     "items": [
      {
       "q": "___ Verdeo moved into this building two years ago.",
       "answer": [
        "T",
        "True"
       ]
      },
      {
       "q": "___ The marketing team is designing the packaging for Korea.",
       "answer": [
        "T",
        "True"
       ]
      },
      {
       "q": "___ New flavours are tested by customers in the lab.",
       "answer": [
        "F",
        "False"
       ]
      },
      {
       "q": "___ Hana wants to know about the company culture.",
       "answer": [
        "T",
        "True"
       ]
      },
      {
       "q": "___ Helena is waiting for them in the canteen.",
       "answer": [
        "F",
        "False"
       ]
      }
     ]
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
       "q": "They're ___ on the campaign for Korea at the moment.",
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
       "q": "Date: ___",
       "answer": [
        "monday 2 june",
        "2 june",
        "monday the second of june",
        "2nd june",
        "june 2",
        "monday 2nd june",
        "monday june 2"
       ]
      },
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
     ]
    },
    "r1a5": {
     "title": "Review 1 · 5 · Language check",
     "note": "Write the correct sentence. Punctuation doesn't matter.",
     "type": "gap",
     "items": [
      {
       "q": "1. I work here since 2019. → ___",
       "answer": [
        "i have worked here since 2019",
        "i've worked here since 2019",
        "i have been working here since 2019",
        "i've been working here since 2019"
       ]
      },
      {
       "q": "2. Could you tell me where is the lab? → ___",
       "answer": [
        "could you tell me where the lab is",
        "can you tell me where the lab is"
       ]
      },
      {
       "q": "3. She is working in Finance for six years. → ___",
       "answer": [
        "she has worked in finance for six years",
        "she's worked in finance for six years",
        "she has been working in finance for six years",
        "she's been working in finance for six years"
       ]
      },
      {
       "q": "4. Would you mind to call me back? → ___",
       "answer": [
        "would you mind calling me back",
        "would you mind calling me back please"
       ]
      },
      {
       "q": "5. The bars are pack by machines. → ___",
       "answer": [
        "the bars are packed by machines",
        "the bars are packed by machine",
        "the bars are packed by a machine"
       ]
      },
      {
       "q": "6. We are needing a new assistant. → ___",
       "answer": [
        "we need a new assistant",
        "we are looking for a new assistant",
        "we're looking for a new assistant"
       ]
      },
      {
       "q": "7. Do you know does Tom speak Portuguese? → ___",
       "answer": [
        "do you know if tom speaks portuguese",
        "do you know whether tom speaks portuguese",
        "could you tell me if tom speaks portuguese",
        "could you tell me whether tom speaks portuguese"
       ]
      },
      {
       "q": "8. Diego is responsible of logistics. → ___",
       "answer": [
        "diego is responsible for logistics"
       ]
      },
      {
       "q": "9. What do you do at the moment? → What ___ at the moment?",
       "answer": [
        "are you doing",
        "are you working on"
       ]
      },
      {
       "q": "10. What is your work? → What ___?",
       "answer": [
        "do you do"
       ]
      }
     ]
    },
    "u3L2a": {
     "title": "2a · Who does what?",
     "note": "Four Verdeo employees talk about their jobs. Listen and complete the table below. Row A is an example.",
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
       "q": "Where do the ingredients come from?",
       "options": [
        "small family farms in Minas Gerais and Paraná",
        "Korea",
        "a supermarket in São Paulo"
       ],
       "answer": 0
      },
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
        "honey",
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
     ]
    },
    "u3a16": {
     "title": "21 · Nordhaven's profile",
     "note": "What is the content of each part?",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Nordhaven Shipping is a family-owned logistics company based in Rotterdam …”",
       "options": [
        "overview: what and where",
        "history",
        "products and services",
        "people and structure",
        "current projects",
        "values and contact"
       ],
       "answer": 0
      },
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
       "q": "Purple: “We have 850 employees in 12 offices …”",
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
     ]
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
       "q": "What is in the first order?",
       "options": [
        "two containers of snack bars – about 38,000 boxes",
        "one container of crackers",
        "38 boxes of samples"
       ],
       "answer": 0
      },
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
     ]
    }
   },
   "card": "pages/card-u3.jpg"
  },
  {
   "short": "Unit 4",
   "title": "Meetings",
   "goals": "preparing an agenda · giving and asking for opinions · agreeing and disagreeing politely · interrupting · summarising action points",
   "icon": "table",
   "pages": [
    {
     "img": "pages/p042.jpg?v=315991ec",
     "label": "p. 42 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u4a1b"
      }
     ],
     "hd": "8891fc8e",
     "vec": "8a8fb164"
    },
    {
     "img": "pages/p043.jpg?v=40d3a70a",
     "label": "p. 43 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "4.1",
       "lex": "u4L2a"
      }
     ],
     "hd": "a15a3f10",
     "vec": "019f1341"
    },
    {
     "img": "pages/p044.jpg?v=5a3ef87d",
     "label": "p. 44 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u4a3"
      },
      {
       "x": 96.4,
       "y": 38.5,
       "ex": "u4a4"
      }
     ],
     "hd": "f1bb058a",
     "vec": "457d07e9"
    },
    {
     "img": "pages/p045.jpg?v=c0e208f0",
     "label": "p. 45 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u4a6"
      },
      {
       "x": 3.6,
       "y": 51.3,
       "ex": "u4a7"
      }
     ],
     "hd": "3aa3f078",
     "vec": "98c673e5"
    },
    {
     "img": "pages/p046.jpg?v=65a1e021",
     "label": "p. 46 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 71.2,
       "ex": "u4a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u4a10"
      },
      {
       "x": 96.4,
       "y": 52.5,
       "ex": "u4a11"
      }
     ],
     "hd": "f5c87cf5",
     "vec": "17d19b13"
    },
    {
     "img": "pages/p047.jpg?v=c3b273da",
     "label": "p. 47 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 42.1,
       "audio": "4.2"
      },
      {
       "x": 3.6,
       "y": 46.7,
       "ex": "u4a12"
      },
      {
       "x": 96.4,
       "y": 42.1,
       "audio": "4.3"
      },
      {
       "x": 96.4,
       "y": 46.7,
       "ex": "u4L13"
      },
      {
       "x": 96.4,
       "y": 64.7,
       "audio": "4.3b"
      }
     ],
     "hd": "8fbdc58c",
     "vec": "782e1fbd"
    },
    {
     "img": "pages/p048.jpg?v=a54be6d4",
     "label": "p. 48 · Connected · Ep. 4",
     "hotspots": [
      {
       "x": 3.6,
       "y": 50.6,
       "audio": "4.4"
      },
      {
       "x": 3.6,
       "y": 55.2,
       "ex": "u4a20"
      },
      {
       "x": 3.6,
       "y": 67.7,
       "audio": "4.4b"
      },
      {
       "x": 3.6,
       "y": 72.3,
       "ex": "u4a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u4a22"
      }
     ],
     "hd": "b83618d2",
     "vec": "e4f22258"
    },
    {
     "img": "pages/p049.jpg?v=adfd3208",
     "label": "p. 49 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 53.4,
       "ex": "u4a16"
      }
     ],
     "hd": "2653e905",
     "vec": "771437b1"
    },
    {
     "img": "pages/p050.jpg?v=34321882",
     "label": "p. 50 · Real-world task",
     "hd": "df408b4d",
     "vec": "d7986ccf"
    },
    {
     "img": "pages/p051.jpg?v=b397fa52",
     "label": "p. 51 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.9,
       "ex": "u4can"
      }
     ],
     "hd": "0b419bb0",
     "vec": "5173ba3a"
    }
   ],
   "tracks": [
    {
     "id": "4.1",
     "title": "Meetings at Verdeo",
     "src": "",
     "script": "ANA: I'm Ana, from Production. Every morning at seven we have a stand-up meeting on the factory floor – ten minutes, no chairs. It works well, but the problem is the noise from the machines. Sometimes the people at the back can't hear a thing.\nRAFAEL: Rafael, from Finance. Once a month I organise the budget review with all the department heads. It's important, but it always runs over time. Last month it took nearly three hours, because people didn't read the figures before the meeting.\nHELENA: I'm Helena, from HR. We have a lot of hybrid meetings now – every week, I'd say – with some people in the room and some people at home. The biggest problem is the sound. The people at home often can't hear the people in the room.\nLEO: Hi, Leo here. In Marketing we have a team meeting every Friday morning. Twelve people, one hour. The problem is that the same three people talk all the time – and we never reach a decision!"
    },
    {
     "id": "4.2",
     "title": "Leo's team meeting",
     "src": "",
     "script": "LEO: So, the packaging for Korea. What do you think, Bia?\nBIA: I think we should use green. It's our brand colour and –\nCAIO: Sorry. Can I just come in here? In Korea, green is everywhere on snacks.\nBIA: Could I just finish? Green shows that the bars are plant-based.\nCAIO: I see what you mean, but we need to stand out on the shelf.\nLEO: That's a good point. Why don't we test two designs with Korean customers?\nBIA: OK. So, to sum up: two designs, one online test, then we decide."
    },
    {
     "id": "4.3",
     "title": "Stress for contrast",
     "src": "",
     "script": "1 A: Is the launch in September? B: No, it's in NOVEMBER.\n2 A: So we need two influencers? B: No, we need THREE.\n3 A: Is Marina taking the minutes? B: No, RAFAEL is taking them.\n4 A: Should we test it in Seoul? B: No, we should test it ONLINE."
    },
    {
     "id": "4.3b",
     "title": "Stress for contrast",
     "src": "",
     "script": "1 A: Is the launch in September? B: No, it's in NOVEMBER.\n2 A: So we need two influencers? B: No, we need THREE.\n3 A: Is Marina taking the minutes? B: No, RAFAEL is taking them.\n4 A: Should we test it in Seoul? B: No, we should test it ONLINE."
    },
    {
     "id": "4.4",
     "title": "Connected · Ep. 4: Any other business?",
     "src": "",
     "script": "MARINA: Good morning, everyone. Let's get started – we've got a lot to cover. Rafael is taking the minutes, and Hana is joining us from Seoul. Can you hear us, Hana?\nHANA: Loud and clear. Good evening from Seoul!\nMARINA: Great. First point: the launch. Leo, what do you think?\nLEO: Well, I think we should launch in all of Korea in September. The market is ready, and –\nRAFAEL: Sorry to interrupt, but that's a lot of money. The budget isn't enough for the whole country.\nLEO: I see what you mean, but if we wait, our competitors might get there first.\nMARINA: Hmm. I don't think we should rush. How about launching in Seoul first, in November? Then we can see how it goes.\nLEO: OK … Seoul in November. That could work.\nMARINA: Good. Second point: influencers. Rafael?\nRAFAEL: Leo wants three influencers. In my opinion, we should start with one. We don't know yet if it works in Korea.\nLEO: Could I just add something? One influencer for one month is fine – as a test.\nMARINA: Perfect. One influencer, one month, then we decide. Hana, the recruitment update?\nHANA: Yes. I've started the search for the marketing assistant. Good candidates take time in Seoul, so I'd like to do the interviews in October. Leo, could you join them?\nLEO: Absolutely.\nMARINA: Great. So, to sum up: we launch in Seoul in November, we test one influencer, and Hana does the interviews in October. Action points: Leo, the influencer proposal by Friday. Rafael, a new budget by Wednesday. Hana, the interviews. Is there any other business?\nLEO: Er, yes, actually. There's a big food trade fair in Busan in October. I think I should go. We could meet distributors and –\nMARINA: Busan? … Write me a one-page proposal. If the numbers work, you can go.\nLEO: Thank you!\nMARINA: Right, that's it. Thanks, everyone – and we finished on time!"
    },
    {
     "id": "4.4b",
     "title": "Connected · Ep. 4: Any other business?",
     "src": "",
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
     "type": "quiz",
     "items": [
      {
       "q": "Ana's stand-up meetings are …",
       "options": [
        "every morning at seven",
        "every Friday",
        "once a month"
       ],
       "answer": 0
      },
      {
       "q": "What is the problem in Ana's meetings?",
       "options": [
        "People arrive late.",
        "The noise from the machines.",
        "They are too long."
       ],
       "answer": 1
      },
      {
       "q": "Why did Rafael's last budget review take nearly three hours?",
       "options": [
        "The CEO was late.",
        "The internet stopped working.",
        "People didn't read the figures before the meeting."
       ],
       "answer": 2
      },
      {
       "q": "In Helena's hybrid meetings, the problem is …",
       "options": [
        "the sound",
        "the agenda",
        "the room"
       ],
       "answer": 0
      },
      {
       "q": "How many people are in Leo's Friday meeting?",
       "options": [
        "three",
        "twelve",
        "twenty-two"
       ],
       "answer": 1
      },
      {
       "q": "What is the problem in Leo's meeting?",
       "options": [
        "It starts too early.",
        "Nobody comes.",
        "The same people talk and they never reach a decision."
       ],
       "answer": 2
      }
     ],
     "note": "Listen to the four people and choose the correct answer.",
     "audio": "4.1"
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
       "q": "We didn't ___ a decision on the budget.",
       "answer": [
        "reach",
        "make"
       ]
      },
      {
       "q": "Marina wants to ___ it until next week.",
       "answer": [
        "postpone",
        "put off"
       ]
      },
      {
       "q": "I took the ___ – they're in the shared folder.",
       "answer": [
        "minutes"
       ]
      },
      {
       "q": "Please read your ___ points before Friday.",
       "answer": [
        "action"
       ]
      },
      {
       "q": "Next time, let's ___ to the agenda!",
       "answer": [
        "stick"
       ]
      }
     ],
     "eg": "Our meeting yesterday <b>ran</b> over time again."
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
     "title": "7 · Modals for opinions and suggestions",
     "type": "quiz",
     "items": [
      {
       "q": "___ start with the budget?",
       "options": [
        "Why don't we",
        "Why we don't"
       ],
       "answer": 0
      },
      {
       "q": "How about ___ the meeting to Thursday?",
       "options": [
        "to move",
        "moving"
       ],
       "answer": 1
      },
      {
       "q": "The launch ___ be in September, but we aren't sure yet.",
       "options": [
        "might",
        "must"
       ],
       "answer": 0
      },
      {
       "q": "We ___ decide today – there's no hurry.",
       "options": [
        "mustn't",
        "don't have to"
       ],
       "answer": 1
      },
      {
       "q": "___ I take the minutes today?",
       "options": [
        "Shall",
        "Will"
       ],
       "answer": 0
      },
      {
       "q": "I think we ___ try a 15-minute stand-up instead.",
       "options": [
        "could",
        "can to"
       ],
       "answer": 0
      }
     ],
     "eg": "We <b>should</b> send the agenda the day before."
    },
    "u4a9": {
     "title": "9 · Fewer, shorter, better",
     "type": "gap",
     "items": [
      {
       "q": "No agenda, no meeting → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "Keep it short → paragraph ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "Everyone speaks → paragraph ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "Always end with tasks → paragraph ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–E).",
     "eg": "The problem → paragraph <b>A</b>"
    },
    "u4a10": {
     "title": "10 · How Verdeo fixed its meetings",
     "type": "quiz",
     "items": [
      {
       "q": "What was the problem with Verdeo's meetings a year ago?",
       "options": [
        "There were too few meetings.",
        "They started late, ran over time and ended without a decision.",
        "Nobody came to them."
       ],
       "answer": 1
      },
      {
       "q": "What can people do if there is no agenda?",
       "options": [
        "decline the invitation",
        "chair the meeting",
        "write the agenda themselves"
       ],
       "answer": 0
      },
      {
       "q": "Why do production teams stand up?",
       "options": [
        "There are no chairs in the factory.",
        "It's healthy.",
        "Nobody wants to talk for too long."
       ],
       "answer": 2
      },
      {
       "q": "Why does the most senior person speak last?",
       "options": [
        "Junior staff won't share their ideas if the CEO has already decided.",
        "The CEO is always late.",
        "It is a rule in Brazil."
       ],
       "answer": 0
      },
      {
       "q": "What has changed since the experiment?",
       "options": [
        "There are no long meetings now.",
        "Meeting time is down by 40% and decisions are made faster.",
        "All meetings are online."
       ],
       "answer": 1
      }
     ]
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
       "q": "Sorry. ___? In Korea, green is everywhere on snacks.",
       "answer": [
        "can i just come in here"
       ]
      },
      {
       "q": "___? Green shows that the bars are plant-based.",
       "answer": [
        "could i just finish"
       ]
      },
      {
       "q": "___, but we need to stand out on the shelf.",
       "answer": [
        "i see what you mean"
       ]
      },
      {
       "q": "___. Why don't we test two designs?",
       "answer": [
        "that's a good point",
        "that is a good point"
       ]
      },
      {
       "q": "OK. So, ___: two designs, one online test, then we decide.",
       "answer": [
        "to sum up"
       ]
      }
     ],
     "note": "I see what you mean · Can I just come in here · What do you think · Could I just finish · That's a good point · to sum up",
     "audio": "4.2",
     "eg": "So, the packaging for Korea. <b>What do you think</b>, Bia?"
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
       "q": "Green: “We agreed to launch in Seoul first …”",
       "options": [
        "decisions",
        "next meeting",
        "closing",
        "greeting and purpose",
        "who does what, when"
       ],
       "answer": 0
      },
      {
       "q": "Orange: “Action points · Leo: send the influencer proposal …”",
       "options": [
        "decisions",
        "next meeting",
        "closing",
        "greeting and purpose",
        "who does what, when"
       ],
       "answer": 4
      },
      {
       "q": "Purple: “Our next meeting is on Tuesday 20 May …”",
       "options": [
        "decisions",
        "next meeting",
        "closing",
        "greeting and purpose",
        "who does what, when"
       ],
       "answer": 1
      },
      {
       "q": "Grey: “Please let me know if I've missed anything …”",
       "options": [
        "decisions",
        "next meeting",
        "closing",
        "greeting and purpose",
        "who does what, when"
       ],
       "answer": 2
      }
     ],
     "eg": "Blue: “Hi everyone, thanks for a really useful meeting …” → <b>greeting and purpose</b>"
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
       "q": "to launch in Seoul first, in November",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 0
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
       "q": "to interview candidates in October",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "to hire two marketing assistants",
       "options": [
        "Yes, they decide this",
        "No"
       ],
       "answer": 1
      }
     ],
     "audio": "4.4"
    },
    "u4a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Marina says yes to the Busan trip straight away.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "The meeting finishes on time.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Rafael wants to start with one influencer.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Marina speaks first on every point.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Leo wants to go to a trade fair in Busan.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "audio": "4.4b"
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
    }
   },
   "card": "pages/card-u4.jpg?v=8e61ed29",
   "card2": "pages/hd/card-u4.webp?v=a697a6f6"
  },
  {
   "short": "Unit 5",
   "title": "Phone & Video Calls",
   "goals": "arranging and changing appointments · dealing with technical problems · checking and clarifying · leaving messages",
   "icon": "video",
   "pages": [
    {
     "img": "pages/p052.jpg?v=0e52944c",
     "label": "p. 52 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u5a1b"
      }
     ],
     "hd": "c8d43d3f",
     "vec": "9a37c929"
    },
    {
     "img": "pages/p053.jpg?v=d7b91fe9",
     "label": "p. 53 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "5.1",
       "lex": "u5L2a"
      }
     ],
     "hd": "debaef4d",
     "vec": "dc13bb00"
    },
    {
     "img": "pages/p054.jpg?v=70b3e775",
     "label": "p. 54 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u5a3"
      },
      {
       "x": 96.4,
       "y": 36.8,
       "ex": "u5a4"
      }
     ],
     "hd": "892079c8",
     "vec": "1179baee"
    },
    {
     "img": "pages/p055.jpg?v=5cd26693",
     "label": "p. 55 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u5a6"
      },
      {
       "x": 3.6,
       "y": 45.7,
       "ex": "u5a7"
      }
     ],
     "hd": "6f011382",
     "vec": "03db6eb7"
    },
    {
     "img": "pages/p056.jpg?v=5ac3b614",
     "label": "p. 56 · Reading",
     "hotspots": [
      {
       "x": 96.4,
       "y": 31.6,
       "ex": "u5a9"
      },
      {
       "x": 96.4,
       "y": 52.3,
       "ex": "u5a10"
      },
      {
       "x": 96.4,
       "y": 75.2,
       "ex": "u5a11"
      }
     ],
     "hd": "a15f9e8d",
     "vec": "fccf1c3d"
    },
    {
     "img": "pages/p057.jpg?v=d378b56d",
     "label": "p. 57 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 43.6,
       "audio": "5.2"
      },
      {
       "x": 3.6,
       "y": 48.2,
       "ex": "u5a12"
      },
      {
       "x": 96.4,
       "y": 43.6,
       "audio": "5.3"
      },
      {
       "x": 96.4,
       "y": 48.2,
       "ex": "u5L13"
      },
      {
       "x": 96.4,
       "y": 59.4,
       "audio": "5.3"
      },
      {
       "x": 96.4,
       "y": 64,
       "ex": "u5a14"
      }
     ],
     "hd": "ae93d953",
     "vec": "c4aae0ef"
    },
    {
     "img": "pages/p058.jpg?v=357d67f4",
     "label": "p. 58 · Connected · Ep. 5",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49.9,
       "audio": "5.4"
      },
      {
       "x": 3.6,
       "y": 54.5,
       "ex": "u5a20"
      },
      {
       "x": 3.6,
       "y": 64.9,
       "audio": "5.4"
      },
      {
       "x": 3.6,
       "y": 69.5,
       "ex": "u5a21"
      },
      {
       "x": 96.4,
       "y": 43.9,
       "ex": "u5a22"
      }
     ],
     "hd": "51d85740",
     "vec": "1ad8b267"
    },
    {
     "img": "pages/p059.jpg?v=b6b3b602",
     "label": "p. 59 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 48.8,
       "ex": "u5a16"
      }
     ],
     "hd": "ef296b93",
     "vec": "84291df8"
    },
    {
     "img": "pages/p060.jpg?v=921c761d",
     "label": "p. 60 · Real-world task",
     "hd": "758094bb",
     "vec": "68419663"
    },
    {
     "img": "pages/p061.jpg?v=d3b88462",
     "label": "p. 61 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 61.7,
       "ex": "u5can"
      }
     ],
     "hd": "e7e88961",
     "vec": "3227040c"
    }
   ],
   "tracks": [
    {
     "id": "5.1",
     "title": "Four short calls",
     "src": "",
     "script": "CALL 1\nHANA: Leo, your screen has frozen. … Leo?\nLEO: … Can you hear me now?\nHANA: Yes, but the picture is very bad.\nLEO: Let me switch off my camera. Is that better?\nHANA: Much better, thanks.\nCALL 2\nVOICEMAIL: You've reached Leo Martins at Verdeo Snacks. Please leave a message after the tone.\nEMMA: Hi Leo, it's Emma Visser from Nordhaven again. I've tried to call you three times. Could you call me back, please? It's about the shipping dates. Thanks.\nCALL 3\nSARA: Hello? Sorry, I can't hear you very well – I'm in a café.\nCLIENT: I said, can we meet on Thursday?\nSARA: Sorry, it's really noisy here. Can I call you back in five minutes?\nCLIENT: Sure, no problem.\nCALL 4\nLEO: Hi Tom! Is this a good time?\nTOM: Leo! It's half past eight in the evening here.\nLEO: Oh no, I'm so sorry – I forgot the time difference.\nTOM: Don't worry. Let's talk tomorrow morning, my time."
    },
    {
     "id": "5.2",
     "title": "A message for Leo",
     "src": "",
     "script": "RECEPTIONIST: Verdeo Snacks, good morning. How can I help you?\nEMMA: Good morning. Could I speak to Leo Martins, please?\nRECEPTIONIST: I'm afraid he's in a meeting. Can I take a message?\nEMMA: Yes, please. This is Emma Visser from Nordhaven Shipping.\nRECEPTIONIST: Could you spell your surname, please?\nEMMA: Sure. V-I-S-S-E-R. V for Victor.\nRECEPTIONIST: Thank you. And your number?\nEMMA: It's plus three one, one oh, five five five, oh one six two.\nRECEPTIONIST: Sorry, did you say oh one six two?\nEMMA: That's right. It's about the shipment to Busan. The ship now leaves on the fourteenth of October, not the fifteenth. So the containers have to be at the port by the eleventh.\nRECEPTIONIST: By the eleventh of October. OK.\nEMMA: And could he call me back today, before four p.m. Rotterdam time?\nRECEPTIONIST: Before four in Rotterdam – so that's eleven a.m. here. I'll give him the message.\nEMMA: Thanks so much. Bye."
    },
    {
     "id": "5.3",
     "title": "Numbers, dates and spelling",
     "src": "",
     "script": "1 thirty · 2 fifteen · 3 the twenty-third · 4 V-I-S-S-E-R · 5 oh one six two · 6 J\n/eɪ/ A H J K · /iː/ B C D E G P T V · /e/ F L M N S X Z · /aɪ/ I Y · /əʊ/ O · /uː/ Q U W · /ɑː/ R"
    },
    {
     "id": "5.4",
     "title": "Connected · Ep. 5: Can we move the call?",
     "src": "",
     "script": "HANA: Leo? Hi! … Leo, you're breaking up. Can you hear me?\nLEO: Hana? Sorry – is that better? I'm at home, and the Wi-Fi is terrible today.\nHANA: Better. Oh – now your screen has frozen.\nLEO: Hang on, I'll switch off my camera. … OK?\nHANA: Yes, I can hear you now.\nLEO: Great. Listen, Hana, I'm really sorry, but I'm afraid I can't make Thursday. Marina has moved the launch meeting to Thursday evening.\nHANA: Oh no. The candidates are all ready.\nLEO: I know. I'm flying to Busan on Friday night, so … would Monday work for you instead? We could meet them in person, in Busan. You're coming to the trade fair, right?\nHANA: Yes, I'm taking the train down on Sunday. In person is a great idea. Let me check … Monday the thirteenth. What time?\nLEO: How about ten?\nHANA: Sorry, did you say nine or ten?\nLEO: Ten. Ten a.m. The fair opens at nine, so ten is better.\nHANA: Ten a.m., Monday the thirteenth, at the fair. Perfect. I'll invite Ji-woo Park and Min-jun Lee.\nLEO: Could you spell that, please? The first name.\nHANA: Ji-woo: J-I, hyphen, W-O-O. Park: P-A-R-K.\nLEO: Got it. And where are you staying?\nHANA: At the Haeundae Grand. And you?\nLEO: The Haeundae Bay Hotel. B-A-Y.\nHANA: Oh, they're very close. … Leo, your battery icon is red.\nLEO: Oh no – it's going to die! OK, I'll send you the details by email. Bye, Hana!\nHANA: Bye! And Leo – do you know your way around Busan?\nLEO: Don't worry, I'm going to download a map. What could possibly go wrong?"
    }
   ],
   "exercises": {
    "u5a1b": {
     "title": "1b · Leo's week",
     "type": "gap",
     "items": [
      {
       "q": "Leo's call with Hana is at ___ in Seoul.",
       "answer": [
        "8 pm",
        "8 p.m.",
        "20.00",
        "2000",
        "20:00",
        "8pm",
        "eight",
        "8"
       ]
      },
      {
       "q": "The face-to-face meeting is with ___.",
       "answer": [
        "marina",
        "marina lopes"
       ]
      },
      {
       "q": "Leo has moved the ___ call.",
       "answer": [
        "supplier"
       ]
      },
      {
       "q": "It is now on Friday at ___.",
       "answer": [
        "9",
        "9.00",
        "9:00",
        "900",
        "nine"
       ]
      },
      {
       "q": "On Friday night Leo is flying to ___.",
       "answer": [
        "busan",
        "korea"
       ]
      }
     ],
     "note": "Use Leo's calendar on page 52."
    },
    "u5L2a": {
     "title": "2a · Four short calls",
     "type": "quiz",
     "items": [
      {
       "q": "Call 1: What does Leo do when his screen freezes?",
       "options": [
        "He calls back later.",
        "He switches off his camera.",
        "He sends an email."
       ],
       "answer": 1
      },
      {
       "q": "Call 2: Why does Emma leave a message?",
       "options": [
        "Leo doesn't answer the phone.",
        "The line is bad.",
        "She has the wrong number."
       ],
       "answer": 0
      },
      {
       "q": "Call 2: What is Emma calling about?",
       "options": [
        "an invoice",
        "the shipping dates",
        "a job interview"
       ],
       "answer": 1
      },
      {
       "q": "Call 3: What is Sara's problem?",
       "options": [
        "Her battery is low.",
        "There is a lot of background noise.",
        "She is on mute."
       ],
       "answer": 1
      },
      {
       "q": "Call 3: What does Sara do?",
       "options": [
        "She calls back in five minutes.",
        "She sends a text.",
        "She goes outside."
       ],
       "answer": 0
      },
      {
       "q": "Call 4: What is the problem?",
       "options": [
        "Tom is on holiday.",
        "Leo forgot the time difference.",
        "Tom is in a meeting."
       ],
       "answer": 1
      }
     ],
     "audio": "5.1"
    },
    "u5a3": {
     "title": "3 · Bring forward, put back or call off?",
     "type": "quiz",
     "items": [
      {
       "q": "The call was at 3 p.m. Now it's at 1 p.m. We've ___.",
       "options": [
        "brought it forward",
        "put it back"
       ],
       "answer": 0
      },
      {
       "q": "The meeting was on Monday. Now it's on Thursday. They've ___.",
       "options": [
        "put it back",
        "called it off"
       ],
       "answer": 0
      },
      {
       "q": "There's no meeting this week. They've ___.",
       "options": [
        "called it off",
        "brought it forward"
       ],
       "answer": 0
      },
      {
       "q": "Can we ___ the call by an hour? I'm stuck in traffic.",
       "options": [
        "push back",
        "bring forward"
       ],
       "answer": 0
      },
      {
       "q": "Marina is very busy, but she can ___ at 4.",
       "options": [
        "fit you in",
        "put you through"
       ],
       "answer": 0
      }
     ]
    },
    "u5a4": {
     "title": "4 · A phone call",
     "type": "gap",
     "items": [
      {
       "q": "Could you put me ___ to Tom Clarke, please?",
       "answer": [
        "through"
       ]
      },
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
     ]
    },
    "u5a6": {
     "title": "6 · Future forms",
     "type": "quiz",
     "items": [
      {
       "q": "Which sentences are about arrangements with a fixed time?",
       "options": [
        "a and b",
        "c and d",
        "e and f"
       ],
       "answer": 0
      },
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
     "note": "Look at the sentences from Leo's calls on page 55."
    },
    "u5a7": {
     "title": "7 · Future forms",
     "type": "quiz",
     "items": [
      {
       "q": "The line is terrible. – OK, ___ you on your mobile.",
       "options": [
        "I'll call",
        "I'm calling"
       ],
       "answer": 0
      },
      {
       "q": "___ Tom at the port at ten tomorrow. It's all arranged.",
       "options": [
        "I'm meeting",
        "I'll meet"
       ],
       "answer": 0
      },
      {
       "q": "Look at the queue! We ___ miss the train.",
       "options": [
        "'re going to",
        "will"
       ],
       "answer": 0
      },
      {
       "q": "I can't find the link. – Don't worry, ___ it again.",
       "options": [
        "I'll send",
        "I'm sending"
       ],
       "answer": 0
      },
      {
       "q": "We've decided: we ___ hire two assistants next year.",
       "options": [
        "'re going to",
        "will"
       ],
       "answer": 0
      },
      {
       "q": "___ anything on Friday evening?",
       "options": [
        "Are you doing",
        "Will you do"
       ],
       "answer": 0
      },
      {
       "q": "I'm sure Hana ___ the candidates.",
       "options": [
        "will like",
        "is liking"
       ],
       "answer": 0
      }
     ]
    },
    "u5a9": {
     "title": "9 · Which tip?",
     "type": "gap",
     "items": [
      {
       "q": "A colleague in Singapore is always tired in your 9 a.m. meetings. → ___",
       "answer": [
        "a"
       ]
      },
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
       "q": "Half the team arrives one hour late for a call. → ___",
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
     "note": "Write the letter of the tip (A–E)."
    },
    "u5a10": {
     "title": "10 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "The team has offices in three countries.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Nordhaven always has meetings at the same time.",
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
      },
      {
       "q": "Cameras must be on for the whole meeting.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ]
    },
    "u5a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "the difficult or unpleasant part → the ___",
       "answer": [
        "pain"
       ]
      },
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
     ]
    },
    "u5a12": {
     "title": "12 · Message for Leo",
     "type": "gap",
     "items": [
      {
       "q": "Caller: Emma ___",
       "answer": [
        "visser"
       ]
      },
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
     "audio": "5.2"
    },
    "u5L13": {
     "title": "13 · What do you hear?",
     "type": "quiz",
     "items": [
      {
       "q": "1",
       "options": [
        "13",
        "30"
       ],
       "answer": 1
      },
      {
       "q": "2",
       "options": [
        "15",
        "50"
       ],
       "answer": 0
      },
      {
       "q": "3",
       "options": [
        "the 3rd",
        "the 23rd"
       ],
       "answer": 1
      },
      {
       "q": "4",
       "options": [
        "VISSER",
        "BISSER"
       ],
       "answer": 0
      },
      {
       "q": "5",
       "options": [
        "0162",
        "0612"
       ],
       "answer": 0
      },
      {
       "q": "6",
       "options": [
        "G",
        "J"
       ],
       "answer": 1
      }
     ],
     "note": "Listen and choose what you hear.",
     "audio": "5.3"
    },
    "u5a14": {
     "title": "14 · Letter sounds",
     "type": "quiz",
     "items": [
      {
       "q": "Which group is “A” in?",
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
     "audio": "5.3"
    },
    "u5a16": {
     "title": "21 · Leo's email",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “I'm really sorry, but I'm afraid I can't do the interviews …”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 2
      },
      {
       "q": "Teal: “Would Friday work for you instead? …”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 0
      },
      {
       "q": "Amber: “Could you let me know which option is better for you? …”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 3
      },
      {
       "q": "Purple: “Sorry again, and thanks for being so flexible!”",
       "options": [
        "suggesting new times",
        "thanks and closing",
        "apologising and giving a reason",
        "asking for confirmation"
       ],
       "answer": 1
      }
     ]
    },
    "u5a20": {
     "title": "17 · Which problems do they have?",
     "type": "quiz",
     "items": [
      {
       "q": "Leo's screen freezes.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Hana can't hear Leo – he's breaking up.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "There's a lot of background noise.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Leo's battery is going to die.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Tom joins the call by mistake.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      }
     ],
     "audio": "5.4"
    },
    "u5a21": {
     "title": "18 · Hana's notes",
     "type": "gap",
     "items": [
      {
       "q": "New day: ___ the 13th",
       "answer": [
        "monday"
       ]
      },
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
     "audio": "5.4"
    },
    "u5a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "Leo? You're ___ up. Can you hear me?",
       "answer": [
        "breaking"
       ]
      },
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
     ]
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
   "card": "pages/card-u5.jpg?v=9d320a5f",
   "card2": "pages/hd/card-u5.webp?v=acede452"
  },
  {
   "short": "Unit 6",
   "title": "Business Travel & Events",
   "goals": "booking travel and hotels · dealing with travel problems · planning an event · small talk abroad · giving recommendations",
   "icon": "plane",
   "pages": [
    {
     "img": "pages/p062.jpg?v=a73fdfd2",
     "label": "p. 62 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u6a1b"
      }
     ],
     "hd": "96e90ce4",
     "vec": "ac73021d"
    },
    {
     "img": "pages/p063.jpg?v=55bcf0e0",
     "label": "p. 63 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "6.1",
       "lex": "u6L2a"
      }
     ],
     "hd": "c28af86b",
     "vec": "6a6cbd3d"
    },
    {
     "img": "pages/p064.jpg?v=528ae4b8",
     "label": "p. 64 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u6a3"
      },
      {
       "x": 96.4,
       "y": 36.8,
       "ex": "u6a4"
      },
      {
       "x": 96.4,
       "y": 70.6,
       "ex": "u6a4b"
      }
     ],
     "hd": "b4680c96",
     "vec": "b5484caf"
    },
    {
     "img": "pages/p065.jpg?v=5d4390ea",
     "label": "p. 65 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u6a6"
      },
      {
       "x": 3.6,
       "y": 51.6,
       "ex": "u6a7"
      }
     ],
     "hd": "8025f9d4",
     "vec": "e8c9ed75"
    },
    {
     "img": "pages/p066.jpg?v=1ce76ac0",
     "label": "p. 66 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 71.2,
       "ex": "u6a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u6a10"
      },
      {
       "x": 96.4,
       "y": 49.1,
       "ex": "u6a11"
      }
     ],
     "hd": "478772b5",
     "vec": "981d275f"
    },
    {
     "img": "pages/p067.jpg?v=685314af",
     "label": "p. 67 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.7,
       "audio": "6.2"
      },
      {
       "x": 3.6,
       "y": 45.3,
       "ex": "u6a12"
      },
      {
       "x": 96.4,
       "y": 40.7,
       "audio": "6.3",
       "lex": "u6L13"
      },
      {
       "x": 96.4,
       "y": 57.3,
       "audio": "6.3"
      }
     ],
     "hd": "1da8fe9e",
     "vec": "c5564ccb"
    },
    {
     "img": "pages/p068.jpg?v=2870a94a",
     "label": "p. 68 · Connected · Ep. 6",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49,
       "audio": "6.4"
      },
      {
       "x": 3.6,
       "y": 53.6,
       "ex": "u6a20"
      },
      {
       "x": 3.6,
       "y": 69.5,
       "audio": "6.4"
      },
      {
       "x": 3.6,
       "y": 74.1,
       "ex": "u6a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u6a22"
      }
     ],
     "hd": "404a0915",
     "vec": "3c7f1d61"
    },
    {
     "img": "pages/p069.jpg?v=c5cfb469",
     "label": "p. 69 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49.6,
       "ex": "u6a16"
      }
     ],
     "hd": "95a7f185",
     "vec": "693a092b"
    },
    {
     "img": "pages/p070.jpg?v=0ea91fd6",
     "label": "p. 70 · Real-world task",
     "hd": "fb74ebf3",
     "vec": "9b940680"
    },
    {
     "img": "pages/p071.jpg?v=7f38e72c",
     "label": "p. 71 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.3,
       "ex": "u6can"
      }
     ],
     "hd": "29d82609",
     "vec": "9eb6aa4a"
    },
    {
     "img": "pages/p072.jpg?v=8a69af69",
     "label": "p. 72 · Review 2 · Game",
     "hd": "87cbf0c8",
     "vec": "8c539ae3"
    },
    {
     "img": "pages/p073.jpg?v=1f993521",
     "label": "p. 73 · Review 2 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "r2a2"
      },
      {
       "x": 96.4,
       "y": 13.4,
       "audio": "R2"
      },
      {
       "x": 96.4,
       "y": 18,
       "ex": "r2a4"
      },
      {
       "x": 96.4,
       "y": 39.9,
       "ex": "r2a5"
      }
     ],
     "hd": "c162c242",
     "vec": "5b10476c"
    },
    {
     "img": "pages/p074.jpg?v=7e7f6bb2",
     "label": "p. 74 · Review 2 · Mediation",
     "hd": "7432421f",
     "vec": "b27b4af0"
    },
    {
     "img": "pages/p075.jpg?v=0be4f3e8",
     "label": "p. 75 · Review 2 · Culture",
     "hd": "aaa0a13a",
     "vec": "dbf049cc"
    }
   ],
   "tracks": [
    {
     "id": "6.1",
     "title": "Business travellers",
     "src": "",
     "script": "SARA: I fly to Frankfurt every month for work. My tip? Always check in online the night before. If you check in online, you can choose a good seat and you don't have to queue at the airport.\nKENJI: When I visit clients in Mexico, I always take a small gift from my city in Japan. If you bring a gift, people remember you. But never bring anything too expensive – it can make people uncomfortable.\nAMARA: I organise conferences, so I'm always on the road. The worst thing is a cancelled flight. If my flight is cancelled, I call the hotel first, not the airline. Hotels fill up fast during a big event!\nDAVID: I hate jet lag. When I fly to Asia, I set off on a morning flight and stay awake until ten p.m. local time. If you go to bed early, you wake up at three in the morning – every night for a week!"
    },
    {
     "id": "6.2",
     "title": "Small talk at the trade fair",
     "src": "",
     "script": "YUNA: Hello! You're from Verdeo, aren't you? I'm Yuna Seo, from Hanbit Foods.\nLEO: Nice to meet you, Yuna. Leo Martins.\nYUNA: Is this your first time in Busan?\nLEO: It is, yes. I got in on Sunday night.\nYUNA: Where are you staying?\nLEO: Near Haeundae Beach. Can you recommend anywhere to eat?\nYUNA: If you like fish, you should try Jagalchi market. And if you like spicy food, you'll love dwaeji gukbap – it's a pork soup. It's a Busan speciality.\nLEO: That sounds great. I'll definitely try it. And how's the fair going for Hanbit?\nYUNA: Very busy! Actually, we're looking for new plant-based brands. If you have a minute, I'd love to hear about your bars.\nLEO: Of course. Here's my card – and a sample."
    },
    {
     "id": "6.3",
     "title": "Linking sounds",
     "src": "",
     "script": "1 check in · 2 pick it up · 3 get on a plane · 4 set off early · 5 drop it off · 6 look around\n1 We need to check in at six. 2 Can you pick it up at the airport? 3 Let's get on the plane. 4 We'll set off early. 5 I'll drop it off at the hotel. 6 If you have time, look around the old town."
    },
    {
     "id": "6.4",
     "title": "Connected · Ep. 6: Lost in Busan",
     "src": "",
     "script": "HANA: Leo! There you are! I called you ten times last night.\nLEO: Sorry, Hana. My phone died on the plane. And when I got to the baggage hall, my suitcase wasn't there. It's in Tokyo!\nHANA: Oh no! So how did you get to the hotel?\nLEO: I tried to walk. Big mistake. It was dark, it was raining and I had no map. In the end, a taxi driver picked me up – and he spoke Portuguese! He lived in São Paulo for two years.\nHANA: Only you, Leo. … And that's a nice shirt.\nLEO: Hotel shop. If the airline doesn't find my bag today, I'll have to buy a suit too.\nHANA: Don't worry. If they find it, they'll drop it off at your hotel. Now – are you ready? Ji-woo is waiting at the café.\n[At the café: the interview]\nLEO: So, Ji-woo, what will you do if a big event goes wrong on the day?\nJI-WOO: Stay calm first. Last year a pipe broke at our launch venue two hours before the guests arrived. I found a rooftop restaurant, sent new invitations and called everyone. We started only thirty minutes late.\nLEO: Impressive. And if you join Verdeo, what will you do in your first month?\nJI-WOO: I'll visit every shop near the big office buildings – and I'll take your bars with me.\n[After the interview]\nHANA: Well?\nLEO: If Min-jun is half as good as Ji-woo, we'll have a difficult decision.\nHANA: He isn't. He arrived an hour late and didn't apologise.\nLEO: Then I think we've found our marketing assistant.\n[Ji-woo comes back with a phone]\nJI-WOO: Sorry … Hello? … Leo, it's for you. It's your hotel. Your suitcase has arrived from Tokyo!\nLEO: Busan, I love you."
    },
    {
     "id": "R2",
     "title": "Review 2 · Ji-woo's voicemail",
     "src": "",
     "script": "JI-WOO: Hi Leo, it's Ji-woo. Just a quick update on the launch party. I've booked the venue – the rooftop at the Lotte Hotel in Myeongdong – for Friday the twenty-eighth, from seven to ten p.m. We're expecting about a hundred and twenty guests. The catering company needs the final guest list by Monday, so could you send me your names before the weekend? Oh, and our CEO, Marina Lopes, will say a few words at half past seven. Call me back when you can. Bye!"
    }
   ],
   "exercises": {
    "u6a1b": {
     "title": "1b · Leo's itinerary",
     "type": "gap",
     "items": [
      {
       "q": "1. Leo changes planes in ___.",
       "answer": [
        "tokyo"
       ]
      },
      {
       "q": "2. He stays at the hotel for ___ nights.",
       "answer": [
        "4",
        "four"
       ]
      },
      {
       "q": "3. Verdeo's stand at the fair is ___.",
       "answer": [
        "b14",
        "b 14",
        "stand b14"
       ]
      },
      {
       "q": "4. The interviews are on Monday at ___.",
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
     "note": "Use Leo's itinerary on page 62."
    },
    "u6L2a": {
     "title": "2a · Business travellers",
     "type": "quiz",
     "items": [
      {
       "q": "What is Sara's tip?",
       "options": [
        "Arrive at the airport early.",
        "Check in online the night before.",
        "Always travel with hand luggage."
       ],
       "answer": 1
      },
      {
       "q": "Why does Kenji take a gift?",
       "options": [
        "People remember him.",
        "It is a rule in Mexico.",
        "His company pays for it."
       ],
       "answer": 0
      },
      {
       "q": "What does Amara do when her flight is cancelled?",
       "options": [
        "She calls the airline.",
        "She takes a train.",
        "She calls the hotel first."
       ],
       "answer": 2
      },
      {
       "q": "What is David's problem?",
       "options": [
        "He hates flying.",
        "Jet lag.",
        "Lost luggage."
       ],
       "answer": 1
      },
      {
       "q": "What does David do to avoid it?",
       "options": [
        "He goes to bed early.",
        "He takes a morning flight and stays awake until 10 p.m.",
        "He sleeps on the plane."
       ],
       "answer": 1
      }
     ],
     "note": "Listen to four business travellers and choose the correct answer.",
     "audio": "6.1"
    },
    "u6a3": {
     "title": "3 · Travel and events",
     "type": "gap",
     "items": [
      {
       "q": "1. boarding pass → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "2. connecting flight → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "3. jet lag → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. itinerary → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "5. venue → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "6. catering → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "7. guest list → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "8. stand → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a tiredness after a long flight · b the place where an event happens · c the names of people invited · d the document you show to get on a plane · e the space where a company shows its products at a fair · f a second flight to complete a journey · g a detailed plan of a trip · h the food and drink at an event"
    },
    "u6a4": {
     "title": "4a · Leo's message",
     "type": "gap",
     "items": [
      {
       "q": "Hi Hana, bad news! My flight is ___ – seven hours late.",
       "answer": [
        "delayed"
       ]
      },
      {
       "q": "So I'll miss my ___ flight in Tokyo.",
       "answer": [
        "connecting"
       ]
      },
      {
       "q": "The airline will put me on the next one. I've got a new boarding ___.",
       "answer": [
        "pass"
       ]
      },
      {
       "q": "I'll ___ in at the hotel around midnight.",
       "answer": [
        "check"
       ]
      },
      {
       "q": "Can you send me the guest ___ for Monday's dinner?",
       "answer": [
        "list"
       ]
      },
      {
       "q": "PS I think I'll have terrible jet ___ tomorrow!",
       "answer": [
        "lag"
       ]
      }
     ]
    },
    "u6a4b": {
     "title": "4b · At the lost luggage desk",
     "type": "gap",
     "items": [
      {
       "q": "LEO: Excuse me. My suitcase ___ arrived.",
       "answer": [
        "hasn't",
        "hasn’t",
        "hasnt",
        "has not"
       ]
      },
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
       "q": "AGENT: If it's on the morning flight, we'll ___ it to your hotel tomorrow.",
       "answer": [
        "deliver"
       ]
      }
     ],
     "note": "deliver · fill · hasn't · tag · take"
    },
    "u6a6": {
     "title": "6 · The first conditional",
     "type": "quiz",
     "items": [
      {
       "q": "Which tense do we use after if?",
       "options": [
        "will + infinitive",
        "the Present Simple",
        "the Past Simple"
       ],
       "answer": 1
      },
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
     "note": "Look at the sentences on page 65."
    },
    "u6a7": {
     "title": "7 · First conditional and phrasal verbs",
     "type": "quiz",
     "items": [
      {
       "q": "If the flight ___ late, we'll miss the dinner.",
       "options": [
        "is",
        "will be"
       ],
       "answer": 0
      },
      {
       "q": "I'll call you when I ___ at the hotel.",
       "options": [
        "arrive",
        "'ll arrive"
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
        "'ll love"
       ],
       "answer": 1
      },
      {
       "q": "The plane took ___ at 23.40.",
       "options": [
        "off",
        "out"
       ],
       "answer": 0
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
        "off",
        "on"
       ],
       "answer": 0
      }
     ]
    },
    "u6a9": {
     "title": "9 · Planning a launch event",
     "type": "gap",
     "items": [
      {
       "q": "Know why → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "Book early → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "Look after your guests → paragraph ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "Keep it short → paragraph ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "The day after → paragraph ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–E)."
    },
    "u6a10": {
     "title": "10 · Five tips from the professionals",
     "type": "quiz",
     "items": [
      {
       "q": "Why do you need one clear goal for an event?",
       "options": [
        "It is cheaper.",
        "If you don't know why, your guests won't know either.",
        "The venue asks for it."
       ],
       "answer": 1
      },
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
     ]
    },
    "u6a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "completely reserved, with no free places → booked ___",
       "answer": [
        "up"
       ]
      },
      {
       "q": "food that some people can't or don't eat → dietary ___",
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
     ]
    },
    "u6a12": {
     "title": "12 · Small talk at the trade fair",
     "type": "gap",
     "items": [
      {
       "q": "Is this your first ___ in Busan?",
       "answer": [
        "time"
       ]
      },
      {
       "q": "Where are you ___?",
       "answer": [
        "staying"
       ]
      },
      {
       "q": "Can you ___ anywhere to eat?",
       "answer": [
        "recommend"
       ]
      },
      {
       "q": "If you like fish, you should ___ Jagalchi market.",
       "answer": [
        "try"
       ]
      },
      {
       "q": "If you like spicy food, you'll ___ dwaeji gukbap.",
       "answer": [
        "love"
       ]
      },
      {
       "q": "That sounds great. I'll ___ try it.",
       "answer": [
        "definitely"
       ]
      }
     ],
     "note": "first time · staying · recommend · try · love · definitely",
     "audio": "6.2"
    },
    "u6L13": {
     "title": "13 · Linking sounds",
     "type": "quiz",
     "items": [
      {
       "q": "check in – which sounds link?",
       "options": [
        "k + i",
        "n + c"
       ],
       "answer": 0
      },
      {
       "q": "pick it up – how many links?",
       "options": [
        "one",
        "two"
       ],
       "answer": 1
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
     "audio": "6.3"
    },
    "u6a16": {
     "title": "21 · Ji-woo's invitation",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Dear Ms Seo, We are delighted to invite you …”",
       "options": [
        "programme",
        "reply",
        "greeting and purpose",
        "date, time and venue",
        "closing"
       ],
       "answer": 2
      },
      {
       "q": "Teal: “The party will take place on Friday 28 November …”",
       "options": [
        "programme",
        "reply",
        "greeting and purpose",
        "date, time and venue",
        "closing"
       ],
       "answer": 3
      },
      {
       "q": "Amber: “After a short welcome at 7.30, our CEO …”",
       "options": [
        "programme",
        "reply",
        "greeting and purpose",
        "date, time and venue",
        "closing"
       ],
       "answer": 0
      },
      {
       "q": "Purple: “Please let us know by 14 November …”",
       "options": [
        "programme",
        "reply",
        "greeting and purpose",
        "date, time and venue",
        "closing"
       ],
       "answer": 1
      },
      {
       "q": "Grey: “We look forward to seeing you …”",
       "options": [
        "programme",
        "reply",
        "greeting and purpose",
        "date, time and venue",
        "closing"
       ],
       "answer": 4
      }
     ]
    },
    "u6a20": {
     "title": "17 · What happens to Leo?",
     "type": "quiz",
     "items": [
      {
       "q": "His phone died on the plane.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "His suitcase went to Tokyo.",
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
       "q": "A taxi driver who spoke Portuguese helped him.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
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
     "audio": "6.4"
    },
    "u6a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Hana called Leo ten times.",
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
       "q": "Ji-woo solved a problem at a launch event.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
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
     "audio": "6.4"
    },
    "u6a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "A taxi driver picked me ___.",
       "answer": [
        "up"
       ]
      },
      {
       "q": "If the airline doesn't find my bag, I'll ___ to buy a suit.",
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
     ]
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
       "q": "Why did they move the date?",
       "options": [
        "The venue was booked up on the 21st.",
        "Marina was busy.",
        "The weather was bad."
       ],
       "answer": 0
      },
      {
       "q": "How many guests are coming from abroad?",
       "options": [
        "120",
        "30",
        "21"
       ],
       "answer": 1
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
        "on Wednesday",
        "on Thursday",
        "on Friday"
       ],
       "answer": 1
      }
     ],
     "note": "Read the email on page 73."
    },
    "r2a4": {
     "title": "Review 2 · 4 · Ji-woo's voicemail",
     "type": "gap",
     "items": [
      {
       "q": "Venue: the rooftop at the Lotte Hotel in ___",
       "answer": [
        "myeongdong"
       ]
      },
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
     "audio": "R2"
    },
    "r2a5": {
     "title": "Review 2 · 5 · Language check",
     "type": "gap",
     "items": [
      {
       "q": "We didn't ___ a decision – let's meet again on Monday.",
       "answer": [
        "reach"
       ]
      },
      {
       "q": "Sorry, you're breaking ___. Can you hear me?",
       "answer": [
        "up"
       ]
      },
      {
       "q": "If you book early, you'll ___ a better price.",
       "answer": [
        "get"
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
       "q": "Could I just ___? I haven't finished.",
       "answer": [
        "finish"
       ]
      }
     ],
     "note": "Complete the sentences with one word."
    }
   },
   "card": "pages/card-u6.jpg?v=553f1c52",
   "card2": "pages/hd/card-u6.webp?v=6b79f104"
  },
  {
   "short": "Unit 7",
   "title": "Customer Service",
   "goals": "handling complaints · apologising and offering solutions · explaining what went wrong · replying to a complaint in writing",
   "icon": "headset",
   "pages": [
    {
     "img": "pages/p076.jpg?v=085c5a02",
     "label": "p. 76 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u7a1b"
      }
     ],
     "hd": "61537538",
     "vec": "762e07db"
    },
    {
     "img": "pages/p077.jpg?v=bacbf2eb",
     "label": "p. 77 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "7.1",
       "lex": "u7L2a"
      }
     ],
     "hd": "9ff2c4fb",
     "vec": "6f2d2638"
    },
    {
     "img": "pages/p078.jpg?v=da7bba4a",
     "label": "p. 78 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u7a3"
      },
      {
       "x": 96.4,
       "y": 40.9,
       "ex": "u7a4"
      }
     ],
     "hd": "07578a7d",
     "vec": "97484f7a"
    },
    {
     "img": "pages/p079.jpg?v=cf70dd13",
     "label": "p. 79 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u7a6"
      },
      {
       "x": 3.6,
       "y": 53.1,
       "ex": "u7a7"
      }
     ],
     "hd": "8807bc89",
     "vec": "122b6060"
    },
    {
     "img": "pages/p080.jpg?v=0b1690fc",
     "label": "p. 80 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 72.4,
       "ex": "u7a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u7a10"
      },
      {
       "x": 96.4,
       "y": 52.5,
       "ex": "u7a11"
      }
     ],
     "hd": "da0b0f81",
     "vec": "21fd63e8"
    },
    {
     "img": "pages/p081.jpg?v=4626ef47",
     "label": "p. 81 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 37.9,
       "audio": "7.2"
      },
      {
       "x": 3.6,
       "y": 42.5,
       "ex": "u7a12"
      },
      {
       "x": 96.4,
       "y": 37.9,
       "audio": "7.3",
       "lex": "u7L13"
      },
      {
       "x": 96.4,
       "y": 59.7,
       "audio": "7.3"
      }
     ],
     "hd": "692e2dba",
     "vec": "433d1cb4"
    },
    {
     "img": "pages/p082.jpg?v=9ad03c2b",
     "label": "p. 82 · Connected · Ep. 7",
     "hotspots": [
      {
       "x": 3.6,
       "y": 50.6,
       "audio": "7.4"
      },
      {
       "x": 3.6,
       "y": 55.2,
       "ex": "u7a20"
      },
      {
       "x": 3.6,
       "y": 69.1,
       "audio": "7.4"
      },
      {
       "x": 3.6,
       "y": 73.7,
       "ex": "u7a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u7a22"
      }
     ],
     "hd": "dec2182a",
     "vec": "16789e9b"
    },
    {
     "img": "pages/p083.jpg?v=a0a052b6",
     "label": "p. 83 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 54.9,
       "ex": "u7a16"
      }
     ],
     "hd": "f072eea4",
     "vec": "8c157e62"
    },
    {
     "img": "pages/p084.jpg?v=6140cdef",
     "label": "p. 84 · Real-world task",
     "hd": "fd7161d9",
     "vec": "3fbf3448"
    },
    {
     "img": "pages/p085.jpg?v=02f0a25d",
     "label": "p. 85 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 61.8,
       "ex": "u7can"
      }
     ],
     "hd": "a0660d21",
     "vec": "7a12ce95"
    }
   ],
   "tracks": [
    {
     "id": "7.1",
     "title": "Three complaints",
     "src": "",
     "script": "CALL 1\nCUSTOMER: Hello. I ordered a coffee machine three weeks ago, and it still hasn't arrived. This is the third time I've called.\nAGENT: I'm so sorry about that. Could you give me your order number? … I see. I'm afraid it was sent to the wrong address. I'll send a new machine today, with free express delivery.\nCALL 2\nCUSTOMER: Hi. I've just received my invoice, and you've charged me twice for the same order.\nAGENT: Oh, I do apologise. Let me look into it … Yes, you're right. I'll refund the extra payment immediately. You'll see it in your account in three to five days. Thank you for telling us.\nCALL 3\nCUSTOMER: The new software stopped working while we were preparing a big presentation. My whole team can't work.\nAGENT: I completely understand – that must be very frustrating. I'm passing this to our technical team now, and they'll call you within thirty minutes."
    },
    {
     "id": "7.2",
     "title": "A call from Hanbit Foods",
     "src": "",
     "script": "YUNA: Leo, it's Yuna from Hanbit Foods. I'm afraid there seems to be a problem with your first delivery.\nLEO: Oh no. What's happened?\nYUNA: We were unpacking the boxes this morning when we noticed the labels. They're in Portuguese. And the flavours are wrong – there's no yuzu, no sesame. These are your Brazilian bars.\nLEO: I'm really sorry, Yuna. That's not what you ordered. Would you mind sending me some photos of the labels?\nYUNA: Of course. But our stores are expecting the Korean flavours next week.\nLEO: I completely understand. I'll find out what happened today. Could I possibly call you back by five o'clock with a solution?\nYUNA: Yes, please. I'll be in the office."
    },
    {
     "id": "7.3",
     "title": "Sounding sympathetic",
     "src": "",
     "script": "1 I'm really sorry about that. 2 I do apologise. 3 I completely understand. 4 That must be very frustrating. 5 Let me sort it out for you.\nYou hear each sentence twice (a and b). One version is flat and bored; the other is warm and sympathetic, with a fall at the end."
    },
    {
     "id": "7.4",
     "title": "Connected · Ep. 7: The wrong delivery",
     "src": "",
     "script": "LEO: Diego, Emma, Ji-woo, thanks for joining so quickly. So, what happened?\nDIEGO: OK. On the third of October our team was loading two containers at the warehouse in Santos – one for Seoul and one for a customer in Lisbon. While they were loading, the computer system crashed.\nEMMA: And when the system came back, the labels for the two containers were swapped. Nobody noticed. We were moving forty containers that day.\nLEO: So Seoul got the Lisbon order …\nDIEGO: … and Lisbon got the yuzu and sesame bars. Our customer in Lisbon called me an hour ago – she checked the papers and was very confused.\nJI-WOO: I went to Hanbit's warehouse this morning and checked every box with Yuna. They're all the Brazilian bars, so the stores can't use any of them.\nLEO: Thanks, Ji-woo. OK. It's only a small first order, but Hanbit's stores need the Korean bars by next Friday. What can we do?\nEMMA: The Lisbon container is still in the port. If you agree, we'll send the Korean bars to Seoul by air. They'll arrive on Wednesday.\nLEO: Who pays for the air freight?\nEMMA: We do. The mistake happened in our system. I'm really sorry, Leo.\nLEO: Thank you, Emma. That's very fair. Right – now I need to call Yuna.\n[Later: Leo phones Yuna]\nLEO: Yuna? It's Leo. First, thank you for being so patient. We've found out what went wrong: while our team was loading two containers, the system crashed and the labels were swapped.\nYUNA: I see. And the Korean flavours?\nLEO: They're coming by air. They'll be in your warehouse on Wednesday – two days before your stores need them. Ji-woo will be there to check every box with you. And of course we'll collect the wrong boxes at no cost to you.\nYUNA: That's good news. Thank you for being so honest, Leo. Many suppliers just make excuses.\nLEO: We made a mistake. It's our job to fix it. And Yuna – would you like the Brazilian bars for your office? They're very good with coffee.\nYUNA: Ha! I'll ask my team. Maybe my boss will like them."
    }
   ],
   "exercises": {
    "u7a1b": {
     "title": "1b · The complaint",
     "type": "gap",
     "items": [
      {
       "q": "1. The email is from ___ Foods.",
       "answer": [
        "hanbit"
       ]
      },
      {
       "q": "2. The order number is ___.",
       "answer": [
        "ko-2291",
        "ko 2291",
        "ko2291"
       ]
      },
      {
       "q": "3. The problem: the labels are in ___.",
       "answer": [
        "portuguese"
       ]
      },
      {
       "q": "4. The stores need the products by ___.",
       "answer": [
        "friday",
        "next friday",
        "friday 21 november",
        "21 november"
       ]
      }
     ],
     "note": "Use the email on page 76."
    },
    "u7L2a": {
     "title": "2a · Three complaints",
     "type": "quiz",
     "items": [
      {
       "q": "Call 1: What is the problem?",
       "options": [
        "The machine is broken.",
        "The machine hasn't arrived.",
        "The price is wrong."
       ],
       "answer": 1
      },
      {
       "q": "Call 1: What does the agent offer?",
       "options": [
        "a refund",
        "a new machine with free express delivery",
        "a discount"
       ],
       "answer": 1
      },
      {
       "q": "Call 2: What is the problem?",
       "options": [
        "a double payment",
        "a late invoice",
        "a wrong address"
       ],
       "answer": 0
      },
      {
       "q": "Call 3: When did the software stop working?",
       "options": [
        "while they were preparing a presentation",
        "during the night",
        "after an update"
       ],
       "answer": 0
      },
      {
       "q": "Call 3: What will happen?",
       "options": [
        "The agent will visit the office.",
        "The technical team will call within 30 minutes.",
        "The customer gets a refund."
       ],
       "answer": 1
      }
     ],
     "note": "Listen to three customer service calls and choose the correct answer.",
     "audio": "7.1"
    },
    "u7a3": {
     "title": "3 · Problems and solutions",
     "type": "gap",
     "items": [
      {
       "q": "1. a refund → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "2. a replacement → ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "3. faulty → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. damaged → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "5. look into → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "6. sort out → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "7. compensation → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "8. a goodwill gesture → ___",
       "answer": [
        "f"
       ]
      }
     ],
     "note": "a not working correctly · b try to find out the facts · c money you give back · d money or a service because of a problem · e a new product instead of a broken one · f something you give to keep a good relationship · g broken or harmed · h solve"
    },
    "u7a4": {
     "title": "4 · Leo's notes",
     "type": "gap",
     "items": [
      {
       "q": "The Korean flavours are ___ – Hanbit got Brazilian bars.",
       "answer": [
        "missing"
       ]
      },
      {
       "q": "I'll ___ into it with Diego today.",
       "answer": [
        "look"
       ]
      },
      {
       "q": "Some boxes are also ___.",
       "answer": [
        "damaged"
       ]
      },
      {
       "q": "Offer a full ___ or a replacement?",
       "answer": [
        "refund"
       ]
      },
      {
       "q": "Maybe a goodwill ___: free samples.",
       "answer": [
        "gesture"
       ]
      },
      {
       "q": "We'll ___ it out by Wednesday!",
       "answer": [
        "sort"
       ]
      }
     ]
    },
    "u7a6": {
     "title": "6 · Polite language and past tenses",
     "type": "quiz",
     "items": [
      {
       "q": "Which sentence is the most polite?",
       "options": [
        "Send me the photos.",
        "Would you mind sending me the photos?",
        "You must send me the photos."
       ],
       "answer": 1
      },
      {
       "q": "After \"Would you mind …?\" we use …",
       "options": [
        "the infinitive",
        "the -ing form",
        "to + infinitive"
       ],
       "answer": 1
      },
      {
       "q": "\"We were loading the container when the system crashed.\" Which action was longer?",
       "options": [
        "were loading",
        "crashed"
       ],
       "answer": 0
      },
      {
       "q": "Which tense do we use for the action that interrupts?",
       "options": [
        "Past Continuous",
        "Past Simple"
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 79."
    },
    "u7a7": {
     "title": "7 · Choose the correct form",
     "type": "quiz",
     "items": [
      {
       "q": "The system crashed while we ___ the order.",
       "options": [
        "were checking",
        "checked"
       ],
       "answer": 0
      },
      {
       "q": "When the parcel arrived, the box ___ damaged.",
       "options": [
        "was",
        "was being"
       ],
       "answer": 0
      },
      {
       "q": "Would you mind ___ me the invoice again?",
       "options": [
        "sending",
        "to send"
       ],
       "answer": 0
      },
      {
       "q": "I was wondering ___ you could call me back.",
       "options": [
        "if",
        "that"
       ],
       "answer": 0
      },
      {
       "q": "I'm afraid there ___ to be a problem with your order.",
       "options": [
        "seems",
        "is seeming"
       ],
       "answer": 0
      },
      {
       "q": "We ___ the boxes when we noticed the labels.",
       "options": [
        "were unpacking",
        "unpacked"
       ],
       "answer": 0
      },
      {
       "q": "Could you ___ check the address?",
       "options": [
        "possibly",
        "possible"
       ],
       "answer": 0
      }
     ]
    },
    "u7a9": {
     "title": "9 · Turning angry customers into fans",
     "type": "gap",
     "items": [
      {
       "q": "Listen first → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "A real apology → paragraph ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "Complaints are good news → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "The danger of silence → paragraph ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "Solve and follow up → paragraph ___",
       "answer": [
        "d"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–E)."
    },
    "u7a10": {
     "title": "10 · Turning angry customers into fans",
     "type": "quiz",
     "items": [
      {
       "q": "What is the \"service recovery paradox\"?",
       "options": [
        "Customers who complain never come back.",
        "Customers can be more loyal after a problem is solved well.",
        "Good service is always expensive."
       ],
       "answer": 1
      },
      {
       "q": "What should you do while the customer is explaining?",
       "options": [
        "interrupt with solutions",
        "listen without interrupting",
        "check the computer"
       ],
       "answer": 1
      },
      {
       "q": "Which apology is better?",
       "options": [
        "\"We're sorry if you were unhappy.\"",
        "\"We're sorry, we made a mistake.\""
       ],
       "answer": 1
      },
      {
       "q": "Why do good agents offer a choice?",
       "options": [
        "It is cheaper.",
        "The customer feels in control.",
        "The manager says so."
       ],
       "answer": 1
      },
      {
       "q": "What happens to a complaint without an answer?",
       "options": [
        "It disappears.",
        "It becomes a bad online review.",
        "It goes to the manager."
       ],
       "answer": 1
      }
     ]
    },
    "u7a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "faithful, buying from the same company again → ___",
       "answer": [
        "loyal"
       ]
      },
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
     ]
    },
    "u7a12": {
     "title": "12 · A call from Hanbit Foods",
     "type": "gap",
     "items": [
      {
       "q": "I'm afraid there ___ to be a problem with your first delivery.",
       "answer": [
        "seems"
       ]
      },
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
     "note": "seems · were · sorry · mind · understand · possibly",
     "audio": "7.2"
    },
    "u7L13": {
     "title": "13 · Sounding sympathetic",
     "type": "quiz",
     "items": [
      {
       "q": "1. I'm really sorry about that.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "2. I do apologise.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "3. I completely understand.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "4. That must be very frustrating.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "5. Let me sort it out for you.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "Which word is stressed in sentence 4?",
       "options": [
        "must",
        "very",
        "that"
       ],
       "answer": 1
      }
     ],
     "note": "Listen. You hear each sentence twice (a and b). Which version sounds warm and sympathetic?",
     "audio": "7.3"
    },
    "u7a16": {
     "title": "21 · Leo's reply",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Dear Ms Seo, Thank you for letting us know …”",
       "options": [
        "explanation",
        "apology",
        "thanks",
        "solution",
        "closing"
       ],
       "answer": 2
      },
      {
       "q": "Teal: “I am very sorry for the inconvenience …”",
       "options": [
        "explanation",
        "apology",
        "thanks",
        "solution",
        "closing"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “While our team was loading two containers …”",
       "options": [
        "explanation",
        "apology",
        "thanks",
        "solution",
        "closing"
       ],
       "answer": 0
      },
      {
       "q": "Purple: “The correct products will arrive by air …”",
       "options": [
        "explanation",
        "apology",
        "thanks",
        "solution",
        "closing"
       ],
       "answer": 3
      },
      {
       "q": "Grey: “Thank you again for your patience …”",
       "options": [
        "explanation",
        "apology",
        "thanks",
        "solution",
        "closing"
       ],
       "answer": 4
      }
     ]
    },
    "u7a20": {
     "title": "17 · What went wrong?",
     "type": "quiz",
     "items": [
      {
       "q": "The team was loading two containers.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "The system crashed.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "A truck had an accident.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "The labels were swapped.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "The Korean bars went to Lisbon.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Verdeo pays for the air freight.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      }
     ],
     "audio": "7.4"
    },
    "u7a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "The containers were in Santos.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Nordhaven was moving four containers that day.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "The Korean bars will arrive on Wednesday.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Yuna is angry with Leo at the end.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Leo offers the Brazilian bars to Yuna's office.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "audio": "7.4"
    },
    "u7a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "While they were ___, the computer system crashed.",
       "answer": [
        "loading"
       ]
      },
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
     ]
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
   "card": "pages/card-u7.jpg?v=893aa054",
   "card2": "pages/hd/card-u7.webp?v=575be3b1"
  },
  {
   "short": "Unit 8",
   "title": "Products & Services",
   "goals": "describing products · comparing options · explaining features and benefits · giving a product demo",
   "icon": "box",
   "pages": [
    {
     "img": "pages/p086.jpg?v=e416007b",
     "label": "p. 86 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u8a1b"
      }
     ],
     "hd": "f8797ee6",
     "vec": "dd610b94"
    },
    {
     "img": "pages/p087.jpg?v=8561dfc4",
     "label": "p. 87 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "8.1",
       "lex": "u8L2a"
      }
     ],
     "hd": "2658dca6",
     "vec": "f863ebe8"
    },
    {
     "img": "pages/p088.jpg?v=507ae617",
     "label": "p. 88 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u8a3"
      },
      {
       "x": 96.4,
       "y": 40.9,
       "ex": "u8a4"
      }
     ],
     "hd": "af067965",
     "vec": "d4670177"
    },
    {
     "img": "pages/p089.jpg?v=bc6c4b07",
     "label": "p. 89 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u8a6"
      },
      {
       "x": 3.6,
       "y": 51.6,
       "ex": "u8a7"
      }
     ],
     "hd": "e6a3253d",
     "vec": "8a5a68d3"
    },
    {
     "img": "pages/p090.jpg?v=8805f8db",
     "label": "p. 90 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 64.4,
       "ex": "u8a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u8a10"
      },
      {
       "x": 96.4,
       "y": 47.5,
       "ex": "u8a11"
      }
     ],
     "hd": "67a8d47e",
     "vec": "6414b471"
    },
    {
     "img": "pages/p091.jpg?v=50214aae",
     "label": "p. 91 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 39.2,
       "audio": "8.2"
      },
      {
       "x": 3.6,
       "y": 43.8,
       "ex": "u8a12"
      },
      {
       "x": 96.4,
       "y": 39.2,
       "audio": "8.3",
       "lex": "u8L13"
      },
      {
       "x": 96.4,
       "y": 60,
       "audio": "8.3"
      }
     ],
     "hd": "b1a58037",
     "vec": "fe2d9d3d"
    },
    {
     "img": "pages/p092.jpg?v=ce65f614",
     "label": "p. 92 · Connected · Ep. 8",
     "hotspots": [
      {
       "x": 3.6,
       "y": 50.7,
       "audio": "8.4"
      },
      {
       "x": 3.6,
       "y": 55.3,
       "ex": "u8a20"
      },
      {
       "x": 3.6,
       "y": 69.7,
       "audio": "8.4"
      },
      {
       "x": 3.6,
       "y": 74.3,
       "ex": "u8a21"
      },
      {
       "x": 96.4,
       "y": 46.3,
       "ex": "u8a22"
      }
     ],
     "hd": "442d7152",
     "vec": "7aeab134"
    },
    {
     "img": "pages/p093.jpg?v=28b35822",
     "label": "p. 93 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.3,
       "ex": "u8a16"
      }
     ],
     "hd": "61ee9563",
     "vec": "1e332a19"
    },
    {
     "img": "pages/p094.jpg?v=60651bfc",
     "label": "p. 94 · Real-world task",
     "hd": "f15a8706",
     "vec": "aeb31b41"
    },
    {
     "img": "pages/p095.jpg?v=5fb42ba0",
     "label": "p. 95 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.6,
       "ex": "u8can"
      }
     ],
     "hd": "4a98ca18",
     "vec": "d6a5a35b"
    }
   ],
   "tracks": [
    {
     "id": "8.1",
     "title": "Three products",
     "src": "",
     "script": "SPEAKER 1: This is our new office chair. It's slightly more expensive than the old model, but it's far more comfortable. You can adjust everything – the height, the back, the arms – which means you can sit well all day.\nSPEAKER 2: Our cloud storage plan is the best value on the market. You get two terabytes for the price of one, and it's just as secure as the big names. So you never have to delete your photos again.\nSPEAKER 3: These headphones aren't as cheap as the basic ones, but the noise cancelling is much better. So you can work on a plane or in a busy office without any distractions. They're also the lightest headphones we've ever made."
    },
    {
     "id": "8.2",
     "title": "Features and benefits",
     "src": "",
     "script": "JI-WOO: So, Yuna, these are our three Korean flavours: sesame and honey, yuzu, and black rice.\nYUNA: Interesting. How are they different from the bars you sell in Brazil?\nJI-WOO: They're less sweet, because Korean customers told us they prefer that. And the bars are a bit smaller – forty grams instead of fifty.\nYUNA: Why smaller?\nJI-WOO: People here eat them between meals, so a smaller bar is the perfect snack. It also means we can keep the price under two thousand won.\nYUNA: That's important for us. And the shelf life?\nJI-WOO: Nine months. That's much longer than most fresh snacks, so your stores waste less."
    },
    {
     "id": "8.3",
     "title": "Stress in compound nouns",
     "src": "",
     "script": "1 SHELF life · 2 PRICE point · 3 SNACK bar · 4 TRADE fair · 5 CUSTOMER service · 6 SALES team\n1 The shelf life is nine months. 2 What's the price point? 3 It's a healthy snack bar. 4 We met at a trade fair. 5 Call customer service. 6 Our sales team is in Seoul."
    },
    {
     "id": "8.4",
     "title": "Connected · Ep. 8: The taste test",
     "src": "",
     "script": "YUNA: Thank you for coming, Leo, Ji-woo. The bars are selling well in my five test stores, but for a bigger order I need my boss. Our category manager, Mr Park, will join us in a minute. He's … not easy to impress.\nLEO: Then let's keep it simple. Ji-woo, would you like to start?\n[Mr Park comes in]\nMR PARK: Good afternoon. I have fifteen minutes. Tell me why Hanbit needs more of your snack bars.\nJI-WOO: Of course. This is our yuzu bar. Please try it.\nMR PARK: Hm. It's … good. Fresher than I expected.\nJI-WOO: Thank you. It has ten grams of protein and no added sugar. What this means for your customers is a healthy snack that still tastes like a treat.\nMR PARK: Every company says \"healthy\". What makes you different?\nLEO: Two things. First, the flavours. We developed them in Seoul, with Korean customers. Second, the price. Our bar is slightly cheaper than the imported brands, but it's just as good – and it's by far the only one made for this market.\nMR PARK: \"By far the only one\"? Is that correct English, Mr Martins?\nLEO: Ha – no. It's the only one. Full stop.\nMR PARK: I like a man who admits his mistakes. And the packaging?\nJI-WOO: Recyclable paper, and the pack closes again. So people can eat half now and half later.\nMR PARK: Hm. Five stores is too small, Yuna. Put them in twenty. Three months. Then we'll see.\nYUNA: Yes, Mr Park.\nLEO: Thank you. You won't regret it.\nMR PARK: We'll see. And Mr Martins – the black rice one. Leave me a box."
    }
   ],
   "exercises": {
    "u8a1b": {
     "title": "1b · The Verdeo Korea range",
     "type": "gap",
     "items": [
      {
       "q": "1. There are ___ flavours.",
       "answer": [
        "3",
        "three"
       ]
      },
      {
       "q": "2. Each bar weighs ___ grams.",
       "answer": [
        "40",
        "forty"
       ]
      },
      {
       "q": "3. The shelf life is ___ months.",
       "answer": [
        "9",
        "nine"
       ]
      },
      {
       "q": "4. The packaging is made of recyclable ___.",
       "answer": [
        "paper"
       ]
      }
     ],
     "note": "Use the product card on page 86."
    },
    "u8L2a": {
     "title": "2a · Three products",
     "type": "quiz",
     "items": [
      {
       "q": "The new chair is …",
       "options": [
        "cheaper than the old one",
        "slightly more expensive but far more comfortable",
        "exactly the same price"
       ],
       "answer": 1
      },
      {
       "q": "What is special about the cloud storage plan?",
       "options": [
        "two terabytes for the price of one",
        "it's free",
        "it's the fastest"
       ],
       "answer": 0
      },
      {
       "q": "The cloud plan is …",
       "options": [
        "less secure than the big names",
        "just as secure as the big names"
       ],
       "answer": 1
      },
      {
       "q": "The headphones are …",
       "options": [
        "cheaper than the basic ones",
        "not as cheap as the basic ones"
       ],
       "answer": 1
      },
      {
       "q": "What is the benefit of the headphones?",
       "options": [
        "You can work without distractions.",
        "They are waterproof.",
        "They have a long battery life."
       ],
       "answer": 0
      }
     ],
     "note": "Listen to three product descriptions and choose the correct answer.",
     "audio": "8.1"
    },
    "u8a3": {
     "title": "3 · Describing products",
     "type": "gap",
     "items": [
      {
       "q": "1. feature → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "2. benefit → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "3. shelf life → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. price point → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "5. range → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "6. durable → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "7. user-friendly → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "8. eco-friendly → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a how long a product can stay in a shop · b a group of similar products · c something a product has or does · d easy to use · e not harmful to the environment · f how a feature helps the customer · g strong, lasting a long time · h the price at which a product is sold"
    },
    "u8a4": {
     "title": "4 · A product review",
     "type": "gap",
     "items": [
      {
       "q": "It's the most ___ bag I've ever had – it's ten years old!",
       "answer": [
        "durable"
       ]
      },
      {
       "q": "The zips are very ___ – my mum uses them easily.",
       "answer": [
        "user-friendly"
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
       "q": "The best ___ is that I never lose my keys now.",
       "answer": [
        "benefit"
       ]
      },
      {
       "q": "It's ___-friendly too: made from recycled bottles.",
       "answer": [
        "eco"
       ]
      }
     ]
    },
    "u8a6": {
     "title": "6 · Comparing",
     "type": "quiz",
     "items": [
      {
       "q": "How do we make the comparative of a short adjective like cheap?",
       "options": [
        "more cheap",
        "cheaper"
       ],
       "answer": 1
      },
      {
       "q": "Which word shows a big difference?",
       "options": [
        "slightly",
        "much"
       ],
       "answer": 1
      },
      {
       "q": "\"It's not as sweet as the original\" means …",
       "options": [
        "it's sweeter",
        "it's less sweet"
       ],
       "answer": 1
      },
      {
       "q": "Which is correct?",
       "options": [
        "the most good",
        "the best"
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 89."
    },
    "u8a7": {
     "title": "7 · Choose the correct form",
     "type": "quiz",
     "items": [
      {
       "q": "This model is ___ than the old one.",
       "options": [
        "lighter",
        "more light"
       ],
       "answer": 0
      },
      {
       "q": "It's ___ the cheapest option on the market.",
       "options": [
        "by far",
        "a lot"
       ],
       "answer": 0
      },
      {
       "q": "The new bar is ___ as sweet as the old one.",
       "options": [
        "nearly",
        "much"
       ],
       "answer": 0
      },
      {
       "q": "This plan is ___ more expensive – only €1 more.",
       "options": [
        "slightly",
        "far"
       ],
       "answer": 0
      },
      {
       "q": "It's the ___ product we've ever made.",
       "options": [
        "most popular",
        "popularest"
       ],
       "answer": 0
      },
      {
       "q": "Our delivery is ___ than theirs.",
       "options": [
        "faster",
        "more fast"
       ],
       "answer": 0
      },
      {
       "q": "It isn't ___ good as I expected.",
       "options": [
        "as",
        "so much"
       ],
       "answer": 0
      }
     ]
    },
    "u8a9": {
     "title": "9 · Don't sell the drill",
     "type": "gap",
     "items": [
      {
       "q": "Two sellers → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "Three steps → paragraph ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "Customers buy results → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "Keep it short → paragraph ___",
       "answer": [
        "d"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–D)."
    },
    "u8a10": {
     "title": "10 · Don't sell the drill – sell the hole",
     "type": "quiz",
     "items": [
      {
       "q": "What do customers really buy?",
       "options": [
        "features",
        "what the features do for them",
        "the cheapest product"
       ],
       "answer": 1
      },
      {
       "q": "Why is the second laptop seller better?",
       "options": [
        "He is cheaper.",
        "He talks about benefits.",
        "He knows more features."
       ],
       "answer": 1
      },
      {
       "q": "What is the first step of a good demo?",
       "options": [
        "show all the features",
        "find out what the customer needs",
        "give the price"
       ],
       "answer": 1
      },
      {
       "q": "How many features should you show?",
       "options": [
        "two or three",
        "all of them",
        "ten"
       ],
       "answer": 0
      },
      {
       "q": "After how long did viewers stop watching online demos?",
       "options": [
        "30 seconds",
        "two and a half minutes",
        "ten minutes"
       ],
       "answer": 1
      }
     ]
    },
    "u8a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "a tool for making holes → a ___",
       "answer": [
        "drill"
       ]
      },
      {
       "q": "becomes slower → slows ___",
       "answer": [
        "down"
       ]
      },
      {
       "q": "change into other words → ___",
       "answer": [
        "translate"
       ]
      },
      {
       "q": "people who watch something → ___",
       "answer": [
        "viewers"
       ]
      }
     ]
    },
    "u8a12": {
     "title": "12 · Features and benefits",
     "type": "gap",
     "items": [
      {
       "q": "They're ___ sweet, because Korean customers prefer that.",
       "answer": [
        "less"
       ]
      },
      {
       "q": "The bars are a bit ___ – forty grams instead of fifty.",
       "answer": [
        "smaller"
       ]
      },
      {
       "q": "A smaller bar is the ___ snack.",
       "answer": [
        "perfect"
       ]
      },
      {
       "q": "It also ___ we can keep the price under 2,000 won.",
       "answer": [
        "means"
       ]
      },
      {
       "q": "That's much ___ than most fresh snacks.",
       "answer": [
        "longer"
       ]
      },
      {
       "q": "So your stores ___ less.",
       "answer": [
        "waste"
       ]
      }
     ],
     "note": "less · smaller · perfect · means · longer · waste",
     "audio": "8.2"
    },
    "u8L13": {
     "title": "13 · Stress in compound nouns",
     "type": "quiz",
     "items": [
      {
       "q": "shelf life",
       "options": [
        "SHELF life",
        "shelf LIFE"
       ],
       "answer": 0
      },
      {
       "q": "price point",
       "options": [
        "PRICE point",
        "price POINT"
       ],
       "answer": 0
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
       "q": "sales team",
       "options": [
        "SALES team",
        "sales TEAM"
       ],
       "answer": 0
      }
     ],
     "note": "Listen. Where is the stress?",
     "audio": "8.3"
    },
    "u8a16": {
     "title": "21 · A product description",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Meet the Verdeo Yuzu Bar …”",
       "options": [
        "name and what it is",
        "features and benefits",
        "comparison",
        "call to action"
       ],
       "answer": 0
      },
      {
       "q": "Teal: “With 10 g of protein and no added sugar, it keeps you going …”",
       "options": [
        "name and what it is",
        "features and benefits",
        "comparison",
        "call to action"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “It's less sweet than most snack bars, but just as tasty …”",
       "options": [
        "name and what it is",
        "features and benefits",
        "comparison",
        "call to action"
       ],
       "answer": 2
      },
      {
       "q": "Purple: “Try all three flavours – now in Hanbit stores.”",
       "options": [
        "name and what it is",
        "features and benefits",
        "comparison",
        "call to action"
       ],
       "answer": 3
      }
     ]
    },
    "u8a20": {
     "title": "17 · The taste test",
     "type": "quiz",
     "items": [
      {
       "q": "Mr Park tries the yuzu bar.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "He thinks it is too sweet.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Leo makes a mistake in English.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Mr Park puts the bars in 200 stores.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "The test lasts three months.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Mr Park wants a box of the black rice bars.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      }
     ],
     "audio": "8.4"
    },
    "u8a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Mr Park has thirty minutes.",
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
       "q": "Yuna is not at the meeting.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Mr Park likes people who admit mistakes.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "audio": "8.4"
    },
    "u8a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "It's ___ than I expected.",
       "answer": [
        "fresher"
       ]
      },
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
        "good"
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
        "box"
       ]
      }
     ]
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
   "card": "pages/card-u8.jpg?v=44867c2b",
   "card2": "pages/hd/card-u8.webp?v=ae2fd4f0"
  },
  {
   "short": "Unit 9",
   "title": "Marketing & Sales",
   "goals": "describing a campaign · talking about results · reporting what customers said · pitching a product",
   "icon": "mega",
   "pages": [
    {
     "img": "pages/p096.jpg?v=8764e5f7",
     "label": "p. 96 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u9a1b"
      }
     ],
     "hd": "d2d4a734",
     "vec": "04ab9733"
    },
    {
     "img": "pages/p097.jpg?v=bb3b8cb7",
     "label": "p. 97 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "9.1",
       "lex": "u9L2a"
      }
     ],
     "hd": "55e9aaa8",
     "vec": "077bee6f"
    },
    {
     "img": "pages/p098.jpg?v=c4bd49db",
     "label": "p. 98 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u9a3"
      },
      {
       "x": 96.4,
       "y": 38.8,
       "ex": "u9a4"
      }
     ],
     "hd": "a027dac9",
     "vec": "37e17c35"
    },
    {
     "img": "pages/p099.jpg?v=f8f4dde5",
     "label": "p. 99 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u9a6"
      },
      {
       "x": 3.6,
       "y": 51.9,
       "ex": "u9a7"
      }
     ],
     "hd": "f5df0514",
     "vec": "e182ee04"
    },
    {
     "img": "pages/p100.jpg?v=0f5ee8a9",
     "label": "p. 100 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.1,
       "ex": "u9a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u9a10"
      },
      {
       "x": 96.4,
       "y": 47.5,
       "ex": "u9a11"
      }
     ],
     "hd": "0b34912f",
     "vec": "80f595ed"
    },
    {
     "img": "pages/p101.jpg?v=f710beee",
     "label": "p. 101 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 43.7,
       "audio": "9.2"
      },
      {
       "x": 3.6,
       "y": 48.3,
       "ex": "u9a12"
      },
      {
       "x": 96.4,
       "y": 43.7,
       "audio": "9.3",
       "lex": "u9L13"
      },
      {
       "x": 96.4,
       "y": 62,
       "audio": "9.3"
      }
     ],
     "hd": "694edcf1",
     "vec": "29ed2797"
    },
    {
     "img": "pages/p102.jpg?v=62fd8ec2",
     "label": "p. 102 · Connected · Ep. 9",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49,
       "audio": "9.4"
      },
      {
       "x": 3.6,
       "y": 53.6,
       "ex": "u9a20"
      },
      {
       "x": 3.6,
       "y": 68,
       "audio": "9.4"
      },
      {
       "x": 3.6,
       "y": 72.6,
       "ex": "u9a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u9a22"
      }
     ],
     "hd": "439c6c41",
     "vec": "17dff6fd"
    },
    {
     "img": "pages/p103.jpg?v=e221a8a4",
     "label": "p. 103 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49.6,
       "ex": "u9a16"
      }
     ],
     "hd": "b74302cb",
     "vec": "c1c179a1"
    },
    {
     "img": "pages/p104.jpg?v=5430e3f0",
     "label": "p. 104 · Real-world task",
     "hd": "4ac679dd",
     "vec": "55664db8"
    },
    {
     "img": "pages/p105.jpg?v=4f7dbb5b",
     "label": "p. 105 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 58.4,
       "ex": "u9can"
      }
     ],
     "hd": "40a7fb5b",
     "vec": "a957befb"
    },
    {
     "img": "pages/p106.jpg?v=63feb422",
     "label": "p. 106 · Review 3 · Game",
     "hd": "70920341",
     "vec": "15bda7d7"
    },
    {
     "img": "pages/p107.jpg?v=74ca8cd7",
     "label": "p. 107 · Review 3 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "r3a2"
      },
      {
       "x": 96.4,
       "y": 13.4,
       "audio": "R3"
      },
      {
       "x": 96.4,
       "y": 18,
       "ex": "r3a4"
      },
      {
       "x": 96.4,
       "y": 37,
       "ex": "r3a5"
      }
     ],
     "hd": "0b97bb40",
     "vec": "862a8be8"
    },
    {
     "img": "pages/p108.jpg?v=1cc03462",
     "label": "p. 108 · Review 3 · Mediation",
     "hd": "2cf3cd05",
     "vec": "61fdcd5b"
    },
    {
     "img": "pages/p109.jpg?v=b6ad43d1",
     "label": "p. 109 · Review 3 · Culture",
     "hd": "6eb659e5",
     "vec": "cddc4ad4"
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
     "script": "MARINA: So, Leo, how did the influencer test go?\nLEO: Better than we expected. Three videos were posted in four weeks. They were watched 1.8 million times, and the engagement rate was 9.4%.\nMARINA: And sales?\nLEO: Sales in the twenty test stores went up by 65% in the first month. Ji-woo spoke to fifty customers, and almost two thirds said they had seen the bars on Minji's channel.\nMARINA: Any negative comments?\nLEO: A few people said the box was hard to open, and some told us it was a bit expensive. One customer said she couldn't find the bars in convenience stores.\nMARINA: Convenience stores. Interesting. And the return on investment?\nLEO: Nearly five to one. We spent 12,500 dollars and sold about 60,000 dollars' worth of bars."
    },
    {
     "id": "9.3",
     "title": "Numbers and percentages",
     "src": "",
     "script": "1 1.8 million – one point eight million\n2 9.4% – nine point four percent\n3 65% – sixty-five percent\n4 12,500 – twelve thousand five hundred\n5 two thirds\n6 0.5% – nought point five percent (zero point five percent)\n7 5:1 – five to one\n8 2027 – twenty twenty-seven"
    },
    {
     "id": "9.4",
     "title": "Connected · Ep. 9: Going viral",
     "src": "",
     "script": "JI-WOO: Leo! Leo, look at this!\nLEO: What is it?\nJI-WOO: Minji's last video. It was posted on Friday night – she's eating a yuzu bar on the subway and laughing. It's been watched three million times. Three million!\nLEO: In two days? That's amazing.\nJI-WOO: And look at the comments. Hundreds of people said they wanted to buy the bars. And Yuna called this morning. She said the bars had sold out in eleven stores.\nLEO: Sold out? So we need more stock – fast. … Wait, my phone.\n[Leo answers his phone]\nLEO: Hello, Leo Martins.\nMS HAN: Mr Martins, this is Han Seo-yeon from GoMart. I'm the director for new products.\nLEO: Ms Han, good morning.\nMS HAN: My daughter showed me a video yesterday. A woman eating a snack bar on the subway. My team told me it was your product.\nLEO: That's right. It was made in Brazil, but the flavours were created here in Seoul, with Korean customers.\nMS HAN: GoMart has four thousand convenience stores. Can you come and tell me your story on Wednesday? Ten minutes.\nLEO: We'd be delighted. Thank you.\n[Leo ends the call]\nJI-WOO: GoMart? Four thousand stores?\nLEO: She said she wanted to hear our story. Not the product – the story. Ji-woo, what do customers say when they try the bars?\nJI-WOO: They say it tastes like home – but healthier.\nLEO: Then that's how we start."
    },
    {
     "id": "R3",
     "title": "Review 3 · A customer call",
     "src": "",
     "script": "AGENT: Good afternoon, Verdeo customer service, this is Sara speaking.\nCUSTOMER: Hello. I bought a box of your sesame bars at a Hanbit store yesterday, and two of the bars were broken.\nAGENT: I'm really sorry to hear that. Could you tell me the date on the box?\nCUSTOMER: Yes, it says best before the twelfth of June.\nAGENT: Thank you. What I can do is send you two new boxes – any flavour you like – free of charge.\nCUSTOMER: Oh, that's very kind. Can I have the yuzu ones?\nAGENT: Of course. And would you mind telling me which store it was? We'd like to check the delivery.\nCUSTOMER: The Hanbit store near Gangnam Station.\nAGENT: Perfect. You'll receive the boxes within three days. Thank you for letting us know."
    }
   ],
   "exercises": {
    "u9a1b": {
     "title": "1b · The campaign dashboard",
     "type": "gap",
     "items": [
      {
       "q": "1. The campaign ran for ___ weeks.",
       "answer": [
        "4",
        "four"
       ]
      },
      {
       "q": "2. The videos were watched ___ million times.",
       "answer": [
        "1.8",
        "1,8"
       ]
      },
      {
       "q": "3. Sales went up by ___%.",
       "answer": [
        "65"
       ]
      },
      {
       "q": "4. The budget was $___.",
       "answer": [
        "12,500",
        "12500",
        "12.500"
       ]
      }
     ],
     "note": "Use the dashboard on page 96."
    },
    "u9L2a": {
     "title": "2a · What customers said",
     "type": "quiz",
     "items": [
      {
       "q": "Why did customer 1 buy a bar?",
       "options": [
        "She saw it on Minji's channel.",
        "It was on special offer.",
        "A friend recommended it."
       ],
       "answer": 0
      },
      {
       "q": "What is customer 2's problem?",
       "options": [
        "The price.",
        "The box is hard to open.",
        "The taste."
       ],
       "answer": 1
      },
      {
       "q": "When will customer 3 buy it again?",
       "options": [
        "next week",
        "if there is a discount",
        "never"
       ],
       "answer": 1
      },
      {
       "q": "What surprised customer 4?",
       "options": [
        "It is Brazilian.",
        "It is vegan.",
        "It is new."
       ],
       "answer": 0
      },
      {
       "q": "What does customer 5 want?",
       "options": [
        "a bigger bar",
        "the bars in convenience stores",
        "more flavours"
       ],
       "answer": 1
      }
     ],
     "note": "Listen to five customers and choose the correct answer.",
     "audio": "9.1"
    },
    "u9a3": {
     "title": "3 · Marketing and sales",
     "type": "gap",
     "items": [
      {
       "q": "1. target market → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "2. brand awareness → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "3. reach → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "4. engagement → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "5. conversion rate → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "6. word of mouth → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "7. lead → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "8. return on investment → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a how many people know a brand · b likes, comments and shares · c people telling friends about a product · d the people you want to sell to · e what you earn compared with what you spend · f a possible customer · g how many people see a post · h the percentage of people who buy"
    },
    "u9a4": {
     "title": "4 · Ji-woo's post",
     "type": "gap",
     "items": [
      {
       "q": "Our summer ___ starts today!",
       "answer": [
        "campaign"
       ]
      },
      {
       "q": "Our ___ market: young office workers in Seoul.",
       "answer": [
        "target"
       ]
      },
      {
       "q": "We're giving out 5,000 free ___ in the subway.",
       "answer": [
        "samples"
       ]
      },
      {
       "q": "We want to build brand ___ fast.",
       "answer": [
        "awareness"
       ]
      },
      {
       "q": "Please share this post – ___ of mouth is everything!",
       "answer": [
        "word"
       ]
      },
      {
       "q": "Last month's posts had great ___: 9% likes and comments.",
       "answer": [
        "engagement"
       ]
      }
     ]
    },
    "u9a6": {
     "title": "6 · The passive and reported speech",
     "type": "quiz",
     "items": [
      {
       "q": "\"Three videos were posted.\" Do we know who posted them?",
       "options": [
        "Yes, it's important.",
        "No, or it isn't important."
       ],
       "answer": 1
      },
      {
       "q": "How do we make the past passive?",
       "options": [
        "was / were + past participle",
        "had + past participle",
        "did + infinitive"
       ],
       "answer": 0
      },
      {
       "q": "\"It's tasty.\" → She said it ___ tasty.",
       "options": [
        "is",
        "was"
       ],
       "answer": 1
      },
      {
       "q": "Which is correct?",
       "options": [
        "He told that the box was hard to open.",
        "He said that the box was hard to open."
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 99."
    },
    "u9a7": {
     "title": "7 · Choose the correct form",
     "type": "quiz",
     "items": [
      {
       "q": "The campaign ___ by our Seoul team in March.",
       "options": [
        "was launched",
        "launched"
       ],
       "answer": 0
      },
      {
       "q": "The bars ___ in Brazil.",
       "options": [
        "were made",
        "made"
       ],
       "answer": 0
      },
      {
       "q": "She ___ me that she loved the yuzu bar.",
       "options": [
        "told",
        "said"
       ],
       "answer": 0
      },
      {
       "q": "He said he ___ the video the day before.",
       "options": [
        "had seen",
        "has seen"
       ],
       "answer": 0
      },
      {
       "q": "They told us they ___ order more.",
       "options": [
        "would",
        "will"
       ],
       "answer": 0
      },
      {
       "q": "One customer ___ the box was hard to open.",
       "options": [
        "said",
        "told"
       ],
       "answer": 0
      },
      {
       "q": "The results ___ to the board last week.",
       "options": [
        "were presented",
        "are presented"
       ],
       "answer": 0
      }
     ]
    },
    "u9a9": {
     "title": "9 · The small campaign that went big",
     "type": "gap",
     "items": [
      {
       "q": "The idea → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "The results → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "The secret → paragraph ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "The lesson → paragraph ___",
       "answer": [
        "d"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–D)."
    },
    "u9a10": {
     "title": "10 · The small campaign that went big",
     "type": "quiz",
     "items": [
      {
       "q": "Why didn't the company buy ads?",
       "options": [
        "It had a tiny budget.",
        "Ads are illegal in Kenya.",
        "It didn't want publicity."
       ],
       "answer": 0
      },
      {
       "q": "What was in each box?",
       "options": [
        "a discount code",
        "a handwritten card from the farmer",
        "a free cup"
       ],
       "answer": 1
      },
      {
       "q": "How many office managers ordered tea in the first month?",
       "options": [
        "200",
        "40",
        "12"
       ],
       "answer": 1
      },
      {
       "q": "What did the journalist ask?",
       "options": [
        "if she could visit the farm",
        "for a free sample",
        "for an interview in Berlin"
       ],
       "answer": 0
      },
      {
       "q": "What did customers say they loved?",
       "options": [
        "the price",
        "the story",
        "the packaging"
       ],
       "answer": 1
      }
     ]
    },
    "u9a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "very small → ___",
       "answer": [
        "tiny"
       ]
      },
      {
       "q": "written by hand → ___",
       "answer": [
        "handwritten"
       ]
      },
      {
       "q": "was better than → ___ (every expectation)",
       "answer": [
        "exceeded"
       ]
      },
      {
       "q": "a person who writes for newspapers → ___",
       "answer": [
        "journalist"
       ]
      }
     ]
    },
    "u9a12": {
     "title": "12 · Reporting results",
     "type": "gap",
     "items": [
      {
       "q": "Three videos ___ posted in four weeks.",
       "answer": [
        "were"
       ]
      },
      {
       "q": "They were ___ 1.8 million times.",
       "answer": [
        "watched"
       ]
      },
      {
       "q": "Sales went ___ by 65%.",
       "answer": [
        "up"
       ]
      },
      {
       "q": "Almost two thirds ___ they had seen the bars on Minji's channel.",
       "answer": [
        "said"
       ]
      },
      {
       "q": "Some ___ us it was a bit expensive.",
       "answer": [
        "told"
       ]
      },
      {
       "q": "One customer said she ___ find the bars in convenience stores.",
       "answer": [
        "couldn't",
        "couldn’t",
        "couldnt",
        "could not"
       ]
      }
     ],
     "note": "were · watched · up · said · told · couldn't",
     "audio": "9.2"
    },
    "u9L13": {
     "title": "13 · Numbers and percentages",
     "type": "quiz",
     "items": [
      {
       "q": "1.8 million",
       "options": [
        "one point eight million",
        "one comma eight million"
       ],
       "answer": 0
      },
      {
       "q": "9.4%",
       "options": [
        "nine point four percent",
        "nine point four percents"
       ],
       "answer": 0
      },
      {
       "q": "12,500",
       "options": [
        "twelve thousand five hundred",
        "twelve thousands five hundreds"
       ],
       "answer": 0
      },
      {
       "q": "2/3",
       "options": [
        "two thirds",
        "two three"
       ],
       "answer": 0
      }
     ],
     "note": "Listen. How do we say these numbers?",
     "audio": "9.3"
    },
    "u9a16": {
     "title": "21 · A campaign report",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “The aim of the campaign was to …”",
       "options": [
        "aim",
        "what we did",
        "results",
        "customer feedback",
        "recommendations"
       ],
       "answer": 0
      },
      {
       "q": "Teal: “Three videos were posted by …”",
       "options": [
        "aim",
        "what we did",
        "results",
        "customer feedback",
        "recommendations"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “Sales in the test stores rose by 65% …”",
       "options": [
        "aim",
        "what we did",
        "results",
        "customer feedback",
        "recommendations"
       ],
       "answer": 2
      },
      {
       "q": "Purple: “Customers told us that the box was …”",
       "options": [
        "aim",
        "what we did",
        "results",
        "customer feedback",
        "recommendations"
       ],
       "answer": 3
      },
      {
       "q": "Grey: “We recommend redesigning the box and …”",
       "options": [
        "aim",
        "what we did",
        "results",
        "customer feedback",
        "recommendations"
       ],
       "answer": 4
      }
     ]
    },
    "u9a20": {
     "title": "17 · Going viral",
     "type": "quiz",
     "items": [
      {
       "q": "Minji's video was posted on Friday.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "It was watched three million times in a week.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "The bars sold out in eleven stores.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han saw the video herself on TV.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "GoMart has 4,000 stores.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Leo will meet Ms Han on Wednesday.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      }
     ],
     "audio": "9.4"
    },
    "u9a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "In the video, Minji is eating a bar on the subway.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Minji is laughing in the video.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han is the director for new products.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han asked for a long presentation.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Customers say the bars taste like home.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "audio": "9.4"
    },
    "u9a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "It ___ posted on Friday night.",
       "answer": [
        "was"
       ]
      },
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
        "created"
       ]
      },
      {
       "q": "She said she wanted to ___ our story.",
       "answer": [
        "hear"
       ]
      }
     ]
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
       "q": "Where did Jun first try the bar?",
       "options": [
        "at the office, from a colleague",
        "at a trade fair",
        "in a supermarket"
       ],
       "answer": 0
      },
      {
       "q": "How is it different from most bars?",
       "options": [
        "It is cheaper.",
        "It is much less sweet.",
        "It is bigger."
       ],
       "answer": 1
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
     "note": "Read the review on page 107."
    },
    "r3a4": {
     "title": "Review 3 · 4 · A customer call",
     "type": "gap",
     "items": [
      {
       "q": "Problem: two bars were ___",
       "answer": [
        "broken"
       ]
      },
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
     "audio": "R3"
    },
    "r3a5": {
     "title": "Review 3 · 5 · Language check",
     "type": "gap",
     "items": [
      {
       "q": "I'm afraid there ___ to be a problem with your order.",
       "answer": [
        "seems"
       ]
      },
      {
       "q": "Would you mind ___ me the photos?",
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
       "q": "The campaign was ___ in May.",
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
     "note": "Complete the sentences with one word."
    }
   },
   "card": "pages/card-u9.jpg?v=7b7d1644",
   "card2": "pages/hd/card-u9.webp?v=69b561dd"
  },
  {
   "short": "Unit 10",
   "title": "Negotiating",
   "goals": "preparing a negotiation · making proposals · bargaining and conceding · dealing with conflict · closing a deal",
   "icon": "hands",
   "pages": [
    {
     "img": "pages/p110.jpg?v=e89bc4e3",
     "label": "p. 110 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u10a1b"
      }
     ],
     "hd": "97e83609",
     "vec": "58dc9ef6"
    },
    {
     "img": "pages/p111.jpg?v=f73d2564",
     "label": "p. 111 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "10.1",
       "lex": "u10L2a"
      }
     ],
     "hd": "03204315",
     "vec": "a33a37fd"
    },
    {
     "img": "pages/p112.jpg?v=c1a51901",
     "label": "p. 112 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u10a3"
      },
      {
       "x": 96.4,
       "y": 36.8,
       "ex": "u10a4"
      }
     ],
     "hd": "8255d83f",
     "vec": "0279cfcc"
    },
    {
     "img": "pages/p113.jpg?v=c327dd00",
     "label": "p. 113 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u10a6"
      },
      {
       "x": 3.6,
       "y": 50.4,
       "ex": "u10a7"
      }
     ],
     "hd": "87dc5c95",
     "vec": "75eba73c"
    },
    {
     "img": "pages/p114.jpg?v=0126bd92",
     "label": "p. 114 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 64.9,
       "ex": "u10a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u10a10"
      },
      {
       "x": 96.4,
       "y": 49.1,
       "ex": "u10a11"
      }
     ],
     "hd": "930219b8",
     "vec": "ea329c43"
    },
    {
     "img": "pages/p115.jpg?v=f8906c77",
     "label": "p. 115 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.7,
       "audio": "10.2"
      },
      {
       "x": 3.6,
       "y": 45.3,
       "ex": "u10a12"
      },
      {
       "x": 96.4,
       "y": 40.7,
       "audio": "10.3",
       "lex": "u10L13"
      },
      {
       "x": 96.4,
       "y": 63.9,
       "audio": "10.3"
      }
     ],
     "hd": "afc47bd3",
     "vec": "ddb0644d"
    },
    {
     "img": "pages/p116.jpg?v=8b988d7f",
     "label": "p. 116 · Connected · Ep. 10",
     "hotspots": [
      {
       "x": 3.6,
       "y": 50.6,
       "audio": "10.4"
      },
      {
       "x": 3.6,
       "y": 55.2,
       "ex": "u10a20"
      },
      {
       "x": 3.6,
       "y": 71.5,
       "audio": "10.4"
      },
      {
       "x": 3.6,
       "y": 76.1,
       "ex": "u10a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u10a22"
      }
     ],
     "hd": "94b210c9",
     "vec": "fb8b17b2"
    },
    {
     "img": "pages/p117.jpg?v=66cafa5d",
     "label": "p. 117 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 51.4,
       "ex": "u10a16"
      }
     ],
     "hd": "e95ba337",
     "vec": "5cdc600d"
    },
    {
     "img": "pages/p118.jpg?v=0595a3ea",
     "label": "p. 118 · Real-world task",
     "hd": "7461d72d",
     "vec": "7f19c2e8"
    },
    {
     "img": "pages/p119.jpg?v=45d180ff",
     "label": "p. 119 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.9,
       "ex": "u10can"
      }
     ],
     "hd": "661030f5",
     "vec": "489bee59"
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
     "script": "1 We were hoping for something a little lower. 2 That might be a bit difficult for us. 3 Would you consider a longer contract? 4 I'm not sure we could agree to that. 5 Perhaps we could meet in the middle?\nYou hear each sentence twice (a and b). One version is flat and direct; the other is soft and tentative, with a rising-falling voice."
    },
    {
     "id": "10.4",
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
       "q": "1. Our first offer: ___ won per bar.",
       "answer": [
        "1,500",
        "1500",
        "1.500"
       ]
      },
      {
       "q": "2. Our cost: about ___ won per bar.",
       "answer": [
        "1,250",
        "1250",
        "1.250"
       ]
      },
      {
       "q": "The plan is for a contract with ___.",
       "answer": [
        "GoMart",
        "Go Mart"
       ]
      },
      {
       "q": "How many points of the plan are still open (?)? ___",
       "answer": [
        "4",
        "four"
       ]
      }
     ],
     "note": "Use the plan on page 110."
    },
    "u10L2a": {
     "title": "2a · Preparing the negotiation",
     "type": "quiz",
     "items": [
      {
       "q": "What is Verdeo's cost per bar?",
       "options": [
        "about 1,250 won",
        "about 1,300 won",
        "about 1,500 won"
       ],
       "answer": 0
      },
      {
       "q": "What will Ms Han probably ask for?",
       "options": [
        "free samples",
        "exclusivity in convenience stores",
        "a lower volume"
       ],
       "answer": 1
      },
      {
       "q": "What will Verdeo do if there's no deal?",
       "options": [
        "stop selling in Korea",
        "stay with Hanbit",
        "find another chain"
       ],
       "answer": 1
      },
      {
       "q": "Why does Rafael say they are stronger?",
       "options": [
        "They don't need the deal.",
        "Their price is low.",
        "Ms Han likes them."
       ],
       "answer": 0
      },
      {
       "q": "What is Rafael's rule?",
       "options": [
        "Always say yes.",
        "Never give without getting something back.",
        "Never talk about price first."
       ],
       "answer": 1
      }
     ],
     "note": "Listen to Rafael and Leo and choose the correct answer.",
     "audio": "10.1"
    },
    "u10a3": {
     "title": "3 · Negotiating",
     "type": "gap",
     "items": [
      {
       "q": "1. terms → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "2. volume → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "3. bottom line → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. concession → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "5. counter-offer → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "6. deadlock → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "7. compromise → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "8. walk away → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a the lowest you can accept · b a new offer in reply · c the conditions of an agreement · d both sides accept less · e stop without a deal · f something you agree to give · g the amount in an order · h nobody will change position"
    },
    "u10a4": {
     "title": "4 · Rafael's notes",
     "type": "gap",
     "items": [
      {
       "q": "Their first offer was too low, so we made a ___-offer.",
       "answer": [
        "counter"
       ]
      },
      {
       "q": "They want ___: only GoMart in convenience stores.",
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
       "q": "Talks reached a ___ over price.",
       "answer": [
        "deadlock"
       ]
      },
      {
       "q": "In the end, a ___-win deal!",
       "answer": [
        "win"
       ]
      }
     ]
    },
    "u10a6": {
     "title": "6 · First or second conditional?",
     "type": "quiz",
     "items": [
      {
       "q": "\"If you order 20,000 bars, we'll give you a discount.\" The situation is …",
       "options": [
        "real and possible",
        "imaginary or unlikely"
       ],
       "answer": 0
      },
      {
       "q": "\"If we sold at 1,200, we'd lose money.\" The situation is …",
       "options": [
        "real and possible",
        "imaginary or unlikely"
       ],
       "answer": 1
      },
      {
       "q": "Which form follows if in the second conditional?",
       "options": [
        "the Present Simple",
        "the Past Simple"
       ],
       "answer": 1
      },
      {
       "q": "Why do negotiators often use the second conditional?",
       "options": [
        "It sounds softer and less direct.",
        "It is about the past."
       ],
       "answer": 0
      }
     ],
     "note": "Look at the sentences on page 113."
    },
    "u10a7": {
     "title": "7 · Choose the correct form",
     "type": "quiz",
     "items": [
      {
       "q": "If we ___ a longer contract, we could lower the price.",
       "options": [
        "signed",
        "will sign"
       ],
       "answer": 0
      },
      {
       "q": "If you order today, we ___ deliver on Monday.",
       "options": [
        "'ll",
        "'d"
       ],
       "answer": 0
      },
      {
       "q": "What would you do if they ___ no?",
       "options": [
        "said",
        "say"
       ],
       "answer": 0
      },
      {
       "q": "If I ___ you, I'd accept the offer.",
       "options": [
        "were",
        "am"
       ],
       "answer": 0
      },
      {
       "q": "We won't agree ___ the price is right.",
       "options": [
        "unless",
        "if"
       ],
       "answer": 0
      },
      {
       "q": "If we had more time, we ___ test the product first.",
       "options": [
        "would",
        "will"
       ],
       "answer": 0
      },
      {
       "q": "We can deliver weekly as ___ as you pay within 30 days.",
       "options": [
        "long",
        "soon"
       ],
       "answer": 0
      }
     ]
    },
    "u10a9": {
     "title": "9 · Four rules of win-win negotiation",
     "type": "gap",
     "items": [
      {
       "q": "Interests, not positions → rule ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "Never give without getting → rule ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "Know your alternative → rule ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "People and problems → rule ___",
       "answer": [
        "4"
       ]
      }
     ],
     "note": "Write the number of the rule (1–4)."
    },
    "u10a10": {
     "title": "10 · Four rules of win-win negotiation",
     "type": "quiz",
     "items": [
      {
       "q": "What is a BATNA?",
       "options": [
        "your first offer",
        "what you will do if there is no deal",
        "the other side's price"
       ],
       "answer": 1
      },
      {
       "q": "Why is a strong BATNA useful?",
       "options": [
        "You won't accept a bad deal because you're afraid.",
        "You can ask for more money.",
        "It makes negotiations shorter."
       ],
       "answer": 0
      },
      {
       "q": "\"Our margins are very small\" is …",
       "options": [
        "a position",
        "an interest"
       ],
       "answer": 1
      },
      {
       "q": "Every concession should …",
       "options": [
        "be free",
        "have a price"
       ],
       "answer": 1
      },
      {
       "q": "Good negotiators are …",
       "options": [
        "hard on people, soft on problems",
        "hard on problems, soft on people"
       ],
       "answer": 1
      }
     ]
    },
    "u10a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "feeling sure about yourself → ___",
       "answer": [
        "confidence"
       ]
      },
      {
       "q": "the profit a seller makes on each product → ___",
       "answer": [
        "margins"
       ]
      },
      {
       "q": "full of new, clever ideas → ___",
       "answer": [
        "creative"
       ]
      },
      {
       "q": "with strong feelings → ___",
       "answer": [
        "emotional"
       ]
      }
     ]
    },
    "u10a12": {
     "title": "12 · Making proposals",
     "type": "gap",
     "items": [
      {
       "q": "If we sold at 1,200, we'd ___ money on every bar.",
       "answer": [
        "lose"
       ]
      },
      {
       "q": "What ___ we looked at the volume?",
       "answer": [
        "if"
       ]
      },
      {
       "q": "If you ___ 30,000 bars a month, we could go down to 1,400.",
       "answer": [
        "ordered"
       ]
      },
      {
       "q": "1,350 might be possible, as ___ as you agree to a twelve-month contract.",
       "answer": [
        "long"
       ]
      },
      {
       "q": "Twelve months … only ___ you give us exclusivity.",
       "answer": [
        "if"
       ]
      },
      {
       "q": "We'd ___ to discuss it with our CEO.",
       "answer": [
        "need"
       ]
      }
     ],
     "note": "lose · if · ordered · long · if · need",
     "audio": "10.2"
    },
    "u10L13": {
     "title": "13 · Tentative intonation",
     "type": "quiz",
     "items": [
      {
       "q": "1. We were hoping for something a little lower.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "2. That might be a bit difficult for us.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "3. Would you consider a longer contract?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "4. I'm not sure we could agree to that.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "5. Perhaps we could meet in the middle?",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      }
     ],
     "note": "Listen. You hear each sentence twice (a and b). Which version sounds polite and tentative?",
     "audio": "10.3"
    },
    "u10a16": {
     "title": "21 · A deal summary email",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Thank you for a very productive meeting …”",
       "options": [
        "thanks",
        "what we agreed",
        "conditions",
        "next steps",
        "request for confirmation"
       ],
       "answer": 0
      },
      {
       "q": "Teal: “Price: 1,350 won per bar. Volume: 20,000 bars a month …”",
       "options": [
        "thanks",
        "what we agreed",
        "conditions",
        "next steps",
        "request for confirmation"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “If bars remain unsold after 90 days, Verdeo will …”",
       "options": [
        "thanks",
        "what we agreed",
        "conditions",
        "next steps",
        "request for confirmation"
       ],
       "answer": 2
      },
      {
       "q": "Purple: “Our lawyers will send the contract by …”",
       "options": [
        "thanks",
        "what we agreed",
        "conditions",
        "next steps",
        "request for confirmation"
       ],
       "answer": 3
      },
      {
       "q": "Grey: “Could you confirm that this summary is correct?”",
       "options": [
        "thanks",
        "what we agreed",
        "conditions",
        "next steps",
        "request for confirmation"
       ],
       "answer": 4
      }
     ]
    },
    "u10a20": {
     "title": "17 · Final offer",
     "type": "quiz",
     "items": [
      {
       "q": "Verdeo offers exclusivity for twelve months.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han agrees to 4,000 stores by the till.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Rafael says 1,350 is the final offer.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Ms Han is worried about the risk.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Verdeo will take back unsold stock.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "They don't reach a deal.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      }
     ],
     "audio": "10.4"
    },
    "u10a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "The space by the till is cheap.",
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
       "q": "The final price is 1,300 won.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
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
       "q": "Leo asked a question before making a new offer.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      }
     ],
     "audio": "10.4"
    },
    "u10a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "If the bars were by the till, sales ___ be much higher.",
       "answer": [
        "would"
       ]
      },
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
     ]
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
   "card": "pages/card-u10.jpg?v=d62e4c7a",
   "card2": "pages/hd/card-u10.webp?v=8cbb466c"
  },
  {
   "short": "Unit 11",
   "title": "Presentations",
   "goals": "structuring a presentation · signposting · describing trends and graphs · handling questions · presenting online",
   "icon": "chart",
   "pages": [
    {
     "img": "pages/p120.jpg?v=08bf12be",
     "label": "p. 120 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.1,
       "ex": "u11a1b"
      }
     ],
     "hd": "cd6c676d",
     "vec": "ffded37b"
    },
    {
     "img": "pages/p121.jpg?v=9c0214e1",
     "label": "p. 121 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "11.1",
       "lex": "u11L2a"
      }
     ],
     "hd": "4810be6a",
     "vec": "5b33fd00"
    },
    {
     "img": "pages/p122.jpg?v=42984d0f",
     "label": "p. 122 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u11a3"
      },
      {
       "x": 96.4,
       "y": 34.8,
       "ex": "u11a4"
      }
     ],
     "hd": "dd81ea56",
     "vec": "de4a825a"
    },
    {
     "img": "pages/p123.jpg?v=b047bb4a",
     "label": "p. 123 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u11a6"
      },
      {
       "x": 3.6,
       "y": 53.6,
       "ex": "u11a7"
      }
     ],
     "hd": "9d900a53",
     "vec": "587305bf"
    },
    {
     "img": "pages/p124.jpg?v=d8d12067",
     "label": "p. 124 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 59,
       "ex": "u11a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u11a10"
      },
      {
       "x": 96.4,
       "y": 49.1,
       "ex": "u11a11"
      }
     ],
     "hd": "c46fbce4",
     "vec": "e1992116"
    },
    {
     "img": "pages/p125.jpg?v=ea2c13c1",
     "label": "p. 125 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 39.2,
       "audio": "11.2"
      },
      {
       "x": 3.6,
       "y": 43.8,
       "ex": "u11a12"
      },
      {
       "x": 96.4,
       "y": 39.2,
       "audio": "11.3",
       "lex": "u11L13"
      },
      {
       "x": 96.4,
       "y": 62.2,
       "audio": "11.3"
      }
     ],
     "hd": "00b703ec",
     "vec": "0ea94202"
    },
    {
     "img": "pages/p126.jpg?v=7373eb8b",
     "label": "p. 126 · Connected · Ep. 11",
     "hotspots": [
      {
       "x": 3.6,
       "y": 50.6,
       "audio": "11.4"
      },
      {
       "x": 3.6,
       "y": 55.2,
       "ex": "u11a20"
      },
      {
       "x": 3.6,
       "y": 69.5,
       "audio": "11.4"
      },
      {
       "x": 3.6,
       "y": 74.1,
       "ex": "u11a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u11a22"
      }
     ],
     "hd": "0e3441ec",
     "vec": "623f85fd"
    },
    {
     "img": "pages/p127.jpg?v=3f1ec039",
     "label": "p. 127 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 50,
       "ex": "u11a16"
      }
     ],
     "hd": "ae58b9e7",
     "vec": "65c7f9ed"
    },
    {
     "img": "pages/p128.jpg?v=23bc1d3e",
     "label": "p. 128 · Real-world task",
     "hd": "0d7b7197",
     "vec": "821b5839"
    },
    {
     "img": "pages/p129.jpg?v=6f51c7a8",
     "label": "p. 129 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.6,
       "ex": "u11can"
      }
     ],
     "hd": "7440491c",
     "vec": "963ab4f3"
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
     "script": "In our first six months | sales rose steadily | and in May | they reached | ninety-two THOUSAND bars. | That's a rise | of more than | a THOUSAND percent.\nPause at each line. Stress the key word in each chunk."
    },
    {
     "id": "11.4",
     "title": "Connected · Ep. 11: The launch pitch",
     "src": "",
     "script": "MARINA: Leo, Seoul is on the line. Whenever you're ready.\nLEO: Thank you, Marina. Good evening from Seoul – and good morning, São Paulo. Let me share my screen. Can everyone see the first slide?\nRAFAEL: Yes, we can see it.\nLEO: Great. I'd like to tell you three things today: where we are, why it worked, and what's next. First, where we are. As you can see, sales started slowly in December, with only 8,000 bars. Then, after the influencer campaign, they rose dramatically. In May, with GoMart, they peaked at 92,000. That's a rise of more than a thousand percent in six months.\nMARINA: Impressive. And costs?\nLEO: I'm coming to that. Costs have risen too, but much more slowly. Our shipping costs have actually fallen slightly since we started tracking every container online.\nRAFAEL: Leo, can I ask the hard question?\nLEO: Of course, Rafael.\nRAFAEL: In May you had the GoMart launch and a big campaign. What happens in the summer, when there's no campaign? Won't sales fall?\nLEO: That's a good question. And you're right – we expect sales to fall slightly in July and August. Our forecast is around 70,000 a month. But look at this: 40% of our buyers are repeat customers, and that number has risen steadily every month. So the base is real.\nRAFAEL: Hm. 70,000 at a lower marketing cost … that's still profitable.\nLEO: Which brings me to my third point: what's next. Japan has the same trends as Korea, and three distributors have already contacted us. So I'd like to propose one thing: an Asia office here in Seoul, to launch in Japan next year.\nMARINA: Thank you, Leo. Very clear. Can you stay on the call for five minutes after this? Just you and me.\nLEO: Of course.\n[After the call, in the Seoul office]\nJI-WOO: Leo! You did it! Why does Marina want to talk to you alone?\nLEO: I have no idea, Ji-woo. No idea at all."
    }
   ],
   "exercises": {
    "u11a1b": {
     "title": "1b · The slide",
     "type": "gap",
     "items": [
      {
       "q": "1. Sales in December: ___ bars.",
       "answer": [
        "8,000",
        "8000",
        "8.000"
       ]
      },
      {
       "q": "2. The peak was in ___.",
       "answer": [
        "may"
       ]
      },
      {
       "q": "3. Peak sales: ___ bars.",
       "answer": [
        "92,000",
        "92000",
        "92.000"
       ]
      },
      {
       "q": "4. Repeat customers: ___%",
       "answer": [
        "40"
       ]
      }
     ],
     "note": "Use the slide on page 120."
    },
    "u11L2a": {
     "title": "2a · Describing graphs",
     "type": "quiz",
     "items": [
      {
       "q": "Speaker 1: When did users peak?",
       "options": [
        "in June",
        "in July",
        "in January"
       ],
       "answer": 1
      },
      {
       "q": "Speaker 2: What happened in the third quarter?",
       "options": [
        "Costs fell sharply.",
        "Costs rose sharply.",
        "Costs fluctuated."
       ],
       "answer": 0
      },
      {
       "q": "Speaker 3: What is the market share now?",
       "options": [
        "2%",
        "2.5%",
        "3%"
       ],
       "answer": 1
      },
      {
       "q": "Speaker 4: How many online orders were there at the end of November?",
       "options": [
        "5,000",
        "about 15,000",
        "almost 20,000"
       ],
       "answer": 2
      }
     ],
     "note": "Listen to four people describing graphs and choose the correct answer.",
     "audio": "11.1"
    },
    "u11a3": {
     "title": "3 · Trends",
     "type": "gap",
     "items": [
      {
       "q": "1. rise / increase → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "2. fall / decrease → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "3. peak → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. level off → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "5. fluctuate → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "6. dramatically → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "7. steadily → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "8. slightly → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a reach the highest point · b go up and down · c go up · d slowly and regularly · e a little · f go down · g stop changing · h very much and very fast"
    },
    "u11a4": {
     "title": "4 · Describe the graph",
     "type": "gap",
     "items": [
      {
       "q": "Sales ___ steadily from January to April.",
       "answer": [
        "rose",
        "increased",
        "grew"
       ]
      },
      {
       "q": "They ___ in May at 90,000.",
       "answer": [
        "peaked"
       ]
      },
      {
       "q": "In June they fell ___ – only 2%.",
       "answer": [
        "slightly"
       ]
      },
      {
       "q": "Then they levelled ___ at about 88,000.",
       "answer": [
        "off"
       ]
      },
      {
       "q": "Prices ___ a lot during the year: up, down, up.",
       "answer": [
        "fluctuated"
       ]
      },
      {
       "q": "Online orders increased ___ – from 5,000 to 20,000.",
       "answer": [
        "dramatically",
        "sharply"
       ]
      }
     ]
    },
    "u11a6": {
     "title": "6 · Trends and tenses for results",
     "type": "quiz",
     "items": [
      {
       "q": "\"Sales rose sharply.\" Rose is a …",
       "options": [
        "verb",
        "noun"
       ],
       "answer": 0
      },
      {
       "q": "\"There was a sharp rise in sales.\" Sharp is an …",
       "options": [
        "adjective",
        "adverb"
       ],
       "answer": 0
      },
      {
       "q": "Which tense do we use for a finished period (last year, in May)?",
       "options": [
        "the Past Simple",
        "the Present Perfect"
       ],
       "answer": 0
      },
      {
       "q": "Which tense do we use for a period that continues to now (this year, since May)?",
       "options": [
        "the Past Simple",
        "the Present Perfect"
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 123."
    },
    "u11a7": {
     "title": "7 · Choose the correct form",
     "type": "quiz",
     "items": [
      {
       "q": "Sales rose ___ in March.",
       "options": [
        "sharply",
        "sharp"
       ],
       "answer": 0
      },
      {
       "q": "There was a ___ fall in costs.",
       "options": [
        "slight",
        "slightly"
       ],
       "answer": 0
      },
      {
       "q": "Prices increased ___ 10%.",
       "options": [
        "by",
        "of"
       ],
       "answer": 0
      },
      {
       "q": "There was an increase ___ 10%.",
       "options": [
        "of",
        "by"
       ],
       "answer": 0
      },
      {
       "q": "Last year our market share ___ 2%.",
       "options": [
        "was",
        "has been"
       ],
       "answer": 0
      },
      {
       "q": "Since January, costs ___ steadily.",
       "options": [
        "have risen",
        "rose"
       ],
       "answer": 0
      },
      {
       "q": "Sales ___ to 92,000 in May.",
       "options": [
        "rose",
        "have risen"
       ],
       "answer": 0
      }
     ]
    },
    "u11a9": {
     "title": "9 · Death by PowerPoint",
     "type": "gap",
     "items": [
      {
       "q": "The problem → paragraph ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "Structure and signposts → paragraph ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "Simple slides → paragraph ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "Online → paragraph ___",
       "answer": [
        "d"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–D)."
    },
    "u11a10": {
     "title": "10 · Death by PowerPoint",
     "type": "quiz",
     "items": [
      {
       "q": "What is \"death by PowerPoint\"?",
       "options": [
        "a speaker who reads lots of slides full of text",
        "a broken projector",
        "a presentation without slides"
       ],
       "answer": 0
      },
      {
       "q": "What is the simple structure?",
       "options": [
        "tell them what you will say, say it, tell them what you said",
        "start with a joke",
        "show the data first"
       ],
       "answer": 0
      },
      {
       "q": "How many ideas per slide?",
       "options": [
        "one",
        "three",
        "as many as possible"
       ],
       "answer": 0
      },
      {
       "q": "What should you do when you show a graph?",
       "options": [
        "read every number",
        "tell people what to look at",
        "show it very quickly"
       ],
       "answer": 1
      },
      {
       "q": "Online, you should look at …",
       "options": [
        "the screen",
        "the camera",
        "your notes"
       ],
       "answer": 1
      }
     ]
    },
    "u11a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "words that show where you are in a talk → ___",
       "answer": [
        "signposts"
       ]
      },
      {
       "q": "the written text you read from → ___",
       "answer": [
        "script"
       ]
      },
      {
       "q": "help, give strength to → ___",
       "answer": [
        "support"
       ]
      },
      {
       "q": "get ready for → prepare ___",
       "answer": [
        "for"
       ]
      }
     ]
    },
    "u11a12": {
     "title": "12 · Signposting",
     "type": "gap",
     "items": [
      {
       "q": "I've divided my presentation into three ___.",
       "answer": [
        "parts"
       ]
      },
      {
       "q": "___, I'll show you the sales figures.",
       "answer": [
        "first"
       ]
      },
      {
       "q": "___, I'll look at the plan for next year.",
       "answer": [
        "finally"
       ]
      },
      {
       "q": "So, let's ___ with sales.",
       "answer": [
        "start"
       ]
      },
      {
       "q": "Let's move ___ to our partners.",
       "answer": [
        "on"
       ]
      },
      {
       "q": "To ___ up, then: strong sales, two good partners and a clear plan.",
       "answer": [
        "sum"
       ]
      }
     ],
     "note": "parts · First · Finally · start · on · sum",
     "audio": "11.2"
    },
    "u11L13": {
     "title": "13 · Pausing and emphasis",
     "type": "quiz",
     "items": [
      {
       "q": "Where does the speaker pause?",
       "options": [
        "between chunks of meaning",
        "after every word"
       ],
       "answer": 0
      },
      {
       "q": "Which word is stressed? \"ninety-two THOUSAND bars\"",
       "options": [
        "ninety-two",
        "thousand",
        "bars"
       ],
       "answer": 1
      },
      {
       "q": "Why do presenters pause?",
       "options": [
        "to give the audience time to understand",
        "because they forgot the text"
       ],
       "answer": 0
      }
     ],
     "note": "Listen. Mark the pauses and the stressed words.",
     "audio": "11.3"
    },
    "u11a16": {
     "title": "21 · Slides and speaker notes",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Korea · six months in numbers”",
       "options": [
        "title slide",
        "key number",
        "reason",
        "next step"
       ],
       "answer": 0
      },
      {
       "q": "Teal: “+1,000% – 8,000 to 92,000 bars”",
       "options": [
        "title slide",
        "key number",
        "reason",
        "next step"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “Why? Flavours · Influencer · GoMart”",
       "options": [
        "title slide",
        "key number",
        "reason",
        "next step"
       ],
       "answer": 2
      },
      {
       "q": "Purple: “Next: Japan 2027”",
       "options": [
        "title slide",
        "key number",
        "reason",
        "next step"
       ],
       "answer": 3
      }
     ]
    },
    "u11a20": {
     "title": "17 · The launch pitch",
     "type": "quiz",
     "items": [
      {
       "q": "Leo says he will talk about three things.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Sales peaked in December.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Shipping costs have fallen slightly.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Leo expects sales to fall in the summer.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Leo proposes an Asia office in Seoul.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Marina wants to talk to Rafael after the call.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      }
     ],
     "audio": "11.4"
    },
    "u11a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Costs have risen faster than sales.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Rafael's question is about the summer.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "The summer forecast is 90,000 bars a month.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Leo presents in the morning, Seoul time.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "No Japanese distributors have contacted Verdeo.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ],
     "audio": "11.4"
    },
    "u11a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "Can everyone see the first ___?",
       "answer": [
        "slide"
       ]
      },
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
     ]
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
       "q": "I can answer questions politely after a presentation."
      },
      {
       "q": "I can present effectively online."
      }
     ]
    }
   },
   "card": "pages/card-u11.jpg?v=c34f34f9",
   "card2": "pages/hd/card-u11.webp?v=ee057e6d"
  },
  {
   "short": "Unit 12",
   "title": "Leadership & Career Development",
   "goals": "describing leadership styles · giving feedback · setting goals · job interviews · planning your career",
   "icon": "compass",
   "pages": [
    {
     "img": "pages/p130.jpg?v=f203b0c0",
     "label": "p. 130 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u12a1b"
      }
     ],
     "hd": "27ce03d2",
     "vec": "3d3059fc"
    },
    {
     "img": "pages/p131.jpg?v=0f0be893",
     "label": "p. 131 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "12.1",
       "lex": "u12L2a"
      }
     ],
     "hd": "a6975294",
     "vec": "f1732778"
    },
    {
     "img": "pages/p132.jpg?v=cc6f4648",
     "label": "p. 132 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u12a3"
      },
      {
       "x": 96.4,
       "y": 42.9,
       "ex": "u12a4"
      }
     ],
     "hd": "2a5aa533",
     "vec": "0834a0ab"
    },
    {
     "img": "pages/p133.jpg?v=f2cae25e",
     "label": "p. 133 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u12a6"
      },
      {
       "x": 3.6,
       "y": 49,
       "ex": "u12a7"
      }
     ],
     "hd": "ff967a28",
     "vec": "b3f01eb9"
    },
    {
     "img": "pages/p134.jpg?v=a6514efc",
     "label": "p. 134 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.8,
       "ex": "u12a9"
      },
      {
       "x": 96.4,
       "y": 32.3,
       "ex": "u12a10"
      },
      {
       "x": 96.4,
       "y": 52.5,
       "ex": "u12a11"
      }
     ],
     "hd": "33b2b214",
     "vec": "a919e369"
    },
    {
     "img": "pages/p135.jpg?v=41baae56",
     "label": "p. 135 · Functional language & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 39.2,
       "audio": "12.2"
      },
      {
       "x": 3.6,
       "y": 43.8,
       "ex": "u12a12"
      },
      {
       "x": 96.4,
       "y": 39.2,
       "audio": "12.3",
       "lex": "u12L13"
      },
      {
       "x": 96.4,
       "y": 66,
       "audio": "12.3"
      }
     ],
     "hd": "5527edf8",
     "vec": "a527f43a"
    },
    {
     "img": "pages/p136.jpg?v=9cfca7d7",
     "label": "p. 136 · Connected · Ep. 12",
     "hotspots": [
      {
       "x": 3.6,
       "y": 49,
       "audio": "12.4"
      },
      {
       "x": 3.6,
       "y": 53.6,
       "ex": "u12a20"
      },
      {
       "x": 3.6,
       "y": 70,
       "audio": "12.4"
      },
      {
       "x": 3.6,
       "y": 74.6,
       "ex": "u12a21"
      },
      {
       "x": 96.4,
       "y": 44.5,
       "ex": "u12a22"
      }
     ],
     "hd": "7aeadbe6",
     "vec": "8a525c6f"
    },
    {
     "img": "pages/p137.jpg?v=47049f4d",
     "label": "p. 137 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 55.9,
       "ex": "u12a16"
      }
     ],
     "hd": "c6006e97",
     "vec": "ca4f090b"
    },
    {
     "img": "pages/p138.jpg?v=1d6554de",
     "label": "p. 138 · Real-world task",
     "hd": "9768d1fa",
     "vec": "d881e4df"
    },
    {
     "img": "pages/p139.jpg?v=591c0276",
     "label": "p. 139 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.9,
       "ex": "u12can"
      }
     ],
     "hd": "8f14ec1e",
     "vec": "1c690ba3"
    },
    {
     "img": "pages/p140.jpg?v=20d61f05",
     "label": "p. 140 · Review 4 · Game",
     "hd": "1a29be48",
     "vec": "bfc93a03"
    },
    {
     "img": "pages/p141.jpg?v=e7b4d81d",
     "label": "p. 141 · Review 4 · Skills",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "r4a2"
      },
      {
       "x": 96.4,
       "y": 13.4,
       "audio": "R4"
      },
      {
       "x": 96.4,
       "y": 18,
       "ex": "r4a4"
      },
      {
       "x": 96.4,
       "y": 41.5,
       "ex": "r4a5"
      }
     ],
     "hd": "027571eb",
     "vec": "53848f44"
    },
    {
     "img": "pages/p142.jpg?v=d278dcaf",
     "label": "p. 142 · Review 4 · Mediation",
     "hd": "702c2dbd",
     "vec": "07bb5e3b"
    },
    {
     "img": "pages/p143.jpg?v=5de54e48",
     "label": "p. 143 · Review 4 · Culture",
     "hd": "284dd223",
     "vec": "6e13ca9d"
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
     "script": "LEO: Ji-woo, have you got ten minutes? I'd like to give you some feedback on the GoMart launch.\nJI-WOO: Sure. Should I be worried?\nLEO: Not at all. First, the store displays were excellent. GoMart said they were the best they'd seen this year. You've been managing fifty stores on your own – that's amazing.\nJI-WOO: Thank you!\nLEO: One thing you could improve is asking for help earlier. You've been working until midnight all week. Next time, tell me, and we'll find more people.\nJI-WOO: You're right. I didn't want to look like I couldn't do it.\nLEO: I understand. But asking for help isn't a weakness. So, what would you like to do next?\nJI-WOO: I'd love to manage a campaign on my own.\nLEO: Then let's make that your goal for next quarter."
    },
    {
     "id": "12.3",
     "title": "Sounding confident",
     "src": "",
     "script": "1 I'm very interested in this position. 2 I've been leading a team of twelve people. 3 My greatest strength is solving problems. 4 I'm ready to take on a new challenge. 5 I'd be happy to relocate.\nYou hear each sentence twice (a and b). One version is unsure, with rising intonation; the other is confident, with a clear fall at the end."
    },
    {
     "id": "12.4",
     "title": "Connected · Ep. 12: One year later",
     "src": "",
     "script": "MARINA: So, Leo. One year as Head of Asia. How does it feel?\nLEO: Honestly? Like five years. We've been working non-stop since the GoMart deal. But it's the best job I've ever had.\nMARINA: The numbers agree with you. And the team?\nLEO: Twenty-two people now. Hana has been building the team since January. She's been interviewing all week for the Japan launch.\nHANA: And I've found our new Marketing Manager for Japan.\nMARINA: Really? Who?\nHANA: Someone you know. Ji-woo. Her interview yesterday was the best I've ever seen. I asked her to describe a difficult situation, and she talked about the wrong delivery: the situation, her task, what she did and the result. A perfect STAR answer.\nLEO: She's been doing half of that job for months already.\nMARINA: Then let's make it official. Ji-woo? Have you got a minute?\nJI-WOO: Yes? … Is something wrong?\nMARINA: The opposite. We'd like to offer you the Japan job.\nJI-WOO: Really? I … thank you! I won't let you down.\nMARINA: One piece of feedback before you start. Delegate more. If you'd asked for help last year, you wouldn't have been so tired.\nJI-WOO: Leo told me the same thing. I've been practising.\nMARINA: Good. You know, Leo, if you hadn't hired Ji-woo in Busan, we wouldn't have found our Japan manager.\nLEO: And if my suitcase hadn't gone to Tokyo, I wouldn't have bought this shirt.\nHANA: You're still wearing that shirt?\nLEO: It's my lucky shirt. And today, I think we all got lucky."
    },
    {
     "id": "R4",
     "title": "Review 4 · Hana's welcome talk",
     "src": "",
     "script": "HANA: Good morning, everyone, and a special welcome to our six new colleagues, who start today. I'm Hana Kim, Head of People for Verdeo Asia, and I'd like to say a few words about our plans. First, our team. We're twenty-two people today, and we plan to be thirty by December. Second, our goals. Sales in Korea rose by more than a thousand percent last year. This year, we're opening in Japan. Finally, how we work. I hope everyone here feels free to ask questions and to disagree. And if you ever need feedback – or a map of Seoul – Leo is happy to help."
    }
   ],
   "exercises": {
    "u12a1b": {
     "title": "1b · The profile",
     "type": "gap",
     "items": [
      {
       "q": "1. Leo's job now: Head of ___",
       "answer": [
        "asia"
       ]
      },
      {
       "q": "2. Based in: ___",
       "answer": [
        "seoul"
       ]
      },
      {
       "q": "3. He has been working for Verdeo for ___ years.",
       "answer": [
        "5",
        "five"
       ]
      },
      {
       "q": "4. Team: ___ people",
       "answer": [
        "22",
        "twenty-two"
       ]
      }
     ],
     "note": "Use the profile on page 130."
    },
    "u12L2a": {
     "title": "2a · My best boss",
     "type": "quiz",
     "items": [
      {
       "q": "Speaker 1: What did Ruth do?",
       "options": [
        "She told her exactly what to do.",
        "She let her decide.",
        "She gave her more money."
       ],
       "answer": 1
      },
      {
       "q": "Speaker 2: When did the hotel manager give feedback?",
       "options": [
        "every Friday",
        "once a year",
        "never"
       ],
       "answer": 0
      },
      {
       "q": "Speaker 2: How did the speaker feel at first?",
       "options": [
        "She loved it.",
        "She hated it.",
        "She didn't notice."
       ],
       "answer": 1
      },
      {
       "q": "Speaker 3: What did the first manager encourage her to do?",
       "options": [
        "apply for a job abroad",
        "study a new language",
        "start her own company"
       ],
       "answer": 0
      },
      {
       "q": "Speaker 3: Where does she work today?",
       "options": [
        "Lisbon",
        "Singapore",
        "Seoul"
       ],
       "answer": 1
      }
     ],
     "note": "Listen to three people talking about their best boss and choose the correct answer.",
     "audio": "12.1"
    },
    "u12a3": {
     "title": "3 · Leadership and careers",
     "type": "gap",
     "items": [
      {
       "q": "1. delegate → ___",
       "answer": [
        "c"
       ]
      },
      {
       "q": "2. empower → ___",
       "answer": [
        "f"
       ]
      },
      {
       "q": "3. motivate → ___",
       "answer": [
        "a"
       ]
      },
      {
       "q": "4. constructive → ___",
       "answer": [
        "h"
       ]
      },
      {
       "q": "5. promotion → ___",
       "answer": [
        "b"
       ]
      },
      {
       "q": "6. relocate → ___",
       "answer": [
        "g"
       ]
      },
      {
       "q": "7. mentor → ___",
       "answer": [
        "d"
       ]
      },
      {
       "q": "8. work-life balance → ___",
       "answer": [
        "e"
       ]
      }
     ],
     "note": "a make someone want to work hard · b a move to a more important job · c give part of your work to someone · d an experienced adviser · e a healthy mix of work and private life · f give people freedom to decide · g move to live and work in another place · h helpful, with the aim of improving"
    },
    "u12a4": {
     "title": "4 · Ji-woo's goals",
     "type": "gap",
     "items": [
      {
       "q": "Get a ___ to manager in the next year.",
       "answer": [
        "promotion"
       ]
      },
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
       "q": "Be ready to ___ to Tokyo if needed.",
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
     ]
    },
    "u12a6": {
     "title": "6 · Present Perfect Continuous and third conditional",
     "type": "quiz",
     "items": [
      {
       "q": "\"I've been working here for a year.\" Do I still work here?",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "How do we make the Present Perfect Continuous?",
       "options": [
        "have / has + been + -ing",
        "had + been + -ing",
        "have + -ing"
       ],
       "answer": 0
      },
      {
       "q": "\"If Leo hadn't gone to Busan, he wouldn't have met Yuna.\" Did Leo go to Busan?",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Which tense do we use after if in these sentences?",
       "options": [
        "the Past Simple",
        "the Past Perfect",
        "would have + past participle"
       ],
       "answer": 1
      }
     ],
     "note": "Look at the sentences on page 133."
    },
    "u12a7": {
     "title": "7 · Choose the correct form",
     "type": "quiz",
     "items": [
      {
       "q": "I've ___ English for six years.",
       "options": [
        "been studying",
        "studying"
       ],
       "answer": 0
      },
      {
       "q": "How long ___ working here?",
       "options": [
        "have you been",
        "are you"
       ],
       "answer": 0
      },
      {
       "q": "She's been ___ all morning – she's tired.",
       "options": [
        "interviewing",
        "interviewed"
       ],
       "answer": 0
      },
      {
       "q": "I've ___ three reports today.",
       "options": [
        "written",
        "been writing"
       ],
       "answer": 0
      },
      {
       "q": "If I hadn't moved to Seoul, I ___ Korean.",
       "options": [
        "wouldn't have learned",
        "wouldn't learn"
       ],
       "answer": 0
      },
      {
       "q": "If she ___ the job last year, she would have moved to Tokyo.",
       "options": [
        "had taken",
        "took"
       ],
       "answer": 0
      },
      {
       "q": "If I'd known about the job, I ___ for it.",
       "options": [
        "would have applied",
        "would apply"
       ],
       "answer": 0
      }
     ]
    },
    "u12a9": {
     "title": "9 · What makes a good leader?",
     "type": "gap",
     "items": [
      {
       "q": "Old ideas → paragraph ___",
       "answer": [
        "a"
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
      },
      {
       "q": "Culture → paragraph ___",
       "answer": [
        "d"
       ]
      }
     ],
     "note": "Write the letter of the paragraph (A–D)."
    },
    "u12a10": {
     "title": "10 · What makes a good leader?",
     "type": "quiz",
     "items": [
      {
       "q": "What did people use to think about leaders?",
       "options": [
        "They were born, not made.",
        "They were quiet.",
        "They were good listeners."
       ],
       "answer": 0
      },
      {
       "q": "What was the most important factor in successful teams?",
       "options": [
        "high salaries",
        "psychological safety",
        "long hours"
       ],
       "answer": 1
      },
      {
       "q": "What does delegating mean?",
       "options": [
        "trusting people to do work their own way",
        "doing everything yourself",
        "giving feedback once a year"
       ],
       "answer": 0
      },
      {
       "q": "How often do good leaders give feedback?",
       "options": [
        "once a year",
        "regularly",
        "only when there is a problem"
       ],
       "answer": 1
      },
      {
       "q": "What do international leaders learn to do?",
       "options": [
        "adapt their style",
        "use one style everywhere",
        "avoid feedback"
       ],
       "answer": 0
      }
     ]
    },
    "u12a11": {
     "title": "11 · Words from the text",
     "type": "gap",
     "items": [
      {
       "q": "a reason that helps something happen → ___",
       "answer": [
        "factor"
       ]
      },
      {
       "q": "not worried about how others will react → feeling ___",
       "answer": [
        "safe"
       ]
      },
      {
       "q": "help someone develop → help them ___",
       "answer": [
        "grow"
       ]
      },
      {
       "q": "change to suit a new situation → ___",
       "answer": [
        "adapt"
       ]
      }
     ]
    },
    "u12a12": {
     "title": "12 · Giving feedback",
     "type": "gap",
     "items": [
      {
       "q": "I'd like to give you some ___ on the GoMart launch.",
       "answer": [
        "feedback"
       ]
      },
      {
       "q": "The store displays were ___.",
       "answer": [
        "excellent"
       ]
      },
      {
       "q": "You've been ___ fifty stores on your own.",
       "answer": [
        "managing"
       ]
      },
      {
       "q": "One thing you could ___ is asking for help earlier.",
       "answer": [
        "improve"
       ]
      },
      {
       "q": "Asking for help isn't a ___.",
       "answer": [
        "weakness"
       ]
      },
      {
       "q": "Let's make that your ___ for next quarter.",
       "answer": [
        "goal"
       ]
      }
     ],
     "note": "feedback · excellent · managing · improve · weakness · goal",
     "audio": "12.2"
    },
    "u12L13": {
     "title": "13 · Sounding confident",
     "type": "quiz",
     "items": [
      {
       "q": "1. I'm very interested in this position.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "2. I've been leading a team of twelve people.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "3. My greatest strength is solving problems.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "4. I'm ready to take on a new challenge.",
       "options": [
        "a",
        "b"
       ],
       "answer": 0
      },
      {
       "q": "5. I'd be happy to relocate.",
       "options": [
        "a",
        "b"
       ],
       "answer": 1
      },
      {
       "q": "Which word is stressed in sentence 3?",
       "options": [
        "my",
        "greatest",
        "is"
       ],
       "answer": 1
      }
     ],
     "note": "Listen. You hear each sentence twice (a and b). Which version sounds confident?",
     "audio": "12.3"
    },
    "u12a16": {
     "title": "21 · A cover letter",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “I am writing to apply for the position of …”",
       "options": [
        "reason for writing",
        "experience",
        "strengths and fit",
        "closing"
       ],
       "answer": 0
      },
      {
       "q": "Teal: “For the past three years, I have been working as …”",
       "options": [
        "reason for writing",
        "experience",
        "strengths and fit",
        "closing"
       ],
       "answer": 1
      },
      {
       "q": "Amber: “I am particularly good at … and I would bring …”",
       "options": [
        "reason for writing",
        "experience",
        "strengths and fit",
        "closing"
       ],
       "answer": 2
      },
      {
       "q": "Purple: “I would welcome the opportunity to discuss …”",
       "options": [
        "reason for writing",
        "experience",
        "strengths and fit",
        "closing"
       ],
       "answer": 3
      }
     ]
    },
    "u12a20": {
     "title": "17 · One year later",
     "type": "quiz",
     "items": [
      {
       "q": "Leo has been Head of Asia for a year.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Marina is unhappy with the numbers.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Hana has been interviewing for the Japan launch.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Ji-woo talked about the wrong delivery in her interview.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      },
      {
       "q": "Ji-woo says no to the job.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 1
      },
      {
       "q": "Leo is wearing the shirt from Busan.",
       "options": [
        "Yes",
        "No"
       ],
       "answer": 0
      }
     ],
     "audio": "12.4"
    },
    "u12a21": {
     "title": "18 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Leo thinks it is the best job he has ever had.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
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
       "q": "Verdeo is launching in Japan because of Min-jun.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      }
     ],
     "audio": "12.4"
    },
    "u12a22": {
     "title": "19 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "We've been working non-___ since the GoMart deal.",
       "answer": [
        "stop"
       ]
      },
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
     ]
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
       "q": "Which country is Verdeo launching in next?",
       "options": [
        "Korea",
        "Japan",
        "China"
       ],
       "answer": 1
      },
      {
       "q": "How big is the team?",
       "options": [
        "four people",
        "twelve people",
        "twenty-five people"
       ],
       "answer": 0
      },
      {
       "q": "Is Japanese necessary?",
       "options": [
        "Yes, it is a must.",
        "No, it is a plus."
       ],
       "answer": 1
      },
      {
       "q": "Where will the interviews take place?",
       "options": [
        "in Seoul",
        "online",
        "in São Paulo"
       ],
       "answer": 0
      }
     ],
     "note": "Read the job advert on page 141."
    },
    "r4a4": {
     "title": "Review 4 · 4 · Hana's welcome talk",
     "type": "gap",
     "items": [
      {
       "q": "Hana's job: Head of ___",
       "answer": [
        "people"
       ]
      },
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
     "audio": "R4"
    },
    "r4a5": {
     "title": "Review 4 · 5 · Language check",
     "type": "gap",
     "items": [
      {
       "q": "If you order 20,000 bars, we'll ___ you a discount.",
       "answer": [
        "give"
       ]
      },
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
       "q": "I've been ___ here for a year now.",
       "answer": [
        "working"
       ]
      },
      {
       "q": "If I hadn't missed that flight, I ___ have met her.",
       "answer": [
        "wouldn't",
        "would not"
       ]
      }
     ],
     "note": "Complete the sentences with one word."
    }
   },
   "card": "pages/card-u12.jpg?v=2a1dea92",
   "card2": "pages/hd/card-u12.webp?v=1ec5de3f"
  },
  {
   "short": "Start here",
   "title": "How this book works",
   "kind": "intro",
   "pages": [
    {
     "img": "pages/p001.jpg?v=a95b66a5",
     "label": "Cover",
     "hd": "35fd01e4",
     "vec": "09e75f3b"
    },
    {
     "img": "pages/p002.jpg?v=e1431b61",
     "label": "Credits & digital book",
     "hd": "a212ff52",
     "vec": "c4c979c2"
    },
    {
     "img": "pages/p003.jpg?v=e3bce581",
     "label": "How this book works",
     "hd": "2bf2204a",
     "vec": "9e8bf3ee"
    },
    {
     "img": "pages/p004.jpg?v=39a683df",
     "label": "Meet the team",
     "hd": "faef168f",
     "vec": "74b45d87"
    },
    {
     "img": "pages/p005.jpg?v=e9b91b05",
     "label": "Contents · Units 1–4",
     "hd": "be0865a2",
     "vec": "0384de26"
    },
    {
     "img": "pages/p006.jpg?v=258ce104",
     "label": "Contents · Units 5–8",
     "hd": "a23f36dd",
     "vec": "379f8972"
    },
    {
     "img": "pages/p007.jpg?v=fb781e64",
     "label": "Contents · Units 9–12",
     "hd": "ee75cb30",
     "vec": "89eef03b"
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
     "img": "pages/p144.jpg?v=73c440d7",
     "label": "p. 144 · Grammar overview",
     "hd": "06983530",
     "vec": "006d41a4"
    },
    {
     "img": "pages/p145.jpg?v=b08485b1",
     "label": "p. 145 · Grammar overview",
     "hd": "aef9c149",
     "vec": "8e3e6cff"
    },
    {
     "img": "pages/p146.jpg?v=6a73f107",
     "label": "p. 146 · Grammar overview",
     "hd": "49278aee",
     "vec": "9a6c32dc"
    },
    {
     "img": "pages/p147.jpg?v=932163fa",
     "label": "p. 147 · Grammar overview",
     "hd": "9d298998",
     "vec": "b89e0657"
    },
    {
     "img": "pages/p148.jpg?v=007de997",
     "label": "p. 148 · Grammar overview",
     "hd": "141cf537",
     "vec": "fe469ea7"
    },
    {
     "img": "pages/p149.jpg?v=f7b53bf6",
     "label": "p. 149 · Grammar overview",
     "hd": "6aff5c0f",
     "vec": "66c983c3"
    },
    {
     "img": "pages/p150.jpg?v=7ab51bf3",
     "label": "p. 150 · Grammar overview",
     "hd": "90ecdee6",
     "vec": "55758723"
    },
    {
     "img": "pages/p151.jpg?v=3efc05a1",
     "label": "p. 151 · Wordlist",
     "hd": "a708e1aa",
     "vec": "b73dda33"
    },
    {
     "img": "pages/p152.jpg?v=0119dac8",
     "label": "p. 152 · Wordlist",
     "hd": "3d347c3e",
     "vec": "d300cfcd"
    },
    {
     "img": "pages/p153.jpg?v=8b8e48a0",
     "label": "p. 153 · Wordlist",
     "hd": "dc81f863",
     "vec": "84f5a5d0"
    },
    {
     "img": "pages/p154.jpg?v=587c9801",
     "label": "p. 154 · Wordlist",
     "hd": "8f66fdf5",
     "vec": "11028e8b"
    },
    {
     "img": "pages/p155.jpg?v=09a745a8",
     "label": "p. 155 · Wordlist",
     "hd": "c0e3be71",
     "vec": "7120dbc2"
    },
    {
     "img": "pages/p156.jpg?v=135f840b",
     "label": "p. 156 · Audioscripts",
     "hd": "e52dd638",
     "vec": "32b8d83b"
    },
    {
     "img": "pages/p157.jpg?v=5926c366",
     "label": "p. 157 · Audioscripts",
     "hd": "11ad3644",
     "vec": "fbadbf76"
    },
    {
     "img": "pages/p158.jpg?v=994ec4fc",
     "label": "p. 158 · Audioscripts",
     "hd": "1ea592b0",
     "vec": "dc537985"
    },
    {
     "img": "pages/p159.jpg?v=1a5f1bdc",
     "label": "p. 159 · Audioscripts",
     "hd": "7bb434ef",
     "vec": "7bee7496"
    },
    {
     "img": "pages/p160.jpg?v=bb068937",
     "label": "p. 160 · Audioscripts",
     "hd": "60125cdd",
     "vec": "610ec625"
    },
    {
     "img": "pages/p161.jpg?v=70cad93a",
     "label": "p. 161 · Audioscripts",
     "hd": "126c08c7",
     "vec": "9df8badd"
    },
    {
     "img": "pages/p162.jpg?v=d53fdb0e",
     "label": "p. 162 · Audioscripts",
     "hd": "e798fe25",
     "vec": "ae4a9119"
    },
    {
     "img": "pages/p163.jpg?v=de1fcfd4",
     "label": "p. 163 · Audioscripts",
     "hd": "25126288",
     "vec": "d694b9ff"
    },
    {
     "img": "pages/p164.jpg?v=dd2a7e35",
     "label": "p. 164 · Audioscripts",
     "hd": "93f63a91",
     "vec": "f97ec012"
    },
    {
     "img": "pages/p165.jpg?v=dad14bad",
     "label": "p. 165 · Audioscripts",
     "hd": "4c270539",
     "vec": "9437083a"
    },
    {
     "img": "pages/p166.jpg?v=607745fd",
     "label": "p. 166 · Audioscripts",
     "hd": "95030bc2",
     "vec": "0932de01"
    },
    {
     "img": "pages/p167.jpg?v=2aa97dd2",
     "label": "p. 167 · Audioscripts",
     "hd": "db710f8b",
     "vec": "da0bea85"
    }
   ],
   "tracks": [],
   "exercises": {}
  }
 ],
 "coverSmall2": "pages/hd/cover-sm.webp?v=b9f78d63",
 "tbCoverSmall2": "pages/hd/tb-cover-sm.webp?v=b337eeb9"
};
