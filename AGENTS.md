# Project Instructions — Daily Brew

## 1. Project Overview

Daily Brew is a fictional Direct-to-Consumer (D2C) specialty coffee brand built as a technical internship selection assignment. It consists of two integrated parts:

- **Part A (Storefront & Product Experience):** A mobile-first, JSON-driven storefront and reusable product detail template with a date-controlled promotional offer banner (`BREW15`) and an embedded Brew Buddy chat widget.
- **Part B (Brew Buddy AI Support Assistant):** A Python-based customer support assistant featuring a JSON knowledge base, keyword retrieval, LLM bypass for out-of-scope queries, in-memory response caching, token/latency tracking, and baseline-vs-improved evaluation.

---

## 2. Project Structure

```text
daily-brew/
├── .env                    # Local API keys (git-ignored)
├── .env.example            # Placeholder environment variable names
├── .gitignore              # Excludes .env, caches, and OS/IDE files
├── AGENTS.md               # Project rules and conventions for contributors/agents
├── ARCHITECTURE.md         # System architecture notes
├── README.md               # High-level project summary
├── part-a/
│   ├── index.html          # Storefront home page
│   ├── product.html        # Reusable product detail template (?id=<slug>)
│   ├── server.py           # Built-in Python HTTP server + POST /api/chat endpoint
│   ├── css/styles.css      # Mobile-first editorial stylesheet
│   ├── js/
│   │   ├── offer-banner.js # Loads offers.json and enforces validity dates
│   │   ├── home.js         # Renders product cards from catalog.json
│   │   ├── product-detail.js # Loads individual product JSON, FAQs, and reviews
│   │   └── chatbot.js      # Floating Brew Buddy widget calling /api/chat
│   ├── config/offers.json  # Promotional offer configuration (BREW15)
│   ├── products/           # catalog.json + per-product JSON files
│   └── assets/images/      # Consistent product photography (.jpg)
└── part-b/
    ├── kb/                 # 17 JSON knowledge-base entries (kb-001.json–kb-017.json)
    ├── eval/
    │   ├── questions.txt   # 15 evaluation questions
    │   └── expected.md     # Expected answer criteria for manual evaluation
    ├── results/            # Saved evaluation outputs (results_baseline.json, results_improved.json)
    └── src/
        ├── kb_loader.py    # Loads and validates all KB JSON files
        ├── retriever.py    # Keyword normalization, specificity scoring, top-3 retrieval
        ├── baseline.py     # Naive full-KB baseline (supports --test and --provider)
        ├── improved.py     # Retrieval + LLM bypass + in-memory caching
        └── providers/
            ├── gemini_provider.py      # Google Gen AI SDK integration
            └── openrouter_provider.py  # OpenRouter OpenAI-compatible integration
```

---

## 3. Tech Stack

- **Part A Frontend:** HTML5, CSS3 (`DM Serif Display` & `DM Sans`), Vanilla JavaScript, JSON.
- **Part A Backend / API Bridge:** Python built-in `http.server` (`ThreadingHTTPServer`) delegating `/api/chat` to `part-b/src/improved.py`.
- **Part B Backend & Evaluation:** Python 3, `python-dotenv`, `google-genai`, `openai` (for OpenRouter's OpenAI-compatible API).
- **AI Models:**
  - Google Gemini: `gemini-2.5-flash` (free tier)
  - OpenRouter: `google/gemma-4-26b-a4b-it:free` (`:free`-enforced)

---

## 4. Setup Instructions

### Dependencies
Install the required Python packages:

```powershell
pip install python-dotenv google-genai openai
```

### Environment Variables
Copy or edit the root `.env` file and add your keys manually:

```env
GEMINI_API_KEY=
OPENROUTER_API_KEY=
GROQ_API_KEY=
```

### Running Commands (from `d:\daily-brew`)

- **Start the Part A storefront & Brew Buddy API server:**
  ```powershell
  python part-a/server.py
  ```
  Then open `http://127.0.0.1:8000/` in a browser.

- **Test Part B KB loader and retriever locally (no API calls):**
  ```powershell
  python part-b/src/kb_loader.py
  python part-b/src/retriever.py
  ```

- **Run a single-question Part B baseline test:**
  ```powershell
  python part-b/src/baseline.py --test
  python part-b/src/baseline.py --provider openrouter --test
  ```

- **Run full 15-question Part B evaluations:**
  ```powershell
  python part-b/src/baseline.py
  python part-b/src/improved.py
  ```

---

## 5. Coding Conventions

- Keep product details, FAQs, reviews, and promotional offers in JSON files (`part-a/products/`, `part-a/config/`), separate from HTML, CSS, and JavaScript.
- Keep LLM provider integrations inside `part-b/src/providers/` separate from chatbot business logic (`baseline.py`, `improved.py`).
- Reuse existing modules (`kb_loader.py`, `retriever.py`, `improved.py`) instead of duplicating code.
- Write readable, modular functions with clear names, concise docstrings, and explicit error handling.
- Use `pathlib.Path` relative to `__file__` so scripts run reliably from any working directory.
- Record actual API token counts (`prompt_token_count` / `prompt_tokens`, `candidates_token_count` / `completion_tokens`) and latency without inventing or estimating metrics.

---

## 6. Important Restrictions

- **Never expose API keys:** Keep secrets in `.env` (git-ignored), never print or log keys, and never place API keys in frontend JavaScript.
- **Do not hardcode product or offer content:** Product specs, pricing, FAQs, and promotional dates belong in JSON.
- **Do not unnecessarily change existing working functionality:** Preserve `part-b/kb/`, `part-b/eval/`, `part-b/src/baseline.py`, and saved evaluation results unless explicitly asked.
- **Do not introduce paid APIs or models without approval:** Use only the explicitly configured free-tier models (`gemini-2.5-flash` and `:free`-validated OpenRouter models), with no paid fallbacks or automatic model routing.
- **Never give medical advice:** Brew Buddy must follow `kb-003` and advise customers to consult a doctor for medical, pregnancy, or heart-condition questions.
