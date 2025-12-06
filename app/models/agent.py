"""
Agent Response Models
Modèles pour les réponses des agents IA (mockées)
"""
from typing import List, Dict, Any, Optional
from pydantic import BaseModel


class AgentResponse(BaseModel):
    """Modèle de base pour la réponse d'un agent"""
    agent_name: str
    status: str = "mocked"  # "mocked" ou "real"
    timestamp: str


class EmotionalNetworkResponse(AgentResponse):
    """Réponse de l'Emotional Network Agent"""
    agent_name: str = "Emotional Network Agent"
    dominant_emotion: str  # panic, euphoria, stress, accumulation, neutral
    emotion_score: int  # 0-100
    emotion_breakdown: Dict[str, int]
    network_pressure: float
    volatility_index: float
    whale_activity_detected: bool
    interpretation: str
    risk_level: str  # LOW, MEDIUM, HIGH, CRITICAL


class WhalePrediction(BaseModel):
    """Prédiction pour un whale"""
    wallet_id: str
    predicted_behavior: str  # accumulation, distribution, holding, strategic_move
    confidence: float  # 0-1
    probability_sell_next_24h: float
    estimated_impact: str  # low, medium, high, critical
    pattern_detected: str


class WhaleBehaviorResponse(AgentResponse):
    """Réponse du Whale Behavior Predictor"""
    agent_name: str = "Whale Behavior Predictor"
    whales_tracked: int
    predictions: List[WhalePrediction]
    overall_sentiment: str  # bullish, bearish, neutral
    risk_score: float
    warning: Optional[str] = None


class SuspiciousWallet(BaseModel):
    """Wallet suspect détecté"""
    wallet_id: str
    threat_type: str  # bot_network, sybil_attack, wash_trading, coordinated_dump
    risk_score: float
    confidence: float
    indicators: List[str]
    connected_wallets: int
    age_hours: int
    recommended_action: str


class ShadowWalletResponse(AgentResponse):
    """Réponse du Shadow Wallet Detector"""
    agent_name: str = "Shadow Wallet Detector"
    suspicious_wallets: List[SuspiciousWallet]
    total_suspicious: int
    network_threat_level: str  # LOW, MEDIUM, HIGH, CRITICAL
    avg_risk_score: float
    clusters_detected: int
    warning: Optional[str] = None


class Scenario(BaseModel):
    """Scénario de simulation"""
    scenario_id: str
    horizon_ticks: int
    risk_type: str  # safe, asset_loss, deadlock, re-entrancy, overflow, unauthorized_access
    risk_score: int
    probability: float
    description: str
    mitigation: Optional[str] = None


class HorizonSimulation(BaseModel):
    """Simulation pour un horizon temporel"""
    horizon_ticks: int
    scenarios_explored: int
    scenarios: List[Scenario]
    highest_risk_scenario: Scenario
    safe_probability: float


class MultiverseResponse(AgentResponse):
    """Réponse du Multiverse Simulator"""
    agent_name: str = "Multiverse Simulator"
    contract_index: int
    simulations: List[HorizonSimulation]
    total_scenarios_explored: int
    max_risk_score: int
    avg_risk_score: float
    overall_safety: str  # SAFE, MODERATE_RISK, HIGH_RISK, CRITICAL_RISK
    critical_warning: Optional[str] = None


class WhalePosition(BaseModel):
    """Position d'un whale en gouvernance"""
    wallet_id: str
    action: str  # accumulating, distributing, holding
    voting_power_pct: float
    tokens_held: float
    recent_change_pct: float


class GovernanceResponse(AgentResponse):
    """Réponse du Governance Sentiment Predictor"""
    agent_name: str = "Governance Sentiment Predictor"
    governance_token: str
    whale_positions: List[WhalePosition]
    total_whales_tracked: int
    total_voting_power_tracked_pct: float
    accumulating_power_pct: float
    distributing_power_pct: float
    predicted_outcome: str  # PASS, REJECT, UNCERTAIN
    confidence: float
    sentiment: str
    recommendation: str
    next_proposal_eta: str


class CascadingEffect(BaseModel):
    """Effet en cascade prédit"""
    effect: str
    probability: float
    estimated_additional_impact_pct: float


class PredictedImpact(BaseModel):
    """Impact prédit"""
    price_impact_pct: float
    liquidity_impact_pct: float
    network_stress_score: float
    impact_level: str  # LOW, MEDIUM, HIGH, CRITICAL


class HistoricalComparison(BaseModel):
    """Comparaison historique"""
    similar_events_found: int
    avg_recovery_time_min: int
    worst_case_impact_pct: float
    best_case_impact_pct: float


class FuturesImpactResponse(AgentResponse):
    """Réponse du Futures Impact Analyzer"""
    agent_name: str = "Futures Impact Analyzer"
    transaction_details: Dict[str, Any]
    predicted_impact: PredictedImpact
    cascading_effects: List[CascadingEffect]
    historical_comparison: HistoricalComparison
    risk_assessment: str
    recommendation: str
