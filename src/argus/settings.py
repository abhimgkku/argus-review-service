from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
        frozen=True,
    )

    app_name: str = "argus-review-service"

    llm_provider: Literal["fake", "ollama"] = "ollama"

    llm_model: Literal["qwen2.5-coder:3b"] = "qwen2.5-coder:3b"

    llm_temperature: float = Field(
        default=0.0,
        ge=0.0,
        le=2.0,
    )

    llm_max_tokens: int = Field(
        default=512,
        ge=1,
        le=2048,
    )

    llm_timeout: float = Field(
        default=180.0,
        gt=0,
    )
