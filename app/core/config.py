from __future__ import annotations

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    app_name: str = Field(default="energy-retrofit-api", alias="APP_NAME")
    app_version: str = Field(default="0.1.0", alias="APP_VERSION")
    database_url: str = Field(
        default="postgresql+psycopg://postgres:postgres@db:5432/energy_retrofit",
        alias="DATABASE_URL",
    )
    electricity_price: float = Field(default=0.25, alias="ELECTRICITY_PRICE")
    log_level: str = Field(default="INFO", alias="LOG_LEVEL")
    cors_origins: list[str] = Field(default_factory=lambda: ["*"], alias="CORS_ORIGINS")
    auto_create_tables: bool = Field(default=False, alias="AUTO_CREATE_TABLES")


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()


settings = get_settings()

