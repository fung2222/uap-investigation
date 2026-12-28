/* Support this site — one-time Google Play purchase via the Digital Goods API.
   Works only inside the Android TWA (Chrome Custom Tab shell); browsers see a note. */
(function () {
  "use strict";
  var SKU = "uap_support";
  var BILLING = "https://play.google.com/billing";
  var EN = (document.documentElement.lang || "").toLowerCase().indexOf("en") === 0;
  var T = EN ? {
    label: "Support this site",
    ready: "Google Play is ready. One-time support, no subscription.",
    thanks: "Thank you for your support.",
    owned: "You have already supported this site. Thank you.",
    failed: "Payment was not completed and nothing was charged. Please try again later.",
    unavailable: "Open this page inside the UAP Android app to pay with Google Play. The browser version cannot take payment.",
    button: function (p) { return "Support " + p; }
  } : {
    label: "支持本站",
    ready: "可以用 Google Play 一次性支持，不自動續期。",
    thanks: "多謝支持。",
    owned: "你已支持過本站，多謝。",
    failed: "付款未完成，沒有扣款；請稍後再試。",
    unavailable: "請在 UAP 機密資料庫 Android app 內開啟此頁，才可以用 Google Play 支持。瀏覽器版不支援付款。",
    button: function (p) { return "支持 " + p; }
  };

  var btn = document.getElementById("support-buy");
  var status = document.getElementById("support-status");
  if (!btn || !status) return;

  function say(msg) { status.textContent = msg; }

  function fmt(det) {
    if (det && det.price) {
      var n = Number(det.price.value);
      if (isFinite(n)) {
        try {
          return new Intl.NumberFormat(EN ? "en-HK" : "zh-HK", { style: "currency", currency: det.price.currency }).format(n);
        } catch (e) {}
      }
      if (det.price.currency === "HKD") return "HK$" + det.price.value;
      return det.price.value + " " + det.price.currency;
    }
    return "HK$18";
  }

  if (!("getDigitalGoodsService" in window)) {
    btn.hidden = true;
    say(T.unavailable);
    return;
  }

  var service = null;
  var details = null;

  function pay() {
    if (!service) return;
    btn.disabled = true;
    var price = (details && details.price) || { currency: "HKD", value: "18" };
    var request = new PaymentRequest(
      [{ supportedMethods: BILLING, data: { sku: SKU } }],
      { total: { label: T.label, amount: { currency: price.currency, value: String(price.value) } } }
    );
    request.show().then(function (response) {
      return response.complete("success").then(function () {
        btn.hidden = true;
        say(T.thanks);
      });
    }).catch(function () {
      btn.disabled = false;
      say(T.failed);
    });
  }

  function init() {
    return getDigitalGoodsService(BILLING).then(function (svc) {
      service = svc;
      return service.getDetails([SKU]);
    }).then(function (got) {
      details = got && got.length ? got[0] : null;
      btn.textContent = T.button(fmt(details));
      btn.hidden = false;
      return service.listPurchases();
    }).then(function (owned) {
      var has = (owned || []).some(function (p) { return p.itemId === SKU || p.sku === SKU; });
      if (has) {
        btn.hidden = true;
        say(T.owned);
        return;
      }
      say(T.ready);
      btn.addEventListener("click", pay);
    }).catch(function () {
      btn.hidden = true;
      say(T.unavailable);
    });
  }

  init();
})();
