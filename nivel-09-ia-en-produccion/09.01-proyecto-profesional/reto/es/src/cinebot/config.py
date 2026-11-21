"""Configuración de CineBot: valores por defecto, .env y variables de entorno."""
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict

ROOT = Path(__file__).parents[2]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="CINEBOT_", env_file=ROOT / ".env")

    data_dir: Path = ROOT / "data"
    model_path: Path = ROOT / "models"
    ollama_model: str = "llama3.2:3b"
    max_messages: int = 6
    log_level: str = "INFO"


settings = Settings()
