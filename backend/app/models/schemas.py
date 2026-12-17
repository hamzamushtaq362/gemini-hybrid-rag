from typing import Literal
from pydantic import BaseModel, Field


class DocumentInfo(BaseModel):
    id: str
    filename: str
    size: int
    chunks: int
    uploaded_at: str


class HistoryItem(BaseModel):
    role: Literal["user", "assistant"]
    content: str


class ChatRequest(BaseModel):
    question: str = Field(min_length=1, max_length=4000)
    history: list[HistoryItem] = []


class Source(BaseModel):
    n: int
    filename: str
    page: int | None = None
    snippet: str
    score: float
    cited: bool


class ChatResponse(BaseModel):
    answer: str
    sources: list[Source]
