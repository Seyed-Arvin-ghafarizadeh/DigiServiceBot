"""Configuration management using pydantic-settings."""
from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    BOT_TOKEN: str
    CONSULTANT_USERNAME: str = "@consultant"
    DATABASE_URL: str = "sqlite:///bot.db"
    API_HOST: str = "0.0.0.0"
    API_PORT: int = 8000
    
    # Proxy settings (optional) - format: http://host:port or socks5://host:port
    PROXY_URL: Optional[str] = None
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


# Global settings instance
settings = Settings()

