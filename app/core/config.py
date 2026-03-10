import os
from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )
    
    DATABASE_URL: str = os.getenv("DATABASE_URL")
    
    APP_NAME: str = "Webhook Delivery system"
    DEBUG: bool = os.getenv("DEBUG")
    
    WORKER_POLL_INTERVAL: int = 5
    MAX_DELIVERY_ATTEMPTS: int = 5
    DELIVERY_LEASE_SECONDS: int = 30
    
    DELIVERY_TIMEOUT_SECONDS: int = 10
    INITIAL_BACKOFF_SECONDS: int = 5


@lru_cache()
def get_settings():
    return Settings()