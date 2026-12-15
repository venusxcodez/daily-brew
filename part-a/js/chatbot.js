(function () {
  function createChatWidget() {
    const launcher = document.createElement("button");
    launcher.type = "button";
    launcher.className = "chat-launcher";
    launcher.setAttribute("aria-expanded", "false");
    launcher.setAttribute("aria-label", "Open Brew Buddy chat");
    launcher.title = "Brew Buddy";
    launcher.innerHTML = `
      <svg width="28" height="28" viewBox="0 0 28 28" fill="none" aria-hidden="true">
        <path d="M8 5C8 3.5 9.5 3.5 9.5 2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
        <path d="M13 5C13 3.5 14.5 3.5 14.5 2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
        <path d="M6 9H19V16.5C19 20.09 16.09 23 12.5 23C8.91 23 6 20.09 6 16.5V9Z" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>
        <path d="M19 11H21C22.38 11 23.5 12.12 23.5 13.5C23.5 14.88 22.38 16 21 16H19" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>
        <circle cx="10.2" cy="14" r="1" fill="currentColor"/>
        <circle cx="14.8" cy="14" r="1" fill="currentColor"/>
        <path d="M10.2 17.2C10.9 18.2 11.7 18.6 12.5 18.6C13.3 18.6 14.1 18.2 14.8 17.2" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/>
      </svg>
    `;

    const win = document.createElement("section");
    win.className = "chat-window";
    win.setAttribute("aria-label", "Brew Buddy Support Chat");
    win.hidden = true;

    const header = document.createElement("div");
    header.className = "chat-header";

    const titleWrap = document.createElement("div");
    const title = document.createElement("h2");
    title.className = "chat-title";
    title.textContent = "Brew Buddy";

    const subtitle = document.createElement("p");
    subtitle.className = "chat-subtitle";
    subtitle.textContent = "Daily Brew Support Assistant";
    titleWrap.append(title, subtitle);

    const closeBtn = document.createElement("button");
    closeBtn.type = "button";
    closeBtn.className = "chat-close";
    closeBtn.setAttribute("aria-label", "Close chat");
    closeBtn.textContent = "×";
    header.append(titleWrap, closeBtn);

    const messages = document.createElement("div");
    messages.className = "chat-messages";

    const form = document.createElement("form");
    form.className = "chat-form";

    const input = document.createElement("input");
    input.type = "text";
    input.className = "chat-input";
    input.placeholder = "Ask about brewing, storage, orders…";
    input.setAttribute("aria-label", "Ask Brew Buddy");
    input.required = true;

    const sendBtn = document.createElement("button");
    sendBtn.type = "submit";
    sendBtn.className = "chat-send";
    sendBtn.textContent = "Send";

    form.append(input, sendBtn);
    win.append(header, messages, form);
    document.body.append(launcher, win);

    function appendMessage(text, variant) {
      const msg = document.createElement("div");
      msg.className = `chat-msg ${variant}`;
      msg.textContent = text;
      messages.appendChild(msg);
      messages.scrollTop = messages.scrollHeight;
      return msg;
    }

    appendMessage(
      "Hi! I'm Brew Buddy. Ask me about Daily Brew cold brew, instant coffee, beans, offers, or orders.",
      "chat-msg-bot"
    );

    function toggleChat(forceOpen) {
      const shouldOpen = typeof forceOpen === "boolean" ? forceOpen : win.hidden;
      win.hidden = !shouldOpen;
      launcher.setAttribute("aria-expanded", String(shouldOpen));
      if (shouldOpen) {
        input.focus();
      }
    }

    launcher.addEventListener("click", () => toggleChat());
    closeBtn.addEventListener("click", () => toggleChat(false));

    form.addEventListener("submit", async (event) => {
      event.preventDefault();
      const question = input.value.trim();
      if (!question) return;

      appendMessage(question, "chat-msg-user");
      input.value = "";
      input.disabled = true;
      sendBtn.disabled = true;

      const loadingEl = appendMessage("Brew Buddy is typing…", "chat-msg-status");

      try {
        const response = await fetch("/api/chat", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ question }),
        });

        const data = await response.json();
        loadingEl.remove();

        if (!response.ok || !data.answer) {
          throw new Error(data.error || "Unexpected response from server.");
        }

        appendMessage(data.answer, "chat-msg-bot");
      } catch (error) {
        loadingEl.remove();
        appendMessage(
          "Sorry, I couldn't reach Brew Buddy right now. Please make sure the Daily Brew server is running and try again.",
          "chat-msg-bot"
        );
      } finally {
        input.disabled = false;
        sendBtn.disabled = false;
        input.focus();
      }
    });
  }

  document.addEventListener("DOMContentLoaded", createChatWidget);
})();
