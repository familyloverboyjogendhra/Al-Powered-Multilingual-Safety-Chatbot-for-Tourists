const CACHE_NAME = 'travel-guide-cache-v1';
const URLS_TO_CACHE = [
  '/',
  '/offline.html',
  '/static/style.css',
  '/static/js/emergencyContacts.js',
  '/static/js/emergencyContacts.js?ver=1'
];

self.addEventListener('install', (event) => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(URLS_TO_CACHE))
  );
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) => Promise.all(
      keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k))
    ))
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  const request = event.request;

  // For navigation requests, try network first, fallback to cache then offline page
  if (request.mode === 'navigate' || (request.method === 'GET' && request.headers.get('accept') && request.headers.get('accept').includes('text/html'))) {
    event.respondWith(
      fetch(request)
        .then((response) => {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(request, copy));
          return response;
        })
        .catch(() => caches.match(request).then((r) => r || caches.match('/offline.html')))
    );
    return;
  }

  // For other requests try cache first then network
  event.respondWith(
    caches.match(request).then((cached) => cached || fetch(request).catch(() => {
      // optional: return a fallback image or other asset
      return; 
    }))
  );
});

// Listen for messages to trigger skipWaiting from the page
self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});
