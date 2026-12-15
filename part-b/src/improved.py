import json
import re
import time
from pathlib import Path

from kb_loader import load_knowledge_base
from providers.gemini_provider import generate_gemini_response
from retriever import retrieve_relevant_entries

PART_B_DIR = Path(__file__).resolve().parent.parent
QUESTIONS_PATH = PART_B_DIR / "eval" / "questions.txt"
RESULTS_PATH = PART_B_DIR / "results" / "results_improved.json"

RESPONSE_CACHE = {}

DAILY_BREW_KEYWORDS = {
    "brew", "coffee", "cold", "instant", "bean", "beans", "hazelnut",
    "caffeine", "order", "orders", "ship", "shipping", "delivery",
    "deliver", "refund", "return", "returns", "payment", "pay",
    "discount", "offer", "code", "price", "cost", "pack", "bottle",
    "store", "storage", "daily",
}

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you are not sure and offer to connect the customer to the support team.
Include all relevant details and conditions from the matching knowledge base entries (such as storage temperatures, timeframes, quantities, and steps) so nothing important is omitted.
Never give medical advice.
KNOWLEDGE BASE:
{kb}
"""


def format_entries(entries):
    """Format retrieved knowledge-base entries as readable text for the system prompt."""
    if not entries:
        return "(No relevant knowledge-base entries found.)"
    lines = [
        f"[{entry['id']}] ({entry['topic']}): {entry['text']}"
        for entry in entries
    ]
    return "\n".join(lines)


def build_bypass_response(question):
    """Return a safe fallback when retrieval finds no relevant KB entries."""
    words = set(re.findall(r"[a-z0-9]+", question.lower()))
    if words & DAILY_BREW_KEYWORDS:
        return (
            "I'm not sure about that because the information isn't available in our "
            "knowledge base. Would you like me to connect you to our support team?"
        )
    return (
        "I'm Brew Buddy, and I can only help with Daily Brew-related questions "
        "such as our coffee products, brewing, storage, and orders. How can I help you with Daily Brew?"
    )


def normalize_question(question):
    """Normalize a question string for use as an in-memory cache key."""
    return re.sub(r"\s+", " ", question.strip().lower())


def answer(question, knowledge_base=None):
    """Answer a question using cache, retrieval, LLM bypass, or Gemini."""
    start = time.time()
    cache_key = normalize_question(question)

    if cache_key in RESPONSE_CACHE:
        return {
            "question": question,
            "answer": RESPONSE_CACHE[cache_key],
            "input_tokens": 0,
            "output_tokens": 0,
            "latency_s": round(time.time() - start, 2),
            "llm_bypassed": False,
            "cache_hit": True,
        }

    kb_entries = knowledge_base if knowledge_base is not None else load_knowledge_base()
    relevant_entries = retrieve_relevant_entries(question, kb_entries)

    if not relevant_entries:
        return {
            "question": question,
            "answer": build_bypass_response(question),
            "input_tokens": 0,
            "output_tokens": 0,
            "latency_s": round(time.time() - start, 2),
            "llm_bypassed": True,
            "cache_hit": False,
        }

    kb_context = format_entries(relevant_entries)
    text, tok_in, tok_out = generate_gemini_response(
        SYSTEM_PROMPT.format(kb=kb_context),
        question,
    )
    RESPONSE_CACHE[cache_key] = text
    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2),
        "llm_bypassed": False,
        "cache_hit": False,
    }


if __name__ == "__main__":
    knowledge_base = load_knowledge_base()

    with open(QUESTIONS_PATH, encoding="utf-8") as f:
        questions = [q.strip() for q in f if q.strip()]

    results = [answer(q, knowledge_base=knowledge_base) for q in questions]

    RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
    with open(RESULTS_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print("done:", len(results), "questions")
