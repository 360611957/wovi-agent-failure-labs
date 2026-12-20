"""Stage 1 · Course 2 Sample — How AI & ChatGPT Actually Work (Pure Python).

Three beginner-friendly building blocks behind modern LLM assistants:
1. pick_top_token: Greedy (Temperature = 0.0) next-word selection.
2. answer_or_abstain: Confidence floor that stops fluent low-certainty hallucinations.
3. retrieve_best_note: Open-Book RAG search that finds the best reference doc first.

Interactive browser course (Chapters 1–3 free, zero login):
https://wovi.world/course-how-ai-works#ch1
"""


def pick_top_token(candidates: list[tuple[str, int]]) -> str:
    """Return the candidate word with the highest probability score."""
    if not candidates:
        raise ValueError("candidates must not be empty")
    best_word = ""
    best_score = -1
    for word, score in candidates:
        if score > best_score:
            best_score = score
            best_word = word
    return best_word


def answer_or_abstain(top_answer: str, top_prob: int, min_prob: int = 60) -> str:
    """Block shaky guesses when top token certainty falls below min_prob."""
    if top_prob < min_prob:
        return "UNSURE_ASK_CLARIFICATION"
    return top_answer


def retrieve_best_note(query_words: list[str], docs: list[tuple[str, list[str]]]) -> str:
    """Return the title of the reference note matching the most query keywords."""
    best_title = "NO_MATCH"
    best_hits = 0
    for title, keywords in docs:
        kw_set = set(keywords)
        hits = sum(1 for w in query_words if w in kw_set)
        if hits > best_hits:
            best_hits = hits
            best_title = title
    return best_title


if __name__ == "__main__":
    odds = [("Lyon", 4), ("Paris", 94), ("Atlantis", 2)]
    print("Top token at Temp=0.0:", pick_top_token(odds))
    print("94% confident ->", answer_or_abstain("Paris", 94))
    print("24% guess     ->", answer_or_abstain("FakeBook 1998", 24))
    notes = [
        ("shipping_faq.md", ["shipping", "delivery", "box"]),
        ("refund_policy.md", ["refund", "return", "days", "14"]),
    ]
    print("Open-Book RAG match ->", retrieve_best_note(["refund", "days"], notes))
