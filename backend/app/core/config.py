from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).resolve().parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ROOT / ".env", extra="ignore")

    google_api_key: str = ""
    chat_model: str = "gemini-2.5-flash"
    # README mentions gemini-embedding-2-preview; swap here if your account has it.
    embedding_model: str = "models/gemini-embedding-001"
    reranker_model: str = "cross-encoder/ms-marco-MiniLM-L-6-v2"
    use_reranker: bool = True

    # Local on-disk Qdrant (persistent). Set QDRANT_PATH= (empty) for in-memory.
    qdrant_path: str = str(ROOT / "data" / "qdrant")
    collection: str = "knowledge_base"
    upload_dir: str = str(ROOT / "data" / "documents")
    registry_path: str = str(ROOT / "data" / "registry.json")

    chunk_size: int = 1000
    chunk_overlap: int = 150
    top_k_vector: int = 20
    top_k_bm25: int = 20
    top_k_fused: int = 15
    top_k_final: int = 5
    max_upload_mb: int = 25

    cors_origins: list[str] = ["http://localhost:5173", "http://127.0.0.1:5173"]


settings = Settings()
