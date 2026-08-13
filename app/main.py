from fastapi import FastAPI
from app.api.routes.health import router as health_router
from app.api.routes.chat import router as chat_router

app = FastAPI(
    title="PC Parts AI Service",
    version="1.0.0",
    description="AI service tư vấn linh kiện máy tính sử dụng Llama Frog qua Ollama"
)

app.include_router(
    health_router,
    prefix="/api",
    tags=["Health"]
)

app.include_router(
    chat_router,
    prefix="/api/ai",
    tags=["AI Chat"]
)
