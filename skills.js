/* ===== LANGUAGE ANALYTICS · qué practica cada pregunta =====
   SKILL_LIST: los puntos que mide la app, por áreas.
   SKILL_MAP: ejercicio → etiqueta. Una sola etiqueta = vale para todas las preguntas del ejercicio.
              Varias separadas por espacios = una por pregunta, en el mismo orden que en book.js.
              Un * al final (g-pp*) = la pregunta comprueba si el alumno CONOCE LA REGLA; sin * = si la USA bien.
   Para añadir una unidad: etiqueta sus ejercicios aquí (y, si hace falta, añade puntos nuevos a SKILL_LIST).
   Etiquetadas por ahora: Unidades 1–3 y Review 1. */
const SKILL_AREAS = { g: 'Grammar', v: 'Vocabulary', f: 'Useful expressions', l: 'Listening', r: 'Reading', w: 'Writing', p: 'Pronunciation' };
const SKILL_LIST = {
  'g-prs': 'Present Simple', 'g-prc': 'Present Continuous', 'g-ps': 'Past Simple', 'g-pp': 'Present Perfect',
  'g-indq': 'Indirect questions', 'g-polite': 'Polite requests', 'g-passive': 'The passive',
  'v-u1': 'Networking and careers', 'v-u2': 'Workplace communication', 'v-u3': 'Company and roles',
  'f-u1': 'Starting and ending conversations', 'f-u2': 'Polite language on calls', 'f-u3': 'Showing a visitor around',
  'l-gist': 'Listening for the main idea', 'l-detail': 'Listening for details',
  'r-gist': 'Reading for the main idea', 'r-detail': 'Reading for details',
  'w-org': 'Organising a text',
  'p-stress': 'Hearing word and sentence stress', 'p-inton': 'Hearing intonation',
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
  r1a5: 'g-indq g-pp g-polite g-passive g-prs g-indq v-u3 g-prc g-prs'
};
