// Service Worker: App offline nutzbar machen. Bei neuem Stand die Versionsnummer erhöhen.
const CACHE = "vokabeln-v11";
const SHELL = ["./", "index.html", "manifest.webmanifest", "data/words.json", "data/words_a1.json", "data/examples.json", "data/verbs.json", "data/verb_examples.json", "data/grammar8.json",
  "icons/icon-192.png", "icons/icon-512.png", "icons/apple-touch-icon.png"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
// Netzwerk zuerst (neue Daten kommen an), bei Offline aus dem Cache
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET" || new URL(e.request.url).origin !== location.origin) return;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copy)); }
    return r;
  }).catch(() => caches.match(e.request).then(r => r || caches.match("index.html"))));
});
