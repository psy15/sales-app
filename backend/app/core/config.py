from pydantic import BaseSettings
from typing import List, Optional

from pathlib import Path
BASE_DIR = Path(__file__).resolve().parent.parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)  # auto-create folder if missing

class Settings(BaseSettings):
    APP_NAME: str = "mini-sales"
    ENV: str = "development"
    DATABASE_URL: str = f"sqlite+aiosqlite:///{DATA_DIR / 'transcripts.db'}"
    # DATABASE_URL: str = "sqlite+aiosqlite:///./data/transcripts.db"
    OPENAI_API_KEY: Optional[str] = None
    CORS_ORIGINS: List[str] = ["*"]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()

