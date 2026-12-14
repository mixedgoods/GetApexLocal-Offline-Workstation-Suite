const CACHE_NAME = 'getapexlocal-v4';
const ASSETS_TO_CACHE = [
  '/',
  '/free',
  '/site-config.js',
  '/assets/unified.css?v=20261214a',
  '/assets/js/marketplace-fees.js',
  '/assets/js/pallet-ui.js',
  '/assets/js/flex-calculator.js',
  '/embed/pallet-calc.html',
  '/embed/clip-calc.html',
  '/favicon.svg',
  '/manifest.webmanifest'
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then((cache) => cache.addAll(ASSETS_TO_CACHE))
      .then(() => self.skipWaiting())
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys()
      .then((keys) => Promise.all(keys.filter((key) => key !== CACHE_NAME).map((key) => caches.delete(key))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const url = new URL(event.request.url);
  if (url.origin !== self.location.origin) return;

  // Network-First so deployed copy, calculators, and stylesheets never stay stale
  event.respondWith(
    fetch(event.request)
      .then((networkResponse) => {
        if (networkResponse && networkResponse.status === 200 && !networkResponse.redirected && networkResponse.type === 'basic') {
          const responseToCache = networkResponse.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, responseToCache));
        }
        return networkResponse;
      })
      .catch(() =>
        caches.match(event.request).then((cachedResponse) => {
          if (cachedResponse) return cachedResponse;
          const accept = event.request.headers.get('accept') || '';
          if (event.request.mode === 'navigate' || accept.includes('text/html')) {
            return caches.match('/free').then((r) => r || caches.match('/'));
          }
          return Response.error();
        })
      )
  );
});
