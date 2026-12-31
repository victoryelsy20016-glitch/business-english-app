/* ===== KLARA · burbuja con dos modos =====
   Klara flota encima de la app: se arrastra, se pega al borde y es discreta.
   · Modo VOZ (por defecto): tocas la burbuja, preguntas en voz alta y ella contesta con la voz del móvil. Sin paneles.
   · Modo TEXTO: tocas la burbuja y se despliega un cuadro para escribir y enviar; la respuesta también se puede leer en voz alta.
   Contesta con Gemini (api/klara.js), que sabe en qué unidad, página y ejercicio está el alumno.
   Si no hay conexión, usa las palabras de words.js. Idioma (español / inglés) en Settings.
   Apagada por defecto. Se enciende en Settings → Floating Klara, o abriendo la app con ?klara=1 (?klara=0 la quita). */
(() => {
  const get = k => { try { return localStorage.getItem(k); } catch { return null; } };
  const set = (k, v) => { try { localStorage.setItem(k, v); } catch {} };
  const q = new URLSearchParams(location.search).get('klara');
  if (q === '1' || q === '0') set('klara-on', q);
  const TTS = 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined';
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;
  const lang = () => get('klara-lang') === 'en' ? 'en' : 'es';
  const mode = () => get('klara-mode') === 'text' ? 'text' : 'voice';
  const readAloud = () => get('klara-voice') !== '0';

  const css = document.createElement('style');
  css.textContent = `
.kl{position:fixed;left:0;top:0;z-index:47;width:76px;height:76px;touch-action:none;-webkit-user-select:none;user-select:none;transition:opacity .3s}
.kl.snap{transition:transform .34s cubic-bezier(.22,1,.36,1),opacity .3s}
.kl .klf{position:absolute;inset:0;width:100%;height:100%;padding:0;border:3px solid #fff;border-radius:50%;overflow:hidden;background:#c9c0b0 url(icons/klara-burbuja.jpg) center/cover;box-shadow:0 6px 18px rgba(10,18,30,.28);cursor:pointer;touch-action:none;opacity:.9}
.kl .klf:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.kl video{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}
.kl::before{content:"";position:absolute;inset:-5px;border-radius:50%;border:2px solid var(--accent);opacity:0;pointer-events:none}
.kl.hear::before{opacity:.9;animation:klp 1.8s ease-in-out infinite}
.kl.think::before{opacity:.6;animation:klp 1.2s ease-in-out infinite}
.kl.talk::before{opacity:.9;border-color:#4c8fe0;animation:klp .9s ease-in-out infinite}
@keyframes klp{50%{transform:scale(1.06);opacity:.35}}
.klc{position:fixed;z-index:47;width:min(300px,calc(100vw - 24px));background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:16px;box-shadow:0 10px 28px rgba(10,18,30,.22);padding:12px 14px;display:none;font-size:15px;line-height:1.4}
.klc.on{display:block}
.klc small{display:block;color:var(--muted);font-size:12.5px}
.klc p{margin:4px 0 10px;overflow-wrap:anywhere;max-height:34vh;overflow:auto;white-space:pre-wrap}
.klc form{display:flex;gap:6px;margin:0}
.klc input{flex:1;min-width:0;min-height:42px;border-radius:999px;border:1px solid var(--line);background:var(--soft);color:var(--ink);padding:0 14px;font:inherit;font-size:16px}
.klc form button{flex:0 0 auto;min-height:42px;min-width:66px;border-radius:999px;border:none;background:var(--brand);color:#fff;font-weight:700;font-size:14px;cursor:pointer}
.klc form button:disabled{opacity:.5}
body.kl-hide .kl,body.kl-hide .klc{display:none}
@media (prefers-reduced-motion:reduce){.kl::before{animation:none !important}}
@media print{.kl,.klc{display:none !important}}`;
  document.head.appendChild(css);

  let box, card, vid, x = 0, y = 0, busy = false, listening = false, speaking = false, rec = null, hist = [], lastA = '', timer = null;
  const $q = s => card.querySelector(s);
  const SIZE = 76;
  const place = () => { box.style.transform = `translate(${x}px,${y}px)`; if (card.classList.contains('on')) placeCard(); };
  const clamp = () => { x = Math.max(8, Math.min(innerWidth - SIZE - 8, x)); y = Math.max(56, Math.min(innerHeight - SIZE - 84, y)); };
  function snap(){
    x = x + SIZE / 2 < innerWidth / 2 ? 8 : innerWidth - SIZE - 8; clamp();
    box.classList.add('snap'); place(); set('klara-pos', JSON.stringify([x < innerWidth / 2 ? 0 : 1, y / innerHeight]));
  }
  function placeCard(){
    const w = card.offsetWidth, h = card.offsetHeight;
    card.style.left = Math.max(12, Math.min(innerWidth - w - 12, x + SIZE / 2 - w / 2)) + 'px';
    const below = y + SIZE + 12;
    card.style.top = (below + h < innerHeight - 12 ? below : Math.max(12, y - h - 12)) + 'px';
  }
  function show(head, text){ $q('small').textContent = head; $q('p').textContent = text; if (card.classList.contains('on')) placeCard(); }
  function setRing(){
    if (!box) return;
    box.classList.toggle('think', busy);
    box.classList.toggle('hear', listening && !busy);
    box.classList.toggle('talk', speaking);
    $q('form button').disabled = busy;
  }
  function flash(msg){   // avisos cortos (micro bloqueado, no te he oído…); en modo voz la burbuja no tiene panel
    show('Klara', msg); card.classList.add('on'); placeCard();
    clearTimeout(timer); timer = setTimeout(() => { if (mode() === 'voice') card.classList.remove('on'); }, 4200);
  }

  /* ---- de dónde está el alumno ---- */
  const unitNow = () => typeof V !== 'undefined' ? V.k : 0;
  const pagesNow = () => { try { return typeof visible === 'function' ? visible() : []; } catch { return []; } };
  const exNow = () => (typeof V !== 'undefined' && V.ex && V.exK === V.k) ? V.ex : null;

  /* ---- respuesta sin conexión: las palabras de words.js ---- */
  const norm = s => ' ' + String(s).toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' ';
  const WHY = {   // el motivo de verdad: «sin conexión» solo cuando no hay internet
    off: ["I'm offline right now. Without a connection I can only explain vocabulary from the book.", 'Ahora mismo no tienes conexión a internet. Sin conexión solo puedo explicar vocabulario del libro.'],
    key: ["I'm not connected yet: the Gemini key is missing on the server.", 'Todavía no estoy conectada: falta la clave de Gemini en el servidor.'],
    bad: ['Google does not accept the Gemini key saved on the server.', 'Google no acepta la clave de Gemini guardada en el servidor.'],
    store: ["I can't answer now: the server's question counter isn't working.", 'Ahora no puedo contestar: falla el contador de preguntas del servidor.'],
    model: ["Google didn't answer my question. Try again in a moment.", 'Google no ha contestado a la pregunta. Prueba otra vez en un momento.'],
    other: ["Something went wrong on the server. Try again in a moment.", 'Algo ha fallado en el servidor. Prueba otra vez en un momento.'] };
  function why(err, code){
    const k = !navigator.onLine || err === 'net' ? 'off' : err === 'no key' ? 'key' : err === 'bad key' ? 'bad' : err === 'no store' ? 'store' : /model|empty answer/.test(err) ? 'model' : 'other';
    return WHY[k][lang() === 'en' ? 0 : 1] + ((k === 'model' || k === 'bad') && code ? ` (${code})` : '');
  }
  function reply(said, err, code){
    const t = norm(said), cards = (typeof WORDS !== 'undefined' ? WORDS : []).flatMap(u => u.cards);
    const tell = c => `${c.w}: ${c.d}. For example: ${c.ex}`;
    const hit = cards.filter(c => t.includes(norm(c.w).replace(/^ (a|an|the|to) /, ' '))).sort((a, b) => b.w.length - a.w.length)[0];
    if (hit) return tell(hit);
    const m = /(?:what does|what is|whats|meaning of|mean by|explain|define) (?:the word |the |a |an )?(.+?)(?: mean| means)? $/.exec(t);
    if (m && m[1].length > 3){ const c = cards.find(c => norm(c.w).includes(' ' + m[1] + ' ')); if (c) return tell(c);
      return `I can't find “${m[1]}” in the vocabulary of this book.`; }
    return why(err, code);
  }

  /* ---- voz del móvil (gratis) ---- */
  let turn = 0;
  const say = (en, es) => lang() === 'en' ? en : es;
  function showAnswer(text){ clearTimeout(timer); show('Klara', text); card.classList.add('on'); placeCard(); }   // si la voz falla, la respuesta se lee
  function speak(text){
    const mine = ++turn;
    if (!TTS) { showAnswer(text); return; }
    const code = lang();
    let started = false, tries = 0;
    const end = () => { if (mine !== turn) return; speaking = false; setRing(); };
    const go = () => {
      if (mine !== turn) return;
      tries++;
      const u = new SpeechSynthesisUtterance(text), vs = speechSynthesis.getVoices().filter(a => a.lang && a.lang.toLowerCase().startsWith(code));
      const v = vs.find(a => a.localService) || vs[0];
      u.lang = code === 'en' ? 'en-GB' : 'es-ES';
      if (v && tries === 1) { u.voice = v; u.lang = v.lang; }
      u.onstart = () => { started = true; };
      u.onend = end;
      u.onerror = () => { if (mine === turn && !started && tries > 1) showAnswer(text); if (tries > 1 || started) end(); };
      speechSynthesis.resume(); speechSynthesis.speak(u);
      setTimeout(() => {   // algunos Android se tragan la primera frase tras usar el micrófono: se repite una vez y, si no, se enseña escrita
        if (mine !== turn || started) return;
        speechSynthesis.cancel();
        if (tries < 2) setTimeout(go, 150); else { showAnswer(text); end(); }
      }, 2500);
    };
    speaking = true; setRing();
    try { if (speechSynthesis.speaking || speechSynthesis.pending) speechSynthesis.cancel(); setTimeout(go, 150); } catch { showAnswer(text); end(); }
    setTimeout(end, 8000 + text.length * 110);   // algunos móviles no avisan al acabar
  }
  function stopSpeaking(){ turn++; if (TTS) speechSynthesis.cancel(); speaking = false; setRing(); }

  /* ---- escuchar (modo voz) ---- */
  function stopListen(){
    const r = rec; rec = null; listening = false;
    if (r){ r.onend = r.onresult = r.onerror = null; try { r.abort(); } catch {} }
    setRing();
  }
  function listen(){
    if (!SR){ flash("This browser can't listen. Try Chrome or Safari, or use text mode."); return; }
    stopListen();
    let r; try { r = new SR(); } catch { flash("This browser can't listen."); return; }
    rec = r; r.lang = lang() === 'en' ? 'en-GB' : 'es-ES'; r.interimResults = false; r.continuous = false;
    if (mode() === 'voice') card.classList.remove('on');
    listening = true; setRing();
    let got = false, told = false;
    r.onresult = e => { got = true; const t = e.results[0] && e.results[0][0] ? e.results[0][0].transcript.trim() : ''; if (t) ask(t); };
    r.onerror = e => {
      if (e.error === 'no-speech' || e.error === 'aborted') return;
      told = true;
      flash((e.error === 'not-allowed' || e.error === 'service-not-allowed' ? say('Allow the microphone for this site in your browser settings.', 'Permite el micrófono para esta página en los ajustes del navegador.') : say("I couldn't hear you. Tap Klara to try again.", 'No te he oído. Toca a Klara y prueba otra vez.')) + ` (${e.error})`);
    };
    r.onend = () => { if (rec === r) rec = null; listening = false; setRing();
      if (!got && !told) flash(say("I couldn't hear you. Tap Klara and speak when the ring moves.", 'No te he oído. Toca a Klara y habla cuando se mueva el aro.')); };
    try { r.start(); } catch { rec = null; listening = false; flash("The microphone isn't working. Tap Klara to try again."); }
  }

  /* ---- preguntar y contestar ---- */
  async function ask(text){
    text = String(text || '').trim().slice(0, 500);
    if (!text || busy) return;
    stopListen(); stopSpeaking();
    busy = true; setRing();
    if (mode() === 'text'){ $q('input').value = ''; show('You', text); card.classList.add('on'); placeCard(); }
    let a = '', err = 'net', code = '';
    try {
      const r = await fetch('api/klara', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: text, lang: lang(), unit: unitNow(), pages: pagesNow(), ex: exNow(), history: hist.slice(-6) }),
      });
      const j = await r.json().catch(() => ({}));
      if (r.status === 429) { a = lang() === 'en' ? 'Klara has reached today\u2019s limit. Try again tomorrow.' : 'Klara ha llegado al límite de hoy. Vuelve mañana.'; }
      else if (!r.ok || !j.answer) { err = j.error || 'server'; code = j.why || ''; throw 0; } else a = j.answer;
    } catch { if (!a) a = reply(text, err, code); }
    busy = false;
    hist = [...hist, { role: 'user', text }, { role: 'assistant', text: a }].slice(-8);
    lastA = a;
    if (mode() === 'text'){
      show('Klara', a);
      if (readAloud()) speak(a); else setRing();
    } else {
      speak(a);            // modo voz: solo la burbuja y la voz, sin paneles
    }
    setRing();
  }

  /* ---- modo texto: el cuadro ---- */
  function toggleCard(){
    const on = !card.classList.contains('on');
    if (!on){ card.classList.remove('on'); stopSpeaking(); return; }
    show('Klara', lastA || (lang() === 'en'
      ? 'Write a question about this page or any exercise. I can explain and give hints, but not the answers.'
      : 'Escribe una pregunta sobre esta página o cualquier ejercicio. Te explico y te doy pistas, pero no las respuestas.'));
    card.classList.add('on'); placeCard();
    setTimeout(() => { const i = $q('input'); if (i) i.focus(); }, 60);
  }

  function build(){
    box = document.createElement('div'); box.className = 'kl';
    box.innerHTML = '<button class="klf" aria-label="Klara"><video src="audio/klara-burbuja.mp4" poster="icons/klara-burbuja.jpg" muted loop playsinline autoplay></video></button>';
    card = document.createElement('div'); card.className = 'klc'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-label', 'Klara');
    card.innerHTML = '<small></small><p aria-live="polite"></p>'
      + '<form autocomplete="off"><input type="text" enterkeyhint="send" placeholder="' + (lang() === 'en' ? 'Write a question…' : 'Escribe una pregunta…') + '" aria-label="Write to Klara"><button type="submit">' + (lang() === 'en' ? 'Send' : 'Enviar') + '</button></form>';
    document.body.append(box, card);
    vid = box.querySelector('video'); vid.muted = true; const go = () => { const p = vid.play(); if (p) p.catch(() => {}); }; go();
    let p = null; try { p = JSON.parse(get('klara-pos')); } catch {}
    x = p && p[0] === 0 ? 8 : innerWidth; y = (p && p[1] || .56) * innerHeight; clamp(); place(); setRing();

    const f = box.querySelector('.klf'); let st = null, moved = false;
    f.addEventListener('pointerdown', e => { moved = false; st = { px: e.clientX, py: e.clientY, x, y }; try { f.setPointerCapture(e.pointerId); } catch {} box.classList.remove('snap'); });
    f.addEventListener('pointermove', e => { if (!st) return; const dx = e.clientX - st.px, dy = e.clientY - st.py;
      if (!moved && Math.hypot(dx, dy) < 7) return; moved = true; x = st.x + dx; y = st.y + dy; clamp(); place(); });
    const up = () => { if (!st) return; st = null; if (moved) snap(); };
    f.addEventListener('pointerup', up); f.addEventListener('pointercancel', up);
    f.addEventListener('click', e => {
      e.stopPropagation();
      if (moved){ moved = false; return; }
      if (mode() === 'text') return toggleCard();
      // modo voz: un toque para preguntar; otro para cortar
      if (listening || speaking || busy){ stopListen(); stopSpeaking(); busy = false; setRing(); }
      else listen();
    });
    // que los gestos de la app (pasar página, volver) no noten los toques sobre Klara
    [box, card].forEach(n => ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'touchend', 'click'].forEach(t => n.addEventListener(t, e => e.stopPropagation(), { passive: true })));
    card.querySelector('form').addEventListener('submit', e => { e.preventDefault(); ask(card.querySelector('input').value); });
    addEventListener('resize', onSize);
    document.addEventListener('visibilitychange', onVis);
    box._go = go;
  }
  const onSize = () => { if (box) snap(); };
  const onVis = () => { if (!box) return; if (document.hidden){ stopListen(); stopSpeaking(); vid.pause(); } else box._go(); };
  function kill(){
    if (!box) return; stopListen(); stopSpeaking();
    removeEventListener('resize', onSize); document.removeEventListener('visibilitychange', onVis);
    box.remove(); card.remove(); box = card = vid = null;
  }

  /* la práctica de pronunciación usa el micrófono: ahí Klara se aparta */
  const pron = document.getElementById('speak');
  if (pron) new MutationObserver(() => {
    const on = pron.classList.contains('on'); document.body.classList.toggle('kl-hide', on);
    if (on && box){ stopListen(); stopSpeaking(); card.classList.remove('on'); }
  }).observe(pron, { attributes: true, attributeFilter: ['class'] });

  /* ajustes: encender, idioma, modo y voz */
  const row = document.getElementById('klBox');
  function paint(){
    if (!row) return;
    const on = get('klara-on') === '1', txt = mode() === 'text', rd = readAloud();
    row.innerHTML = `<div class="setrow"><span>Floating Klara<small>Ask her about this page and its exercises</small></span><button class="tgl${on ? ' on' : ''}" data-kl-on aria-pressed="${on}">${on ? 'On' : 'Off'}</button></div>`
      + `<div class="setrow"><span>Klara's language<small>Her answers and her voice</small></span><button class="tgl" data-kl-lang>${lang() === 'en' ? 'English' : 'Español'}</button></div>`
      + `<div class="setrow"><span>How you ask<small>${txt ? 'Text: a box to write in' : 'Voice: tap her and speak'}</small></span><button class="tgl" data-kl-mode>${txt ? 'Text' : 'Voice'}</button></div>`
      + (txt ? `<div class="setrow"><span>Read answers aloud<small>Uses this phone's voice, free</small></span><button class="tgl${rd ? ' on' : ''}" data-kl-voice aria-pressed="${rd}">${rd ? 'On' : 'Off'}</button></div>` : '');
    row.querySelector('[data-kl-on]').addEventListener('click', () => { set('klara-on', on ? '0' : '1'); if (on) kill(); else build(); paint(); });
    row.querySelector('[data-kl-lang]').addEventListener('click', () => { set('klara-lang', lang() === 'en' ? 'es' : 'en'); paint(); });
    row.querySelector('[data-kl-mode]').addEventListener('click', () => {
      set('klara-mode', txt ? 'voice' : 'text');
      if (box){ stopListen(); stopSpeaking(); card.classList.remove('on'); }
      paint();
    });
    const vb = row.querySelector('[data-kl-voice]');
    if (vb) vb.addEventListener('click', () => { set('klara-voice', rd ? '0' : '1'); paint(); });
  }
  paint();
  if (get('klara-on') === '1') build();
})();
