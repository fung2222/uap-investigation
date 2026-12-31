/* UAP 機密資料庫 2.0 service worker
   Shell cache only: HTML is network-first so official data never goes stale;
   CSS/JS/brand assets are stale-while-revalidate. */
const VERSION = "uap-v2-20261230-p4-integrated-exploration-v2";
const SHELL = [
  "./", "./index.html", "./search.html", "./404.html",
  "./assets/css/main.css",
  "./assets/js/app.js", "./assets/js/storage.js", "./assets/js/cases.js",
  "./assets/js/timeline.js", "./assets/js/map.js", "./assets/js/search.js",
  "./assets/brand/icon-192.png", "./assets/brand/icon-512.png",
  "./assets/brand/favicon-32.png", "./assets/brand/apple-touch-icon.png",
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

  // 2026-12-29：所有本機檔案 network-first（cache: "no-cache" 順便略過 GitHub Pages 10 分鐘 HTTP cache）
  // → 站主 push 完，正常刷新一次就見到新版本；離線先用 cache。
  event.respondWith(
    fetch(req, { cache: "no-cache" }).then((res) => {
      if (res && res.ok) {
        const copy = res.clone();
        caches.open(VERSION).then((c) => c.put(req, copy)).catch(() => {});
      }
      return res;
    }).catch(() =>
      caches.match(req).then((hit) => hit || (req.mode === "navigate" ? caches.match("./index.html") : null))
        .then((hit) => hit || Response.error())
    )
  );
});
