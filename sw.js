// Guarda la app en el móvil para que abra rápido y sin conexión.
// Cambia el número de versión cada vez que subas cambios (y también APPV en index.html: deben ser iguales).
const VERSION = 'bep-v368';
const SHELL = ['./', 'index.html', 'book.js', 'words.js', 'pron.js', 'waudio.js', 'shadow.js', 'glosas.js', 'skills.js', 'bank.js', 'teacher.js', 'klara.js', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png', 'icons/logo-mark.png', 'icons/klara-burbuja.jpg'];

const PAGES = 'bep-pages';   // las páginas del libro: se guardan aparte y no se borran al actualizar
const AUDIO = 'bep-audio';   // los audios: cada mp3 se baja una sola vez por móvil (la URL lleva ?v=hash, así un audio nuevo se baja solo)

// Audio: si ya está en el móvil, sale de ahí (sin gastar datos de Vercel). Si no, se descarga completo y se guarda.
// Responde también a peticiones por rangos (Range), que usa el reproductor de iPhone para avanzar o retroceder.
async function audioResponse(req){
  const c = await caches.open(AUDIO);
  let res = await c.match(req.url);
  if (!res) {
    try {
      const r = await fetch(req.url);              // sin cabecera Range: queremos el archivo completo
      if (!r.ok) return r;
      await c.put(req.url, r.clone());
      res = await c.match(req.url);
    } catch (err) { return Response.error(); }
  }
  return withRange(res, req.headers.get('range'));
}
async function withRange(res, range){
  if (!range) return res;
  const blob = await res.blob();
  const size = blob.size;
  const m = /bytes=(\d*)-(\d*)/.exec(range);
  if (!m) return new Response(blob, { headers: { 'Content-Type': 'audio/mpeg', 'Accept-Ranges': 'bytes' } });
  let start, end;
  if (m[1] === '' && m[2] !== '') { start = Math.max(0, size - parseInt(m[2], 10)); end = size - 1; }  // últimos N bytes
  else { start = m[1] === '' ? 0 : parseInt(m[1], 10); end = m[2] === '' ? size - 1 : Math.min(parseInt(m[2], 10), size - 1); }
  if (start > end || start >= size) return new Response(null, { status: 416, headers: { 'Content-Range': 'bytes */' + size } });
  return new Response(blob.slice(start, end + 1), { status: 206, headers: {
    'Content-Type': res.headers.get('Content-Type') || 'audio/mpeg',
    'Content-Range': 'bytes ' + start + '-' + end + '/' + size,
    'Content-Length': String(end - start + 1),
    'Accept-Ranges': 'bytes' } });
}
// Borra los audios que ya no aparecen en book.js (cuando cambias un audio, su ?v cambia y la copia vieja sale).
async function pruneAudio(){
  try {
    const txt = await (await fetch('book.js', {cache: 'no-store'})).text();
    const keep = new Set(txt.match(/audio\/[\w.-]+\.mp3(?:\?v=\w+)?/g) || []);
    const c = await caches.open(AUDIO);
    for (const req of await c.keys()) {
      const u = new URL(req.url);
      const rel = u.pathname.slice(u.pathname.indexOf('audio/')) + u.search;
      if (!keep.has(rel) && !rel.includes('klara-burbuja') && !rel.startsWith('audio/words/')) await c.delete(req.url);   // las voces de las tarjetas están en waudio.js
    }
  } catch (e) {}   // sin internet no borra nada
}

// Cada vez que cambia una página se guarda con otro ?v: aquí se borran las copias viejas y se queda solo la última de cada una.
async function cleanPages(){
  try {
    const c = await caches.open(PAGES), last = new Map();
    for (const r of await c.keys()) { const p = new URL(r.url).pathname; if (last.has(p)) await c.delete(last.get(p)); last.set(p, r); }
  } catch (e) {}
}

// Descarga todas las páginas e imágenes que aparecen en book.js para usar la app sin internet.
async function saveAllPages(){
  try {
    const txt = await (await fetch('book.js', {cache: 'no-store'})).text();
    const urls = [...new Set(txt.match(/pages\/[\w.-]+\.(?:jpg|png|webp)(?:\?v=\w+)?/g) || [])];
    const c = await caches.open(PAGES);
    for (const u of urls) { if (!(await c.match(u))) { try { await c.add(u); } catch (e) {} } }
  } catch (e) {}
}

self.addEventListener('install', e => {
  e.waitUntil((async () => {
    const save = async () => { const c = await caches.open(VERSION); await c.addAll(SHELL.map(u => new Request(u, { cache: 'reload' }))); };   // siempre del servidor, nunca de la copia del navegador
    try { await save(); } catch (err) { await cleanPages(); await save().catch(async () => { await caches.delete(PAGES); await save(); }); }   // dispositivo sin sitio: se libera espacio y se repite
    await self.skipWaiting();
  })());
});
self.addEventListener('activate', e => {
  e.waitUntil((async () => {
    const old = (await caches.keys()).filter(k => k !== VERSION && k !== PAGES && k !== AUDIO);
    await Promise.all(old.map(k => caches.delete(k)));
    await self.clients.claim();
    // las versiones anteriores a la 367 no se actualizaban solas en algunos iPad: esta vez se vuelve a abrir la pantalla con la versión nueva
    if (old.some(k => +(/^bep-v(\d+)$/.exec(k) || [])[1] < 367))
      for (const c of await self.clients.matchAll({ type: 'window' })) { try { c.navigate(c.url).catch(() => {}); } catch (err) {} }
    cleanPages().then(saveAllPages); pruneAudio();
  })());
});
self.addEventListener('message', e => { if (e.data === 'save-pages') e.waitUntil(saveAllPages()); });
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.includes('/audio/')) { e.respondWith(audioResponse(e.request)); return; } // audios (y el vídeo de Klara): copia en el móvil
  if (url.pathname.endsWith('/sw.js')) return;    // para saber si hay versión nueva: siempre del servidor
  if (url.pathname.startsWith('/api/')) return;   // recordatorios: siempre del servidor, nunca de la copia
  if (url.pathname.includes('/pages/')) {
    // página del libro: si el móvil ya tiene esta versión (?v=…) la muestra al instante;
    // si la página ha cambiado, descarga la nueva; sin internet, usa la última copia guardada
    e.respondWith(caches.open(PAGES).then(async c => {
      const hit = await c.match(e.request);
      if (hit) return hit;
      try { const r = await fetch(e.request); if (r.ok) c.put(e.request, r.clone()); return r; }
      catch (err) { return (await c.match(e.request, {ignoreSearch: true})) || (await c.match(url.pathname.replace(/^.*\/pages\//, 'pages/'))) || Response.error(); }
    }));
    return;
  }
  // resto de la app: intenta internet, pero si tarda más de 3 s (ascensor, metro…) usa la copia del móvil
  e.respondWith((async () => {
    const cached = await caches.match(e.request, {ignoreSearch: true});
    const net = fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return r; });
    if (!cached) return net.catch(() => caches.match('index.html'));
    return Promise.race([net.catch(() => cached), new Promise(res => setTimeout(() => res(cached), 3000))]);
  })());
});

// Recordatorio diario: muestra la notificación y, al tocarla, abre la app en las tarjetas de vocabulario.
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (err) { d = { body: e.data && e.data.text() }; }
  e.waitUntil(Promise.all([self.registration.showNotification(d.title || 'Business English in Practice', {
    body: d.body || 'Time for your English!', icon: 'icons/icon-192.png', badge: 'icons/icon-192.png',
    tag: 'bep-reminder', renotify: true, data: { url: d.url || './#words' } }),
    (d.badge && self.navigator && self.navigator.setAppBadge) ? self.navigator.setAppBadge(d.badge).catch(() => {}) : null]));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const target = new URL((e.notification.data && e.notification.data.url) || './#words', self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    for (const c of list) { if ('focus' in c) { c.navigate(target).catch(() => {}); return c.focus(); } }
    return self.clients.openWindow(target);
  }));
});
