# Enterprise Knowledge Assistant (full stack)

Hybrid RAG (BM25 + Qdrant vectors + RRF + cross-encoder rerank) with Gemini answers and citations.
Backend: FastAPI. Frontend: React + Tailwind (Vite).

## Backend (Windows)
```bat
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
copy .env.example .env      & rem then set GOOGLE_API_KEY
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

## Frontend
```bat
cd frontend
npm install
npm run dev
```
Open http://localhost:5173 (Vite proxies `/api` to port 8000).

## Endpoints
- `POST /api/documents` (multipart `file`) · `GET /api/documents` · `DELETE /api/documents/{id}`
- `POST /api/chat` `{question, history[]}` -> `{answer, sources[]}`

## Config (.env)
`GOOGLE_API_KEY`, `CHAT_MODEL` (default gemini-2.5-flash), `EMBEDDING_MODEL`
(default models/gemini-embedding-001), `USE_RERANKER=false` to skip the local
cross-encoder download, `QDRANT_PATH=` (empty) for in-memory.
Data persists in `backend/data/` (Qdrant on disk + registry.json); BM25 is rebuilt on startup.
Changing the embedding model requires deleting `backend/data/qdrant` (dimensions must match).
