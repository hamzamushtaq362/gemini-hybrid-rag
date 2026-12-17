import re
import threading
from rank_bm25 import BM25Okapi

_tok = re.compile(r"\w+", re.UNICODE)


def tokenize(text: str) -> list[str]:
    return _tok.findall(text.lower())


class BM25Index:
    def __init__(self):
        self._lock = threading.Lock()
        self._chunks: list[dict] = []
        self._bm25: BM25Okapi | None = None

    def rebuild(self, chunks: list[dict]) -> None:
        with self._lock:
            self._chunks = chunks
            corpus = [tokenize(c["text"]) for c in chunks]
            self._bm25 = BM25Okapi(corpus) if corpus else None

    def search(self, query: str, k: int) -> list[dict]:
        with self._lock:
            if not self._bm25:
                return []
            scores = self._bm25.get_scores(tokenize(query))
            ranked = sorted(range(len(scores)), key=lambda i: scores[i], reverse=True)[:k]
            return [self._chunks[i] for i in ranked if scores[i] > 0]


bm25_index = BM25Index()
