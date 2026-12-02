// Service worker: guarda todo el catálogo para usarlo sin conexión.
const VERSION = 'sencico-v5';
const ASSETS = [
  './', 'index.html', 'manifest.webmanifest',
  'vendor/three-r128.min.js', 'fonts/fonts.css',
  'fonts/montserrat-latin-500-normal.woff2', 'fonts/montserrat-latin-600-normal.woff2',
  'fonts/montserrat-latin-700-normal.woff2', 'fonts/montserrat-latin-800-normal.woff2',
  'img/portada.jpg', 'img/redes-card.jpg', 'img/prod-card.jpg', 'img/redes.jpg', 'img/prod.jpg',
  'img/dual-redes.jpg', 'img/dual-prod.jpg', 'img/logo-sencico.png', 'img/logo-mvcs.png',
  'img/logo-peru-responde.png', 'img/logo-apoyo.png',
  'libro.html', 'vendor/page-flip-2.0.7.js',
  'libro/p-01.jpg', 'libro/t-01.jpg', 'libro/p-02.jpg', 'libro/t-02.jpg', 'libro/p-03.jpg', 'libro/t-03.jpg', 'libro/p-04.jpg', 'libro/t-04.jpg', 'libro/p-05.jpg', 'libro/t-05.jpg', 'libro/p-06.jpg', 'libro/t-06.jpg', 'libro/p-07.jpg', 'libro/t-07.jpg', 'libro/p-08.jpg', 'libro/t-08.jpg', 'libro/p-09.jpg', 'libro/t-09.jpg', 'libro/p-10.jpg', 'libro/t-10.jpg', 'libro/p-11.jpg', 'libro/t-11.jpg', 'libro/p-12.jpg', 'libro/t-12.jpg', 'libro/p-13.jpg', 'libro/t-13.jpg',
  'icons/icon-192.png', 'icons/icon-512.png', 'icons/apple-touch-icon.png'
];
self.addEventListener('install', e => {
  e.waitUntil(caches.open(VERSION).then(c => c.addAll(ASSETS)).then(() => self.skipWaiting()));
});
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== VERSION).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  // Página: red primero (para recibir actualizaciones), caché si no hay conexión.
  if (req.mode === 'navigate') {
    e.respondWith(fetch(req).then(r => { const c = r.clone(); caches.open(VERSION).then(x => x.put(req, c)); return r; })
      .catch(() => caches.match(req, { ignoreSearch: true }).then(hit => hit || caches.match('index.html'))));
    return;
  }
  // Recursos: caché primero.
  e.respondWith(caches.match(req, { ignoreSearch: true }).then(hit => hit || fetch(req).then(r => {
    const c = r.clone(); caches.open(VERSION).then(x => x.put(req, c)); return r;
  })));
});
