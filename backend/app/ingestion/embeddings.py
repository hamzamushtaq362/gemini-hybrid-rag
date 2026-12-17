import time
from functools import lru_cache
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from app.core.config import settings


@lru_cache
def _emb() -> GoogleGenerativeAIEmbeddings:
    return GoogleGenerativeAIEmbeddings(
        model=settings.embedding_model, google_api_key=settings.google_api_key
    )


def embed_query(text: str) -> list[float]:
    return _emb().embed_query(text)


def embed_documents(texts: list[str], batch: int = 50) -> list[list[float]]:
    out: list[list[float]] = []
    for i in range(0, len(texts), batch):
        part = texts[i : i + batch]
        for attempt in range(4):  # simple backoff for free-tier rate limits
            try:
                out.extend(_emb().embed_documents(part))
                break
            except Exception:
                if attempt == 3:
                    raise
                time.sleep(2 ** (attempt + 1))
    return out
