from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PC Parts AI Service"

    model_name: str = "viet-tutor-frog:latest"
    ollama_url: str = "http://localhost:11434/api/chat"

    model_context_size: int = 4096
    model_threads: int = 8

    model_temperature: float = 0.3
    model_max_tokens: int = 512

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )


settings = Settings()
