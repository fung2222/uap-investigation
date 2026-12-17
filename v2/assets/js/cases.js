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
  var resetBtn = document.getElementById("case-reset");
  var favBtn = document.getElementById("case-fav");
  var countEl = document.getElementById("case-count");
  var emptyEl = document.getElementById("case-empty");
  var chips = Array.prototype.slice.call(document.querySelectorAll("#status-chips .chip"));

  var state = { q: "", status: "", region: "", evidence: "", sort: "new", fav: false };

  function readUrl() {
    var p = new URLSearchParams(location.search);
    state.q = p.get("q") || "";
    state.status = p.get("status") || "";
    state.region = p.get("region") || "";
    state.evidence = p.get("evidence") || "";
    state.sort = p.get("sort") || "new";
    state.fav = p.get("fav") === "1";
  }
  function writeUrl() {
    if (!window.history || !history.replaceState) return;
    var p = new URLSearchParams();
    if (state.q) p.set("q", state.q);
    if (state.status) p.set("status", state.status);
    if (state.region) p.set("region", state.region);
    if (state.evidence) p.set("evidence", state.evidence);
    if (state.sort && state.sort !== "new") p.set("sort", state.sort);
    if (state.fav) p.set("fav", "1");
    var qs = p.toString();
    history.replaceState(null, "", location.pathname + (qs ? "?" + qs : ""));
  }
  function syncControls() {
    if (qInput) qInput.value = state.q;
    if (sortSel) sortSel.value = state.sort;
    if (regionSel) regionSel.value = state.region;
    if (evidenceSel) evidenceSel.value = state.evidence;
    chips.forEach(function (c) {
      c.setAttribute("aria-pressed", c.getAttribute("data-status") === state.status ? "true" : "false");
    });
    if (favBtn) favBtn.setAttribute("aria-pressed", state.fav ? "true" : "false");
  }

  function apply() {
    var favs = window.UAPStore ? window.UAPStore.getFavourites() : [];
    var terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;

    cards.forEach(function (card) {
      var d = card.dataset;
      var ok = true;
      if (state.status && d.status !== state.status) ok = false;
      if (ok && state.region && d.region !== state.region) ok = false;
      if (ok && state.evidence && (d.evidence || "").split(" ").indexOf(state.evidence) === -1) ok = false;
      if (ok && state.fav && favs.indexOf(d.id) === -1) ok = false;
      if (ok && terms.length) {
        var hay = d.search || "";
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

    if (countEl) countEl.textContent = "顯示 " + shown + " / " + cards.length + " 個事件";
    if (emptyEl) emptyEl.classList.toggle("hidden", shown !== 0);
    writeUrl();
  }

  function reset() {
    state = { q: "", status: "", region: "", evidence: "", sort: "new", fav: false };
    syncControls();
    apply();
  }

  if (qInput) qInput.addEventListener("input", function () { state.q = qInput.value.trim(); apply(); });
  if (sortSel) sortSel.addEventListener("change", function () { state.sort = sortSel.value; apply(); });
  if (regionSel) regionSel.addEventListener("change", function () { state.region = regionSel.value; apply(); });
  if (evidenceSel) evidenceSel.addEventListener("change", function () { state.evidence = evidenceSel.value; apply(); });
  chips.forEach(function (c) {
    c.addEventListener("click", function () {
      var v = c.getAttribute("data-status");
      state.status = state.status === v ? "" : v;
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

  readUrl();
  syncControls();
  apply();
})();
