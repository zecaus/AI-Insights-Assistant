"""Application configuration using pydantic-settings."""
import os
from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # App
    APP_NAME: str = "Secure AI Insights Assistant"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Security
    API_KEY: str = "insights-demo-key-2025"
    ALLOWED_ORIGINS: list[str] = ["http://localhost:3000", "http://localhost:5173", "http://127.0.0.1:5173"]
    
    # OpenAI
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"
    OPENAI_EMBEDDING_MODEL: str = "text-embedding-3-small"
    
    # Database
    DATABASE_URL: str = "sqlite:///./data/entertainment.db"
    
    # ChromaDB
    CHROMA_PERSIST_DIR: str = "./data/chroma_db"
    CHROMA_COLLECTION: str = "internal_documents"
    
    # Data paths
    CSV_DIR: str = "./data/csv"
    PDF_DIR: str = "./data/pdfs"
    
    # Rate limiting
    RATE_LIMIT_PER_MINUTE: int = 30
    
    model_config = {"env_file": ".env", "extra": "ignore"}


@lru_cache()
def get_settings() -> Settings:
    return Settings()
