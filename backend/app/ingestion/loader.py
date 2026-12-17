from pathlib import Path

SUPPORTED = {".pdf", ".txt", ".docx"}


def load_document(path: Path) -> list[dict]:
    """Return a list of {"text": str, "page": int | None}."""
    ext = path.suffix.lower()
    if ext == ".pdf":
        from pypdf import PdfReader
        reader = PdfReader(str(path))
        return [{"text": (p.extract_text() or ""), "page": i + 1} for i, p in enumerate(reader.pages)]
    if ext == ".docx":
        from docx import Document
        doc = Document(str(path))
        parts = [p.text for p in doc.paragraphs if p.text.strip()]
        for t in doc.tables:
            for row in t.rows:
                parts.append(" | ".join(c.text.strip() for c in row.cells))
        return [{"text": "\n".join(parts), "page": None}]
    if ext == ".txt":
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="latin-1")
        return [{"text": text, "page": None}]
    raise ValueError(f"Unsupported file type: {ext}")
