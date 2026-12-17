/* UAP Intelligence 2.0 service worker
   Shell cache only: HTML is network-first so official data never goes stale;
   CSS/JS/brand assets are stale-while-revalidate. */
const VERSION = "uap-v2-20261218-appicon2";
const SHELL = [
  "./", "./index.html", "./search.html", "./404.html",
  "./assets/css/main.css",
  "./assets/js/app.js", "./assets/js/storage.js", "./assets/js/cases.js",
  "./assets/js/timeline.js", "./assets/js/map.js", "./assets/js/search.js",
  "./assets/brand/app-icon.svg", "./assets/brand/app-icon-maskable.svg",
];

self.addEventListener("install", (event) => {
  event.waitUntil(
    caches.open(VERSION).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())
  );
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== VERSION).map((k) => caches.delete(k)))
    ).then(() => self.clients.claim())
  );
});

self.addEventListener("fetch", (event) => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  // HTML + JSON: network first, fall back to cache (then offline page for HTML)
  if (req.mode === "navigate" || url.pathname.endsWith(".json")) {
    event.respondWith(
      fetch(req).then((res) => {
        const copy = res.clone();
        caches.open(VERSION).then((c) => c.put(req, copy)).catch(() => {});
        return res;
      }).catch(() => caches.match(req).then((hit) => hit || caches.match("./index.html")))
    );
    return;
  }

  // CSS / JS: network first so fixes land on the next load (fallback to cache offline)
  if (/\.(css|js)$/.test(url.pathname)) {
    event.respondWith(
      fetch(req).then((res) => {
        if (res && res.status === 200) {
          const copy = res.clone();
          caches.open(VERSION).then((c) => c.put(req, copy)).catch(() => {});
        }
        return res;
      }).catch(() => caches.match(req))
    );
    return;
  }

  // images / icons / fonts: cache first, revalidate in background
  event.respondWith(
    caches.match(req).then((hit) => {
      const net = fetch(req).then((res) => {
        if (res && res.status === 200) {
          const copy = res.clone();
          caches.open(VERSION).then((c) => c.put(req, copy)).catch(() => {});
        }
        return res;
      }).catch(() => hit);
      return hit || net;
    })
  );
});
