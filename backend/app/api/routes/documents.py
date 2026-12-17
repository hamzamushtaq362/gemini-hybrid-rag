import uuid
from datetime import datetime, timezone
from pathlib import Path
from fastapi import APIRouter, File, HTTPException, UploadFile
from app.core.config import settings
from app.ingestion.chunker import chunk_pages
from app.ingestion.indexer import delete_doc_chunks, index_chunks
from app.ingestion.loader import SUPPORTED, load_document
from app.models.schemas import DocumentInfo
from app.services import registry

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.get("", response_model=list[DocumentInfo])
def list_documents():
    return sorted(registry.load().values(), key=lambda d: d["uploaded_at"], reverse=True)


@router.post("", response_model=DocumentInfo)
def upload_document(file: UploadFile = File(...)):
    name = Path(file.filename or "").name
    ext = Path(name).suffix.lower()
    if ext not in SUPPORTED:
        raise HTTPException(400, f"Unsupported file type '{ext}'. Use PDF, TXT or DOCX.")
    data = file.file.read()
    if len(data) > settings.max_upload_mb * 1024 * 1024:
        raise HTTPException(413, f"File exceeds {settings.max_upload_mb} MB.")

    doc_id = uuid.uuid4().hex
    dest_dir = Path(settings.upload_dir)
    dest_dir.mkdir(parents=True, exist_ok=True)
    dest = dest_dir / f"{doc_id}{ext}"
    dest.write_bytes(data)
    try:
        chunks = chunk_pages(load_document(dest))
        if not chunks:
            raise HTTPException(422, "No extractable text found in this file.")
        n = index_chunks(doc_id, name, chunks)
    except HTTPException:
        dest.unlink(missing_ok=True)
        raise
    except Exception as e:
        dest.unlink(missing_ok=True)
        delete_doc_chunks(doc_id)
        raise HTTPException(500, f"Failed to index document: {e}")

    doc = {
        "id": doc_id, "filename": name, "size": len(data), "chunks": n,
        "uploaded_at": datetime.now(timezone.utc).isoformat(),
    }
    registry.add(doc)
    return doc


@router.delete("/{doc_id}")
def delete_document(doc_id: str):
    doc = registry.remove(doc_id)
    if not doc:
        raise HTTPException(404, "Document not found.")
    delete_doc_chunks(doc_id)
    for f in Path(settings.upload_dir).glob(f"{doc_id}.*"):
        f.unlink(missing_ok=True)
    return {"deleted": doc_id}
