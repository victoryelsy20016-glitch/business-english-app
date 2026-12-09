// Guarda la app en el móvil para que abra rápido y sin conexión.
// Cambia el número de versión cada vez que subas cambios.
const VERSION = 'bep-v137';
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
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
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
