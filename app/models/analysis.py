"""
Analysis Result Models
Modèles pour les résultats d'analyse du système
"""
from typing import Dict, Any, List, Optional
from pydantic import BaseModel
from datetime import datetime


class NetworkFeatures(BaseModel):
    """Features du réseau global"""
    tick: int
    timestamp: datetime
    total_balance: int
    total_assets: int
    wallets_tracked: int
    whale_count: int
    sentiment: str  # panic, euphoria, stress, accumulation, neutral
    network_pressure: float
    network_trend: str  # up, down, stable
    graph_nodes: int
    graph_edges: int


class WalletFeatures(BaseModel):
    """Features d'un wallet individuel"""
    wallet_id: str
    current_balance: int
    balance_delta: int
    balance_percent_change: float
    balance_trend: str  # up, down, stable
    assets_owned_count: int
    assets_possessed_count: int
    assets_issued_count: int
    asset_volatility: float
    activity_score: float
    is_whale: bool
    timestamp: datetime


class OverallRisk(BaseModel):
    """Évaluation du risque global"""
    overall_score: float  # 0-100
    risk_level: str  # LOW, MEDIUM, HIGH, CRITICAL
    risk_breakdown: Dict[str, float]  # Scores par source
    primary_threats: List[str]
    recommendation: str


class NetworkAnalysis(BaseModel):
    """Résultat complet d'une analyse réseau"""
    analysis_id: str
    timestamp: str
    network_snapshot: Dict[str, Any]
    features: Dict[str, Any]
    agent_results: Dict[str, Any]
    overall_risk: OverallRisk
    webhooks_sent: List[Dict[str, Any]]
    processing_time_ms: int
