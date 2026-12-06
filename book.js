/* ===== CONTENIDO DEL LIBRO =====
   units[0..11] = las 12 unidades (las que tienen pages[] vacías salen como "Coming soon").
   units[12] = Start here (páginas iniciales) · units[13] = Extras (gramática y transcripciones).
   Para añadir un audio: pon el MP3 en la carpeta audio y escribe su ruta en "src", p. ej. "audio/1.1.mp3".
   Hotspots: x / y = posición del botón en % de la página; audio = pista; ex = ejercicio interactivo. */
const BOOK = {
 "title": "Business English in Practice",
 "level": "B2",
 "author": "Victor Boada",
 "cover": "pages/p001.jpg",
 "coverSmall": "pages/cover-sm.jpg",
 "units": [
  {
   "short": "Unit 1",
   "title": "Professional Introductions & Networking",
   "goals": "introducing yourself · talking about your job · describing your experience · starting and ending conversations · writing a professional profile",
   "icon": "hands",
   "pages": [
    {
     "img": "pages/p008.jpg",
     "label": "p. 8 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.7,
       "ex": "u1a1b"
      }
     ]
    },
    {
     "img": "pages/p009.jpg",
     "label": "p. 9 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.6,
       "audio": "1.1",
       "lex": "u1L2a"
      }
     ]
    },
    {
     "img": "pages/p010.jpg",
     "label": "p. 10 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.6,
       "ex": "u1a3"
      },
      {
       "x": 96.4,
       "y": 46.6,
       "ex": "u1a4"
      }
     ]
    },
    {
     "img": "pages/p011.jpg",
     "label": "p. 11 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 51,
       "ex": "u1a7"
      },
      {
       "x": 3.6,
       "y": 14.7,
       "ex": "u1a6"
      }
     ]
    },
    {
     "img": "pages/p012.jpg",
     "label": "p. 12 · Reading",
     "hotspots": [
      {
       "x": 96.4,
       "y": 27.9,
       "ex": "u1a9"
      },
      {
       "x": 96.4,
       "y": 38.7,
       "ex": "u1a10"
      },
      {
       "x": 96.4,
       "y": 54.5,
       "ex": "u1a11"
      }
     ]
    },
    {
     "img": "pages/p013.jpg",
     "label": "p. 13 · Conversations & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 41.1,
       "audio": "1.2"
      },
      {
       "x": 3.6,
       "y": 45.7,
       "ex": "u1a12"
      },
      {
       "x": 96.4,
       "y": 41.1,
       "audio": "1.3",
       "lex": "u1L14"
      },
      {
       "x": 96.4,
       "y": 55.3,
       "audio": "1.3",
       "lex": "u1L15"
      }
     ]
    },
    {
     "img": "pages/p014.jpg",
     "label": "p. 14 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 45.2,
       "ex": "u1a16"
      }
     ]
    },
    {
     "img": "pages/p015.jpg",
     "label": "p. 15 · Connected · Episode 1",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.1,
       "audio": "1.4"
      },
      {
       "x": 3.6,
       "y": 51.7,
       "ex": "u1a21"
      },
      {
       "x": 3.6,
       "y": 65.6,
       "audio": "1.4",
       "lex": "u1L22"
      },
      {
       "x": 96.4,
       "y": 42,
       "ex": "u1a23"
      }
     ]
    },
    {
     "img": "pages/p016.jpg",
     "label": "p. 16 · Real-world task"
    },
    {
     "img": "pages/p017.jpg",
     "label": "p. 17 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.9,
       "ex": "u1can"
      }
     ]
    }
   ],
   "tracks": [
    {
     "id": "1.1",
     "title": "Welcome session",
     "src": "",
     "script": "RANIA: Hi, I'm Rania Aziz. I'm an accountant at an engineering company in Cairo. This is my first conference abroad, so I'm a bit nervous!\nLUCAS: Hello everyone. I'm Lucas Ferreira. I work in customer service for an airline – we're based in Lisbon.\nMEI: Good morning. My name's Mei Lin. I'm a product designer for a games studio in Taipei.\nDAVID: Hi there, I'm David Novak. I'm responsible for training at a hotel group in Prague. Nice to meet you all."
    },
    {
     "id": "1.2",
     "title": "At the coffee break",
     "src": "",
     "script": "SOFÍA: Excuse me, I don't think we've met. Is this seat free?\nAHMED: Yes, of course. Please, sit down.\nSOFÍA: Thanks. I'm Sofía, by the way.\nAHMED: Nice to meet you, Sofía. I'm Ahmed. So, what do you do?\nSOFÍA: I'm an accountant for a hotel chain in Madrid.\nAHMED: That sounds great! I've always wanted to work in tourism.\nSOFÍA: Really? What about you?\nAHMED: I'm in IT. I look after the network for a university. … Oh, the next session is starting. It's been a pleasure meeting you.\nSOFÍA: You too. Let's keep in touch."
    },
    {
     "id": "1.3",
     "title": "Stress and intonation",
     "src": "",
     "script": "Nice to MEET you. · What do you DO? · Have you got a CARD? · It's been a PLEAsure.\nWhat brings you here? ↘ · Have you been to this event before? ↗ · How long have you worked there? ↘ · Oh, really? ↗"
    },
    {
     "id": "1.4",
     "title": "Connected · Ep. 1: Do you mind if I join you?",
     "src": "",
     "script": "LEO: Hi, do you mind if I join you? I don't know anyone here yet.\nHANA: Of course not, please do. I'm Hana, by the way. Hana Kim.\nLEO: Nice to meet you, Hana. I'm Leo Martins.\nHANA: And this is Tom. We met about five minutes ago, so we're old friends now.\nTOM: [laughs] Hi, Leo. Good to meet you.\nLEO: You too. So, what brings you both to the summit?\nTOM: Well, I work in finance for a shipping company in Rotterdam. We're looking for ways to make our international payments faster, so I'm here for the fintech sessions.\nLEO: Oh, really? That's interesting. How long have you been with them?\nTOM: About four years now. Before that, I worked for a bank in London, but I wanted something more international.\nHANA: That's quite a change! I'm in HR. I'm a talent consultant – I help tech companies in Seoul to recruit people from abroad.\nLEO: That must be challenging. What's the hardest part?\nHANA: Honestly? Communication. Candidates often have excellent technical skills, but they sometimes find it hard to explain what they do in a simple way. What about you, Leo?\nLEO: I'm a marketing manager for a food-tech start-up in São Paulo. We make plant-based snacks, and we're planning to launch in Asia next year.\nTOM: Plant-based snacks? So you're the reason the coffee break was so healthy this morning!\nLEO: [laughs] I wish! But yes, that's the idea. Actually, Hana, I'd love to hear more about recruiting in Korea. We'll need a local team soon.\nHANA: Sure. Have you got a card? Or we could connect online.\nLEO: Here's my card. My email's on the back.\nHANA: Great. I'll send you a message next week, then.\nTOM: Sorry to interrupt, but I think the next session is starting.\nLEO: Oh, so it is. Well, it's been really nice talking to you both.\nTOM: Likewise. Enjoy the rest of the summit.\nHANA: See you at the dinner, maybe!"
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
       "q": "2. … is new in the job? ___",
       "answer": [
        "kofi"
       ]
      },
      {
       "q": "3. … gives advice about networking? ___",
       "answer": [
        "sofia",
        "mark",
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
     "note": "a a networking event · b useful connections · c rapport with clients · d your career goals · e on a conversation · f new responsibilities · g contact details · h relevant work experience",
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
        "c"
       ]
      },
      {
       "q": "3 follow up ___",
       "answer": [
        "e"
       ]
      },
      {
       "q": "4 establish ___",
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
     "note": "Use expressions from the table.",
     "type": "gap",
     "items": [
      {
       "q": "1. I'd like to change my ___ and become a nurse.",
       "answer": [
        "career path"
       ]
      },
      {
       "q": "2. Data analysis is my main ___.",
       "answer": [
        "area of expertise"
       ]
      },
      {
       "q": "3. Thanks for the meeting – I'll ___ with an email on Monday.",
       "answer": [
        "follow up"
       ]
      },
      {
       "q": "4. Asking good questions is the best way to ___ with clients.",
       "answer": [
        "build rapport"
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
       "q": "1. Daniel ___ (work) as a project manager at the moment.",
       "answer": [
        "works",
        "is working"
       ]
      },
      {
       "q": "2. He ___ (study) engineering in Munich.",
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
     "note": "Choose the best title for Text 1.1.",
     "type": "quiz",
     "items": [
      {
       "q": "The best title is …",
       "options": [
        "How to sell at a conference",
        "A conversation that opened a door",
        "Problems with hospital technology"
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
       "q": "S: Thanks. I'm Sofía, ___.",
       "answer": [
        "by the way"
       ]
      },
      {
       "q": "A: Nice to meet you, Sofía. I'm Ahmed. So, ___?",
       "answer": [
        "what do you do"
       ]
      },
      {
       "q": "A: ___! I've always wanted to work in tourism.",
       "answer": [
        "that sounds great"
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
        "keep in touch"
       ]
      }
     ],
     "audio": "1.2"
    },
    "u1a21": {
     "title": "21 · Episode 1: the big picture",
     "note": "Listen and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "1. Who joins the conversation?",
       "options": [
        "Leo",
        "Hana",
        "Tom"
       ],
       "answer": 0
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
     "note": "Listen to the four people and choose the correct answer.",
     "type": "quiz",
     "audio": "1.1",
     "items": [
      {
       "q": "Who is an accountant?",
       "options": [
        "Rania",
        "Lucas",
        "Mei",
        "David"
       ],
       "answer": 0
      },
      {
       "q": "Who works for an airline?",
       "options": [
        "Rania",
        "Lucas",
        "Mei",
        "David"
       ],
       "answer": 1
      },
      {
       "q": "Who is a product designer?",
       "options": [
        "Rania",
        "Lucas",
        "Mei",
        "David"
       ],
       "answer": 2
      },
      {
       "q": "Who is responsible for training?",
       "options": [
        "Rania",
        "Lucas",
        "Mei",
        "David"
       ],
       "answer": 3
      },
      {
       "q": "Where is Mei's company?",
       "options": [
        "Cairo",
        "Lisbon",
        "Taipei",
        "Prague"
       ],
       "answer": 2
      },
      {
       "q": "Why is Rania a bit nervous?",
       "options": [
        "It's her first conference abroad",
        "She has to give a talk",
        "She doesn't know anyone"
       ],
       "answer": 0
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
     "audio": "1.3",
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
     "title": "22 · Leo, Hana and Tom",
     "note": "Listen again and choose the correct answer.",
     "type": "quiz",
     "audio": "1.4",
     "items": [
      {
       "q": "Leo's job:",
       "options": [
        "marketing manager",
        "talent consultant",
        "finance analyst"
       ],
       "answer": 0
      },
      {
       "q": "Leo's company makes …",
       "options": [
        "software",
        "plant-based snacks",
        "ships"
       ],
       "answer": 1
      },
      {
       "q": "Hana helps tech companies in Seoul to …",
       "options": [
        "sell abroad",
        "recruit people from abroad",
        "open new offices"
       ],
       "answer": 1
      },
      {
       "q": "Tom works in finance for …",
       "options": [
        "a bank in London",
        "a shipping company in Rotterdam",
        "a start-up in Seoul"
       ],
       "answer": 1
      },
      {
       "q": "Before his current job, Tom worked …",
       "options": [
        "for a bank in London",
        "in Asia",
        "in marketing"
       ],
       "answer": 0
      },
      {
       "q": "For Hana, the hardest part of her job is …",
       "options": [
        "the salaries",
        "communication",
        "travelling"
       ],
       "answer": 1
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
       "q": "Which describe experience from the past until now, with no finished time?",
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
       "q": "arriving quickly in large numbers → filling ___",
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
     "title": "16 · Marta's profile",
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
       "q": "Purple: “Since then, I have created more than thirty digital courses …”",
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
     "title": "23 · Which expressions do they use?",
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
       "q": "I can adapt my language to formal and semi-formal situations."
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
     "img": "pages/p018.jpg",
     "label": "p. 18 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u2a1b"
      }
     ]
    },
    {
     "img": "pages/p019.jpg",
     "label": "p. 19 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.6,
       "audio": "2.1",
       "lex": "u2L2a"
      }
     ]
    },
    {
     "img": "pages/p020.jpg",
     "label": "p. 20 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.6,
       "ex": "u2a3"
      }
     ]
    },
    {
     "img": "pages/p021.jpg",
     "label": "p. 21 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 53.2,
       "ex": "u2a7"
      },
      {
       "x": 3.6,
       "y": 14.7,
       "ex": "u2a6"
      }
     ]
    },
    {
     "img": "pages/p022.jpg",
     "label": "p. 22 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 73,
       "ex": "u2a9"
      },
      {
       "x": 96.4,
       "y": 27.9,
       "ex": "u2a10"
      },
      {
       "x": 96.4,
       "y": 49.3,
       "ex": "u2a11"
      }
     ]
    },
    {
     "img": "pages/p023.jpg",
     "label": "p. 23 · Conversations & pronunciation",
     "hotspots": [
      {
       "x": 3.6,
       "y": 33.2,
       "audio": "2.2"
      },
      {
       "x": 3.6,
       "y": 37.800000000000004,
       "ex": "u2a12"
      },
      {
       "x": 96.4,
       "y": 33.2,
       "audio": "2.3",
       "lex": "u2L13"
      },
      {
       "x": 96.4,
       "y": 50.4,
       "audio": "2.3",
       "lex": "u2L13"
      }
     ]
    },
    {
     "img": "pages/p024.jpg",
     "label": "p. 24 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.8,
       "ex": "u2a16"
      }
     ]
    },
    {
     "img": "pages/p025.jpg",
     "label": "p. 25 · Connected · Episode 2",
     "hotspots": [
      {
       "x": 3.6,
       "y": 40.7,
       "audio": "2.4"
      },
      {
       "x": 3.6,
       "y": 45.300000000000004,
       "ex": "u2a20"
      },
      {
       "x": 3.6,
       "y": 55.9,
       "audio": "2.4",
       "lex": "u2L21"
      },
      {
       "x": 96.4,
       "y": 35,
       "ex": "u2a22"
      }
     ]
    },
    {
     "img": "pages/p026.jpg",
     "label": "p. 26 · Real-world task"
    },
    {
     "img": "pages/p027.jpg",
     "label": "p. 27 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.9,
       "ex": "u2can"
      }
     ]
    }
   ],
   "tracks": [
    {
     "id": "2.1",
     "title": "Tom's voicemail",
     "src": "",
     "script": "TOM: Hi Leo, it's Tom Clarke from Nordhaven Shipping in Rotterdam – we met at the summit last month. I'm calling about your launch in Asia. Our sales team would like to send you a quote for shipping to Busan, but they need a couple of details first. Could you let me know how many containers you're planning for the first order, and roughly when you need them? If you could get back to me by Thursday, that'd be great. You can reach me on plus three one, one zero, five five five, zero one four seven. Or just send me an email. Thanks, Leo. Speak soon!"
    },
    {
     "id": "2.2",
     "title": "A call from Nordhaven",
     "src": "",
     "script": "LEO: Verdeo Snacks, Leo Martins speaking.\nEMMA: Hello, Mr Martins. This is Emma Visser from Nordhaven Shipping. Tom Clarke gave me your number.\nLEO: Oh, hello. Please, call me Leo.\nEMMA: Thank you, Leo. I was wondering if you could help me. We're preparing a quote for your shipment to Busan.\nLEO: Of course. What do you need to know?\nEMMA: Could you tell me how many containers you need?\nLEO: Two for the first order.\nEMMA: Great. And do you know when the goods will be ready?\nLEO: I'm afraid I'm not sure yet. Can I get back to you on that?\nEMMA: No problem. Would you mind sending me an email when you know?\nLEO: Not at all. I'll do it by Friday.\nEMMA: Perfect. Thanks, Leo."
    },
    {
     "id": "2.3",
     "title": "Polite intonation",
     "src": "",
     "script": "Each request is said twice: once flat (bored) and once friendly (wide range). 1 Could you send me the file? (a flat, b friendly) · 2 Would you mind waiting a moment? (a friendly, b flat) · 3 Sorry, could you repeat that? (a friendly, b flat) · 4 Thanks so much! (a flat, b friendly)"
    },
    {
     "id": "2.4",
     "title": "Connected · Ep. 2: You're on mute!",
     "src": "",
     "script": "HANA: Hi Leo! Can you hear me? … Leo? I think you're on mute.\nLEO: [laughs] Sorry! Is that better?\nHANA: Much better. Good morning – or good evening for me!\nLEO: Thanks for staying late, Hana. I know it's eight o'clock in Seoul.\nHANA: No problem. So, I've read your email. You'd like a marketing assistant, right?\nLEO: Exactly. Could you tell me how long the process usually takes?\nHANA: Usually about six weeks. Two weeks to find candidates, then the interviews.\nLEO: Six weeks … That's fine. Our launch is in September.\nHANA: OK. I was wondering if you could send me a short job description. Nothing long, just the main responsibilities.\nLEO: Sure. Would Wednesday be OK?\nHANA: Wednesday is perfect. And do you know if the person will work from the office or from home?\nLEO: Good question. Probably three days in the office. Can I get back to you on that?\nHANA: Of course. Oh – someone wants to join the call. It's Tom!\nTOM: Hi both! Sorry to interrupt. Hana, I saw your message about the logistics event. Would you mind sending me the link?\nHANA: Not at all. I'll put it in the chat now.\nTOM: Thanks. And Leo, did you get my voicemail?\nLEO: I did, Tom. Sorry, I haven't had time to reply. I'll email you the container numbers tomorrow, I promise.\nTOM: No worries. Right, I'll let you two continue. Bye!\nHANA: Bye, Tom. So, Leo, let's touch base again next Friday?\nLEO: Perfect. Same time?\nHANA: Same time. And Leo – this time, check your microphone!\nLEO: [laughs] I will. Thanks, Hana. Bye!"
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
     "note": "Use the correct form of expressions from the table.",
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
        "could you tell me where the meeting room is"
       ]
      },
      {
       "q": "2. Has Tom sent the quote? → ___",
       "answer": [
        "do you know if tom has sent the quote",
        "do you know whether tom has sent the quote"
       ]
      },
      {
       "q": "3. When does the delivery arrive? → ___",
       "answer": [
        "do you know when the delivery arrives"
       ]
      },
      {
       "q": "4. Call me back. → ___",
       "answer": [
        "could you call me back",
        "could you call me back please"
       ]
      },
      {
       "q": "5. Check the figures. → ___",
       "answer": [
        "would you mind checking the figures"
       ]
      },
      {
       "q": "6. Can you help me? → ___",
       "answer": [
        "i was wondering if you could help me"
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
     "title": "20 · Episode 2: You're on mute!",
     "note": "Listen and choose the correct answer.",
     "type": "quiz",
     "items": [
      {
       "q": "1. At the start of the call, Hana can't …",
       "options": [
        "see Leo",
        "hear Leo",
        "find the link"
       ],
       "answer": 1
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
        "the container numbers"
       ],
       "answer": 0
      }
     ],
     "audio": "2.4"
    },
    "u2a22": {
     "title": "22 · Who says it?",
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
     "note": "Listen and choose the correct answer.",
     "type": "quiz",
     "audio": "2.1",
     "items": [
      {
       "q": "Tom is calling about …",
       "options": [
        "a problem with an invoice",
        "Leo's launch in Asia",
        "a meeting in Rotterdam"
       ],
       "answer": 1
      },
      {
       "q": "His sales team wants to send Leo …",
       "options": [
        "a contract",
        "a quote for shipping to Busan",
        "a list of customers"
       ],
       "answer": 1
      },
      {
       "q": "Tom needs to know …",
       "options": [
        "the price of the snacks",
        "how many containers and when",
        "the address in Busan"
       ],
       "answer": 1
      },
      {
       "q": "Leo should answer by …",
       "options": [
        "Tuesday",
        "Thursday",
        "Friday"
       ],
       "answer": 1
      },
      {
       "q": "Tom's number ends in …",
       "options": [
        "0147",
        "0174",
        "1047"
       ],
       "answer": 0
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
     "title": "21 · Hana's notes",
     "note": "Listen again and choose the correct answer.",
     "type": "quiz",
     "audio": "2.4",
     "items": [
      {
       "q": "Job:",
       "options": [
        "sales assistant",
        "marketing assistant",
        "HR consultant"
       ],
       "answer": 1
      },
      {
       "q": "Leo sends the job description on …",
       "options": [
        "Monday",
        "Wednesday",
        "Friday"
       ],
       "answer": 1
      },
      {
       "q": "Office or home?",
       "options": [
        "only from home",
        "probably three days in the office",
        "every day in the office"
       ],
       "answer": 1
      },
      {
       "q": "Next call:",
       "options": [
        "tomorrow",
        "next Friday, same time",
        "in two weeks"
       ],
       "answer": 1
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
     "note": "Write the word from the text.",
     "type": "gap",
     "items": [
      {
       "q": "a series of emails on one topic (para. 2) → ___",
       "answer": [
        "thread",
        "a thread"
       ]
      },
      {
       "q": "at once, without waiting (para. 3) → ___",
       "answer": [
        "immediately"
       ]
      },
      {
       "q": "when people understand something wrongly (para. 4) → ___",
       "answer": [
        "misunderstanding",
        "a misunderstanding"
       ]
      },
      {
       "q": "a written document you can check later (para. 6) → ___",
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
     "title": "16 · Leo's email",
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
     "img": "pages/p028.jpg",
     "label": "p. 28 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 66.7,
       "ex": "u3a1b"
      }
     ]
    },
    {
     "img": "pages/p029.jpg",
     "label": "p. 29 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.7,
       "audio": "3.1",
       "lex": "u3L2a"
      }
     ]
    },
    {
     "img": "pages/p030.jpg",
     "label": "p. 30 · Vocabulary",
     "hotspots": [
      {
       "x": 3.6,
       "y": 53,
       "ex": "u3a3"
      },
      {
       "x": 96.4,
       "y": 33.2,
       "ex": "u3a4"
      }
     ]
    },
    {
     "img": "pages/p031.jpg",
     "label": "p. 31 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.8,
       "ex": "u3a7"
      },
      {
       "x": 3.6,
       "y": 14,
       "ex": "u3a6"
      }
     ]
    },
    {
     "img": "pages/p032.jpg",
     "label": "p. 32 · Reading",
     "hotspots": [
      {
       "x": 3.6,
       "y": 54.7,
       "ex": "u3a9"
      },
      {
       "x": 96.4,
       "y": 27.3,
       "ex": "u3a10"
      }
     ]
    },
    {
     "img": "pages/p033.jpg",
     "label": "p. 33 · Functional language",
     "hotspots": [
      {
       "x": 3.6,
       "y": 34.6,
       "ex": "u3a12"
      },
      {
       "x": 96.4,
       "y": 34.6,
       "audio": "3.2",
       "lex": "u3L14"
      },
      {
       "x": 96.4,
       "y": 45.2,
       "audio": "3.2",
       "lex": "u3L15"
      }
     ]
    },
    {
     "img": "pages/p034.jpg",
     "label": "p. 34 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 48.9,
       "ex": "u3a16"
      }
     ]
    },
    {
     "img": "pages/p035.jpg",
     "label": "p. 35 · Connected · Ep. 3",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.9,
       "audio": "3.3"
      },
      {
       "x": 3.6,
       "y": 51.5,
       "ex": "u3a20"
      },
      {
       "x": 3.6,
       "y": 56.9,
       "audio": "3.3"
      },
      {
       "x": 3.6,
       "y": 61.5,
       "ex": "u3a21"
      },
      {
       "x": 96.4,
       "y": 40.6,
       "ex": "u3a22"
      }
     ]
    },
    {
     "img": "pages/p036.jpg",
     "label": "p. 36 · Real-world task"
    },
    {
     "img": "pages/p037.jpg",
     "label": "p. 37 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.4,
       "ex": "u3can"
      }
     ]
    },
    {
     "img": "pages/p038.jpg",
     "label": "p. 38 · Review 1 · Game"
    },
    {
     "img": "pages/p039.jpg",
     "label": "p. 39 · Review 1 · Skills",
     "hotspots": [
      {
       "x": 96.4,
       "y": 14.7,
       "audio": "R1"
      },
      {
       "x": 96.4,
       "y": 19.3,
       "ex": "r1a4"
      },
      {
       "x": 96.4,
       "y": 35.3,
       "ex": "r1a5"
      },
      {
       "x": 3.6,
       "y": 14,
       "ex": "r1a2"
      }
     ]
    },
    {
     "img": "pages/p040.jpg",
     "label": "p. 40 · Review 1 · Mediation"
    },
    {
     "img": "pages/p041.jpg",
     "label": "p. 41 · Review 1 · Culture"
    }
   ],
   "tracks": [
    {
     "id": "3.1",
     "title": "Who does what?",
     "src": "",
     "script": "ANA: Hi, I'm Ana Ribeiro, and I'm a production supervisor here at Verdeo. I check that every production line runs safely and on time, and I manage a team of twelve people. At the moment we're testing a new line for protein bars, so I'm spending a lot of time on the factory floor.\nRAFAEL: I'm Rafael Costa. I work in the finance department as a finance assistant. I prepare invoices, I pay our suppliers and I check the monthly figures. This month I'm helping with the budget for the Asia launch, so I'm working closely with the marketing team.\nHELENA: My name's Helena Duarte and I'm the HR manager. I'm responsible for recruitment and training. I usually interview candidates and I organise induction days for new staff. Right now we're hiring twenty new people for our second factory, so it's a very busy time!\nDIEGO: Hi, I'm Diego Alves, and I'm in logistics. I organise deliveries to supermarkets all over Brazil, and I deal with the transport and shipping companies. Currently, I'm planning our first exports to Korea with Nordhaven Shipping."
    },
    {
     "id": "3.2",
     "title": "Word stress in job titles",
     "src": "",
     "script": "MANager · diRECtor · acCOUNtant · engiNEER · ANalyst · asSIStant · SUpervisor · recepTIONist → reCEPtionist"
    },
    {
     "id": "3.3",
     "title": "Connected · Ep. 3: Welcome to Verdeo",
     "src": "",
     "script": "LEO: Hana, Tom – welcome to Verdeo! How was the flight?\nHANA: Long! But I'm very happy to be here.\nTOM: Me too. This building is amazing, Leo.\nLEO: Thanks. We moved here two years ago, when the company started growing really fast. Come on, let me show you around. This way, please.\nLEO: So, on your left you can see the marketing area. This is where the magic happens! The team is working on the campaign for Korea at the moment – they're designing the new packaging.\nHANA: How many people work in marketing?\nLEO: Twenty-two. Most of them are under thirty. … OK, through here is the lab. All our new flavours are tested here first – by our own team, before customers see them.\nTOM: Do you get to taste them?\nLEO: [laughs] Every Friday. It's the best part of my job. … And this is the canteen. Lunch is free for everyone – the CEO thinks it's important that people from different departments eat together.\nHANA: That's interesting. Candidates in Seoul always ask about the company culture. Can I take some photos for them?\nLEO: Of course – but not in the lab or in production, I'm afraid. Food safety rules.\nHANA: No problem.\nLEO: Finally, the warehouse. Tom, I'd like you to meet Diego. He's in charge of logistics.\nDIEGO: Hi Tom! Great to meet you in person at last.\nTOM: You too, Diego. I've got lots of questions about the shipment.\nDIEGO: And I've got lots of answers. Coffee first?\nLEO: Good idea. Hana, shall we go and meet Helena from HR? She's waiting for us upstairs.\nHANA: Perfect. Lead the way!"
    },
    {
     "id": "R1",
     "title": "Review 1 · A voicemail from HR",
     "src": "",
     "script": "HELENA: Hello, this is Helena Duarte from HR at Verdeo Snacks. I'm calling about your induction day. It's on Monday the third of June, and it starts at half past eight. Please go to reception on the ground floor and ask for me. Don't forget to bring your ID card and your bank details for the payroll. Your first meeting is with your new manager, Leo Martins, at ten o'clock. If you have any questions, just call me back on extension two-one-four. See you on Monday!"
    }
   ],
   "exercises": {
    "u3a1b": {
     "title": "1b · Verdeo Snacks at a glance",
     "note": "Use the fact box on page 28.",
     "type": "gap",
     "items": [
      {
       "q": "1. The company was founded in ___.",
       "answer": [
        "2018"
       ]
      },
      {
       "q": "2. Number of employees: ___",
       "answer": [
        "240"
       ]
      },
      {
       "q": "3. It makes plant-based snack bars and ___.",
       "answer": [
        "crackers"
       ]
      },
      {
       "q": "4. Next step: a launch in ___.",
       "answer": [
        "south korea",
        "korea"
       ]
      }
     ]
    },
    "u3a3": {
     "title": "3 · Which department?",
     "note": "Write the department.",
     "type": "gap",
     "items": [
      {
       "q": "1. A customer says a product tastes strange. → ___",
       "answer": [
        "customer service",
        "quality"
       ]
      },
      {
       "q": "2. Your laptop doesn't work. → ___",
       "answer": [
        "it"
       ]
      },
      {
       "q": "3. You want to apply for a job. → ___",
       "answer": [
        "hr",
        "human resources"
       ]
      },
      {
       "q": "4. An invoice hasn't been paid. → ___",
       "answer": [
        "finance"
       ]
      },
      {
       "q": "5. A delivery hasn't arrived. → ___",
       "answer": [
        "logistics"
       ]
      }
     ]
    },
    "u3a4": {
     "title": "4 · Who does what?",
     "note": "report to · be in charge of · work closely with · be based in · look after · be responsible for",
     "type": "gap",
     "items": [
      {
       "q": "1. Leo ___ the Commercial Director.",
       "answer": [
        "reports to"
       ]
      },
      {
       "q": "2. The Operations Director ___ production, logistics and quality.",
       "answer": [
        "is in charge of",
        "is responsible for"
       ]
      },
      {
       "q": "3. The IT team ___ the company's computers and software.",
       "answer": [
        "looks after"
       ]
      },
      {
       "q": "4. Marketing ___ Sales on new campaigns.",
       "answer": [
        "works closely with"
       ]
      },
      {
       "q": "5. The head office ___ São Paulo.",
       "answer": [
        "is based in"
       ]
      },
      {
       "q": "6. The HR Manager ___ recruitment and training.",
       "answer": [
        "is responsible for",
        "is in charge of"
       ]
      }
     ]
    },
    "u3a7": {
     "title": "7 · Present Simple or Continuous?",
     "type": "quiz",
     "items": [
      {
       "q": "Diego ___ deliveries to supermarkets every day.",
       "options": [
        "organises",
        "is organising"
       ],
       "answer": 0
      },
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
     ]
    },
    "u3a9": {
     "title": "9 · How a Verdeo bar is made",
     "note": "Write the number of each step (1–6).",
     "type": "gap",
     "items": [
      {
       "q": "Ingredients are bought → step ___",
       "answer": [
        "1"
       ]
      },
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
     ]
    },
    "u3a12": {
     "title": "12 · A company tour",
     "note": "around · in charge of · left · meet · questions · way · where",
     "type": "gap",
     "items": [
      {
       "q": "Let me show you ___.",
       "answer": [
        "around"
       ]
      },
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
     ]
    },
    "u3a20": {
     "title": "20 · The tour",
     "note": "Number the places in the order they visit them (1–5).",
     "type": "gap",
     "audio": "3.3",
     "items": [
      {
       "q": "reception → ___",
       "answer": [
        "1"
       ]
      },
      {
       "q": "the marketing area → ___",
       "answer": [
        "2"
       ]
      },
      {
       "q": "the lab → ___",
       "answer": [
        "3"
       ]
      },
      {
       "q": "the canteen → ___",
       "answer": [
        "4"
       ]
      },
      {
       "q": "the warehouse → ___",
       "answer": [
        "5"
       ]
      }
     ]
    },
    "u3a21": {
     "title": "21 · True or false?",
     "type": "quiz",
     "audio": "3.3",
     "items": [
      {
       "q": "Verdeo moved into this building two years ago.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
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
       "q": "New flavours are tested by customers in the lab.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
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
     ]
    },
    "u3a22": {
     "title": "22 · What Leo says",
     "type": "gap",
     "items": [
      {
       "q": "Let me ___ you around.",
       "answer": [
        "show"
       ]
      },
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
     ]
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
        "monday 3 june",
        "3 june",
        "monday the third of june",
        "3rd june",
        "june 3",
        "monday 3rd june"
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
        "could you tell me where the lab is"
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
        "would you mind calling me back"
       ]
      },
      {
       "q": "5. The bars are pack by machines. → ___",
       "answer": [
        "the bars are packed by machines"
       ]
      },
      {
       "q": "6. We are needing a new assistant. → ___",
       "answer": [
        "we need a new assistant"
       ]
      },
      {
       "q": "7. Do you know does Tom speak Portuguese? → ___",
       "answer": [
        "do you know if tom speaks portuguese",
        "do you know whether tom speaks portuguese"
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
        "are you doing"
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
     "note": "Listen to the four Verdeo employees and choose the correct answer.",
     "type": "quiz",
     "audio": "3.1",
     "items": [
      {
       "q": "At the moment, Ana's team is …",
       "options": [
        "testing a new line for protein bars",
        "moving to a new factory",
        "hiring new staff"
       ],
       "answer": 0
      },
      {
       "q": "Rafael usually …",
       "options": [
        "organises deliveries",
        "prepares invoices and checks the figures",
        "interviews candidates"
       ],
       "answer": 1
      },
      {
       "q": "This month Rafael is …",
       "options": [
        "on holiday",
        "helping with the budget for the Asia launch",
        "working in Korea"
       ],
       "answer": 1
      },
      {
       "q": "Helena usually …",
       "options": [
        "interviews candidates and organises induction days",
        "checks the production lines",
        "pays suppliers"
       ],
       "answer": 0
      },
      {
       "q": "Right now Helena is …",
       "options": [
        "hiring twenty people for the second factory",
        "training managers",
        "writing job descriptions"
       ],
       "answer": 0
      },
      {
       "q": "Currently, Diego is …",
       "options": [
        "delivering to supermarkets",
        "planning the first exports to Korea",
        "visiting Rotterdam"
       ],
       "answer": 1
      }
     ]
    },
    "u3L14": {
     "title": "14 · Word stress in job titles",
     "note": "Listen. Which syllable is stressed?",
     "type": "quiz",
     "audio": "3.2",
     "items": [
      {
       "q": "manager",
       "options": [
        "MAnager",
        "maNAger",
        "manaGER"
       ],
       "answer": 0
      },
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
     "note": "Choose the correct pattern for each job title.",
     "type": "quiz",
     "audio": "3.2",
     "items": [
      {
       "q": "manager",
       "options": [
        "Ooo",
        "oOo",
        "ooO"
       ],
       "answer": 0
      },
      {
       "q": "director",
       "options": [
        "Ooo",
        "oOo",
        "ooO"
       ],
       "answer": 1
      },
      {
       "q": "engineer",
       "options": [
        "Ooo",
        "oOo",
        "ooO"
       ],
       "answer": 2
      },
      {
       "q": "analyst",
       "options": [
        "Ooo",
        "oOo",
        "ooO"
       ],
       "answer": 0
      },
      {
       "q": "assistant",
       "options": [
        "Ooo",
        "oOo",
        "ooO"
       ],
       "answer": 1
      },
      {
       "q": "supervisor",
       "options": [
        "Oooo",
        "oOoo"
       ],
       "answer": 0
      },
      {
       "q": "receptionist",
       "options": [
        "Oooo",
        "oOoo"
       ],
       "answer": 1
      }
     ]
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
     "title": "16 · Nordhaven's profile",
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
     "img": "pages/p042.jpg?v=b396a9c0",
     "label": "p. 42 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u4a1b"
      }
     ]
    },
    {
     "img": "pages/p043.jpg?v=089d6209",
     "label": "p. 43 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 63.2,
       "audio": "4.1",
       "lex": "u4L2a"
      }
     ]
    },
    {
     "img": "pages/p044.jpg?v=4ca32488",
     "label": "p. 44 · Vocabulary",
     "hotspots": [
      {
       "x": 96.4,
       "y": 13.4,
       "ex": "u4a3"
      },
      {
       "x": 96.4,
       "y": 34.8,
       "ex": "u4a4"
      }
     ]
    },
    {
     "img": "pages/p045.jpg?v=1a8938aa",
     "label": "p. 45 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u4a6"
      },
      {
       "x": 3.6,
       "y": 52.1,
       "ex": "u4a7"
      }
     ]
    },
    {
     "img": "pages/p046.jpg?v=811de220",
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
     ]
    },
    {
     "img": "pages/p047.jpg?v=c1896ce5",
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
       "y": 66.9,
       "audio": "4.3"
      }
     ]
    },
    {
     "img": "pages/p048.jpg?v=eda32131",
     "label": "p. 48 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 52.4,
       "ex": "u4a16"
      }
     ]
    },
    {
     "img": "pages/p049.jpg?v=96da101e",
     "label": "p. 49 · Connected · Ep. 4",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.5,
       "audio": "4.4"
      },
      {
       "x": 3.6,
       "y": 52.1,
       "ex": "u4a20"
      },
      {
       "x": 3.6,
       "y": 66.1,
       "audio": "4.4"
      },
      {
       "x": 3.6,
       "y": 70.7,
       "ex": "u4a21"
      },
      {
       "x": 96.4,
       "y": 41.5,
       "ex": "u4a22"
      }
     ]
    },
    {
     "img": "pages/p050.jpg?v=e578532e",
     "label": "p. 50 · Real-world task"
    },
    {
     "img": "pages/p051.jpg?v=0d23570d",
     "label": "p. 51 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 60.9,
       "ex": "u4can"
      }
     ]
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
     "script": "1 A: Is the launch in September? B: No, it's in OCTOBER.\n2 A: So we need two influencers? B: No, we need THREE.\n3 A: Is Marina taking the minutes? B: No, RAFAEL is taking them.\n4 A: Should we test it in Seoul? B: No, we should test it ONLINE."
    },
    {
     "id": "4.4",
     "title": "Connected · Ep. 4: Any other business?",
     "src": "",
     "script": "MARINA: Good morning, everyone. Let's get started – we've got a lot to cover. Rafael is taking the minutes, and Hana is joining us from Seoul. Can you hear us, Hana?\nHANA: Loud and clear. Good evening from Seoul!\nMARINA: Great. First point: the launch. Leo, what do you think?\nLEO: Well, I think we should launch in all of Korea in September. The market is ready, and –\nRAFAEL: Sorry to interrupt, but that's a lot of money. The budget isn't enough for the whole country.\nLEO: I see what you mean, but if we wait, our competitors might get there first.\nMARINA: Hmm. I don't think we should rush. How about launching in Seoul first, in October? Then we can see how it goes.\nLEO: OK … Seoul in October. That could work.\nMARINA: Good. Second point: influencers. Rafael?\nRAFAEL: Leo wants three influencers. In my opinion, we should start with one. We don't know yet if it works in Korea.\nLEO: Could I just add something? One influencer for one month is fine – as a test.\nMARINA: Perfect. One influencer, one month, then we decide. Hana, the recruitment update?\nHANA: Yes. We've got a shortlist of three candidates for the marketing assistant job. I'd like to interview them next week. Leo, could you join the interviews online?\nLEO: Absolutely.\nMARINA: Great. So, to sum up: we launch in Seoul in October, we test one influencer, and Hana interviews three candidates next week. Action points: Leo, the influencer proposal by Friday. Rafael, a new budget by Wednesday. Hana, the interviews. Is there any other business?\nLEO: Er, yes, actually. There's a big food trade fair in Busan in October. I think I should go. We could meet distributors and –\nMARINA: Busan? … Write me a one-page proposal. If the numbers work, you can go.\nLEO: Thank you!\nMARINA: Right, that's it. Thanks, everyone – and we finished on time!"
    }
   ],
   "exercises": {
    "u4a1b": {
     "title": "1b · The agenda",
     "type": "gap",
     "items": [
      {
       "q": "1. The meeting is on ___ 14 May.",
       "answer": [
        "tuesday"
       ]
      },
      {
       "q": "2. It lasts ___ hour(s).",
       "answer": [
        "one",
        "1",
        "an"
       ]
      },
      {
       "q": "3. ___ is chairing the meeting.",
       "answer": [
        "marina",
        "marina lopes"
       ]
      },
      {
       "q": "4. ___ is taking the minutes.",
       "answer": [
        "rafael",
        "rafael costa"
       ]
      },
      {
       "q": "5. AOB means ___.",
       "answer": [
        "any other business"
       ]
      }
     ],
     "note": "Use the agenda on page 42."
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
       "q": "1. chair → ___",
       "answer": [
        "a meeting",
        "g"
       ]
      },
      {
       "q": "2. take → ___",
       "answer": [
        "the minutes",
        "c"
       ]
      },
      {
       "q": "3. reach → ___",
       "answer": [
        "an agreement",
        "e"
       ]
      },
      {
       "q": "4. raise → ___",
       "answer": [
        "an issue",
        "b"
       ]
      },
      {
       "q": "5. run → ___",
       "answer": [
        "over time",
        "h"
       ]
      },
      {
       "q": "6. set → ___",
       "answer": [
        "a deadline",
        "a"
       ]
      },
      {
       "q": "7. stick to → ___",
       "answer": [
        "the agenda",
        "d"
       ]
      },
      {
       "q": "8. follow up on → ___",
       "answer": [
        "the action points",
        "action points",
        "f"
       ]
      }
     ],
     "note": "a deadline · an issue · the minutes · the agenda · an agreement · the action points · a meeting · over time"
    },
    "u4a4": {
     "title": "4 · Rafael's message",
     "type": "gap",
     "items": [
      {
       "q": "Our meeting yesterday ___ over time again.",
       "answer": [
        "ran"
       ]
      },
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
     ]
    },
    "u4a6": {
     "title": "6 · Opinions and suggestions",
     "type": "quiz",
     "items": [
      {
       "q": "Which modal shows a strong opinion or something necessary?",
       "options": [
        "must",
        "might",
        "could"
       ],
       "answer": 0
      },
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
     "note": "Look at the sentences from Verdeo meetings on page 45."
    },
    "u4a7": {
     "title": "7 · Modals for opinions and suggestions",
     "type": "quiz",
     "items": [
      {
       "q": "We ___ send the agenda the day before.",
       "options": [
        "should",
        "should to"
       ],
       "answer": 0
      },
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
        "Should"
       ],
       "answer": 0
      },
      {
       "q": "I think we ___ try a 15-minute stand-up instead.",
       "options": [
        "could",
        "might"
       ],
       "answer": 0
      }
     ]
    },
    "u4a9": {
     "title": "9 · Fewer, shorter, better",
     "type": "gap",
     "items": [
      {
       "q": "The problem → paragraph ___",
       "answer": [
        "a"
       ]
      },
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
     "note": "Write the letter of the paragraph (A–E)."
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
        "Meeting time is down by 40% and decisions happen faster.",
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
       "q": "say no to an invitation → ___",
       "answer": [
        "decline"
       ]
      },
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
     ]
    },
    "u4a12": {
     "title": "12 · Leo's team meeting",
     "type": "gap",
     "items": [
      {
       "q": "So, the packaging for Korea. ___, Bia?",
       "answer": [
        "what do you think"
       ]
      },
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
     "audio": "4.2"
    },
    "u4L13": {
     "title": "13 · Stress for contrast",
     "type": "quiz",
     "items": [
      {
       "q": "Is the launch in September? – No, it's in October.",
       "options": [
        "it's",
        "October",
        "in"
       ],
       "answer": 1
      },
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
     "audio": "4.3"
    },
    "u4a16": {
     "title": "16 · Rafael's follow-up email",
     "type": "quiz",
     "items": [
      {
       "q": "Blue: “Hi everyone, thanks for a really useful meeting …”",
       "options": [
        "decisions",
        "next meeting",
        "closing",
        "greeting and purpose",
        "who does what, when"
       ],
       "answer": 3
      },
      {
       "q": "Teal: “We agreed to launch in Seoul first …”",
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
       "q": "Amber: “Action points · Leo: send the influencer proposal …”",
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
       "q": "Purple: “Our next meeting is on Tuesday 21 May …”",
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
     ]
    },
    "u4a20": {
     "title": "20 · What do they decide?",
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
       "q": "to launch in Seoul first, in October",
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
       "q": "to interview three candidates next week",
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
     "title": "21 · True or false?",
     "type": "quiz",
     "items": [
      {
       "q": "Rafael is taking the minutes.",
       "options": [
        "True",
        "False"
       ],
       "answer": 0
      },
      {
       "q": "Hana is in the meeting room in São Paulo.",
       "options": [
        "True",
        "False"
       ],
       "answer": 1
      },
      {
       "q": "Rafael thinks the influencer plan is too expensive.",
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
     "audio": "4.4"
    },
    "u4a22": {
     "title": "22 · What they say",
     "type": "gap",
     "items": [
      {
       "q": "Let's ___ started. We've got a lot to cover.",
       "answer": [
        "get"
       ]
      },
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
     ]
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
   "card": "pages/card-u4.jpg?v=8e61ed29"
  },
  {
   "short": "Unit 5",
   "title": "Phone & Video Calls",
   "goals": "arranging and changing appointments · dealing with technical problems · checking and clarifying · leaving messages",
   "icon": "video",
   "pages": [
    {
     "img": "pages/p052.jpg?v=7984cc26",
     "label": "p. 52 · Opener",
     "hotspots": [
      {
       "x": 3.6,
       "y": 67.7,
       "ex": "u5a1b"
      }
     ]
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
     ]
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
     ]
    },
    {
     "img": "pages/p055.jpg?v=1bd39e63",
     "label": "p. 55 · Grammar",
     "hotspots": [
      {
       "x": 3.6,
       "y": 13.4,
       "ex": "u5a6"
      },
      {
       "x": 3.6,
       "y": 47.4,
       "ex": "u5a7"
      }
     ]
    },
    {
     "img": "pages/p056.jpg?v=61db59bb",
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
       "y": 71.2,
       "ex": "u5a11"
      }
     ]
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
     ]
    },
    {
     "img": "pages/p058.jpg?v=873eab75",
     "label": "p. 58 · Writing",
     "hotspots": [
      {
       "x": 3.6,
       "y": 47.1,
       "ex": "u5a16"
      }
     ]
    },
    {
     "img": "pages/p059.jpg?v=7ec0c44a",
     "label": "p. 59 · Connected · Ep. 5",
     "hotspots": [
      {
       "x": 3.6,
       "y": 46.9,
       "audio": "5.4"
      },
      {
       "x": 3.6,
       "y": 51.5,
       "ex": "u5a20"
      },
      {
       "x": 3.6,
       "y": 61.8,
       "audio": "5.4"
      },
      {
       "x": 3.6,
       "y": 66.4,
       "ex": "u5a21"
      },
      {
       "x": 96.4,
       "y": 40.8,
       "ex": "u5a22"
      }
     ]
    },
    {
     "img": "pages/p060.jpg?v=921c761d",
     "label": "p. 60 · Real-world task"
    },
    {
     "img": "pages/p061.jpg?v=53fec4d5",
     "label": "p. 61 · In a nutshell",
     "hotspots": [
      {
       "x": 3.6,
       "y": 61.7,
       "ex": "u5can"
      }
     ]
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
     "script": "HANA: Leo? Hi! … Leo, you're breaking up. Can you hear me?\nLEO: Hana? Sorry – is that better? I'm at home, and the Wi-Fi is terrible today.\nHANA: Better. Oh – now your screen has frozen.\nLEO: Hang on, I'll switch off my camera. … OK?\nHANA: Yes, I can hear you now.\nLEO: Great. Listen, Hana, I'm really sorry, but I'm afraid I can't make Thursday. Marina has moved the launch meeting to Thursday evening.\nHANA: Oh no. The candidates are all ready.\nLEO: I know. I'm flying to Busan on Friday night, so … would Monday work for you instead? We could meet them in person, in Busan. You're coming to the trade fair, right?\nHANA: Yes, I'm taking the train down on Sunday. In person is a great idea. Let me check … Monday the fourteenth. What time?\nLEO: How about ten?\nHANA: Sorry, did you say nine or ten?\nLEO: Ten. Ten a.m. The fair opens at nine, so ten is better.\nHANA: Ten a.m., Monday the fourteenth, at the fair. Perfect. I'll invite Ji-woo Park and Min-jun Lee.\nLEO: Could you spell that, please? The first name.\nHANA: Ji-woo: J-I, hyphen, W-O-O. Park: P-A-R-K.\nLEO: Got it. And where are you staying?\nHANA: At the Haeundae Grand. And you?\nLEO: The Haeundae Bay Hotel. B-A-Y.\nHANA: Oh, they're very close. … Leo, your battery icon is red.\nLEO: Oh no – it's going to die! OK, I'll send you the details by email. Bye, Hana!\nHANA: Bye! And Leo – do you know your way around Busan?\nLEO: Don't worry, I'm going to download a map. What could possibly go wrong?"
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
       "q": "Which sentence is a plan that Leo decided before?",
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
     "title": "16 · Leo's email",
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
     "title": "20 · Which problems do they have?",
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
     "title": "21 · Hana's notes",
     "type": "gap",
     "items": [
      {
       "q": "New day: ___ the 14th",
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
     "title": "22 · What they say",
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
   "card": "pages/card-u5.jpg?v=9d320a5f"
  },
  {
   "short": "Unit 6",
   "title": "Business Travel & Events",
   "goals": "booking travel and hotels · dealing with travel problems · planning an event · small talk abroad · giving recommendations",
   "icon": "plane",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Unit 7",
   "title": "Customer Service",
   "goals": "handling complaints · apologising and offering solutions · explaining what went wrong · replying to a complaint in writing",
   "icon": "headset",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Unit 8",
   "title": "Products & Services",
   "goals": "describing products · comparing options · explaining features and benefits · giving a product demo",
   "icon": "box",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Unit 9",
   "title": "Marketing & Sales",
   "goals": "describing a campaign · talking about results · reporting what customers said · pitching a product",
   "icon": "mega",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Unit 10",
   "title": "Negotiating",
   "goals": "preparing a negotiation · making proposals · bargaining and conceding · dealing with conflict · closing a deal",
   "icon": "hands",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Unit 11",
   "title": "Presentations",
   "goals": "structuring a presentation · signposting · describing trends and graphs · handling questions · presenting online",
   "icon": "chart",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Unit 12",
   "title": "Leadership & Career Development",
   "goals": "describing leadership styles · giving feedback · setting goals · job interviews · planning your career",
   "icon": "compass",
   "pages": [],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Start here",
   "title": "How this book works",
   "kind": "intro",
   "pages": [
    {
     "img": "pages/p001.jpg",
     "label": "Cover"
    },
    {
     "img": "pages/p002.jpg",
     "label": "Credits & digital book"
    },
    {
     "img": "pages/p003.jpg",
     "label": "How this book works"
    },
    {
     "img": "pages/p004.jpg",
     "label": "Meet the team"
    },
    {
     "img": "pages/p005.jpg",
     "label": "Contents · Units 1–4"
    },
    {
     "img": "pages/p006.jpg",
     "label": "Contents · Units 5–8"
    },
    {
     "img": "pages/p007.jpg",
     "label": "Contents · Units 9–12"
    }
   ],
   "tracks": [],
   "exercises": {}
  },
  {
   "short": "Extras",
   "title": "Grammar overview & audioscripts",
   "kind": "extras",
   "pages": [
    {
     "img": "pages/p144.jpg",
     "label": "p. 144 · Grammar overview"
    },
    {
     "img": "pages/p145.jpg",
     "label": "p. 145 · Grammar overview"
    },
    {
     "img": "pages/p146.jpg?v=6a73f107",
     "label": "p. 146 · Grammar overview"
    },
    {
     "img": "pages/p156.jpg",
     "label": "p. 156 · Audioscripts"
    },
    {
     "img": "pages/p157.jpg",
     "label": "p. 157 · Audioscripts"
    },
    {
     "img": "pages/p158.jpg",
     "label": "p. 158 · Audioscripts"
    },
    {
     "img": "pages/p159.jpg?v=24ac0e2f",
     "label": "p. 159 · Audioscripts"
    },
    {
     "img": "pages/p160.jpg?v=9e9ac3b4",
     "label": "p. 160 · Audioscripts"
    }
   ],
   "tracks": [],
   "exercises": {}
  }
 ]
};
