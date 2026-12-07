/* ===== TARJETAS DE VOCABULARIO (Bloque 1 · Unidades 1–3) =====
   Cada tarjeta: w = palabra o expresión · d = definición · ex = ejemplo.
   Para añadir una unidad nueva, copia un bloque { unit: …, cards: [ … ] } y cambia el número.
   El repaso automático (cuándo vuelve a salir cada palabra) lo calcula la app. */
const WORDS = [
 { unit: 1, cards: [
  { w: "attend a networking event", d: "go to a meeting where people meet others who may be useful for their work", ex: "I attend a networking event in my city every month." },
  { w: "exchange contact details", d: "give each other your phone number, email or LinkedIn profile", ex: "Before the session ended, we exchanged contact details." },
  { w: "build rapport", d: "create a friendly, positive relationship with someone", ex: "Asking good questions is the best way to build rapport with clients." },
  { w: "follow up", d: "contact someone again after a first meeting or conversation", ex: "Thanks for the meeting – I'll follow up with an email on Monday." },
  { w: "establish useful connections", d: "start relationships with people who can help you professionally", ex: "The conference helped me establish useful connections in Asia." },
  { w: "gain work experience", d: "get practical experience by doing a job", ex: "She gained relevant work experience during her internship." },
  { w: "take on responsibilities", d: "accept new duties or tasks at work", ex: "Since my promotion, I've taken on new responsibilities." },
  { w: "achieve your career goals", d: "reach the things you want to do in your professional life", ex: "A mentor can help you achieve your career goals." },
  { w: "career path", d: "the direction your working life takes over time", ex: "I'd like to change my career path and become a nurse." },
  { w: "area of expertise", d: "the subject or skill you know most about", ex: "Data analysis is my main area of expertise." },
  { w: "keynote", d: "the main talk at a conference", ex: "Let's get a coffee before the keynote starts." },
  { w: "overhear", d: "hear something by accident, without trying to", ex: "I overheard two people talking about the new contract." },
  { w: "contract", d: "a formal business agreement", ex: "We signed a two-year contract with a hospital group." },
  { w: "keep in touch", d: "continue to contact someone after you meet", ex: "It was great to meet you. Let's keep in touch." },
  { w: "What brings you here?", d: "a friendly question to ask why someone is at an event", ex: "So, what brings you here? Are you speaking today?" },
  { w: "It's been a pleasure meeting you.", d: "a polite way to end a first conversation", ex: "Oh, the next session is starting. It's been a pleasure meeting you." }
 ]},
 { unit: 2, cards: [
  { w: "attach", d: "add a file to an email or message", ex: "I've attached the new price list." },
  { w: "get back to someone", d: "reply to someone later, when you have the information", ex: "Sorry for the delay – I'll get back to you by Thursday." },
  { w: "keep someone in the loop", d: "give someone regular updates about a situation", ex: "Could you keep me in the loop about the launch?" },
  { w: "chase someone up", d: "contact someone again to remind them to do something", ex: "Emma hasn't sent the quote yet. I'll chase her up this afternoon." },
  { w: "send a reminder", d: "send a message so that people don't forget something", ex: "I'll send everyone a reminder on Sunday evening." },
  { w: "thread", d: "a series of emails or messages on one topic", ex: "Please reply in the same thread so we can see the whole conversation." },
  { w: "immediately", d: "at once, without waiting", ex: "Chat is useful when you need an answer immediately." },
  { w: "misunderstanding", d: "a situation where people understand something wrongly", ex: "A quick call can stop a small misunderstanding from growing." },
  { w: "written record", d: "a written document you can check later", ex: "Send an email afterwards so there's a written record of the decision." },
  { w: "touch base", d: "contact someone briefly to check how things are going", ex: "Let's touch base again next Friday." },
  { w: "voicemail", d: "a spoken message you leave when someone doesn't answer the phone", ex: "I left her a voicemail, but she hasn't called back yet." },
  { w: "Would you mind …?", d: "a polite way to ask someone to do something", ex: "Would you mind sending me the link?" },
  { w: "I was wondering if …", d: "a very polite way to start a request", ex: "I was wondering if you could send me a short job description." },
  { w: "Can I get back to you on that?", d: "a polite way to say you need time before you answer", ex: "Good question. Can I get back to you on that?" },
  { w: "be on mute", d: "have your microphone switched off in a video call", ex: "Sorry, Leo, you're on mute – we can't hear you." }
 ]},
 { unit: 3, cards: [
  { w: "be founded", d: "be started as a new company or organisation", ex: "Verdeo Snacks was founded in 2018." },
  { w: "head office", d: "the main office of a company", ex: "Our head office is in São Paulo." },
  { w: "be based in", d: "have your main office or work in a place", ex: "Our design team is based in Lisbon." },
  { w: "report to", d: "have someone as your manager", ex: "Leo reports to the Commercial Director." },
  { w: "be in charge of", d: "be the person who controls or manages something", ex: "Diego is in charge of logistics." },
  { w: "be responsible for", d: "have a particular task or duty as part of your job", ex: "The HR Manager is responsible for recruitment and training." },
  { w: "look after", d: "take care of something or someone", ex: "The IT team looks after the company's computers and software." },
  { w: "work closely with", d: "work together a lot with another person or team", ex: "Marketing works closely with Sales on new campaigns." },
  { w: "department", d: "one of the sections of a company, such as Finance or HR", ex: "Which department do you work in?" },
  { w: "HR (Human Resources)", d: "the department that hires, trains and looks after staff", ex: "If you want to apply for a job, contact HR." },
  { w: "logistics", d: "organising the transport and delivery of goods", ex: "A delivery hasn't arrived – I'll call logistics." },
  { w: "finance", d: "the department that manages a company's money", ex: "An invoice hasn't been paid, so I've emailed Finance." },
  { w: "induction", d: "a short programme that introduces new staff to a company", ex: "Your induction day starts at 8:30 at reception." },
  { w: "show someone around", d: "take a visitor to see the different parts of a place", ex: "Welcome to Verdeo! Let me show you around." },
  { w: "plant-based", d: "made from plants, without meat or other animal products", ex: "We make plant-based snack bars and crackers." },
  { w: "launch", d: "the moment a company starts selling a new product or enters a new market", ex: "Our next step is a launch in South Korea." }
 ]}
];
