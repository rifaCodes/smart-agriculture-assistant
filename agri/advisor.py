"""Curated advisory engine.

Matches a farmer's question against the knowledge base using normalized tokens
and light fuzzy matching, so plurals ("pests") and small typos ("irigation")
still resolve correctly. No external LLM or API is required.
"""

import difflib
import re

from .data import ADVISORY_TOPICS

_FALLBACK = (
    "For optimal crop yield, conduct regular soil testing, maintain balanced NPK "
    "fertilizer application, monitor for early pest symptoms, and practice crop "
    "rotation. For a specific problem, describe the crop, the visible symptoms, "
    "and the growth stage."
)


def _tokenize(text: str) -> set[str]:
    """Lowercase word tokens, plus simple singular forms (pests -> pest)."""
    tokens: set[str] = set()
    for word in re.findall(r"[a-z]+", text.lower()):
        tokens.add(word)
        if len(word) > 3 and word.endswith("ies"):
            tokens.add(word[:-3] + "y")
        if len(word) > 3 and word.endswith("s"):
            tokens.add(word[:-1])
    return tokens


def _score(tokens: set[str], keywords: set[str]) -> float:
    """Score a topic by exact keyword hits plus near-miss fuzzy hits."""
    score = float(len(tokens & keywords))
    for token in tokens:
        if len(token) >= 5 and token not in keywords:
            if difflib.get_close_matches(token, keywords, n=1, cutoff=0.86):
                score += 0.5
    return score


def get_crop_advice(query: str) -> str:
    """Return the best matching advisory answer, or a general fallback."""
    if not query or not query.strip():
        return _FALLBACK

    tokens = _tokenize(query)
    scored = sorted(
        (
            (_score(tokens, topic["keywords"]), topic_id, topic)
            for topic_id, topic in ADVISORY_TOPICS.items()
        ),
        key=lambda item: item[0],
        reverse=True,
    )

    top_score = scored[0][0]
    if top_score <= 0:
        return _FALLBACK

    # If two topics tie for the best score, return both answers (max 2).
    best_answers = [
        topic["answer"] for score, _, topic in scored if score == top_score
    ][:2]
    return "\n\n".join(best_answers)
