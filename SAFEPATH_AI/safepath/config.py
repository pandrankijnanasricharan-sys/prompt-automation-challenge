"""Application configuration loaded from environment variables."""
from functools import lru_cache
import os
from dotenv import load_dotenv

load_dotenv()

def _as_bool(value: str, default: bool) -> bool:
    if value.strip().lower() in {"1", "true", "yes", "on"}:
        return True
    if value.strip().lower() in {"0", "false", "no", "off"}:
        return False
    return default

@lru_cache(maxsize=1)
def get_settings() -> dict:
    """Return a cached, minimal settings dictionary."""
    return {
        "google_api_key": os.getenv("GOOGLE_API_KEY", "").strip(),
        "gemini_model": os.getenv("GEMINI_MODEL", "gemini-2.5-flash").strip(),
        "demo_mode": _as_bool(os.getenv("USE_DEMO_MODE", "true"), True),
        "log_level": os.getenv("LOG_LEVEL", "INFO").upper(),
    }
