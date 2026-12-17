/* Event map — equirectangular SVG, markers only for events with reliable
   (area-level) coordinates. Everything else is listed as "位置未確認". */
(function () {
  "use strict";
  var svg = document.getElementById("map-svg");
  if (!svg) return;
  var SELF = document.currentScript ? document.currentScript.src : "";
  var ROOT = SELF.indexOf("assets/js/map.js") > -1 ? SELF.slice(0, SELF.indexOf("assets/js/map.js")) : "";
  var g = document.getElementById("map-markers");
  var listEl = document.getElementById("map-list");
  var countEl = document.getElementById("map-count");
  var emptyEl = document.getElementById("map-empty");

  var W = 1000, H = 500;
  function px(lon) { return ((lon + 180) / 360) * W; }
  function py(lat) { return ((90 - lat) / 180) * H; }

  fetch(ROOT + "data/events.json")
    .then(function (r) { if (!r.ok) throw new Error("HTTP " + r.status); return r.json(); })
    .then(function (events) {
      var located = events.filter(function (e) { return e.location && e.location.lat != null && e.location.lon != null; });
      var missing = events.filter(function (e) { return located.indexOf(e) === -1; });
      var placed = [];
      var ns = "http://www.w3.org/2000/svg";

      located.forEach(function (e) {
        var x = px(e.location.lon), y = py(e.location.lat);
        // de-overlap nearby markers with a tiny deterministic spiral
        var tries = 0;
        while (placed.some(function (p) { return Math.hypot(p[0] - x, p[1] - y) < 11; }) && tries < 12) {
          tries++;
          var ang = tries * 1.3, rad = 9 + tries * 2.5;
          x = px(e.location.lon) + Math.cos(ang) * rad;
          y = py(e.location.lat) + Math.sin(ang) * rad;
        }
        placed.push([x, y]);

        var c = document.createElementNS(ns, "circle");
        c.setAttribute("cx", x.toFixed(1));
        c.setAttribute("cy", y.toFixed(1));
        c.setAttribute("r", "5");
        c.setAttribute("class", "map-dot");
        c.setAttribute("tabindex", "0");
        c.setAttribute("role", "link");
        c.setAttribute("aria-label", e.id + " " + e.title);
        c.addEventListener("click", function () { location.href = ROOT + "cases/" + e.slug + ".html"; });
        c.addEventListener("keydown", function (ev) {
          if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); location.href = ROOT + "cases/" + e.slug + ".html"; }
        });
        var t = document.createElementNS(ns, "title");
        t.textContent = e.id + " · " + e.title;
        c.appendChild(t);
        g.appendChild(c);
      });

      if (countEl) countEl.textContent = located.length + " 個事件有可靠區域座標（另有 " + missing.length + " 個位置未確認）。";
      if (emptyEl) emptyEl.classList.toggle("hidden", located.length !== 0);

      located.forEach(function (e) {
        var a = document.createElement("a");
        a.href = ROOT + "cases/" + e.slug + ".html";
        var s1 = document.createElement("span");
        s1.textContent = e.id + " · " + e.title;
        var s2 = document.createElement("span");
        s2.className = "place";
        s2.textContent = e.location.place;
        a.appendChild(s1); a.appendChild(s2);
        listEl.appendChild(a);
      });
    })
    .catch(function () {
      if (listEl) {
        var p = document.createElement("p");
        p.className = "empty";
        p.textContent = "無法載入事件資料（請檢查網絡連線後再試）。";
        listEl.appendChild(p);
      }
    });
})();
