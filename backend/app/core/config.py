from pydantic_settings import BaseSettings
from typing import List, Optional

class Settings(BaseSettings):
    # Database
    DATABASE_URL: str
    
    # JWT
    SECRET_KEY: str
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # OpenAI (optional)
    OPENAI_API_KEY: Optional[str] = "sk-test-key"
    
    # Firebase (optional)
    FIREBASE_CREDENTIALS_PATH: Optional[str] = None
    
    # Redis (optional)
    REDIS_URL: str = "redis://localhost:6379"
    
    # Google Cloud (optional)
    GOOGLE_APPLICATION_CREDENTIALS: Optional[str] = None
    
    # App
    DEBUG: bool = False
    CORS_ORIGINS: List[str] = ["*"]
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
