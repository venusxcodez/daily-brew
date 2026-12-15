# baseline.py: the naive version. Sends the WHOLE knowledge base every time.
import json
import os
import sys
import time
from pathlib import Path

from kb_loader import load_knowledge_base
from providers.gemini_provider import generate_gemini_response
from providers.openrouter_provider import generate_openrouter_response

PART_B_DIR = Path(__file__).resolve().parent.parent
QUESTIONS_PATH = PART_B_DIR / "eval" / "questions.txt"
RESULTS_PATH = PART_B_DIR / "results" / "results_baseline.json"
PROVIDER = os.getenv("BASELINE_PROVIDER", "gemini").strip().lower()

SYSTEM_PROMPT = """You are Brew Buddy, the friendly assistant for Daily Brew coffee.
Answer ONLY using the knowledge base below. If the answer is not in it, say you are not sure and offer to connect the customer to the support team.
Never give medical advice.
KNOWLEDGE BASE:
{kb}
"""


def load_kb():
    """Load the full knowledge base and format all entries as readable text."""
    entries = load_knowledge_base()
    lines = [
        f"[{entry['id']}] ({entry['topic']}): {entry['text']}"
        for entry in entries
    ]
    return "\n".join(lines)


def call_llm(system, user, provider=None):
    """Delegate the LLM call to the explicitly configured provider ('gemini' or 'openrouter')."""
    selected = (provider or PROVIDER).strip().lower()
    if selected == "gemini":
        return generate_gemini_response(system, user)
    if selected == "openrouter":
        return generate_openrouter_response(system, user)
    raise ValueError(f"Unsupported provider '{selected}'. Expected 'gemini' or 'openrouter'.")


def answer(question, provider=None):
    """Answer a question by sending the entire knowledge base to the LLM."""
    kb = load_kb()
    start = time.time()
    text, tok_in, tok_out = call_llm(SYSTEM_PROMPT.format(kb=kb), question, provider=provider)
    return {
        "question": question,
        "answer": text,
        "input_tokens": tok_in,
        "output_tokens": tok_out,
        "latency_s": round(time.time() - start, 2),
    }


if __name__ == "__main__":
    selected_provider = PROVIDER
    if "--provider" in sys.argv:
        idx = sys.argv.index("--provider")
        if idx + 1 >= len(sys.argv):
            raise ValueError("Missing value after --provider. Use 'gemini' or 'openrouter'.")
        selected_provider = sys.argv[idx + 1].strip().lower()

    if "--test" in sys.argv:
        sample_question = "How long does the cold brew last after opening?"
        result = answer(sample_question, provider=selected_provider)
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        with open(QUESTIONS_PATH, encoding="utf-8") as f:
            questions = [q.strip() for q in f if q.strip()]

        results = [answer(q, provider=selected_provider) for q in questions]

        RESULTS_PATH.parent.mkdir(parents=True, exist_ok=True)
        with open(RESULTS_PATH, "w", encoding="utf-8") as f:
            json.dump(results, f, indent=2, ensure_ascii=False)

        print("done:", len(results), "questions")
