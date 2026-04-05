from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

_BACKEND_DIR = Path(__file__).resolve().parent


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=_BACKEND_DIR / ".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    GITHUB_PAT: str = ""

    @field_validator("GITHUB_PAT", mode="before")
    @classmethod
    def strip_github_pat(cls, v: object) -> str:
        if v is None:
            return ""
        return str(v).strip()


settings = Settings()
