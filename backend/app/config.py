"""Application configuration, loaded from environment variables / .env file."""
from functools import lru_cache
from pathlib import Path
from pydantic_settings import BaseSettings, SettingsConfigDict

# Resolve .env path relative to this file, not the working directory
ENV_FILE = str(Path(__file__).parent.parent / ".env")


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=ENV_FILE, env_file_encoding="utf-8", extra="ignore")

    # Sportradar
    sportradar_api_key: str = ""
    sportradar_access_level: str = "t"   # "t" = trial, "p" = production
    sportradar_version: str = "2"
    sportradar_language: str = "en"
    sportradar_min_request_interval: float = 1.1

    # Caching (seconds)
    cache_ttl_rankings: int = 3600
    cache_ttl_schedule: int = 600
    cache_ttl_live: int = 20

    # CORS
    cors_origins: str = "*"

    @property
    def sportradar_base_url(self) -> str:
        # Base URL without locale - locale is added in the path per endpoint
        if self.sportradar_access_level == "t":
            access_label = "trial"
        else: 
            access_label = "production"

        return (
            f"https://api.sportradar.com/squash/"
            f"{access_label}/v{self.sportradar_version}"
        )

    @property
    def has_live_credentials(self) -> bool:
        return bool(self.sportradar_api_key)

    @property
    def cors_origin_list(self) -> list[str]:
        if self.cors_origins.strip() == "*":
            return ["*"]
        return [o.strip() for o in self.cors_origins.split(",") if o.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
