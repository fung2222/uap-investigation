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
      document.documentElement.classList.toggle("nav-open", open);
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

  /* ---------- research mode: reveals structured research data on case pages ---------- */
  var rBtn = $("#research-toggle");
  var RKEY = "uap-research";
  var rStored = null;
  try { rStored = localStorage.getItem(RKEY); } catch (e) {}
  function setResearch(on) {
    document.documentElement.classList.toggle("research", on);
    if (!rBtn) return;
    rBtn.setAttribute("aria-pressed", on ? "true" : "false");
    rBtn.textContent = isEnglish()
      ? (on ? "Research mode: on" : "Research mode")
      : (on ? "研究者模式：開" : "研究者模式");
  }
  setResearch(rStored === "1");
  if (rBtn) {
    rBtn.addEventListener("click", function () {
      var on = !document.documentElement.classList.contains("research");
      try { localStorage.setItem(RKEY, on ? "1" : "0"); } catch (e) {}
      setResearch(on);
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

  /* ---------- console: random UAP file button ---------- */
  var rcard = document.getElementById("random-card");
  var rcBtn = document.getElementById("console-random");
  if (rcard || rcBtn) {
    var rcNode = document.getElementById("random-cards-data");
    var rcCards = [];
    try { rcCards = JSON.parse((rcNode && rcNode.textContent) || "[]") || []; } catch (e) { rcCards = []; }
    var rcGo = function (ev) {
      if (ev) { ev.preventDefault(); ev.stopPropagation(); }
      if (!rcCards.length) return;
      var c = rcCards[Math.floor(Math.random() * rcCards.length)];
      window.location.href = c.href || "cases/index.html";
    };
    if (rcBtn) rcBtn.addEventListener("click", rcGo);
    if (rcard) rcard.addEventListener("click", rcGo);
  }

  /* ---------- documents accordion: slow motion + highlight + expand all ---------- */
  var accToggle = document.getElementById("doc-acc-toggle");
  var accs = document.querySelectorAll(".doc-acc");
  function accAnim(det, open) {
    var body = det.querySelector(".doc-acc-body");
    if (!body) { det.open = open; return; }
    if (open) {
      det.open = true;
      var h = body.scrollHeight;
      body.style.height = "0px";
      body.style.opacity = "0";
      requestAnimationFrame(function () {
        body.style.transition = "height .5s cubic-bezier(.22,.7,.3,1), opacity .4s ease";
        body.style.height = h + "px";
        body.style.opacity = "1";
      });
      body.addEventListener("transitionend", function onEnd(ev) {
        if (ev.propertyName !== "height") return;
        body.removeEventListener("transitionend", onEnd);
        body.style.height = ""; body.style.transition = ""; body.style.opacity = "";
      });
    } else {
      body.style.height = body.scrollHeight + "px";
      body.style.transition = "height .5s cubic-bezier(.4,0,.2,1), opacity .4s ease";
      requestAnimationFrame(function () {
        body.style.height = "0px";
        body.style.opacity = "0";
      });
      body.addEventListener("transitionend", function onEnd(ev) {
        if (ev.propertyName !== "height") return;
        body.removeEventListener("transitionend", onEnd);
        det.open = false;
        body.style.height = ""; body.style.transition = ""; body.style.opacity = "";
      });
    }
  }
  Array.prototype.forEach.call(accs, function (det) {
    var sum = det.querySelector("summary");
    if (!sum) return;
    sum.addEventListener("click", function (ev) {
      ev.preventDefault();
      accAnim(det, !det.open);
    });
  });
  if (accToggle) {
    accToggle.addEventListener("click", function () {
      var open = accToggle.getAttribute("aria-expanded") === "true";
      Array.prototype.forEach.call(accs, function (d) {
        d.style.removeProperty("height");
        var body = d.querySelector(".doc-acc-body");
        if (body) { body.style.height = ""; body.style.transition = ""; body.style.opacity = ""; }
        if (open) d.removeAttribute("open"); else d.setAttribute("open", "");
      });
      accToggle.setAttribute("aria-expanded", open ? "false" : "true");
    });
  }


  /* ---------- open a document accordion when linked via #doc-id ---------- */
  function openHashDoc() {
    if (!location.hash) return;
    var el = document.getElementById(decodeURIComponent(location.hash.slice(1)));
    if (el && el.classList && el.classList.contains("doc-acc") && !el.open) {
      el.open = true;
      el.scrollIntoView({ block: "center" });
    }
  }
  openHashDoc();
  window.addEventListener("hashchange", openHashDoc);

  /* ---------- footer year ---------- */
  $all("[data-current-year]").forEach(function (el) { el.textContent = String(new Date().getFullYear()); });

  /* ---------- Android app install prompt (TWA) ---------- */
  var PLAY_URL = "https://play.google.com/store/apps/details?id=com.fung2222.uapintel";
  function showInstallBar() {
    if (document.getElementById("install-bar")) return;
    var en = (document.documentElement.lang || "").toLowerCase().indexOf("en") === 0;
    var bar = document.createElement("div");
    bar.id = "install-bar";
    bar.className = "install-bar";
    bar.setAttribute("role", "region");
    bar.setAttribute("aria-label", en ? "Install the Android app" : "安裝 Android App");
    bar.innerHTML =
      '<img class="install-bar-ico" src="' + SITE_ROOT + 'assets/brand/icon-192.png" alt="" width="40" height="40">' +
      '<div class="install-bar-txt"><b>' + (en ? "Install the Android app" : "安裝 Android App") + '</b><span>' +
      (en ? "Offline reading, full screen." : "離線閱讀，全螢幕體驗。") + '</span></div>' +
      '<a class="install-bar-btn" href="' + PLAY_URL + '" target="_blank" rel="noopener">' +
      (en ? "Get it" : "取得 App") + '</a>' +
      '<button class="install-bar-x" type="button" aria-label="' + (en ? "Close" : "關閉") + '">×</button>';
    bar.querySelector(".install-bar-x").addEventListener("click", function () {
      bar.remove();
      try { localStorage.setItem("uap-install-bar", "dismissed"); } catch (e) { /* ignore */ }
    });
    document.body.appendChild(bar);
  }
  (function () {
    if (!/Android/i.test(navigator.userAgent)) return;
    if (window.matchMedia && window.matchMedia("(display-mode: standalone)").matches) return;
    if (window.navigator.standalone === true) return;
    try { if (localStorage.getItem("uap-install-bar") === "dismissed") return; } catch (e) { /* ignore */ }
    var maybeShow = function (installed) {
      if (installed) return;
      setTimeout(showInstallBar, 1000);
    };
    if (navigator.getInstalledRelatedApps) {
      navigator.getInstalledRelatedApps().then(function (apps) {
        maybeShow(apps && apps.length > 0);
      }).catch(function () { maybeShow(false); });
    } else {
      maybeShow(false);
    }
  })();

  /* ---------- image gallery: live text + role filtering ---------- */
  var galleryFilter = $("[data-gallery-filter]");
  if (galleryFilter) {
    var galleryQuery = $("#gallery-filter-q", galleryFilter);
    var galleryRole = $("#gallery-filter-role", galleryFilter);
    var galleryStatus = $("#gallery-filter-status", galleryFilter);
    var galleryEmpty = $("[data-gallery-empty]", galleryFilter);
    var galleryCards = $all(".gallery-grid .gcard");
    var gallerySections = $all("[data-gallery-section]");
    var updateGallery = function () {
      var query = galleryQuery ? galleryQuery.value.trim().toLocaleLowerCase() : "";
      var role = galleryRole ? galleryRole.value : "";
      var visible = 0;
      galleryCards.forEach(function (card) {
        var haystack = (card.getAttribute("data-gallery-search") || card.textContent || "").toLocaleLowerCase();
        var cardRole = card.getAttribute("data-gallery-role") || "";
        var show = (!query || haystack.indexOf(query) !== -1) && (!role || cardRole === role);
        card.hidden = !show;
        if (show) visible += 1;
      });
      gallerySections.forEach(function (section) {
        var sectionCards = $all(".gcard", section);
        section.hidden = sectionCards.length > 0 && !sectionCards.some(function (card) { return !card.hidden; });
      });
      if (galleryStatus) galleryStatus.textContent = isEnglish() ? ("Showing " + visible + " of " + galleryCards.length + " images") : ("顯示 " + visible + " / " + galleryCards.length + " 張圖片");
      if (galleryEmpty) galleryEmpty.hidden = visible !== 0;
    };
    if (galleryQuery) galleryQuery.addEventListener("input", updateGallery);
    if (galleryRole) galleryRole.addEventListener("change", updateGallery);
    updateGallery();
  }

  /* ---------- image gallery: accessible native lightbox ---------- */
  var galleryGrids = $all(".gallery-grid");
  var lightboxSupported = typeof document.createElement("dialog").showModal === "function";
  if (galleryGrids.length && lightboxSupported) {
    var galleryLightbox = document.createElement("dialog");
    galleryLightbox.className = "gallery-lightbox";
    galleryLightbox.setAttribute("aria-labelledby", "gallery-lightbox-title");

    var lightboxBar = document.createElement("div");
    lightboxBar.className = "gallery-lightbox__bar";
    var lightboxTitle = document.createElement("h2");
    lightboxTitle.className = "gallery-lightbox__title";
    lightboxTitle.id = "gallery-lightbox-title";
    var lightboxClose = document.createElement("button");
    lightboxClose.type = "button";
    lightboxClose.className = "gallery-lightbox__close";
    lightboxClose.setAttribute("aria-label", isEnglish() ? "Close enlarged image" : "關閉放大圖片");
    lightboxClose.textContent = "×";
    lightboxBar.appendChild(lightboxTitle);
    lightboxBar.appendChild(lightboxClose);

    var lightboxFigure = document.createElement("figure");
    lightboxFigure.className = "gallery-lightbox__figure";
    var lightboxImage = document.createElement("img");
    lightboxImage.className = "gallery-lightbox__image";
    lightboxImage.alt = "";
    var lightboxHint = document.createElement("p");
    lightboxHint.className = "gallery-lightbox__hint";
    lightboxHint.textContent = isEnglish() ? "Press Esc or click outside the image to close." : "按 Esc 或點擊背景關閉圖片。";
    lightboxFigure.appendChild(lightboxImage);
    lightboxFigure.appendChild(lightboxHint);
    galleryLightbox.appendChild(lightboxBar);
    galleryLightbox.appendChild(lightboxFigure);
    document.body.appendChild(galleryLightbox);

    var lastLightboxTrigger = null;
    galleryGrids.forEach(function (galleryGrid) {
      galleryGrid.addEventListener("click", function (event) {
      var trigger = event.target.closest(".gallery-lightbox-trigger");
      if (!trigger || !galleryGrid.contains(trigger)) return;
      var sourceImage = $("img", trigger);
      if (!sourceImage) return;
      event.preventDefault();
      lastLightboxTrigger = trigger;
      lightboxTitle.textContent = trigger.getAttribute("data-lightbox-title") || $("h3", trigger.closest(".gcard"))?.textContent || sourceImage.alt || "Image";
      lightboxImage.src = trigger.getAttribute("href") || sourceImage.currentSrc || sourceImage.src;
      lightboxImage.alt = sourceImage.alt || lightboxTitle.textContent;
      galleryLightbox.showModal();
      lightboxClose.focus();
      });
    });

    lightboxClose.addEventListener("click", function () { galleryLightbox.close(); });
    galleryLightbox.addEventListener("click", function (event) {
      if (event.target === galleryLightbox) galleryLightbox.close();
    });
    galleryLightbox.addEventListener("close", function () {
      lightboxImage.removeAttribute("src");
      if (lastLightboxTrigger && lastLightboxTrigger.isConnected) lastLightboxTrigger.focus();
      lastLightboxTrigger = null;
    });
  }

  /* ---------- service worker ---------- */
  if ("serviceWorker" in navigator && location.protocol === "https:" && SITE_ROOT) {
    window.addEventListener("load", function () {
      navigator.serviceWorker.register(SITE_ROOT + "sw.js", { scope: SITE_ROOT }).catch(function () { /* fail silent */ });
    });
  }
})();

/* ---------- swipe between primary pages (2027-01-01) ---------- */
(function () {
  var order = ["index.html", "cases/index.html", "media.html", "documents/index.html", "map.html"];
  var p = location.pathname;
  var root = p.replace(/[^/]*$/, "");
  var idx = -1;
  if (/\/cases\//.test(p)) { idx = 1; root = p.replace(/cases\/.*$/, ""); }
  else if (/\/gallery\//.test(p)) { idx = 2; root = p.replace(/gallery\/.*$/, ""); }
  else if (/\/documents\//.test(p)) { idx = 3; root = p.replace(/documents\/.*$/, ""); }
  else if (/\/reports\//.test(p)) { idx = 3; root = p.replace(/reports\/.*$/, ""); }
  else if (/media\.html$/.test(p)) { idx = 2; }
  else if (/map\.html$/.test(p)) { idx = 4; }
  else if (/index\.html$/.test(p) || /\/$/.test(p)) { idx = 0; }
  if (idx === -1) return;

  var main = document.getElementById("main");
  var startX = 0, startY = 0, startT = 0, active = false, dx = 0;

  function reset() {
    if (!main) return;
    main.style.transition = "transform .22s ease";
    main.style.transform = "";
    window.setTimeout(function () { if (main) main.style.transition = ""; }, 240);
  }
  function onStart(e) {
    if (e.touches.length !== 1) { active = false; return; }
    var t = e.touches[0];
    if (e.target && e.target.closest && e.target.closest("input,textarea,select,label,[data-noswipe]")) { active = false; return; }
    startX = t.clientX; startY = t.clientY; startT = Date.now(); active = true; dx = 0;
    if (main) main.style.transition = "";
  }
  function onMove(e) {
    if (!active) return;
    var t = e.touches[0];
    dx = t.clientX - startX;
    var dy = t.clientY - startY;
    if (Math.abs(dy) > Math.abs(dx) && Math.abs(dy) > 14) { active = false; reset(); return; }
    if (Math.abs(dx) > 8 && main) main.style.transform = "translateX(" + (dx * 0.32) + "px)";
  }
  function onEnd() {
    if (!active) return;
    active = false;
    var dt = Date.now() - startT;
    var dir = dx < 0 ? 1 : -1;
    var ni = idx + dir;
    if (Math.abs(dx) > 70 && dt < 900 && ni >= 0 && ni < order.length) {
      if (main) {
        main.style.transition = "transform .18s ease";
        main.style.transform = "translateX(" + ((dx < 0 ? -1 : 1) * 90) + "px)";
      }
      window.setTimeout(function () { location.href = root + order[ni]; }, 170);
      return;
    }
    reset();
  }
  document.addEventListener("touchstart", onStart, { passive: true });
  document.addEventListener("touchmove", onMove, { passive: true });
  document.addEventListener("touchend", onEnd, { passive: true });
  document.addEventListener("touchcancel", function () { active = false; reset(); }, { passive: true });
})();
