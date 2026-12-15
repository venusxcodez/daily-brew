# Daily Brew

An end-to-end Direct-to-Consumer (D2C) specialty coffee prototype combining a JSON-driven storefront (**Part A**) with **Brew Buddy**, an optimized AI customer support assistant (**Part B**).

---

## Project Structure

- **`part-a/`** — Mobile-first storefront (`index.html`), reusable product detail template (`product.html?id=<slug>`), JSON product & offer configs (`products/`, `config/offers.json`), consistent product photography (`assets/images/`), floating Brew Buddy chat widget (`js/chatbot.js`), and a built-in Python server (`server.py`) exposing `POST /api/chat`.
- **`part-b/`** — 17-entry JSON knowledge base (`kb/`), 15-question evaluation suite (`eval/questions.txt`, `eval/expected.md`), keyword retriever (`src/retriever.py`), naive baseline (`src/baseline.py`), optimized assistant with retrieval + LLM bypass + in-memory caching (`src/improved.py`), and provider integrations (`src/providers/gemini_provider.py`, `src/providers/openrouter_provider.py`).
- **`ai-logs/`** — Session-by-session development logs.

---

## Run in Under 5 Minutes

### 1. Install Dependencies
```powershell
pip install python-dotenv google-genai openai
```

### 2. Configure API Keys
Create or edit `.env` in the project root (never commit `.env` to Git):
```env
GEMINI_API_KEY=your_gemini_api_key
OPENROUTER_API_KEY=your_openrouter_api_key
```

### 3. Start the Storefront & Brew Buddy API
```powershell
python part-a/server.py
```
Open `http://127.0.0.1:8000/` in your browser to browse the four products (`Classic Cold Brew`, `Hazelnut Cold Brew`, `Instant Coffee`, `Coffee Beans`), inspect the date-controlled `BREW15` offer banner (`2026-12-01` to `2026-12-31`), and chat with Brew Buddy in the bottom-right corner.

### 4. Run Part B Checks & Evaluations (Optional)
```powershell
# Local KB loader & retriever checks (no API calls)
python part-b/src/kb_loader.py
python part-b/src/retriever.py

# Single-question provider smoke test
python part-b/src/baseline.py --test
python part-b/src/baseline.py --provider openrouter --test

# Full 15-question evaluations
python part-b/src/baseline.py
python part-b/src/improved.py
```

---

## Evaluation Results (`gemini-2.5-flash`, 15 Questions)

| Metric | Baseline (`results_baseline.json`) | Improved (`results_improved.json`) |
| :--- | :---: | :---: |
| **Questions evaluated** | 15 | 15 |
| **LLM API calls** | 15 | 14 |
| **LLM bypasses** | 0 | 1 |
| **Total input tokens** | 13,900 | 3,067 |
| **Total output tokens** | 564 | 594 |

- Sending only the top-3 retrieved KB entries instead of the full 17-entry KB reduced total input tokens from **13,900** to **3,067** (~77.9% reduction).
- Out-of-scope queries with no KB matches bypass the LLM (`0` tokens), and repeated questions hit the in-memory `RESPONSE_CACHE` (`0` tokens, `0.0 s` latency).

---

## If There Were Another Week for Development

- **Improving Answer Accuracy:** Enhance Brew Buddy's ability to handle highly specific, complex, and multi-part questions by improving retrieval quality, contextual understanding, and response generation. This would help it provide more accurate and relevant answers, even for less common customer queries.
- **Multilingual Support:** Extend Brew Buddy to support multiple languages, including Hinglish and other commonly used languages, so customers can interact with the assistant naturally in their preferred language.
- **Order Tracking Integration:** Integrate a real order-tracking system that allows customers to check their order status, shipping updates, and estimated delivery information using their order ID, rather than relying only on static knowledge-base information.
- **Smarter Unsupported-Query Bypass:** Refine retrieval/bypass handling for unsupported in-domain questions (e.g., `"Do you ship to Canada?"`, where `"ship"` currently matches domestic shipping `kb-004`) so they can be answered or bypassed without unnecessary LLM calls.
- **Persistent Caching & Multi-Turn Context:** Replace the in-memory dictionary cache with SQLite or Redis so cached answers survive server restarts, and pass short conversation history in `/api/chat` for follow-up questions.
- **Automated Evaluation Scoring:** Add a script that checks `results_baseline.json` and `results_improved.json` against the criteria in `part-b/eval/expected.md` for repeatable regression testing.
- **Storefront Cart & Checkout Flow:** Add a client-side cart drawer with live `BREW15` 15% discount calculation (enforcing the validity window) and order-summary preview.
- **Production Hardening:** Add `/api/chat` rate limiting, max-length input validation, and automated unit/integration tests for `retriever.py`, `improved.py`, and `server.py`.
