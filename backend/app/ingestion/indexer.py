import threading
import uuid
from qdrant_client import models
from app.core.config import settings
from app.core.qdrant import get_client
from app.ingestion.embeddings import embed_documents, embed_query
from app.retrieval.bm25 import bm25_index

_lock = threading.Lock()


def _ensure_collection() -> None:
    client = get_client()
    if client.collection_exists(settings.collection):
        return
    dim = len(embed_query("dimension probe"))  # never hardcode the vector size
    client.create_collection(
        collection_name=settings.collection,
        vectors_config=models.VectorParams(size=dim, distance=models.Distance.COSINE),
    )


def rebuild_bm25() -> None:
    client = get_client()
    if not client.collection_exists(settings.collection):
        bm25_index.rebuild([])
        return
    chunks, offset = [], None
    while True:
        points, offset = client.scroll(
            settings.collection, limit=500, offset=offset, with_payload=True, with_vectors=False
        )
        chunks.extend(dict(p.payload) for p in points)
        if offset is None:
            break
    bm25_index.rebuild(chunks)


def index_chunks(doc_id: str, filename: str, chunks: list[dict]) -> int:
    if not chunks:
        return 0
    vectors = embed_documents([c["text"] for c in chunks])
    with _lock:
        _ensure_collection()
        points = []
        for c, v in zip(chunks, vectors):
            cid = str(uuid.uuid4())
            payload = {**c, "chunk_id": cid, "doc_id": doc_id, "filename": filename}
            points.append(models.PointStruct(id=cid, vector=v, payload=payload))
        get_client().upsert(settings.collection, points=points)
        rebuild_bm25()
    return len(points)


def delete_doc_chunks(doc_id: str) -> None:
    with _lock:
        client = get_client()
        if client.collection_exists(settings.collection):
            client.delete(
                settings.collection,
                points_selector=models.FilterSelector(
                    filter=models.Filter(
                        must=[models.FieldCondition(key="doc_id", match=models.MatchValue(value=doc_id))]
                    )
                ),
            )
        rebuild_bm25()
