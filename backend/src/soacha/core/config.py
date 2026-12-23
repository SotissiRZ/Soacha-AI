"""Configuration de l'application.

Toute la configuration vient des variables d'environnement (ou du fichier .env en local).
Aucun secret n'est écrit dans le code : c'est la règle « 12-factor app ».
"""

from functools import lru_cache
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_prefix="SOACHA_",
        extra="ignore",
    )

    environment: Literal["dev", "test", "prod"] = "dev"
    log_level: Literal["DEBUG", "INFO", "WARNING", "ERROR"] = "INFO"

    # PostgreSQL
    database_url: SecretStr = SecretStr("postgresql+psycopg://soacha:soacha@localhost:5433/soacha")

    # Redis (file de tâches)
    redis_url: str = "redis://localhost:6379/0"

    # Stockage objets compatible S3 (RustFS en local, voir ADR-0007)
    s3_endpoint: str = "http://localhost:9000"
    s3_access_key: SecretStr = SecretStr("soacha")
    s3_secret_key: SecretStr = SecretStr("soacha-dev-secret")
    s3_bucket: str = "soacha"


@lru_cache
def get_settings() -> Settings:
    """Renvoie la configuration, lue une seule fois puis mise en cache."""
    return Settings()
