"""Dynamic Bilingual NLP Advisory Retriever (Hybrid Word + Char N-gram TF-IDF).

Loads the trained TF-IDF matrices from ``models/registry.json`` and ranks
``ADVISORY_TOPICS`` using cosine similarity across both word and character
n-grams, improving recall on Bangla morphology, typos, and Banglish queries.
"""

from __future__ import annotations

from typing import Any, Optional

import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

from ..data import ADVISORY_TOPICS
from .registry import load_joblib_artifact

_TOPIC_LABELS: dict[str, tuple[str, str]] = {
    "fertilizer": ("সার ও পুষ্টি ব্যবস্থাপনা", "Fertilizer & soil nutrition"),
    "irrigation": ("সেচ ও পানি ব্যবস্থাপনা", "Irrigation & water management"),
    "rice": ("ধান চাষ ও যত্ন", "Paddy cultivation"),
    "blast": ("ধানের ব্লাস্ট রোগ", "Rice blast disease"),
    "brown_spot": ("ধানের বাদামী দাগ রোগ", "Rice brown spot"),
    "pest": ("পোকামাকড় দমন", "Pest control"),
    "potato": ("আলু চাষ ও নাবি ধসা", "Potato & late blight"),
    "weather": ("আবহাওয়া ও দুর্যোগ প্রস্তুতি", "Weather & storm readiness"),
    "soil": ("মাটি পরীক্ষা ও pH", "Soil testing & pH"),
    "storage": ("ফসল সংরক্ষণ ও শুকানো", "Harvest drying & storage"),
    "weed": ("আগাছা দমন", "Weed management"),
    "harvest": ("ফসল কাটা ও মাড়াই", "Harvesting & threshing"),
    "seed": ("বীজ শোধন ও বীজতলা", "Seed treatment & seedbed"),
    "market": ("বাজারদর ও বিপণন", "Market prices & selling"),
}


def query_nlp_advisor(
    query: str, lang: str = "bn", threshold: float = 0.08
) -> Optional[dict[str, Any]]:
    """Rank advisory topics with hybrid TF-IDF cosine similarity.

    Returns ``None`` if the trained artifact is unavailable so the caller can
    fall back to the rule-based matcher cleanly.
    """
    bundle = load_joblib_artifact("nlp_advisor")
    if not bundle or not query or not query.strip():
        return None

    text = query.strip().lower()
    word_q = bundle["word_vectorizer"].transform([text])
    char_q = bundle["char_vectorizer"].transform([text])

    word_sim = cosine_similarity(word_q, bundle["word_matrix"])[0]
    char_sim = cosine_similarity(char_q, bundle["char_matrix"])[0]
    # Hybrid blend: word matches carry strong signal; char n-grams catch Bangla/Banglish variants
    combined = 0.62 * word_sim + 0.38 * char_sim

    order = np.argsort(combined)[::-1]
    best_idx = int(order[0])
    best_score = float(combined[best_idx])

    if best_score < threshold:
        return {
            "matched": False,
            "confidence_pct": round(best_score * 100.0, 1),
            "answer": None,
            "topic_id": None,
            "related": [],
            "method": "tfidf_ml",
        }

    topic_ids: list[str] = bundle["topic_ids"]
    answer_key = "answer_bn" if lang == "bn" else "answer_en"
    top_topic_id = topic_ids[best_idx]
    top_topic = ADVISORY_TOPICS.get(top_topic_id, {})
    answers = [top_topic.get(answer_key, top_topic.get("answer", ""))]

    # Include a second closely related topic if its score is within 85% of top
    if len(order) > 1:
        second_idx = int(order[1])
        second_score = float(combined[second_idx])
        if second_score >= max(threshold, best_score * 0.85):
            second_topic = ADVISORY_TOPICS.get(topic_ids[second_idx], {})
            second_ans = second_topic.get(answer_key, second_topic.get("answer", ""))
            if second_ans and second_ans not in answers:
                answers.append(second_ans)

    # Confidence scaled smoothly to an intuitive 45–96% band
    confidence_pct = round(min(96.0, max(45.0, 40.0 + best_score * 115.0)), 1)

    idx_lang = 0 if lang == "bn" else 1
    related = []
    for r_idx in order[1:4]:
        rid = topic_ids[int(r_idx)]
        label = _TOPIC_LABELS.get(rid, (rid, rid))[idx_lang]
        related.append({"id": rid, "label": label})

    return {
        "matched": True,
        "confidence_pct": confidence_pct,
        "topic_id": top_topic_id,
        "topic_label": _TOPIC_LABELS.get(top_topic_id, (top_topic_id, top_topic_id))[idx_lang],
        "answer": "\n\n".join(a for a in answers if a),
        "related": related,
        "method": "tfidf_ml",
    }
