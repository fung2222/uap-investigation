/* UAP Intelligence 2.0 — global shell behaviour (nav, theme, search, SW) */
(function () {
  "use strict";

  var SELF = document.currentScript ? document.currentScript.src : "";
  var SITE_ROOT = SELF.indexOf("assets/js/app.js") > -1 ? SELF.slice(0, SELF.indexOf("assets/js/app.js")) : "";

  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  /* ---------- mobile nav drawer ---------- */
  var menuBtn = $("#menu-btn");
  var nav = $("#site-nav");
  var scrim = $("#nav-scrim");
  if (menuBtn && nav) {
    var setNav = function (open) {
      nav.classList.toggle("is-open", open);
      if (scrim) scrim.classList.toggle("is-open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.setAttribute("aria-label", open ? "關閉選單" : "開啟選單");
      document.documentElement.style.overflow = open ? "hidden" : "";
    };
    menuBtn.addEventListener("click", function () {
      setNav(menuBtn.getAttribute("aria-expanded") !== "true");
    });
    if (scrim) {
      scrim.addEventListener("click", function () { setNav(false); });
    }
    nav.addEventListener("click", function (e) {
      if (e.target.closest("a")) setNav(false);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && nav.classList.contains("is-open")) {
        setNav(false);
        menuBtn.focus();
      }
    });
  }

  /* ---------- theme: dark by default; toggle lives in the menu tools ---------- */
  var themeBtn = $("#theme-toggle");
  var KEY = "uap-theme";
  var stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) { /* private mode */ }
  if (stored === "light" || stored === "dark") {
    document.documentElement.setAttribute("data-theme", stored);
  }
  function currentMode() {
    return document.documentElement.getAttribute("data-theme") === "light" ? "light" : "dark";
  }
  function isEnglish() {
    return (document.documentElement.lang || "").toLowerCase().indexOf("en") === 0;
  }
  function applyThemeLabel() {
    if (!themeBtn) return;
    var mode = currentMode();
    themeBtn.setAttribute("aria-pressed", mode === "light" ? "true" : "false");
    themeBtn.textContent = isEnglish()
      ? (mode === "light" ? "Dark mode" : "Light mode")
      : (mode === "light" ? "深色模式" : "淺色模式");
  }
  if (themeBtn) {
    applyThemeLabel();
    themeBtn.addEventListener("click", function () {
      var next = currentMode() === "light" ? "dark" : "light";
      document.documentElement.setAttribute("data-theme", next);
      try { localStorage.setItem(KEY, next); } catch (e) {}
      applyThemeLabel();
    });
  }

  /* ---------- header search (hero has its own inline form) ---------- */
  $all("form[data-search-form]").forEach(function (form) {
    form.addEventListener("submit", function (e) {
      var input = form.querySelector("input[type=search]");
      var q = input ? input.value.trim() : "";
      e.preventDefault();
      window.location.href = form.getAttribute("data-target") + "?q=" + encodeURIComponent(q);
    });
  });

  /* ---------- console: random case button ---------- */
  var randomBtn = document.getElementById("console-random");
  var randomPool = document.getElementById("console-random-pool");
  if (randomBtn && randomPool) {
    randomBtn.addEventListener("click", function () {
      var links = randomPool.querySelectorAll("a");
      if (!links.length) return;
      var target = links[Math.floor(Math.random() * links.length)];
      window.location.href = target.getAttribute("href");
    });
  }

  /* ---------- documents accordion: expand / collapse all ---------- */
  var accToggle = document.getElementById("doc-acc-toggle");
  if (accToggle) {
    var accs = document.querySelectorAll(".doc-acc");
    accToggle.addEventListener("click", function () {
      var open = accToggle.getAttribute("aria-expanded") === "true";
      Array.prototype.forEach.call(accs, function (d) {
        if (open) d.removeAttribute("open"); else d.setAttribute("open", "");
      });
      accToggle.setAttribute("aria-expanded", open ? "false" : "true");
    });
  }

  /* ---------- footer year ---------- */
  $all("[data-current-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* ---------- service worker ---------- */
  if ("serviceWorker" in navigator && location.protocol === "https:" && SITE_ROOT) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register(SITE_ROOT + "sw.js", { scope: SITE_ROOT }).catch(function () { /* fail silent */ });
    });
  }
})();
