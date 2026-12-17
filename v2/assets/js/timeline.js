/* Timeline — filter by text and item type. Items are static HTML. */
(function () {
  "use strict";
  var root = document.getElementById("timeline");
  if (!root) return;

  var groups = Array.prototype.slice.call(root.querySelectorAll(".tl-year"));
  var items = Array.prototype.slice.call(root.querySelectorAll(".tl-item"));
  var qInput = document.getElementById("tl-q");
  var typeChips = Array.prototype.slice.call(document.querySelectorAll("#tl-type .chip"));
  var countEl = document.getElementById("tl-count");
  var emptyEl = document.getElementById("tl-empty");
  var state = { q: "", type: "" };

  function apply() {
    var terms = state.q.toLowerCase().split(/\s+/).filter(Boolean);
    var shown = 0;
    items.forEach(function (it) {
      var ok = true;
      if (state.type && it.dataset.type !== state.type) ok = false;
      if (ok && terms.length) {
        var hay = it.dataset.search || "";
        ok = terms.every(function (t) { return hay.indexOf(t) > -1; });
      }
      it.classList.toggle("hidden", !ok);
      if (ok) shown++;
    });
    groups.forEach(function (g) {
      var any = g.querySelectorAll(".tl-item:not(.hidden)").length > 0;
      g.classList.toggle("hidden", !any);
    });
    if (countEl) countEl.textContent = "顯示 " + shown + " 項";
    if (emptyEl) emptyEl.classList.toggle("hidden", shown !== 0);
  }

  if (qInput) qInput.addEventListener("input", function () { state.q = qInput.value.trim(); apply(); });
  typeChips.forEach(function (c) {
    c.addEventListener("click", function () {
      var v = c.getAttribute("data-type");
      state.type = state.type === v ? "" : v;
      typeChips.forEach(function (x) {
        x.setAttribute("aria-pressed", x.getAttribute("data-type") === state.type ? "true" : "false");
      });
      apply();
    });
  });
  apply();
})();
