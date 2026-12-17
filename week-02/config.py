"""Configuration is inspected locally before any provider network call."""
import os
from dataclasses import dataclass

MAX_MESSAGE_CHARS = 2000
MAX_HISTORY_TURNS = 5

@dataclass(frozen=True)
class Settings:
    mode: str
    openai_api_key: str | None
    gemini_api_key: str | None
    openai_model: str
    gemini_model: str

def load_settings() -> Settings:
    mode = os.getenv("CHAT_MODE", "mock").strip().lower()
    if mode not in {"mock", "live"}:
        raise ValueError("CHAT_MODE must be either 'mock' or 'live'.")
    return Settings(
        mode=mode,
        openai_api_key=os.getenv("OPENAI_API_KEY"),
        gemini_api_key=os.getenv("GEMINI_API_KEY"),
        openai_model=os.getenv("OPENAI_MODEL", "gpt-5.4-mini"),
        gemini_model=os.getenv("GEMINI_MODEL", "gemini-2.5-flash"),
    )

def validate_live_credentials(provider: str, settings: Settings) -> str:
    """Return a configured key or raise a clear local error; performs no I/O."""
    keys = {"openai": settings.openai_api_key, "gemini": settings.gemini_api_key}
    if provider not in keys:
        raise ValueError(f"Unknown provider: {provider}")
    key = keys[provider]
    if not key:
        env_name = "OPENAI_API_KEY" if provider == "openai" else "GEMINI_API_KEY"
        raise RuntimeError(
            f"Missing credentials: set {env_name} before selecting live mode. "
            "No network request was made."
        )
    return key
