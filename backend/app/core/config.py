"""Application configuration.

TRACE: AICTXT-001 Config Contract
SUBPLAN: WS00_INFRASTRUCTURE
"""
import os
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """App settings loaded from environment."""
    
    model_config = SettingsConfigDict(
        env_file=".env",
        case_sensitive=True,
        extra="ignore"
    )
    
    # Application
    ENV: str = "dev"
    DEBUG: bool = True
    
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
    
    # Development
    SKIP_AUTH: bool = False  # 设置为 True 可跳过认证（仅开发环境）


settings = Settings()
