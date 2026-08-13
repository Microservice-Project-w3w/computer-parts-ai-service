import requests
from app.core.config import settings

class LlamaService:
    def __init__(self):
        print(f"Connecting to Ollama with model: {settings.model_name}")

    def chat(self, question: str) -> str:
        messages = [
            {
                "role": "system",
                "content": (
                    "Bạn là trợ lý AI chuyên tư vấn "
                    "linh kiện máy tính. "
                    "Hãy trả lời bằng tiếng Việt, "
                    "dễ hiểu, chính xác và ngắn gọn. "
                    "Nếu không chắc chắn, hãy nói rõ "
                    "thay vì tự bịa thông tin."
                )
            },
            {
                "role": "user",
                "content": question
            }
        ]

        payload = {
            "model": settings.model_name,
            "messages": messages,
            "stream": False,
            "options": {
                "temperature": settings.model_temperature,
                "num_predict": settings.model_max_tokens,
                "num_ctx": settings.model_context_size,
                "num_thread": settings.model_threads
            }
        }

        try:
            response = requests.post(settings.ollama_url, json=payload)
            response.raise_for_status()
            data = response.json()
            return data["message"]["content"]
        except Exception as e:
            print(f"Error calling Ollama API: {e}")
            raise e

llama_service = LlamaService()
