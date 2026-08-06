from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Agent Hub API"
    app_env: str = "development"
    openai_api_key: str | None = None
    knowledge_embedding_model: str = "text-embedding-3-small"
    knowledge_top_k: int = 5

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
