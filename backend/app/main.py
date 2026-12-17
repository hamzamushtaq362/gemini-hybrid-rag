from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import chat, documents
from app.core.config import settings
from app.ingestion.indexer import rebuild_bm25


@asynccontextmanager
async def lifespan(_: FastAPI):
    rebuild_bm25()  # restore keyword index from persisted Qdrant data
    yield


app = FastAPI(title="Enterprise Knowledge Assistant", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware, allow_origins=settings.cors_origins,
    allow_methods=["*"], allow_headers=["*"],
)
app.include_router(documents.router)
app.include_router(chat.router)


@app.get("/")
def health():
    return {"status": "ok", "service": "Enterprise Knowledge Assistant"}
