/* Site search — events, documents and media. Data loaded from /data/*.json */
(function () {
  "use strict";
  var form = document.getElementById("search-page-form");
  if (!form) return;
  var SELF = document.currentScript ? document.currentScript.src : "";
  var ROOT = SELF.indexOf("assets/js/search.js") > -1 ? SELF.slice(0, SELF.indexOf("assets/js/search.js")) : "";
  var input = document.getElementById("search-q");
  var resultsEl = document.getElementById("search-results");
  var countEl = document.getElementById("search-count");
  var emptyEl = document.getElementById("search-empty");
  var errorEl = document.getElementById("search-error");
  var typeChips = Array.prototype.slice.call(document.querySelectorAll("#search-type .chip"));

  var index = [];
  var state = { q: "", type: "" };
  var loaded = false;

  function strip(s) { return (s || "").replace(/\s+/g, " ").trim(); }

  function buildIndex(events, docs, media) {
    events.forEach(function (e) {
      index.push({
        type: "event",
        id: e.id,
        title: e.title,
        meta: [e.date, e.location && e.location.place, e.status].filter(Boolean).join(" · "),
        body: [e.summary].concat(e.facts || []).concat(e.tags || []).join(" "),
        href: ROOT + "cases/" + e.slug + ".html"
      });
    });
    docs.forEach(function (d) {
      index.push({
        type: "document",
        id: d.id,
        title: d.title,
        meta: [d.publisher, d.published_at || ""].filter(Boolean).join(" · "),
        body: [d.summary, d.title].join(" "),
        href: ROOT + "documents/index.html#" + d.id
      });
    });
    media.videos.forEach(function (v) {
      index.push({ type: "media", id: v.id, title: v.title, meta: "影片 · " + v.publisher, body: v.description || "", href: ROOT + "gallery/videos.html#video-" + v.event_id });
    });
    media.images.forEach(function (im) {
      index.push({ type: "media", id: im.id, title: im.title, meta: "圖片 · " + (im.kind === "video_still" ? "影片畫面" : "圖片"), body: im.description || "", href: ROOT + "gallery/images.html#img-" + im.id });
    });
  }

  function snippet(text, q) {
    text = strip(text);
    var i = q ? text.toLowerCase().indexOf(q.toLowerCase()) : -1;
    if (i < 0) return text.slice(0, 150) + (text.length > 150 ? "…" : "");
    var start = Math.max(0, i - 50);
    return (start > 0 ? "…" : "") + text.slice(start, start + 180) + (text.length > start + 180 ? "…" : "");
  }

  function render() {
    var q = state.q.toLowerCase();
    resultsEl.textContent = "";
    if (!q) {
      countEl.textContent = "";
      emptyEl.classList.add("hidden");
      return;
    }
    var terms = q.split(/\s+/).filter(Boolean);
    var hits = index.filter(function (it) {
      if (state.type && it.type !== state.type) return false;
      var hay = (it.title + " " + it.body + " " + it.meta).toLowerCase();
      return terms.every(function (t) { return hay.indexOf(t) > -1; });
    });
    hits.forEach(function (h) {
      var a = document.createElement("a");
      a.className = "card";
      a.href = h.href;
      var top = document.createElement("span");
      top.className = "card-id";
      top.textContent = (h.type === "event" ? "事件" : h.type === "document" ? "文件" : "媒體") + " · " + h.id;
      var ti = document.createElement("h3");
      ti.textContent = h.title;
      var me = document.createElement("p");
      me.className = "note";
      me.textContent = h.meta;
      var sn = document.createElement("p");
      sn.textContent = snippet(h.body, terms[0]);
      a.appendChild(top); a.appendChild(ti); a.appendChild(me); a.appendChild(sn);
      resultsEl.appendChild(a);
    });
    countEl.textContent = q ? "找到 " + hits.length + " 個結果" : "";
    emptyEl.classList.toggle("hidden", hits.length !== 0);
  }

  function load() {
    return Promise.all([
      fetch(ROOT + "data/events.json").then(function (r) { return r.json(); }),
      fetch(ROOT + "data/documents.json").then(function (r) { return r.json(); }),
      fetch(ROOT + "data/media.json").then(function (r) { return r.json(); })
    ]).then(function (res) {
      buildIndex(res[0], res[1], res[2]);
      loaded = true;
    });
  }

  function syncChips() {
    typeChips.forEach(function (c) {
      c.setAttribute("aria-pressed", c.getAttribute("data-type") === state.type ? "true" : "false");
    });
  }

  typeChips.forEach(function (c) {
    c.addEventListener("click", function () {
      var v = c.getAttribute("data-type") || "";
      state.type = state.type === v ? "" : v;
      syncChips();
      render();
    });
  });

  form.addEventListener("submit", function (e) {
    e.preventDefault();
    state.q = input.value.trim();
    history.replaceState(null, "", location.pathname + (state.q ? "?q=" + encodeURIComponent(state.q) : ""));
    render();
  });
  input.addEventListener("input", function () {
    state.q = input.value.trim();
    render();
  });

  var initial = new URLSearchParams(location.search).get("q") || "";
  input.value = initial;
  state.q = initial.trim();
  var job = load();
  job.then(function () {
    loaded = true;
    render();
  }).catch(function () {
    if (errorEl) errorEl.classList.remove("hidden");
  });
})();
