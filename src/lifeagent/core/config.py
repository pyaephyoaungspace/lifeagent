from typing import Literal

from pydantic import SecretStr, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        str_strip_whitespace=True,
        str_min_length=1,
        hide_input_in_errors=True,
    )

    app_name: str = "LifeAgent"
    app_env: Literal["development", "production", "test"] = "development"
    ai_provider: Literal["groq"] = "groq"
    groq_model: str = "openai/gpt-oss-20b"
    groq_api_key: SecretStr

    @field_validator("groq_api_key")
    @classmethod
    def check_key(cls, value: SecretStr) -> SecretStr:
        key = value.get_secret_value().strip()
        if not key or key == "your_actual_api_key_here":
            raise ValueError("Set GROQ_API_KEY in .env")
        return SecretStr(key)
