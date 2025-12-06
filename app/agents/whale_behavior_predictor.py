"""
Agent 2: Whale Behavior Predictor
Prédit les actions des wallets à fort impact (whales)
"""
import random
from typing import List, Dict, Any
from app.models.agent import WhaleBehaviorResponse, WhalePrediction


class WhaleBehaviorPredictor:
    """
    Agent qui analyse et prédit le comportement des whales

    Comportements prédits:
    - accumulation: Achat progressif
    - distribution: Vente progressive
    - holding: Position stable
    - strategic_move: Mouvement coordonné suspect

    NOTE: Résultats MOCKÉS - l'agent réel est un endpoint externe
    """

    def __init__(self):
        self.name = "Whale Behavior Predictor"

    async def predict(self, wallet_features: List[Dict[str, Any]]) -> WhaleBehaviorResponse:
        """
        Prédit le comportement des whales

        Args:
            wallet_features: Liste des features des wallets (whales uniquement)

        Returns:
            WhaleBehaviorResponse avec les prédictions (MOCKÉES)
        """
        # Filtrer les whales
        whales = [w for w in wallet_features if w.get("is_whale", False)]

        # MOCK: Simulation des prédictions
        behaviors = ["accumulation", "distribution", "holding", "strategic_move"]
        predictions = []

        for whale in whales[:5]:  # Top 5 whales
            behavior = random.choice(behaviors)
            confidence = round(random.uniform(0.60, 0.95), 2)

            predictions.append(WhalePrediction(
                wallet_id=whale["wallet_id"][:10] + "...",
                predicted_behavior=behavior,
                confidence=confidence,
                probability_sell_next_24h=round(random.uniform(0.1, 0.9), 2),
                estimated_impact=random.choice(["low", "medium", "high", "critical"]),
                pattern_detected=self._get_pattern(behavior),
            ))

        # Sentiment global des whales
        accumulating = sum(1 for p in predictions if p.predicted_behavior == "accumulation")
        distributing = sum(1 for p in predictions if p.predicted_behavior == "distribution")

        if accumulating > distributing:
            overall_sentiment = "bullish"
        elif distributing > accumulating:
            overall_sentiment = "bearish"
        else:
            overall_sentiment = "neutral"

        warning = None
        if overall_sentiment == "bearish":
            warning = "Forte probabilité de dump par les whales dans les prochaines 6 heures"

        return WhaleBehaviorResponse(
            whales_tracked=len(whales),
            predictions=predictions,
            overall_sentiment=overall_sentiment,
            risk_score=round(random.uniform(30, 90), 1),
            warning=warning,
            timestamp="",
        )

    def _get_pattern(self, behavior: str) -> str:
        """Obtenir la description du pattern typique"""
        patterns = {
            "accumulation": "Augmentation constante des positions sur 48h, flux sortant minimal",
            "distribution": "Vente progressive via multiples transactions pour minimiser le slippage",
            "holding": "Wallet inactif pendant 72h+, aucun mouvement significatif",
            "strategic_move": "Pattern de transaction inhabituel, coordination potentielle détectée",
        }
        return patterns.get(behavior, "Pattern inconnu")
