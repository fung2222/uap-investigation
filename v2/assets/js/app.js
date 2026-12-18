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

  /* ---------- share buttons: upgrade static hrefs to the live page URL and
     title, so EN mirrors share their own page; copy link uses the live URL ---------- */
  function fallbackCopy(text) {
    var ta = document.createElement("textarea");
    ta.value = text;
    ta.setAttribute("readonly", "");
    ta.style.position = "fixed"; ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    try { document.execCommand("copy"); } catch (e) { /* clipboard unavailable */ }
    document.body.removeChild(ta);
  }
  $all("[data-share]").forEach(function (box) {
    var url = window.location.href.split("#")[0];
    var title = document.title;
    var setHref = function (sel, href) {
      var a = box.querySelector(sel);
      if (a) a.setAttribute("href", href);
    };
    setHref("[data-share-x]", "https://twitter.com/intent/tweet?text=" + encodeURIComponent(title) + "&url=" + encodeURIComponent(url));
    setHref("[data-share-fb]", "https://www.facebook.com/sharer/sharer.php?u=" + encodeURIComponent(url));
    setHref("[data-share-wa]", "https://wa.me/?text=" + encodeURIComponent(title + " " + url));
    var copyBtn = box.querySelector("[data-share-copy]");
    if (copyBtn) {
      var label = copyBtn.textContent;
      var doneLabel = isEnglish() ? "Copied" : "已複製";
      copyBtn.addEventListener("click", function () {
        var done = function () {
          copyBtn.textContent = doneLabel;
          setTimeout(function () { copyBtn.textContent = label; }, 2000);
        };
        if (navigator.clipboard && navigator.clipboard.writeText) {
          navigator.clipboard.writeText(url).then(done, function () { fallbackCopy(url); done(); });
        } else {
          fallbackCopy(url);
          done();
        }
      });
    }
  });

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
