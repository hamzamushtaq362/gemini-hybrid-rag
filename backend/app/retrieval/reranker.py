from functools import lru_cache
from app.core.config import settings


@lru_cache
def _model():
    from sentence_transformers import CrossEncoder
    return CrossEncoder(settings.reranker_model)  # downloads on first use


def rerank(query: str, chunks: list[dict], top_n: int) -> list[dict]:
    if not chunks:
        return []
    if not settings.use_reranker:
        return [{**c, "score": c.get("rrf_score", 0.0)} for c in chunks[:top_n]]
    scores = _model().predict([(query, c["text"]) for c in chunks])
    ranked = sorted(zip(chunks, scores), key=lambda x: x[1], reverse=True)[:top_n]
    return [{**c, "score": float(s)} for c, s in ranked]
