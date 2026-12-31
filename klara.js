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
.klc{position:fixed;z-index:47;width:min(300px,calc(100vw - 24px));background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:16px;box-shadow:0 10px 28px rgba(10,18,30,.22);padding:20px 14px 12px;display:none;font-size:15px;line-height:1.4;touch-action:none;-webkit-user-select:none;user-select:none;cursor:grab}
.klc::before{content:"";position:absolute;left:50%;top:8px;width:44px;height:5px;margin-left:-22px;border-radius:99px;background:var(--muted);opacity:.45}
.klc.drag{cursor:grabbing;box-shadow:0 16px 38px rgba(10,18,30,.32)}
.klc p.sc{touch-action:pan-y}
.klc input{-webkit-user-select:text;user-select:text;cursor:text}
.kl.side{transition:transform .22s cubic-bezier(.22,1,.36,1)}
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

  let box, card, vid, x = 0, y = 0, busy = false, listening = false, speaking = false, rec = null, hist = [], lastA = '', timer = null, cp = null, below = false;   // cp: sitio del cuadro cuando lo has movido tú; below: Klara va debajo de él
  const $q = s => card.querySelector(s);
  const SIZE = 76;
  const place = () => { box.style.transform = `translate(${x}px,${y}px)`; if (card.classList.contains('on')) placeCard(); };
  const clamp = () => { x = Math.max(8, Math.min(innerWidth - SIZE - 8, x)); y = Math.max(56, Math.min(innerHeight - SIZE - 84, y)); };
  function snap(){
    x = x + SIZE / 2 < innerWidth / 2 ? 8 : innerWidth - SIZE - 8; clamp();
    box.classList.add('snap'); place(); set('klara-pos', JSON.stringify([x < innerWidth / 2 ? 0 : 1, y / innerHeight]));
  }
  /* Klara y el cuadro van siempre juntos: si mueves el cuadro, ella se pega arriba o abajo; si la mueves a ella, el cuadro la sigue */
  const TOP = 8, GAP = 10;
  const floor = () => innerHeight - 8;
  function placeCard(){
    const p = $q('p'); p.style.maxHeight = Math.max(90, Math.min(innerHeight * .4, innerHeight - SIZE - GAP - 150)) + 'px';   // siempre cabe con Klara al lado
    p.classList.toggle('sc', p.scrollHeight > p.clientHeight + 2);
    const w = card.offsetWidth, h = card.offsetHeight; let l, t;
    if (cp){
      l = cp.l = Math.max(8, Math.min(innerWidth - w - 8, cp.l)); t = cp.t = Math.max(TOP, Math.min(floor() - h, cp.t));
      const under = t + h + GAP + SIZE <= floor(), over = t - GAP - SIZE >= TOP, was = below;
      if (below ? !under && over : !over) below = under || !over;   // cambia de lado solo cuando no cabe
      if (was !== below){ box.classList.remove('snap'); box.classList.add('side'); setTimeout(() => box && box.classList.remove('side'), 240); }
      x = l + w / 2 < innerWidth / 2 - 4 ? l : l + w - SIZE; y = below ? Math.min(floor() - SIZE, t + h + GAP) : Math.max(TOP, t - GAP - SIZE);
      box.style.transform = `translate(${x}px,${y}px)`;
    } else {
      l = Math.max(8, Math.min(innerWidth - w - 8, x + SIZE / 2 - w / 2)); below = !(y + SIZE + GAP + h <= floor());
      t = below ? Math.max(TOP, y - h - GAP) : y + SIZE + GAP;
      if (below && y - h - GAP < TOP){ y = Math.min(floor() - SIZE, TOP + h + GAP); box.style.transform = `translate(${x}px,${y}px)`; }
    }
    card.style.left = l + 'px'; card.style.top = t + 'px';
  }
  function dragCard(){
    let st = null, on = false;
    card.addEventListener('pointerdown', e => {
      if (e.target.closest('input,button') || e.target.closest('p.sc')) return;   // un texto largo se desliza; el cuadro se coge por la barra de arriba
      const r = card.getBoundingClientRect(); on = false; st = { id: e.pointerId, px: e.clientX, py: e.clientY, l: r.left, t: r.top };
      try { card.setPointerCapture(e.pointerId); } catch {}
    });
    card.addEventListener('pointermove', e => {
      if (!st || e.pointerId !== st.id) return;
      const dx = e.clientX - st.px, dy = e.clientY - st.py;
      if (!on){ if (Math.hypot(dx, dy) < 5) return; on = true; clearTimeout(timer); box.classList.remove('snap'); card.classList.add('drag'); }
      cp = { l: st.l + dx, t: st.t + dy }; placeCard();
    });
    const up = e => { if (!st || e.pointerId !== st.id) return; st = null; card.classList.remove('drag'); if (on) set('klara-pos', JSON.stringify([x + SIZE / 2 < innerWidth / 2 ? 0 : 1, y / innerHeight])); };
    card.addEventListener('pointerup', up); card.addEventListener('pointercancel', up);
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
    clearTimeout(timer); timer = setTimeout(() => { if (mode() === 'voice') card.classList.remove('on'); }, 8000);
  }

  /* ---- de dónde está el alumno ---- */
  const inBook = () => /^#unit-\d+$/.test(location.hash);
  const pageNow = () => { try { const m = /p(\d+)\.jpg/.exec(BOOK.units[unitNow()].pages[pagesNow()[0]].img); return inBook() && m ? +m[1] : 0; } catch { return 0; } };
  const pos = () => { try { return window.bepPos(); } catch { return { unit: 0, pages: [], ex: null }; } };
  const unitNow = () => { const m = /^#unit-(\d+)$/.exec(location.hash); return m ? m[1] - 1 : pos().unit; };
  const pagesNow = () => pos().pages;
  const exNow = () => pos().ex;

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
  // Se graba la pregunta y la entiende Gemini: así no depende del dictado del móvil, que a veces no oye.
  // Para solo al callarte, al tocar otra vez a Klara o a los 25 s. Sin grabadora, se usa el dictado del navegador.
  const canRecord = () => !!(navigator.mediaDevices && navigator.mediaDevices.getUserMedia && window.MediaRecorder);
  function stopListen(){
    const r = rec; rec = null; listening = false;
    if (r) r.cancel();
    setRing();
  }
  const noHear = () => flash(say("I couldn't hear you. Tap Klara and speak when the ring moves.", 'No te he oído. Toca a Klara y habla cuando se mueva el aro.'));
  const micFail = n => flash(/NotAllowed|Security|not-allowed|service/.test(n)
    ? say('Allow the microphone for this app in your phone settings.', 'Permite el micrófono para esta app en los ajustes del móvil.')
    : say('Another app or a call is using the microphone. Close it and try again.', 'Otra app o una llamada está usando el micrófono. Ciérrala y prueba otra vez.') + ` (${n})`);
  const toB64 = blob => new Promise((ok, no) => { const f = new FileReader(); f.onload = () => ok(String(f.result).split(',')[1] || ''); f.onerror = no; f.readAsDataURL(blob); });
  function listen(){
    stopListen();
    if (mode() === 'voice') card.classList.remove('on');
    if (new URLSearchParams(location.search).get('klprueba')) return testAudio();
    if (canRecord()) recordAsk(); else if (SR) dictate(); else flash(say("This browser can't listen. Use text mode.", 'Este navegador no puede escuchar. Usa el modo texto.'));
  }
  async function testAudio(){   // ?klprueba=1: manda una grabación guardada en vez del micrófono, para comprobar el servidor
    try { ask('', { mime: 'audio/webm', data: await toB64(await (await fetch('audio/klara-prueba.webm')).blob()) }); } catch { flash('No test audio'); }
  }
  async function recordAsk(){
    let off = false, ms = null, mr = null, ctx = null, tick = 0, send = false, peak = 0;
    const me = { cancel(){ off = true; clean(); }, finish(){ if (mr && mr.state !== 'inactive'){ send = true; mr.stop(); } else stopListen(); } };
    const clean = () => { clearInterval(tick); if (mr && mr.state !== 'inactive') try { mr.stop(); } catch {} if (ms) ms.getTracks().forEach(t => t.stop()); if (ctx) ctx.close().catch(() => {}); ctx = null; };
    rec = me;
    try { ms = await navigator.mediaDevices.getUserMedia({ audio: { echoCancellation: true, noiseSuppression: true, autoGainControl: true } }); }
    catch (e) { if (!off){ rec = null; micFail(e.name || 'error'); } return; }
    if (off){ clean(); return; }
    const type = ['audio/webm;codecs=opus', 'audio/webm', 'audio/mp4'].find(t => MediaRecorder.isTypeSupported && MediaRecorder.isTypeSupported(t));
    const bits = [], t0 = Date.now();
    try { mr = new MediaRecorder(ms, type ? { mimeType: type, audioBitsPerSecond: 32000 } : undefined); } catch (e) { rec = null; clean(); micFail(e.name || 'error'); return; }
    mr.ondataavailable = e => { if (e.data && e.data.size) bits.push(e.data); };
    mr.onstop = async () => {
      const mt = (mr.mimeType || type || 'audio/webm').split(';')[0]; clean();
      if (off || !send) return;
      rec = null; listening = false; setRing();
      const blob = new Blob(bits, { type: mt });
      if (Date.now() - t0 < 600 || blob.size < 500) return noHear();
      if (peak >= 0 && peak < 0.0008) return micFail(say('silent microphone', 'micrófono sin sonido'));
      try { ask('', { mime: mt === 'audio/mp4' ? 'audio/m4a' : mt, data: await toB64(blob) }); } catch { noHear(); }
    };
    mr.start(250); listening = true; setRing();
    try {   // volumen: para saber cuándo has terminado de hablar
      ctx = new (window.AudioContext || window.webkitAudioContext)(); if (ctx.state === 'suspended') ctx.resume().catch(() => {});
      const an = ctx.createAnalyser(); an.fftSize = 1024; ctx.createMediaStreamSource(ms).connect(an);
      const d = new Float32Array(an.fftSize); let floor = 1, spoke = 0, last = 0, n = 0;
      tick = setInterval(() => {
        const now = Date.now(), el = now - t0;
        if (ctx && ctx.state === 'running'){
          an.getFloatTimeDomainData(d); let q = 0; for (const v of d) q += v * v; const rms = Math.sqrt(q / d.length);
          n++; peak = Math.max(peak, rms); floor = Math.min(rms, floor * 1.02 + 1e-6);
          if (rms > Math.max(0.01, floor * 3)){ spoke++; last = now; }
        }
        if ((spoke > 2 && now - last > 1500) || (spoke <= 2 && el > 9000) || el > 25000){ if (!n) peak = -1; me.finish(); }
      }, 100);
    } catch { peak = -1; tick = setTimeout(() => me.finish(), 9000); }
  }
  function dictate(){
    let r; try { r = new SR(); } catch { noHear(); return; }
    let got = false, told = false, part = '';
    rec = { cancel(){ r.onend = r.onresult = r.onerror = null; try { r.abort(); } catch {} }, finish(){ try { r.stop(); } catch {} } };
    r.lang = lang() === 'en' ? 'en-GB' : 'es-ES'; r.interimResults = true; r.continuous = false;
    listening = true; setRing();
    const use = t => { if (got || !t) return; got = true; ask(t); };
    r.onresult = e => { const x = e.results[e.results.length - 1]; part = x && x[0] ? x[0].transcript.trim() : part; if (x && x.isFinal !== false) use(part); };
    r.onerror = e => { if (e.error === 'no-speech' || e.error === 'aborted') return; told = true; micFail(e.error); };
    r.onend = () => { rec = null; listening = false; setRing(); if (got) return; if (part) use(part); else if (!told) noHear(); };
    try { r.start(); } catch { rec = null; listening = false; setRing(); micFail('start'); }
  }

  /* ---- preguntar y contestar ---- */
  async function ask(text, audio){
    text = String(text || '').trim().slice(0, 500);
    if ((!text && !audio) || busy) return;
    stopListen(); stopSpeaking();
    busy = true; setRing();
    if (mode() === 'text'){ $q('input').value = ''; show('You', text); card.classList.add('on'); placeCard(); }
    let a = '', err = 'net', code = ''; const at = pageNow();
    try {
      const r = await fetch('api/klara', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ question: text, audio, lang: lang(), open: inBook(), unit: unitNow(), pages: pagesNow(), ex: exNow(), history: hist.slice(-6) }),
      });
      const j = await r.json().catch(() => ({}));
      if (r.status === 429) { a = lang() === 'en' ? 'Klara has reached today\u2019s limit. Try again tomorrow.' : 'Klara ha llegado al límite de hoy. Vuelve mañana.'; }
      else if (!r.ok || !j.answer) { err = j.error || 'server'; code = j.why || ''; throw 0; } else { a = j.answer; if (audio) text = String(j.heard || '').slice(0, 500); }
    } catch { if (!a) a = reply(text, err, code); }
    busy = false;
    if (err === 'not heard'){ setRing(); noHear(); return; }
    if (audio && !text) text = '…';
    hist = [...hist, { role: 'user', text, at }, { role: 'assistant', text: a, at }].slice(-8);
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
    if (!on){ card.classList.remove('on'); cp = null; snap(); stopSpeaking(); return; }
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
      if (!moved && Math.hypot(dx, dy) < 7) return; moved = true; cp = null; x = st.x + dx; y = st.y + dy; clamp(); place(); });
    const up = () => { if (!st) return; st = null; if (moved) snap(); };
    f.addEventListener('pointerup', up); f.addEventListener('pointercancel', up);
    f.addEventListener('click', e => {
      e.stopPropagation();
      if (moved){ moved = false; return; }
      if (mode() === 'text') return toggleCard();
      // modo voz: un toque para preguntar, otro para enviar; si está hablando, la corta
      if (listening && rec && rec.finish) rec.finish();   // ya has terminado: se manda
      else if (listening || speaking || busy){ stopListen(); stopSpeaking(); busy = false; setRing(); }
      else listen();
    });
    // que los gestos de la app (pasar página, volver) no noten los toques sobre Klara
    [box, card].forEach(n => ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'touchend', 'click'].forEach(t => n.addEventListener(t, e => e.stopPropagation(), { passive: true })));
    card.querySelector('form').addEventListener('submit', e => { e.preventDefault(); ask(card.querySelector('input').value); });
    dragCard();
    addEventListener('resize', onSize);
    document.addEventListener('visibilitychange', onVis);
    box._go = go;
  }
  const onSize = () => { if (!box) return; if (cp && card.classList.contains('on')) placeCard(); else { cp = null; snap(); } };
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
