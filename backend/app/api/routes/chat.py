from fastapi import APIRouter, HTTPException
from app.core.config import settings
from app.models.schemas import ChatRequest, ChatResponse
from app.services.rag import answer_question

router = APIRouter(prefix="/api", tags=["chat"])


@router.post("/chat", response_model=ChatResponse)
def chat(req: ChatRequest):
    if not settings.google_api_key:
        raise HTTPException(500, "GOOGLE_API_KEY is not set on the server (.env).")
    try:
        return answer_question(req.question, [h.model_dump() for h in req.history])
    except Exception as e:
        raise HTTPException(502, f"Answer generation failed: {e}")
