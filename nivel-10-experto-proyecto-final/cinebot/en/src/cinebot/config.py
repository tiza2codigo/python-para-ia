"""CineBot settings: environment variables and the .env file."""

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_prefix="CINEBOT_", env_file=".env")

    model_path: str = "models/rating.joblib"
    ollama_model: str = "llama3.2:3b"
    log_level: str = "INFO"
    mode: str = "ollama"


settings = Settings()
