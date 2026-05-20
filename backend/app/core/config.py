# backend/app/core/config.py

from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import field_validator
from typing import List




class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )

    # App
    APP_TITLE: str = "CRM HCP Interaction Logger"
    APP_VERSION: str = "0.1.0"
    APP_ENV: str = "development"

    # Database
    DATABASE_URL: str

    # Groq
    GROQ_API_KEY: str

    # CORS — must be a JSON array string in .env: ["http://localhost:5173"]
    CORS_ORIGINS: List[str] = ["http://localhost:5173"]

    @property
    def is_development(self) -> bool:
        return self.APP_ENV.lower() == "development"


settings = Settings()