/* Local-only storage abstraction (bookmarks + recent views).
   Designed so the implementation can be swapped for Capacitor Preferences
   without touching page code: everything goes through UAPStore.*            */
(function () {
  "use strict";
  var FAV_KEY = "uap-favourites-v1";
  var RECENT_KEY = "uap-recent-v1";
  var MAX_RECENT = 12;

  function read(key) {
    try {
      var raw = localStorage.getItem(key);
      var val = raw ? JSON.parse(raw) : [];
      return Array.isArray(val) ? val : [];
    } catch (e) { return []; }
  }
  function write(key, val) {
    try { localStorage.setItem(key, JSON.stringify(val)); return true; } catch (e) { return false; }
  }

  window.UAPStore = {
    getFavourites: function () { return read(FAV_KEY); },
    isFavourite: function (id) { return read(FAV_KEY).indexOf(id) > -1; },
    toggleFavourite: function (id) {
      var list = read(FAV_KEY);
      var i = list.indexOf(id);
      if (i > -1) { list.splice(i, 1); } else { list.unshift(id); }
      write(FAV_KEY, list);
      return i === -1;
    },
    getRecent: function () { return read(RECENT_KEY); },
    pushRecent: function (id) {
      var list = read(RECENT_KEY).filter(function (x) { return x !== id; });
      list.unshift(id);
      write(RECENT_KEY, list.slice(0, MAX_RECENT));
    },
    /** Swap this out for Capacitor Preferences later. */
    adapter: "localStorage"
  };
})();
