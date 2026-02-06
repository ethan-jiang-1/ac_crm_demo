"""Application configuration."""
# TRACE: AICTXT-001 Config Contract
import os
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """App settings loaded from environment."""
    
    # Database
    DATABASE_URL: str = "postgresql://localhost/crm_dev"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # JWT
    JWT_SECRET: str = "dev-secret-key-change-in-production"
    JWT_ALGORITHM: str = "HS256"
    JWT_EXPIRE_HOURS: int = 24
    
    # Logging
    LOG_DIR: str = "logs/dev"
    
    # Environment
    ENV: str = "dev"
    DEBUG: bool = True
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
