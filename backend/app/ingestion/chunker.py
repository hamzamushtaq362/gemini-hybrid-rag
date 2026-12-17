from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.core.config import settings


def chunk_pages(pages: list[dict]) -> list[dict]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size, chunk_overlap=settings.chunk_overlap
    )
    chunks, idx = [], 0
    for p in pages:
        if not p["text"].strip():
            continue
        for piece in splitter.split_text(p["text"]):
            if piece.strip():
                chunks.append({"text": piece, "page": p["page"], "chunk_index": idx})
                idx += 1
    return chunks
