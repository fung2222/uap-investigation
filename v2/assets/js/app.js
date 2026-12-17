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
  if (menuBtn && nav) {
    var setNav = function (open) {
      nav.classList.toggle("is-open", open);
      menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
      menuBtn.setAttribute("aria-label", open ? "關閉選單" : "開啟選單");
      document.documentElement.style.overflow = open ? "hidden" : "";
    };
    menuBtn.addEventListener("click", function () {
      setNav(menuBtn.getAttribute("aria-expanded") !== "true");
    });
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

  /* ---------- theme ---------- */
  var themeBtn = $("#theme-btn");
  var KEY = "uap-theme";
  var stored = null;
  try { stored = localStorage.getItem(KEY); } catch (e) { /* private mode */ }
  if (stored === "light" || stored === "dark") {
    document.documentElement.setAttribute("data-theme", stored);
  }
  function applyThemeLabel() {
    if (!themeBtn) return;
    var mode = document.documentElement.getAttribute("data-theme");
    if (!mode) {
      mode = window.matchMedia && window.matchMedia("(prefers-color-scheme: light)").matches ? "light" : "dark";
    }
    themeBtn.setAttribute("aria-label", mode === "light" ? "切換到深色主題" : "切換到淺色主題");
    themeBtn.setAttribute("title", mode === "light" ? "深色主題" : "淺色主題");
    themeBtn.setAttribute("data-mode", mode);
    var sun = $(".i-sun", themeBtn), moon = $(".i-moon", themeBtn);
    if (sun && moon) {
      sun.classList.toggle("hidden", mode === "light");
      moon.classList.toggle("hidden", mode !== "light");
    }
  }
  if (themeBtn) {
    applyThemeLabel();
    themeBtn.addEventListener("click", function () {
      var mode = themeBtn.getAttribute("data-mode");
      var next = mode === "light" ? "dark" : "light";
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

  /* ---------- footer year ---------- */
  $all("[data-current-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* ---------- service worker ---------- */
  if ("serviceWorker" in navigator && location.protocol === "https:" && SITE_ROOT) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register(SITE_ROOT + "sw.js", { scope: SITE_ROOT }).catch(function () { /* fail silent */ });
    });
  }
})();
