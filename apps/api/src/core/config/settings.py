from functools import lru_cache

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    app_name: str = "StoreGard API"
    app_version: str = "0.1.0"
    environment: str = "local"
    log_level: str = "info"
    api_v1_prefix: str = "/api/v1"

    public_app_url: str = "http://localhost:3000"
    cors_origins: str = "http://localhost:3000"

    database_url: str = "postgresql://storegard:storegard@postgres:5432/storegard"
    redis_url: str = "redis://redis:6379/0"
    celery_broker_url: str = "redis://redis:6379/0"
    celery_result_backend: str = "redis://redis:6379/1"

    jwt_secret_key: str = "change-me"
    jwt_access_token_expire_minutes: int = 60

    file_storage_type: str = "local"
    local_storage_path: str = "/app/storage"

    gemini_api_key: str = ""
    email_provider: str = ""
    email_from: str = ""

    @property
    def cors_origin_list(self) -> list[str]:
        return [origin.strip() for origin in self.cors_origins.split(",") if origin.strip()]


@lru_cache
def get_settings() -> Settings:
    return Settings()
