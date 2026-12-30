(() => {
  "use strict";
  const input = document.getElementById("report-search");
  const year = document.getElementById("report-year");
  const cards = Array.from(document.querySelectorAll(".doc-acc"));
  const count = document.getElementById("report-count");
  if (!input || !year || !count) return;
  const years = [...new Set(cards.map(card => {
    const text = card.querySelector(".doc-meta-details")?.textContent || "";
    return (text.match(/\\b(?:19|20)\\d{2}\\b/) || [""])[0];
  }).filter(Boolean))].sort().reverse();
  years.forEach(value => {
    const option = document.createElement("option");
    option.value = value;
    option.textContent = value;
    year.appendChild(option);
  });
  function update() {
    const q = input.value.trim().toLocaleLowerCase();
    const y = year.value;
    let visible = 0;
    cards.forEach(card => {
      const text = card.textContent.toLocaleLowerCase();
      const date = card.querySelector(".doc-meta-details")?.textContent || "";
      const match = (!q || text.includes(q)) && (!y || date.includes(y));
      card.hidden = !match;
      if (match) visible++;
    });
    count.textContent = visible + " / " + cards.length;
  }
  input.addEventListener("input", update);
  year.addEventListener("change", update);
  update();
})();