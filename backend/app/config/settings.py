from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "PaperMentor API"
    debug: bool = False
    database_url: str = "sqlite:///./papermentor.db"
    max_upload_size_mb: int = 20
    jwt_secret: str = "change-me"
    jwt_algorithm: str = "HS256"
    openai_api_key: str | None = None
    openai_model: str = "gpt-4.1-mini"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
