
import os
from pathlib import Path

from dotenv import load_dotenv

# Project root directory
BASE_DIR = Path(__file__).resolve().parent

# Load environment variables
load_dotenv(BASE_DIR / ".env")


class Settings:
    """Central configuration for the AI agent."""

    # Application
    APP_NAME: str = os.getenv(
        "APP_NAME",
        "Universal Domain-Specific AI Agent"
    )

    APP_ENV: str = os.getenv("APP_ENV", "development")

    # AI Provider
    AI_PROVIDER: str = os.getenv("AI_PROVIDER", "groq").lower()

    # Groq
    GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")
    GROQ_MODEL: str = os.getenv(
        "GROQ_MODEL",
        "openai/gpt-oss-20b"
    )

    # Claude
    ANTHROPIC_API_KEY: str = os.getenv(
        "ANTHROPIC_API_KEY",
        ""
    )

    CLAUDE_MODEL: str = os.getenv(
        "CLAUDE_MODEL",
        "claude-sonnet-4-5"
    )

    # Agent
    MAX_TOKENS: int = int(os.getenv("MAX_TOKENS", "2000"))
    MAX_TOOL_CALLS: int = int(os.getenv("MAX_TOOL_CALLS", "5"))
    TEMPERATURE: float = float(os.getenv("TEMPERATURE", "0.3"))

    # Spend Controls
    MAX_COST_PER_RUN: float = float(
        os.getenv("MAX_COST_PER_RUN", "0.01")
    )

    MAX_COST_PER_SESSION: float = float(
        os.getenv("MAX_COST_PER_SESSION", "0.05")
    )

    # Session
    SESSION_STORAGE: Path = BASE_DIR / os.getenv(
        "SESSION_STORAGE",
        "sessions"
    )

    @classmethod
    def validate(cls):
        """Validate application configuration."""

        supported_providers = ["groq", "claude"]

        if cls.AI_PROVIDER not in supported_providers:
            raise ValueError(
                f"Unsupported AI provider: {cls.AI_PROVIDER}"
            )

        if cls.AI_PROVIDER == "groq" and not cls.GROQ_API_KEY:
            print("WARNING: GROQ_API_KEY is not configured.")

        if cls.AI_PROVIDER == "claude" and not cls.ANTHROPIC_API_KEY:
            print("WARNING: ANTHROPIC_API_KEY is not configured.")

        if cls.MAX_TOKENS <= 0:
            raise ValueError("MAX_TOKENS must be greater than zero.")

        if cls.MAX_TOOL_CALLS <= 0:
            raise ValueError("MAX_TOOL_CALLS must be greater than zero.")

        if cls.MAX_COST_PER_RUN <= 0:
            raise ValueError("MAX_COST_PER_RUN must be greater than zero.")

        if cls.MAX_COST_PER_SESSION <= 0:
            raise ValueError("MAX_COST_PER_SESSION must be greater than zero.")

        if cls.TEMPERATURE < 0 or cls.TEMPERATURE > 2:
            raise ValueError("TEMPERATURE must be between 0 and 2.")

        return True


# Shared settings instance
settings = Settings()

