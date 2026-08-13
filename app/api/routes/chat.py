from fastapi import APIRouter, HTTPException

from app.schemas.chat import (
    ChatRequest,
    ChatResponse,
)

from app.services.llama_service import (
    llama_service,
)

router = APIRouter()

@router.post(
    "/chat",
    response_model=ChatResponse
)
def chat(request: ChatRequest):
    try:
        answer = llama_service.chat(
            request.message
        )
        return ChatResponse(
            success=True,
            answer=answer
        )
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
