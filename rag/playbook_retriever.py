import json
import re
from pathlib import Path
from functools import lru_cache
from typing import Any, Dict, List

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


BASE_DIR = Path(__file__).resolve().parent.parent
SOC_PLAYBOOK_PATH = BASE_DIR / "knowledge_base" / "soc_playbook.txt"


def _clean_text(value: Any) -> str:
    if value is None:
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def _safe_json_dumps(data: Any) -> str:
    return json.dumps(data, ensure_ascii=False, default=str)


@lru_cache(maxsize=1)
def load_soc_playbook_chunks() -> List[str]:
    if not SOC_PLAYBOOK_PATH.exists():
        return ["SOC playbook not found."]

    text = SOC_PLAYBOOK_PATH.read_text(encoding="utf-8")

    chunks = re.split(r"\n\s*##\s+", text)
    chunks = [_clean_text(chunk) for chunk in chunks if _clean_text(chunk)]

    return chunks if chunks else ["SOC playbook is empty."]


@lru_cache(maxsize=1)
def get_soc_tfidf_index():
    documents = load_soc_playbook_chunks()

    vectorizer = TfidfVectorizer(
        lowercase=True,
        stop_words="english",
        ngram_range=(1, 2),
        max_features=8000,
    )

    matrix = vectorizer.fit_transform(documents)
    return vectorizer, matrix, documents


def retrieve_relevant_soc_actions(alert_data: Dict[str, Any], top_k: int = 3) -> str:
    try:
        vectorizer, matrix, documents = get_soc_tfidf_index()

        event_type = _clean_text(alert_data.get("event_type", ""))
        alert_text = _safe_json_dumps(alert_data)

        query = _clean_text(event_type + " " + alert_text)

        query_vector = vectorizer.transform([query])
        scores = cosine_similarity(query_vector, matrix).flatten()

        ranked_indexes = scores.argsort()[::-1][:top_k]

        results = []
        for index in ranked_indexes:
            score = scores[index]
            if score > 0:
                results.append(f"[Score: {score:.3f}]\n{documents[index]}")

        if not results:
            return "No matching SOC playbook context found."

        return "\n\n---\n\n".join(results)

    except Exception as error:
        return f"SOC playbook retrieval failed: {error}"