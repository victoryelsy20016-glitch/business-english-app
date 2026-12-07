// Guarda la app en el móvil para que abra rápido y sin conexión.
// Cambia el número de versión cada vez que subas cambios.
const VERSION = 'bep-v117';
const SHELL = ['./', 'index.html', 'book.js', 'words.js', 'teacher.js', 'manifest.webmanifest',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/maskable-512.png', 'icons/logo-mark.png'];

const PAGES = 'bep-pages';   // las páginas del libro: se guardan aparte y no se borran al actualizar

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
  // 'reload': fill the copy straight from the server, never from the browser's own http cache
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL.map(u => new Request(u, {cache: 'reload'})))).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== VERSION && k !== PAGES).map(k => caches.delete(k))))
    .then(() => self.clients.claim()).then(() => { saveAllPages(); }));
});
self.addEventListener('message', e => { if (e.data === 'save-pages') e.waitUntil(saveAllPages()); });
self.addEventListener('fetch', e => {
  const url = new URL(e.request.url);
  if (e.request.method !== 'GET' || url.origin !== location.origin) return;
  if (url.pathname.includes('/audio/')) return; // los audios se cargan de internet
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
  // la app en sí (index.html, los .js, el manifiesto): primero internet, siempre la versión nueva.
  // Solo si no hay conexión, o el servidor no contesta en 8 s, se abre la copia guardada en el móvil.
  if (e.request.mode === 'navigate' || /(\/|\.html|\.js|\.webmanifest)$/.test(url.pathname)) {
    e.respondWith((async () => {
      const req = new Request(url.href, {cache: 'no-cache', credentials: 'same-origin'});
      const net = fetch(req).then(async r => {
        if (r.redirected) r = new Response(await r.blob(), {status: r.status, statusText: r.statusText, headers: r.headers});  // Safari refuses redirected pages from a service worker
        if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request.mode === 'navigate' ? 'index.html' : e.request, copy)); }
        return r;
      });
      const saved = async () => e.request.mode === 'navigate'   // the newest copy of the app, whatever address opened it
        ? (await caches.match('index.html', {ignoreSearch: true})) || (await caches.match(e.request, {ignoreSearch: true}))
        : caches.match(e.request, {ignoreSearch: true});
      if (self.navigator && navigator.onLine === false) { const c = await saved(); if (c) { net.catch(() => {}); return c; } }
      try { return await Promise.race([net, new Promise((_, no) => setTimeout(() => no(new Error('slow')), 8000))]); }
      catch (err) { const c = await saved(); if (c) return c; return net; }
    })());
    return;
  }
  // resto (iconos, portadas, fotos): la copia del móvil al instante y, por detrás, la nueva desde internet
  e.respondWith((async () => {
    const cached = await caches.match(e.request, {ignoreSearch: !/[?&]v=/.test(url.search)});   // a file with ?v=… must be exactly that version
    const net = fetch(e.request).then(r => { if (r.ok) { const copy = r.clone(); caches.open(VERSION).then(c => c.put(e.request, copy)); } return r; });
    if (!cached) return net.catch(async () => (await caches.match(e.request, {ignoreSearch: true})) || Response.error());
    net.catch(() => {});
    return cached;
  })());
});

// Recordatorio diario: muestra la notificación y, al tocarla, abre la app en las tarjetas de vocabulario.
self.addEventListener('push', e => {
  let d = {}; try { d = e.data ? e.data.json() : {}; } catch (err) { d = { body: e.data && e.data.text() }; }
  e.waitUntil(self.registration.showNotification(d.title || 'Business English in Practice', {
    body: d.body || 'Time for your English!', icon: 'icons/icon-192.png', badge: 'icons/icon-192.png',
    tag: 'bep-reminder', renotify: true, data: { url: d.url || './#words' } }));
});
self.addEventListener('notificationclick', e => {
  e.notification.close();
  const target = new URL((e.notification.data && e.notification.data.url) || './#words', self.registration.scope).href;
  e.waitUntil(self.clients.matchAll({ type: 'window', includeUncontrolled: true }).then(list => {
    for (const c of list) { if ('focus' in c) { c.navigate(target).catch(() => {}); return c.focus(); } }
    return self.clients.openWindow(target);
  }));
});
