"""Curated advisory engine supporting both Bangla and English.

Matches a farmer's question against the knowledge base using normalized tokens
and light fuzzy matching, so plurals, transliteration and Bangla keywords
resolve correctly without needing an external LLM.
"""

from __future__ import annotations

import difflib
import re

from .data import ADVISORY_TOPICS

_FALLBACK_EN = (
    "For optimal crop yield, conduct regular soil testing, maintain balanced NPK "
    "fertilizer application, monitor for early pest symptoms, and practice crop "
    "rotation. For a specific problem, describe the crop, the visible symptoms, "
    "and the growth stage."
)

_FALLBACK_BN = (
    "ভালো ফলনের জন্য নিয়মিত মাটি পরীক্ষা করুন, পরিমিত মাত্রায় সুষম সার (ইউরিয়া, টিএসপি, পটাশ) "
    "প্রয়োগ করুন এবং নিয়মিত ফসলের খেত পর্যবেক্ষণ করুন। সুনির্দিষ্ট পরামর্শ পেতে ফসলের নাম, "
    "লক্ষণ ও বর্তমান অবস্থা বিস্তারিতভাবে লিখুন বা বলুন।"
)


def _tokenize(text: str) -> set[str]:
    """Extract lowercase word tokens in English and Bangla characters."""
    tokens: set[str] = set()
    # Support both English words and Bengali Unicode range \u0980-\u09FF
    words = re.findall(r"[\w\u0980-\u09ff]+", text.lower())
    for word in words:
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
        if len(token) >= 4 and token not in keywords:
            if difflib.get_close_matches(token, keywords, n=1, cutoff=0.82):
                score += 0.5
    return score


def get_crop_advice_detailed(query: str, lang: str = "bn") -> dict:
    """Return structured advisory response using dynamic TF-IDF ML (with rule fallback)."""
    fallback = _FALLBACK_BN if lang == "bn" else _FALLBACK_EN
    if not query or not query.strip():
        return {
            "answer": fallback,
            "confidence_pct": None,
            "topic_label": None,
            "related": [],
            "method": "fallback",
        }

    # 1. Try dynamic TF-IDF + char n-gram ML retriever from models/registry.json
    try:
        from .ml.nlp_advisor import query_nlp_advisor

        ml_res = query_nlp_advisor(query, lang=lang)
        if ml_res and ml_res.get("matched") and ml_res.get("answer"):
            return {
                "answer": ml_res["answer"],
                "confidence_pct": ml_res.get("confidence_pct"),
                "topic_label": ml_res.get("topic_label"),
                "related": ml_res.get("related") or [],
                "method": "tfidf_ml",
            }
    except Exception:
        pass

    # 2. Fallback to deterministic keyword + fuzzy matcher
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
        return {
            "answer": fallback,
            "confidence_pct": None,
            "topic_label": None,
            "related": [],
            "method": "fallback",
        }

    answer_key = "answer_bn" if lang == "bn" else "answer_en"
    best_answers = [
        topic.get(answer_key, topic.get("answer", ""))
        for score, _, topic in scored
        if score == top_score
    ][:2]
    return {
        "answer": "\n\n".join(best_answers),
        "confidence_pct": None,
        "topic_label": None,
        "related": [],
        "method": "keyword",
    }


def get_crop_advice(query: str, lang: str = "bn") -> str:
    """Return the best matching advisory answer in the requested language (bn or en)."""
    return str(get_crop_advice_detailed(query, lang=lang)["answer"])
