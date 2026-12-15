# Session 3: Environment Setup, LLM Providers & Baseline Evaluation

**Date:** 2026-12-15  
**Focus:** Configuring `.env`, integrating Gemini and OpenRouter Gemma, and running the baseline evaluation.

## Summary of Work

1. **Environment Configuration**
   - Created `.env` and updated `.env.example` with empty placeholders for `GEMINI_API_KEY`, `OPENROUTER_API_KEY`, and `GROQ_API_KEY`.
   - Verified `.gitignore` excludes `.env` while allowing `.env.example` (`git check-ignore -v .env .env.example`), and confirmed `python-dotenv` was installed.

2. **Baseline Implementation (`part-b/src/baseline.py`)**
   - Implemented `load_kb()`, `SYSTEM_PROMPT`, `call_llm(system, user)`, `answer(question)`, and the main runner reading `part-b/eval/questions.txt` and writing `part-b/results/results_baseline.json`.
   - Preserved naive baseline behavior (sends all 17 KB entries on every call, no retriever, no caching, no bypass).

3. **Gemini Provider (`part-b/src/providers/gemini_provider.py`)**
   - Installed `google-genai` (`3.9.0`).
   - Configured explicit free-tier model `GEMINI_MODEL = "gemini-2.5-flash"` with no paid fallback or model routing.
   - Extracted actual `prompt_token_count` and `candidates_token_count` from `response.usage_metadata`.
   - Verified with `python part-b/src/baseline.py --test`: `927` input tokens, `31` output tokens, `3.46 s` latency.

4. **Baseline Evaluation Run**
   - Ran `python part-b/src/baseline.py` across all 15 questions and saved `part-b/results/results_baseline.json`:
     - **Completed:** 15 / 15 (0 failures)
     - **Total input tokens:** 13,900 (`926.67` avg)
     - **Total output tokens:** 564 (`37.60` avg)
     - **Average latency:** `1.83 s`

5. **OpenRouter Gemma Provider (`part-b/src/providers/openrouter_provider.py`)**
   - Installed `openai` (`3.69.1`) for OpenRouter's OpenAI-compatible API (`https://openrouter.ai/api/v1`).
   - Configured `OPENROUTER_MODEL = "google/gemma-4-26b-a4b-it:free"` with `validate_free_model()` refusing any model ID not ending with `:free` or using `openrouter/free`, and `max_retries=0`.
   - Added `--provider gemini|openrouter` and `BASELINE_PROVIDER` support to `baseline.py`.

## Files Created / Modified
- `.env`, `.env.example`
- `part-b/src/baseline.py`
- `part-b/src/providers/__init__.py`
- `part-b/src/providers/gemini_provider.py`
- `part-b/src/providers/openrouter_provider.py`
- `part-b/results/results_baseline.json`
