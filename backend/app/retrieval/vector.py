from app.core.config import settings
from app.core.qdrant import get_client
from app.ingestion.embeddings import embed_query


def vector_search(query: str, k: int) -> list[dict]:
    client = get_client()
    if not client.collection_exists(settings.collection):
        return []
    res = client.query_points(
        collection_name=settings.collection,
        query=embed_query(query),
        limit=k,
        with_payload=True,
    )
    return [dict(p.payload) for p in res.points]
