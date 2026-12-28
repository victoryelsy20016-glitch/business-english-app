/* ===== KLARA EN UNA BURBUJA (prueba) =====
   Klara flota encima de la app: se arrastra, se pega al borde y, al tocarla, escucha.
   Apagada por defecto. Se enciende en Settings → Klara, o abriendo la app con ?klara=1 (?klara=0 la quita).
   Todavía NO hay IA: explica las palabras de words.js y poco más. Al conectar Gemini, cambiar solo reply().
   La voz es la del propio móvil. El vídeo es la escucha de klara-app (bucle de audio/klara-burbuja.mp4). */
(() => {
  const get = k => { try { return localStorage.getItem(k); } catch { return null; } };
  const set = (k, v) => { try { localStorage.setItem(k, v); } catch {} };
  const q = new URLSearchParams(location.search).get('klara');
  if (q === '1' || q === '0') set('klara-on', q);
  const SR = window.SpeechRecognition || window.webkitSpeechRecognition || null;
  const TTS = 'speechSynthesis' in window && typeof SpeechSynthesisUtterance !== 'undefined';

  const css = document.createElement('style');
  css.textContent = `
.kl{position:fixed;left:0;top:0;z-index:47;width:76px;height:76px;touch-action:none;-webkit-user-select:none;user-select:none;transition:width .28s cubic-bezier(.22,1,.36,1),height .28s cubic-bezier(.22,1,.36,1)}
.kl.open{width:124px;height:124px}
.kl.snap{transition:transform .34s cubic-bezier(.22,1,.36,1),width .28s cubic-bezier(.22,1,.36,1),height .28s cubic-bezier(.22,1,.36,1)}
.kl .klf{position:absolute;inset:0;width:100%;height:100%;padding:0;border:3px solid #fff;border-radius:50%;overflow:hidden;background:#c9c0b0 url(icons/klara-burbuja.jpg) center/cover;box-shadow:0 8px 24px rgba(10,18,30,.34);cursor:pointer;touch-action:none}
.kl .klf:focus-visible{outline:3px solid var(--accent);outline-offset:3px}
.kl video{width:100%;height:100%;object-fit:cover;display:block;pointer-events:none}
.kl::before{content:"";position:absolute;inset:-5px;border-radius:50%;border:3px solid var(--accent);opacity:0;pointer-events:none}
.kl.hear::before{opacity:1;animation:klp 1.8s ease-in-out infinite}
.kl.talk::before{opacity:1;border-color:#4c8fe0;animation:klp .9s ease-in-out infinite}
@keyframes klp{50%{transform:scale(1.07);opacity:.45}}
.klc{position:fixed;z-index:47;width:min(300px,calc(100vw - 24px));background:var(--card);color:var(--ink);border:1px solid var(--line);border-radius:16px;box-shadow:0 10px 30px rgba(10,18,30,.26);padding:12px 14px;display:none;font-size:15px;line-height:1.4}
.klc.on{display:block}
.klc small{display:block;color:var(--muted);font-size:12.5px}
.klc p{margin:4px 0 10px;overflow-wrap:anywhere;max-height:30vh;overflow:auto}
.klc div{display:flex;gap:8px}
.klc button{flex:1;min-height:44px;border-radius:999px;border:1px solid var(--line);background:var(--soft);font-weight:600;font-size:14px;cursor:pointer}
.klc button.mic{background:var(--brand);color:#fff;border-color:var(--brand)}
body.kl-hide .kl,body.kl-hide .klc{display:none}
@media (prefers-reduced-motion:reduce){.kl,.kl.snap{transition:none}.kl::before{animation:none !important}}
@media print{.kl,.klc{display:none !important}}`;
  document.head.appendChild(css);

  let box, card, vid, x = 0, y = 0, open = false, mic = false, rec = null, talking = false, turn = 0;
  const $q = s => card.querySelector(s);
  const size = () => open ? 124 : 76;
  const place = () => { box.style.transform = `translate(${x}px,${y}px)`; if (open) placeCard(); };
  const clamp = () => { const s = size(); x = Math.max(8, Math.min(innerWidth - s - 8, x)); y = Math.max(56, Math.min(innerHeight - s - 84, y)); };
  function snap(){
    const s = size(); x = x + s / 2 < innerWidth / 2 ? 8 : innerWidth - s - 8; clamp();
    box.classList.add('snap'); place(); set('klara-pos', JSON.stringify([x < innerWidth / 2 ? 0 : 1, y / innerHeight]));
  }
  function placeCard(){
    const s = size(), w = card.offsetWidth, h = card.offsetHeight;
    card.style.left = Math.max(12, Math.min(innerWidth - w - 12, x + s / 2 - w / 2)) + 'px';
    const below = y + s + 12;
    card.style.top = (below + h < innerHeight - 12 ? below : Math.max(12, y - h - 12)) + 'px';
  }
  function show(head, text){ $q('small').textContent = head; $q('p').textContent = text; if (open) placeCard(); }
  function state(){
    box.classList.toggle('hear', mic && !talking); box.classList.toggle('talk', talking);
    $q('.mic').textContent = mic ? 'Mute' : 'Talk'; $q('.mic').setAttribute('aria-pressed', mic);
  }

  /* ---- lo que contesta (provisional, sin IA) ---- */
  const norm = s => ' ' + String(s).toLowerCase().replace(/[’']/g, '').replace(/[^a-z0-9]+/g, ' ').trim() + ' ';
  function reply(said){
    const t = norm(said), cards = (typeof WORDS !== 'undefined' ? WORDS : []).flatMap(u => u.cards);
    const tell = c => `${c.w}: ${c.d}. For example: ${c.ex}`;
    const hit = cards.filter(c => t.includes(norm(c.w).replace(/^ (a|an|the|to) /, ' '))).sort((a, b) => b.w.length - a.w.length)[0];
    if (hit) return tell(hit);
    const m = /(?:what does|what is|whats|meaning of|mean by|explain|define) (?:the word |the |a |an )?(.+?)(?: mean| means)? $/.exec(t);
    if (m && m[1].length > 3){ const c = cards.find(c => norm(c.w).includes(' ' + m[1] + ' ')); if (c) return tell(c);
      return `I can't find “${m[1]}” in the vocabulary of this book.`; }
    if (/ (hello|hi|hey|good morning|good afternoon|good evening) /.test(t)) return 'Hi! Ask me about a word from the book. For example: what does build rapport mean?';
    if (/ (thanks|thank you) /.test(t)) return "You're welcome!";
    if (/ (bye|goodbye|see you) /.test(t)) return 'Goodbye! See you soon.';
    return 'I heard you. In this test version I can only explain vocabulary from the book.';
  }

  /* ---- voz y micrófono ---- */
  function voice(){
    const v = speechSynthesis.getVoices() || [], en = v.filter(a => /^en[-_](GB|US)/i.test(a.lang));
    return en.find(a => /female|Kate|Serena|Martha|Samantha|Sonia|Libby/i.test(a.name)) || en.find(a => /GB/i.test(a.lang)) || en[0] || null;
  }
  function stopRec(){ const r = rec; rec = null; if (r){ r.onend = r.onresult = r.onerror = null; try { r.abort(); } catch {} } }
  function hush(){ turn++; if (talking && TTS) speechSynthesis.cancel(); talking = false; }
  function speak(text){
    if (!TTS) { listen(); return; }
    const mine = ++turn; stopRec(); talking = true; state();
    const done = () => { if (mine !== turn) return; turn++; talking = false; state(); listen(); };
    try {
      speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text), v = voice();
      if (v) u.voice = v; u.lang = v ? v.lang : 'en-GB'; u.onend = u.onerror = done; speechSynthesis.speak(u);
      setTimeout(done, 4000 + text.length * 110);   // algunos móviles no avisan al acabar
    } catch { done(); }
  }
  function listen(){
    if (!open || !mic || talking || rec) return;
    let r; try { r = new SR(); } catch { mic = false; state(); return; }
    rec = r; r.lang = 'en-GB'; r.interimResults = true; r.continuous = false;
    let said = '', bad = '';
    r.onresult = e => { said = [...e.results].map(a => a[0].transcript).join(' ').trim(); if (said) show('You', said); };
    r.onerror = e => { bad = e.error; };
    r.onend = () => {
      if (rec !== r) return; rec = null;
      if (said){ const a = reply(said); show('Klara', a); speak(a); return; }
      if (bad && bad !== 'no-speech' && bad !== 'aborted'){
        mic = false; state();
        show('Klara', bad === 'network' ? 'I need an internet connection to hear you.' : bad === 'not-allowed' || bad === 'service-not-allowed' ? 'The microphone is blocked. Allow it for this app in your browser settings.' : "The microphone isn't working. Tap Talk to try again."); return;
      }
      setTimeout(listen, 300);
    };
    try { r.start(); } catch { rec = null; mic = false; state(); }
  }
  function micOn(on){
    if (on && !SR){ show('Klara', "This browser can't listen. Try Chrome or Safari."); return; }
    mic = on; hush(); stopRec();
    if (on){ document.querySelectorAll('audio').forEach(a => a.pause()); show('Klara is listening', 'Ask about a word from the book, in English.'); }
    state(); listen();
  }
  function toggle(on){
    if (open === on) return; const d = (124 - 76) / 2 * (on ? -1 : 1);
    open = on; x += d; y += d; box.classList.toggle('open', on); card.classList.toggle('on', on);
    box.querySelector('.klf').setAttribute('aria-expanded', on);
    if (on) micOn(true); else { mic = false; hush(); stopRec(); state(); }
    snap();
  }

  function build(){
    box = document.createElement('div'); box.className = 'kl';
    box.innerHTML = '<button class="klf" aria-label="Talk to Klara" aria-expanded="false"><video src="audio/klara-burbuja.mp4" poster="icons/klara-burbuja.jpg" muted loop playsinline autoplay></video></button>';
    card = document.createElement('div'); card.className = 'klc'; card.setAttribute('role', 'dialog'); card.setAttribute('aria-label', 'Klara');
    card.innerHTML = '<small></small><p aria-live="polite"></p><div><button class="mic"></button><button class="end">Close</button></div>';
    document.body.append(box, card);
    vid = box.querySelector('video'); vid.muted = true; const go = () => { const p = vid.play(); if (p) p.catch(() => {}); }; go();
    let p = null; try { p = JSON.parse(get('klara-pos')); } catch {}
    x = p && p[0] === 0 ? 8 : innerWidth; y = (p && p[1] || .56) * innerHeight; clamp(); place(); state();

    const f = box.querySelector('.klf'); let st = null, moved = false;
    f.addEventListener('pointerdown', e => { moved = false; st = { px: e.clientX, py: e.clientY, x, y }; try { f.setPointerCapture(e.pointerId); } catch {} box.classList.remove('snap'); });
    f.addEventListener('pointermove', e => { if (!st) return; const dx = e.clientX - st.px, dy = e.clientY - st.py;
      if (!moved && Math.hypot(dx, dy) < 7) return; moved = true; x = st.x + dx; y = st.y + dy; clamp(); place(); });
    const up = () => { if (!st) return; st = null; if (moved) snap(); };
    f.addEventListener('pointerup', up); f.addEventListener('pointercancel', up);
    f.addEventListener('click', e => { e.stopPropagation(); if (moved){ moved = false; return; } toggle(!open); });
    // que los gestos de la app (pasar página, volver) no noten los toques sobre Klara
    [box, card].forEach(n => ['pointerdown', 'pointermove', 'pointerup', 'touchstart', 'touchmove', 'touchend', 'click'].forEach(t => n.addEventListener(t, e => e.stopPropagation(), { passive: true })));
    $q('.mic').addEventListener('click', () => micOn(!mic)); $q('.end').addEventListener('click', () => toggle(false));
    addEventListener('resize', onSize);
    document.addEventListener('visibilitychange', onVis);
    box._go = go;
  }
  const onSize = () => { if (box) snap(); };
  const onVis = () => { if (!box) return; if (document.hidden){ if (mic) micOn(false); vid.pause(); } else box._go(); };
  function kill(){ if (!box) return; if (open) toggle(false); removeEventListener('resize', onSize); document.removeEventListener('visibilitychange', onVis); box.remove(); card.remove(); box = card = vid = null; }

  /* la práctica de pronunciación usa el mismo micrófono: ahí Klara se aparta */
  const pron = document.getElementById('speak');
  if (pron) new MutationObserver(() => { const on = pron.classList.contains('on'); document.body.classList.toggle('kl-hide', on); if (on && box && open) toggle(false); }).observe(pron, { attributes: true, attributeFilter: ['class'] });

  /* interruptor en Settings */
  const row = document.getElementById('klBox');
  function paint(){
    const on = get('klara-on') === '1';
    row.innerHTML = `<div class="setrow"><span>Floating Klara<small>Test version: ask her about words from the book while you read</small></span><button class="tgl${on ? ' on' : ''}" aria-pressed="${on}">${on ? 'On' : 'Off'}</button></div>`;
    row.querySelector('button').addEventListener('click', () => { set('klara-on', on ? '0' : '1'); if (on) kill(); else build(); paint(); });
  }
  if (row) paint();
  if (get('klara-on') === '1') build();
})();
