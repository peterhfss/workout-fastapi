from typing import Annotated

from pydantic import PostgresDsn, UrlConstraints, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

AsyncPostgresDsn = Annotated[
    PostgresDsn,
    UrlConstraints(allowed_schemes=["postgresql+asyncpg"], host_required=True),
]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")
    DATABASE_URL: AsyncPostgresDsn

    @field_validator("DATABASE_URL")
    @classmethod
    def require_db_name(cls, v: PostgresDsn) -> PostgresDsn:
        if not v.path or len(v.path) <= 1:
            raise ValueError("Informe o nome do banco no path da URL")
        return v
