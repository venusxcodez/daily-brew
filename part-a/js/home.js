(function () {
  function createProductCard(product) {
    const card = document.createElement("article");
    card.className = "product-card";

    const media = document.createElement("div");
    media.className = "product-card-media";

    const img = document.createElement("img");
    img.src = product.image;
    img.alt = product.alt || product.name;
    img.loading = "lazy";
    media.appendChild(img);

    const body = document.createElement("div");
    body.className = "product-card-body";

    const meta = document.createElement("p");
    meta.className = "product-card-meta";
    meta.textContent = product.packSize;

    const title = document.createElement("h3");
    title.className = "product-card-title";
    title.textContent = product.name;

    const tagline = document.createElement("p");
    tagline.className = "product-card-tagline";
    tagline.textContent = product.tagline;

    const footer = document.createElement("div");
    footer.className = "product-card-footer";

    const price = document.createElement("span");
    price.className = "product-card-price";
    price.textContent = `${product.currency}${product.price}`;

    const link = document.createElement("a");
    link.className = "btn btn-outline";
    link.href = `product.html?id=${encodeURIComponent(product.id)}`;
    link.textContent = "View Details";

    footer.append(price, link);
    body.append(meta, title, tagline, footer);
    card.append(media, body);
    return card;
  }

  async function loadCatalog() {
    const grid = document.getElementById("product-grid");
    if (!grid) return;

    try {
      const response = await fetch("products/catalog.json");
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const products = await response.json();
      const fragment = document.createDocumentFragment();
      products.forEach((product) => fragment.appendChild(createProductCard(product)));
      grid.replaceChildren(fragment);
    } catch (error) {
      grid.textContent = "Unable to load products right now. Please refresh the page.";
    }
  }

  document.addEventListener("DOMContentLoaded", loadCatalog);
})();
