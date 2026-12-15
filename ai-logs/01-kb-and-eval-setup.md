# Session 1: Knowledge Base & Evaluation Dataset

**Date:** 2026-12-14  
**Focus:** Creating the initial Daily Brew knowledge-base entries and the 15-question evaluation suite.

## Summary of Work

1. **Created Initial Knowledge-Base Files (`part-b/kb/`)**
   - Created `kb-001.json` (`storage`), `kb-002.json` (`brewing`), `kb-003.json` (`health-safety`), `kb-004.json` (`orders`), and `kb-005.json` (`caffeine`) using the schema `{"id", "topic", "text"}`.
   - Validated all five files as valid UTF-8 JSON with Python's `json` module.
   - Listed and reviewed all 17 KB entries (`kb-001.json` through `kb-017.json`) once the remaining entries were added to `part-b/kb/`.

2. **Created Evaluation Dataset (`part-b/eval/`)**
   - Created `part-b/eval/questions.txt` with 15 unnumbered evaluation questions (one per line) covering brewing, storage, caffeine, pricing, `BREW15` discount, payment methods, pregnancy/heart-condition safety, out-of-scope queries (`Who won the IPL?`, `Do you ship to Canada?`), Hinglish queries, angry order-delay queries, and leaking-bottle returns.
   - Created `part-b/eval/expected.md` with 15 numbered headings (`## 1.`–`## 15.`) and bulleted evaluation criteria for manual scoring.

## Files Created
- `part-b/kb/kb-001.json` – `kb-005.json`
- `part-b/eval/questions.txt`
- `part-b/eval/expected.md`

## Verification
- Confirmed all 5 initial KB files parsed as valid JSON with expected `id` and `topic` fields.
- Confirmed `questions.txt` contained exactly 15 lines and `expected.md` contained all 15 matching headings.
