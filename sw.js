const CACHE_NAME = 'open-house-cache-v1';
const urlsToCache = [
  'Shane_OpenHouse_SignIn_TABLET_FINAL.html',
  'manifest.json',
  'qrcode.png'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => {
        return cache.addAll(urlsToCache);
      })
  );
});

self.addEventListener('fetch', event => {
  event.respondWith(
    caches.match(event.request)
      .then(response => {
        if (response) {
          return response;
        }
        return fetch(event.request);
      })
  );
});
