(function () {
  async function loadOfferBanner() {
    const bannerEl = document.getElementById("offer-banner");
    if (!bannerEl) return;

    try {
      const response = await fetch("config/offers.json");
      if (!response.ok) return;

      const offer = await response.json();
      if (!offer || !offer.validFrom || !offer.validTo) return;

      const today = new Date().toISOString().slice(0, 10);
      if (today < offer.validFrom || today > offer.validTo) {
        bannerEl.hidden = true;
        return;
      }

      const inner = document.createElement("div");
      inner.className = "offer-banner-inner";

      const headline = document.createElement("span");
      headline.textContent = `${offer.headline}: `;

      const code = document.createElement("span");
      code.className = "offer-code";
      code.textContent = offer.code;

      const note = document.createElement("span");
      note.textContent = `— ${offer.description}`;

      inner.append(headline, code, note);
      bannerEl.replaceChildren(inner);
      bannerEl.hidden = false;
    } catch (error) {
      bannerEl.hidden = true;
    }
  }

  document.addEventListener("DOMContentLoaded", loadOfferBanner);
})();
