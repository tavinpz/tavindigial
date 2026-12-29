/* Piscina no Ponto: rede primeiro, cópia guardada se estiver sem internet */
var CACHE = 'pnp-v2';
var BASE = ['./', './manifest.webmanifest', './icone-192.png', './icone-180.png', './img/luz.webp', './img/agua-limpa.webp', './img/agua-verde.webp', './img/agua-turva.webp', './img/agua-amarela.webp', './img/agua-espuma.webp', './img/agua-borda.webp', './img/agua-limo.webp'];
self.addEventListener('install', function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(BASE); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener('activate', function (e) {
  e.waitUntil(caches.keys().then(function (ks) { return Promise.all(ks.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); })); }).then(function () { return self.clients.claim(); }));
});
self.addEventListener('fetch', function (e) {
  var r = e.request;
  if (r.method !== 'GET' || new URL(r.url).origin !== location.origin) return;
  e.respondWith(fetch(r).then(function (resp) {
    if (resp && resp.ok) { var copia = resp.clone(); caches.open(CACHE).then(function (c) { c.put(r, copia); }); }
    return resp;
  }).catch(function () { return caches.match(r, {ignoreSearch: true}).then(function (m) { return m || (r.mode === 'navigate' ? caches.match('./') : Response.error()); }); }));
});
