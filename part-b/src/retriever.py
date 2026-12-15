import re

STOP_WORDS = {
    "the",
    "is",
    "a",
    "an",
    "how",
    "what",
    "where",
    "when",
    "can",
    "i",
    "my",
    "do",
    "to",
    "of",
    "for",
    "and",
    "in",
    "on",
    "it",
    "about",
    "tell",
    "me",
    "you",
    "your",
    "have",
    "any",
    "please",
    "could",
    "would",
    "should",
    "does",
    "did",
    "are",
    "was",
    "were",
    "be",
    "been",
    "with",
    "from",
    "that",
    "this",
    "these",
    "those",
    "there",
    "here",
    "get",
    "give",
    "want",
    "need",
    "know",
    "many",
    "much",
    "some",
    "like",
    "just",
    "mera",
    "kitne",
}

# Map common domain synonyms and Hinglish terms to canonical KB keywords.
WORD_ALIASES = {
    "store": "storage",
    "stores": "storage",
    "storing": "storage",
    "discount": "offer",
    "discounts": "offer",
    "promo": "offer",
    "coupon": "offer",
    "kab": "delivery",
    "aayega": "delivery",
    "aaya": "delivery",
    "din": "day",
    "chalega": "last",
}

SAFETY_KEYWORDS = {
    "pregnancy",
    "pregnant",
    "heart",
    "medication",
    "medicine",
    "doctor",
    "medical",
}

MAX_RESULTS = 3
MIN_SCORE = 0.4
TOPIC_MATCH_WEIGHT = 1.0
SAFETY_BOOST = 5.0


def normalize_word(word):
    """Normalize simple plural suffixes and common domain/Hinglish aliases."""
    if word in WORD_ALIASES:
        return WORD_ALIASES[word]
    if len(word) > 4 and word.endswith("ies"):
        return word[:-3] + "y"
    if len(word) > 3 and word.endswith("s") and not word.endswith("ss"):
        return word[:-1]
    return word


def extract_keywords(text):
    """Extract normalized lowercase keywords from text, excluding stop words."""
    words = re.findall(r"[a-z0-9]+", text.lower())
    return {
        normalize_word(word)
        for word in words
        if len(word) > 1 and word not in STOP_WORDS
    }


def retrieve_relevant_entries(question, knowledge_base):
    """Return up to the top 3 knowledge-base entries meeting the minimum relevance score."""
    if not question or not isinstance(question, str):
        return []

    question_keywords = extract_keywords(question)
    if not question_keywords:
        return []

    # Precompute how many KB entries contain each keyword so rare, specific words score higher.
    entry_tokens = []
    doc_freq = {}
    for entry in knowledge_base:
        topic_words = extract_keywords(entry.get("topic", ""))
        text_words = extract_keywords(entry.get("text", ""))
        all_words = topic_words | text_words
        entry_tokens.append((entry, topic_words, text_words))
        for word in all_words:
            doc_freq[word] = doc_freq.get(word, 0) + 1

    has_safety_query = bool(question_keywords & SAFETY_KEYWORDS)
    scored_entries = []

    for entry, topic_words, text_words in entry_tokens:
        topic_matches = len(question_keywords & topic_words)
        text_score = sum(
            1.0 / doc_freq[word]
            for word in (question_keywords & text_words)
        )
        score = (topic_matches * TOPIC_MATCH_WEIGHT) + text_score

        if has_safety_query and entry.get("topic") == "health-safety":
            score += SAFETY_BOOST

        if score >= MIN_SCORE:
            scored_entries.append((score, entry))

    scored_entries.sort(key=lambda item: item[0], reverse=True)
    return [entry for _, entry in scored_entries[:MAX_RESULTS]]


if __name__ == "__main__":
    from kb_loader import load_knowledge_base

    kb = load_knowledge_base()
    sample_questions = [
        "How should I store my cold brew?",
        "What is the caffeine content?",
        "Do you have any discount offers?",
        "Tell me about quantum physics",
        "How many days can I keep an opened bottle?",
        "Can I get a refund for a damaged product?",
    ]

    for query in sample_questions:
        matches = retrieve_relevant_entries(query, kb)
        match_ids = [item["id"] for item in matches]
        print(f"Q: {query} -> Matches: {match_ids}")
