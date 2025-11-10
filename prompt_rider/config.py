"""Configuration management for Prompt Rider."""

import os
from pathlib import Path
from typing import Optional
from pydantic_settings import BaseSettings
from pydantic import Field


class Settings(BaseSettings):
    """Application settings with environment variable support."""

    # API Configuration
    anthropic_api_key: Optional[str] = Field(default=None, alias="ANTHROPIC_API_KEY")
    openai_api_key: Optional[str] = Field(default=None, alias="OPENAI_API_KEY")

    # Default LLM provider (anthropic or openai)
    default_provider: str = Field(default="anthropic", alias="PROMPT_RIDER_PROVIDER")

    # Model configuration
    anthropic_model: str = Field(default="claude-3-5-sonnet-20241022", alias="ANTHROPIC_MODEL")
    openai_model: str = Field(default="gpt-4-turbo-preview", alias="OPENAI_MODEL")

    # File storage
    saved_prompts_dir: Path = Field(default=Path("saved_prompts"))

    # Processing
    max_tokens: int = Field(default=4096)
    temperature: float = Field(default=0.7)

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
        case_sensitive = False


# Global settings instance
settings = Settings()


# Domains supported by the tool
class Domain:
    """Domain types for prompt optimization."""
    PROGRAMMING = "programming"
    DATA_ANALYSIS = "data_analysis"
    GENERAL = "general"

    ALL = [PROGRAMMING, DATA_ANALYSIS, GENERAL]

    @classmethod
    def get_display_name(cls, domain: str) -> str:
        """Get human-readable domain name."""
        names = {
            cls.PROGRAMMING: "Programming & Development",
            cls.DATA_ANALYSIS: "Data Analysis & Business",
            cls.GENERAL: "General Purpose"
        }
        return names.get(domain, domain)
