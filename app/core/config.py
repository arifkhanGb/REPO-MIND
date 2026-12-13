"""Application settings loaded from environment variables.

API keys are never hardcoded — set them in `.env` (see `.env.example`).
"""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for REPO-MIND."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        env_ignore_empty=True,
        extra="ignore",
    )

    # Application
    app_name: str = "REPO-MIND"
    app_env: str = "development"
    debug: bool = True
    # Versioned API root — future routes mount under this prefix
    api_prefix: str = "/api/v1"
    app_host: str = "127.0.0.1"
    app_port: int = 8000

    # Secrets — populate via environment / .env only (OPENAI_API_KEY, etc.)
    openai_api_key: SecretStr | None = None
    pinecone_api_key: SecretStr | None = None
    github_token: SecretStr | None = None


@lru_cache
def get_settings() -> Settings:
    """Return a cached Settings instance."""
    return Settings()


settings = get_settings()
