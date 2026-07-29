from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    app_name: str = "PaperMentor API"
    app_version: str = "0.1.0"
    environment: str = "development"

    database_url: str = "sqlite+aiosqlite:///./papermentor.db"
    secret_key: str = Field(default="change-me", min_length=8)
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 60

    max_upload_size_mb: int = 30
    allowed_file_extensions: list[str] = [".pdf"]
    allowed_origins: list[str] = ["http://localhost:3000"]

    openai_api_key: str | None = None
    openai_model: str = "gpt-5.5"
    openai_embedding_model: str = "text-embedding-3-large"

    chunk_size: int = 1400
    chunk_overlap: int = 200


@lru_cache
def get_settings() -> Settings:
    return Settings()
