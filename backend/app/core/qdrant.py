from functools import lru_cache
from qdrant_client import QdrantClient
from app.core.config import settings


@lru_cache
def get_client() -> QdrantClient:
    if settings.qdrant_path:
        return QdrantClient(path=settings.qdrant_path)
    return QdrantClient(":memory:")
