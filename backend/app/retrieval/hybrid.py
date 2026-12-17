from app.core.config import settings
from app.retrieval.bm25 import bm25_index
from app.retrieval.fusion import reciprocal_rank_fusion
from app.retrieval.reranker import rerank
from app.retrieval.vector import vector_search


def hybrid_search(query: str) -> list[dict]:
    vec = vector_search(query, settings.top_k_vector)
    kw = bm25_index.search(query, settings.top_k_bm25)
    fused = reciprocal_rank_fusion([vec, kw])[: settings.top_k_fused]
    return rerank(query, fused, settings.top_k_final)
