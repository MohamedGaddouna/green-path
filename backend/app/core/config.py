from pydantic_settings import BaseSettings
import os
from typing import Optional


class Settings(BaseSettings):
    """Application configuration settings."""
    
    # Core
    APP_NAME: str = "GreenPath"
    DEBUG: bool = True
    VERSION: str = "0.1.0"
    
    # Database
    DATABASE_URL: str = os.getenv(
        "DATABASE_URL",
        "postgresql://greenpath:greenpath@localhost:5432/greenpath"
    )
    
    # API Keys
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-prod")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS
    ALLOWED_ORIGINS: list = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]
    
    # External APIs
    CARBON_API_KEY: Optional[str] = os.getenv("CARBON_API_KEY")
    MAPS_API_KEY: Optional[str] = os.getenv("MAPS_API_KEY")
    
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
