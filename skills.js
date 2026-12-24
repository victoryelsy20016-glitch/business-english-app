/* ===== LANGUAGE ANALYTICS · qué practica cada pregunta =====
   SKILL_LIST: los puntos que mide la app, por áreas.
   SKILL_MAP: ejercicio → etiqueta. Una sola etiqueta = vale para todas las preguntas del ejercicio.
              Varias separadas por espacios = una por pregunta, en el mismo orden que en book.js.
              Un * al final (g-pp*) = la pregunta comprueba si el alumno CONOCE LA REGLA; sin * = si la USA bien.
   Para añadir una unidad: etiqueta sus ejercicios aquí (y, si hace falta, añade puntos nuevos a SKILL_LIST).
   Etiquetadas: las 12 unidades y los cuatro Reviews. */
const SKILL_AREAS = { g: 'Grammar', v: 'Vocabulary', f: 'Useful expressions', l: 'Listening', r: 'Reading', w: 'Writing', p: 'Pronunciation' };
const SKILL_LIST = {
  'g-prs': 'Present Simple', 'g-prc': 'Present Continuous', 'g-ps': 'Past Simple', 'g-pp': 'Present Perfect',
  'g-indq': 'Indirect questions', 'g-polite': 'Polite requests', 'g-passive': 'The passive',
  'g-modal': 'Modals for opinions and suggestions', 'g-fut': 'Future forms', 'g-c1': 'First conditional', 'g-phr': 'Phrasal verbs',
  'g-pc': 'Past Continuous', 'g-comp': 'Comparatives and superlatives', 'g-rep': 'Reported speech', 'g-c2': 'Second conditional',
  'g-trend': 'Describing trends', 'g-ppc': 'Present Perfect Continuous', 'g-c3': 'Third conditional',
  'v-u1': 'Networking and careers', 'v-u2': 'Workplace communication', 'v-u3': 'Company and roles',
  'v-u4': 'Meetings', 'v-u5': 'Phone and video calls', 'v-u6': 'Travel and events',
  'v-u7': 'Customer service', 'v-u8': 'Products and services', 'v-u9': 'Marketing and sales',
  'v-u10': 'Negotiating', 'v-u11': 'Trends and graphs', 'v-u12': 'Leadership and careers',
  'f-u1': 'Starting and ending conversations', 'f-u2': 'Polite language on calls', 'f-u3': 'Showing a visitor around',
  'f-u4': 'Taking part in meetings', 'f-u5': 'Arranging and changing calls', 'f-u6': 'Small talk and travel situations',
  'f-u7': 'Dealing with complaints', 'f-u8': 'Presenting a product', 'f-u9': 'Reporting results',
  'f-u10': 'Making proposals', 'f-u11': 'Signposting a presentation', 'f-u12': 'Giving feedback',
  'l-gist': 'Listening for the main idea', 'l-detail': 'Listening for details',
  'r-gist': 'Reading for the main idea', 'r-detail': 'Reading for details',
  'w-org': 'Organising a text', 'w-formal': 'Formal and informal style',
  'p-stress': 'Hearing word and sentence stress', 'p-inton': 'Hearing intonation',
  'p-num': 'Hearing letters and numbers', 'p-link': 'Hearing linking and pauses',
  /* from the microphone practice (Pronunciation) */
  'p-say-stress': 'Saying it: word stress', 'p-say-silent': 'Saying it: silent letters', 'p-say-drop': 'Saying it: syllables that disappear',
  'p-say-vowel': 'Saying it: vowel sounds', 'p-say-sound': 'Saying it: consonant sounds', 'p-say-ending': 'Saying it: word endings'
};
const SKILL_MAP = {
  /* Unit 1 */
  u1a1b: 'r-detail', u1a3: 'v-u1', u1a4: 'v-u1',
  u1a6: 'g-pp* g-ps* g-pp* g-ps*',
  u1a7: 'g-ps g-pp g-ps g-pp g-prs g-ps g-pp',
  u1a9: 'r-gist', u1a10: 'r-detail', u1a11: 'v-u1', u1a12: 'f-u1', u1a16: 'w-org',
  u1L2a: 'l-detail', u1L14: 'p-stress', u1L15: 'p-inton', u1a21: 'l-gist', u1L22: 'l-detail', u1a23: 'l-detail',
  /* Unit 2 */
  u2a1b: 'r-gist', u2L2a: 'l-detail', u2a3: 'v-u2',
  u2a6: 'g-indq* g-indq* g-indq* g-polite*',
  u2a7: 'g-indq g-indq g-indq g-polite g-polite g-polite',
  u2a9: 'r-gist', u2a10: 'r-detail', u2a11: 'v-u2',
  u2a12: 'g-polite g-indq g-indq f-u2 f-u2 f-u2 g-polite f-u2',
  u2L13: 'p-inton', u2a16: 'w-org', u2a20: 'l-detail', u2L21: 'l-detail', u2a22: 'f-u2',
  /* Unit 3 */
  u3a1b: 'r-detail', u3L2a: 'l-detail', u3a3: 'v-u3', u3a4: 'v-u3',
  u3a6: 'g-prs* g-prc* g-prs* g-prc*',
  u3a7: 'g-prc g-prs g-prc g-prs g-prs g-prc',
  u3a9: 'r-detail', u3a10: 'r-detail', u3a12: 'f-u3', u3L14: 'p-stress', u3L15: 'p-stress', u3a16: 'w-org',
  u3a20: 'l-gist', u3a21: 'l-detail', u3a22: 'f-u3',
  /* Review 1 */
  r1a2: 'r-detail', r1a4: 'l-detail',
  r1a5: 'g-indq g-pp g-polite g-passive g-prs g-indq v-u3 g-prc g-prs',
  /* Unit 4 */
  u4a1b: 'r-detail', u4L2a: 'l-detail', u4a3: 'v-u4', u4a4: 'v-u4',
  u4a6: 'g-modal*', u4a7: 'g-modal',
  u4a9: 'r-gist', u4a10: 'r-detail', u4a11: 'v-u4', u4a12: 'f-u4', u4L13: 'p-stress', u4a16: 'w-org', u4w22: 'w-formal',
  u4a20: 'l-gist', u4a21: 'l-detail', u4a22: 'f-u4',
  /* Unit 5 */
  u5a1b: 'r-detail', u5L2a: 'l-detail', u5a3: 'v-u5', u5a4: 'v-u5',
  u5a6: 'g-fut*', u5a7: 'g-fut',
  u5a9: 'r-gist', u5a10: 'r-detail', u5a11: 'v-u5', u5a12: 'l-detail', u5L13: 'p-num', u5a14: 'p-num', u5a16: 'w-org',
  u5a20: 'l-gist', u5a21: 'l-detail', u5a22: 'f-u5',
  /* Unit 6 */
  u6a1b: 'r-detail', u6L2a: 'l-detail', u6a3: 'v-u6', u6a4: 'v-u6', u6a4b: 'v-u6',
  u6a6: 'g-c1*', u6a7: 'g-c1 g-c1 g-c1 g-phr g-phr g-phr',
  u6a9: 'r-gist', u6a10: 'r-detail', u6a11: 'v-u6', u6a12: 'f-u6', u6L13: 'p-link', u6a16: 'w-formal',
  u6a20: 'l-gist', u6a21: 'l-detail', u6a22: 'g-c1 g-phr g-c1 g-c1 g-pp',
  /* Review 2 */
  r2a2: 'r-detail', r2a4: 'l-detail', r2a5: 'v-u5 g-c1 g-fut g-phr f-u4',
  /* Unit 7 */
  u7a1b: 'r-detail', u7L2a: 'l-detail', u7a3: 'v-u7', u7a4: 'v-u7',
  u7a6: 'g-polite* g-polite* g-pc* g-ps* g-pc*',
  u7a7: 'g-pc g-polite g-ps g-pc g-polite g-polite',
  u7a9: 'r-gist', u7a10: 'r-detail', u7a11: 'v-u7', u7a12: 'g-pc f-u7 g-polite f-u7 g-polite',
  u7L13: 'p-inton p-inton p-inton p-inton p-stress', u7a16: 'w-org', u7w22: 'w-formal',
  u7a20: 'l-gist', u7a21: 'l-detail', u7a22: 'f-u7',
  /* Unit 8 */
  u8a1b: 'r-detail', u8L2a: 'l-detail', u8a3: 'v-u8', u8a4: 'v-u8',
  u8a6: 'g-comp*', u8a7: 'g-comp',
  u8a9: 'r-gist', u8a10: 'r-detail', u8a11: 'v-u8', u8a12: 'f-u8', u8L13: 'p-stress', u8a16: 'w-org',
  u8a20: 'l-detail', u8a21: 'l-detail', u8a22: 'f-u8 g-comp g-comp f-u8 f-u8',
  /* Unit 9 */
  u9a1b: 'r-detail', u9L2a: 'l-detail', u9a3: 'v-u9', u9a4: 'v-u9',
  u9a6: 'g-passive* g-rep* g-rep* g-rep* g-rep*',
  u9a7: 'g-rep g-passive g-rep g-passive g-rep g-passive',
  u9a9: 'r-detail', u9a10: 'r-detail', u9a11: 'v-u9', u9a12: 'f-u9', u9L13: 'p-num', u9a16: 'w-formal',
  u9a20: 'l-detail', u9a21: 'l-detail', u9a22: 'g-rep g-rep g-rep g-passive f-u9',
  /* Review 3 */
  r3a2: 'r-detail', r3a4: 'l-detail', r3a5: 'g-polite g-comp g-comp g-passive g-rep',
  /* Unit 10 */
  u10a1b: 'r-detail', u10L2a: 'l-detail', u10a3: 'v-u10', u10a4: 'v-u10',
  u10a6: 'g-c2* g-c2* g-c2* g-c2* g-c1*',
  u10a7: 'g-c1 g-c2 g-c1 g-c2',
  u10a9: 'r-detail', u10a10: 'r-detail', u10a11: 'v-u10',
  u10a12: 'f-u10 g-c2 f-u10 g-c1 g-c1 v-u10',
  u10L13: 'p-inton', u10a16: 'w-org', u10a17: 'w-formal',
  u10a20: 'l-detail', u10a21: 'l-detail', u10a22: 'f-u10 f-u10 f-u10 f-u10 g-c2',
  /* Unit 11 */
  u11a1b: 'r-detail', u11L2a: 'l-gist', u11a3: 'v-u11', u11a4: 'v-u11',
  u11a6: 'g-trend* g-trend* g-ps* g-pp*',
  u11a7: 'g-trend g-pp g-trend g-ps g-ps',
  u11a9: 'r-gist', u11a10: 'r-detail', u11a11: 'v-u11', u11a12: 'f-u11', u11L13: 'p-link', u11a16: 'w-org', u11a17: 'w-org',
  u11a20: 'l-gist', u11a21: 'l-detail', u11a22: 'f-u11 v-u11 f-u11 f-u11 f-u11',
  /* Unit 12 */
  u12a1b: 'r-detail', u12L2a: 'l-detail', u12a3: 'v-u12', u12a4: 'v-u12',
  u12a6: 'g-ppc* g-c3* g-c3* g-c3*',
  u12a7: 'g-ppc g-pp g-ppc g-c3 g-c3 g-c3',
  u12a9: 'r-gist', u12a10: 'r-detail', u12a11: 'v-u12', u12a12: 'f-u12', u12L13: 'p-inton', u12a16: 'w-org',
  u12a17: 'g-ppc w-org v-u12',
  u12a20: 'l-detail', u12a21: 'l-detail', u12a22: 'g-ppc f-u12 f-u12 g-c3 g-c3',
  /* Review 4 */
  r4a2: 'r-detail', r4a4: 'l-detail', r4a5: 'g-c2 g-trend f-u11 g-ppc g-c3'
};
