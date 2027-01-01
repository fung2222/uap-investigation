/* Cases index — client-side filter / sort / search with URL state.
   The list is already in the HTML (SEO + no-JS fallback); JS only shows/hides. */
(function () {
  "use strict";
  var list = document.getElementById("case-list");
  if (!list) return;

  var cards = Array.prototype.slice.call(list.querySelectorAll(".case-card"));
  var qInput = document.getElementById("case-q");
  var sortSel = document.getElementById("case-sort");
  var regionSel = document.getElementById("case-region");
  var evidenceSel = document.getElementById("case-evidence");
  var countrySel = document.getElementById("case-country");
  var yearSel = document.getElementById("case-year");
  var shapeSel = document.getElementById("case-shape");
  var mediaSel = document.getElementById("case-media");
  var resetBtn = document.getElementById("case-reset");
  var favBtn = document.getElementById("case-fav");
  var countEl = document.getElementById("case-count");
  var emptyEl = document.getElementById("case-empty");
  var chips = Array.prototype.slice.call(document.querySelectorAll("#status-chips .chip"));
  var ctabs = Array.prototype.slice.call(document.querySelectorAll(".ctab"));

  var state = { q: "", status: "", region: "", country: "", year: "", shape: "", media: "", evidence: "", collection: "", sort: "new", fav: false };

  function readUrl() {
    var p = new URLSearchParams(location.search);
    state.q = p.get("q") || "";
    state.status = p.get("status") || "";
    state.region = p.get("region") || "";
    state.country = p.get("country") || "";
    state.year = p.get("year") || "";
    state.shape = p.get("shape") || "";
    state.media = p.get("media") || "";
    state.evidence = p.get("evidence") || "";
    state.sort = p.get("sort") || "new";
    state.fav = p.get("fav") === "1";
    var interactiveTabs = ctabs.some(function (t) { return t.hasAttribute("data-collection"); });
    state.collection = p.get("col") || (interactiveTabs ? "official_records" : "");
  }
  function writeUrl() {
    if (!window.history || !history.replaceState) return;
    var p = new URLSearchParams();
    if (state.q) p.set("q", state.q);
    if (state.status) p.set("status", state.status);
    if (state.region) p.set("region", state.region);
    if (state.country) p.set("country", state.country);
    if (state.year) p.set("year", state.year);
    if (state.shape) p.set("shape", state.shape);
    if (state.media) p.set("media", state.media);
    if (state.evidence) p.set("evidence", state.evidence);
    if (state.sort && state.sort !== "new") p.set("sort", state.sort);
    if (state.fav) p.set("fav", "1");
    if (state.collection) p.set("col", state.collection);
    var qs = p.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : ""));
  }
  function syncControls() {
    if (qInput) qInput.value = state.q;
    if (sortSel) sortSel.value = state.sort;
    if (regionSel) regionSel.value = state.region;
    if (countrySel) countrySel.value = state.country;
    if (yearSel) yearSel.value = state.year;
    if (shapeSel) shapeSel.value = state.shape;
    if (mediaSel) mediaSel.value = state.media;
    if (evidenceSel) evidenceSel.value = state.evidence;
    chips.forEach(function (c) {
      c.setAttribute("aria-pressed", c.getAttribute("data-status") === state.status ? "true" : "false");
    });
    if (favBtn) favBtn.setAttribute("aria-pressed", state.fav ? "true" : "false");
    ctabs.forEach(function (t) {
      t.setAttribute("aria-pressed", t.getAttribute("data-collection") === state.collection ? "true" : "false");
    });
  }

  function apply() {
    var favs = window.UAPStore ? window.UAPStore.getFavourites() : [];
    var terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;

    cards.forEach(function (card) {
      var d = card.dataset;
      var ok = true;
      if (state.collection && (d.collections || "").split(" ").indexOf(state.collection) === -1) ok = false;
      if (ok && state.status && d.status !== state.status) ok = false;
      if (ok && state.region && d.region !== state.region) ok = false;
      if (ok && state.country && d.country !== state.country) ok = false;
      if (ok && state.year && d.year !== state.year) ok = false;
      if (ok && state.shape && (d.shapes || "").split(" ").indexOf(state.shape) === -1) ok = false;
      if (ok && state.media) {
        var hasImage = (d.media || "").split(" ").indexOf("image") !== -1;
        var hasVideo = (d.media || "").split(" ").indexOf("video") !== -1;
        if (state.media === "image" && !hasImage) ok = false;
        if (state.media === "video" && !hasVideo) ok = false;
        if (state.media === "both" && !(hasImage && hasVideo)) ok = false;
        if (state.media === "none" && (hasImage || hasVideo)) ok = false;
      }
      if (ok && state.evidence && (d.evidence || "").split(" ").indexOf(state.evidence) === -1) ok = false;
      if (ok && state.fav && favs.indexOf(d.id) === -1) ok = false;
      if (ok && terms.length) {
        var hay = ((d.search || "") + " " + (card.textContent || "")).toLowerCase();
        ok = terms.every(function (t) { return hay.indexOf(t) > -1; });
      }
      card.classList.toggle("hidden", !ok);
      if (ok) shown++;
    });

    var sorted = cards.slice().sort(function (a, b) {
      var da = a.dataset, db = b.dataset;
      if (state.sort === "old") return (da.sortdate || "").localeCompare(db.sortdate || "");
      if (state.sort === "updated") return (db.updated || "").localeCompare(da.updated || "");
      return (db.sortdate || "").localeCompare(da.sortdate || "");
    });
    sorted.forEach(function (c) { list.appendChild(c); });

    if (countEl) {
      var isEnglish = document.documentElement.lang === "en";
      countEl.textContent = isEnglish
        ? "Showing " + shown + " of " + cards.length + " cases"
        : "顯示 " + shown + " / " + cards.length + " 個事件";
    }
    if (emptyEl) emptyEl.classList.toggle("hidden", shown !== 0);
    writeUrl();
  }

  function reset() {
    state = { q: "", status: "", region: "", country: "", year: "", shape: "", media: "", evidence: "", collection: "", sort: "new", fav: false };
    syncControls();
    apply();
  }

  if (qInput) qInput.addEventListener("input", function () { state.q = qInput.value.trim(); apply(); });
  if (sortSel) sortSel.addEventListener("change", function () { state.sort = sortSel.value; apply(); });
  if (regionSel) regionSel.addEventListener("change", function () { state.region = regionSel.value; apply(); });
  if (countrySel) countrySel.addEventListener("change", function () { state.country = countrySel.value; apply(); });
  if (yearSel) yearSel.addEventListener("change", function () { state.year = yearSel.value; apply(); });
  if (shapeSel) shapeSel.addEventListener("change", function () { state.shape = shapeSel.value; apply(); });
  if (mediaSel) mediaSel.addEventListener("change", function () { state.media = mediaSel.value; apply(); });
  if (evidenceSel) evidenceSel.addEventListener("change", function () { state.evidence = evidenceSel.value; apply(); });
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var v = c.getAttribute("data-status");
      state.status = state.status === v ? "" : v;
      syncControls();
      apply();
    });
  });
  ctabs.forEach(function (t) {
    t.addEventListener("click", function (ev) {
      ev.preventDefault();
      var v = t.getAttribute("data-collection");
      state.collection = state.collection === v ? "" : v;
      syncControls();
      apply();
    });
  });
  if (favBtn) favBtn.addEventListener("click", function () {
    state.fav = !state.fav;
    syncControls();
    apply();
  });
  if (resetBtn) resetBtn.addEventListener("click", reset);
  var emptyReset = emptyEl && emptyEl.querySelector("button");
  if (emptyReset) emptyReset.addEventListener("click", reset);

  /* Accordion: slow open/close animation, one card at a time, scroll to centre */
  function ccAnim(det, open, done) {
    var body = det.querySelector(".cc2-body");
    if (!body) { det.open = open; if (done) done(); return; }
    body.style.overflow = "hidden";
    if (open) {
      det.open = true;
      var h = body.scrollHeight;
      body.style.height = "0px"; body.style.opacity = "0";
      window.requestAnimationFrame(function () {
        body.style.transition = "height .46s cubic-bezier(.22,.7,.3,1), opacity .34s ease";
        body.style.height = h + "px"; body.style.opacity = "1";
      });
      body.addEventListener("transitionend", function onEnd(ev) {
        if (ev.propertyName !== "height") return;
        body.removeEventListener("transitionend", onEnd);
        body.style.height = ""; body.style.overflow = ""; body.style.transition = "";
        if (done) done();
      });
    } else {
      var h2 = body.scrollHeight;
      body.style.height = h2 + "px";
      window.requestAnimationFrame(function () {
        body.style.transition = "height .30s cubic-bezier(.4,0,.6,1), opacity .22s ease";
        body.style.height = "0px"; body.style.opacity = "0";
      });
      body.addEventListener("transitionend", function onEnd(ev) {
        if (ev.propertyName !== "height") return;
        body.removeEventListener("transitionend", onEnd);
        det.open = false;
        body.style.height = ""; body.style.opacity = ""; body.style.overflow = ""; body.style.transition = "";
        if (done) done();
      });
    }
  }
  var ccNav = document.getElementById("cc-nav");
  var ccPrev = document.getElementById("cc-prev");
  var ccNext = document.getElementById("cc-next");

  function visibleCards() {
    return cards.filter(function (c) { return !c.classList.contains("hidden"); });
  }
  function openIndex() {
    for (var i = 0; i < cards.length; i++) if (cards[i].open) return i;
    return -1;
  }
  function updateNav() {
    if (!ccNav) return;
    var vis = visibleCards();
    var cur = openIndex();
    ccNav.hidden = cur === -1;
    if (cur === -1) return;
    var idx = vis.indexOf(cards[cur]);
    if (ccPrev) ccPrev.disabled = idx <= 0;
    if (ccNext) ccNext.disabled = idx === -1 || idx >= vis.length - 1;
  }
  function closeCard(c) {
    c.classList.remove("is-open");
    ccAnim(c, false, updateNav);
  }
  function openCard(c) {
    cards.forEach(function (o) { if (o !== c && o.open) closeCard(o); });
    c.classList.add("is-open");
    ccAnim(c, true, function () {
      updateNav();
      c.scrollIntoView({ behavior: "smooth", block: "center" });
    });
    updateNav();
  }
  function stepCard(dir) {
    var vis = visibleCards();
    var cur = openIndex();
    if (cur === -1) return;
    var idx = vis.indexOf(cards[cur]) + dir;
    if (idx < 0 || idx >= vis.length) return;
    openCard(vis[idx]);
  }
  if (ccPrev) ccPrev.addEventListener("click", function () { stepCard(-1); });
  if (ccNext) ccNext.addEventListener("click", function () { stepCard(1); });

  cards.forEach(function (c) {
    var sum = c.querySelector("summary");
    if (!sum) return;
    sum.addEventListener("click", function (ev) {
      ev.preventDefault();
      if (c.open) { closeCard(c); updateNav(); return; }
      openCard(c);
    });
  });

  readUrl();
  syncControls();
  apply();
})();
