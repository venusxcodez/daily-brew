(function () {
  function populateList(listEl, items) {
    const fragment = document.createDocumentFragment();
    items.forEach((item) => {
      const li = document.createElement("li");
      li.textContent = item;
      fragment.appendChild(li);
    });
    listEl.replaceChildren(fragment);
  }

  function renderGallery(galleryEl, images, productName) {
    const fragment = document.createDocumentFragment();
    images.forEach((imgData) => {
      const frame = document.createElement("div");
      frame.className = "product-gallery-frame";

      const img = document.createElement("img");
      img.src = imgData.src;
      img.alt = imgData.alt || productName;
      frame.appendChild(img);
      fragment.appendChild(frame);
    });
    galleryEl.replaceChildren(fragment);
  }

  function renderFaqs(faqEl, faqs) {
    const fragment = document.createDocumentFragment();
    faqs.forEach((faq, index) => {
      const item = document.createElement("div");
      item.className = "faq-item";

      const button = document.createElement("button");
      button.type = "button";
      button.className = "faq-question";
      button.setAttribute("aria-expanded", index === 0 ? "true" : "false");

      const qSpan = document.createElement("span");
      qSpan.textContent = faq.question;

      const iconSpan = document.createElement("span");
      iconSpan.textContent = index === 0 ? "−" : "+";

      button.append(qSpan, iconSpan);

      const answer = document.createElement("div");
      answer.className = "faq-answer";
      answer.textContent = faq.answer;
      answer.hidden = index !== 0;

      button.addEventListener("click", () => {
        const isOpen = button.getAttribute("aria-expanded") === "true";
        button.setAttribute("aria-expanded", String(!isOpen));
        iconSpan.textContent = isOpen ? "+" : "−";
        answer.hidden = isOpen;
      });

      item.append(button, answer);
      fragment.appendChild(item);
    });
    faqEl.replaceChildren(fragment);
  }

  function renderReviews(reviewsEl, reviews) {
    const fragment = document.createDocumentFragment();
    reviews.forEach((review) => {
      const card = document.createElement("article");
      card.className = "review-card";

      const header = document.createElement("div");
      header.className = "review-header";

      const author = document.createElement("span");
      author.className = "review-author";
      author.textContent = review.author;

      const rating = document.createElement("span");
      rating.className = "review-rating";
      rating.textContent = `${"★".repeat(review.rating)}${"☆".repeat(5 - review.rating)}`;
      rating.setAttribute("aria-label", `${review.rating} out of 5 stars`);

      header.append(author, rating);

      const comment = document.createElement("p");
      comment.className = "review-comment";
      comment.textContent = review.comment;

      const date = document.createElement("p");
      date.className = "review-date";
      date.textContent = review.date;

      card.append(header, comment, date);
      fragment.appendChild(card);
    });
    reviewsEl.replaceChildren(fragment);
  }

  async function loadProductDetail() {
    const params = new URLSearchParams(window.location.search);
    const productId = (params.get("id") || "classic-cold-brew").replace(/[^a-z0-9-]/gi, "");

    const detailEl = document.getElementById("product-detail");
    const errorEl = document.getElementById("product-error");
    const breadcrumbEl = document.getElementById("breadcrumb-name");

    try {
      const response = await fetch(`products/${encodeURIComponent(productId)}.json`);
      if (!response.ok) {
        throw new Error("Product not found.");
      }
      const product = await response.json();

      document.title = `${product.name} — Daily Brew`;
      breadcrumbEl.textContent = product.name;
      document.getElementById("product-pack").textContent = product.packSize;
      document.getElementById("product-name").textContent = product.name;
      document.getElementById("product-price").textContent = `${product.currency}${product.price}`;

      const mrpEl = document.getElementById("product-mrp");
      if (product.mrp) {
        mrpEl.textContent = `MRP ${product.currency}${product.mrp}`;
        mrpEl.hidden = false;
      } else {
        mrpEl.hidden = true;
      }

      document.getElementById("product-description").textContent = product.description;

      renderGallery(document.getElementById("product-gallery"), product.images, product.name);
      populateList(document.getElementById("product-benefits"), product.benefits);
      populateList(document.getElementById("product-ingredients"), product.ingredients);
      populateList(document.getElementById("product-serving"), product.servingInstructions);
      renderFaqs(document.getElementById("product-faqs"), product.faqs);
      renderReviews(document.getElementById("product-reviews"), product.reviews);

      detailEl.hidden = false;
    } catch (error) {
      breadcrumbEl.textContent = "Not Found";
      errorEl.textContent = "We could not find that product. Return to the Daily Brew home page to browse our collection.";
      errorEl.hidden = false;
    }
  }

  document.addEventListener("DOMContentLoaded", loadProductDetail);
})();
