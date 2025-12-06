"""
Application Settings
Configuration centralisée pour QUBIC AEGIS
"""
import os
from typing import Optional
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Configuration de l'application"""

    APP_NAME: str = "QUBIC AEGIS"
    APP_VERSION: str = "2.0.0"
    APP_DESCRIPTION: str = "AI Multi-Agent Predictive Security & Risk Intelligence"
    API_PREFIX: str = "/api"
    DOCS_URL: str = "/docs"
    REDOC_URL: str = "/redoc"
    QUBIC_RPC_URL: str = os.getenv("QUBIC_RPC_URL", "https://api.qubic.org")
    QUBIC_TIMEOUT: int = 30 
    N8N_WEBHOOK_URL: Optional[str] = os.getenv("N8N_WEBHOOK_URL")
    ANALYSIS_INTERVAL: float = float(os.getenv("MOCK_DATA_INTERVAL", "5.0"))
    TOP_WALLETS_COUNT: int = 50
    RISK_WHALE_THRESHOLD: float = float(os.getenv("RISK_WHALE_THRESHOLD", "50000.0"))
    RISK_BASELINE_AMOUNT: float = float(os.getenv("RISK_BASELINE_AMOUNT", "10000.0"))
    RISK_ACTIVITY_WINDOW_MINUTES: int = int(os.getenv("RISK_ACTIVITY_WINDOW_MINUTES", "10"))
    CORS_ORIGINS: list = ["*"]
    CORS_ALLOW_CREDENTIALS: bool = True
    CORS_ALLOW_METHODS: list = ["*"]
    CORS_ALLOW_HEADERS: list = ["*"]
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")

    class Config:
        case_sensitive = True
        env_file = ".env"

settings = Settings()
