"""
Agent 5: Governance Sentiment Predictor
Prédit les résultats de votes de gouvernance basés sur les mouvements de tokens
"""
import random
from typing import List, Dict, Any
from app.models.agent import GovernanceResponse, WhalePosition


class GovernanceSentimentPredictor:
    """
    Agent qui prédit les sentiments et résultats de gouvernance

    Analyse:
    - Mouvements des tokens de gouvernance
    - Positions des whales
    - Pouvoir de vote agrégé

    Résultats prédits:
    - PASS: La proposition passera
    - REJECT: La proposition sera rejetée
    - UNCERTAIN: Résultat incertain

    NOTE: Résultats MOCKÉS - l'agent réel est un endpoint externe
    """

    def __init__(self):
        self.name = "Governance Sentiment Predictor"

    async def predict(
        self,
        wallet_features: List[Dict[str, Any]],
        governance_token: str = "QGOV"
    ) -> GovernanceResponse:
        """
        Prédit le sentiment de gouvernance et les résultats de vote

        Args:
            wallet_features: Features des wallets détenant des tokens de gouvernance
            governance_token: Nom du token de gouvernance

        Returns:
            GovernanceResponse avec les prédictions (MOCKÉES)
        """
        # MOCK: Simulation des positions des whales
        whale_positions = []
        for i in range(random.randint(3, 8)):
            action = random.choice(["accumulating", "distributing", "holding"])
            voting_power = round(random.uniform(0.5, 15.0), 2)  # % du supply total

            whale_positions.append(WhalePosition(
                wallet_id=f"WHALE_{i+1}",
                action=action,
                voting_power_pct=voting_power,
                tokens_held=round(voting_power * 1_000_000, 0),  # Mock supply = 100M
                recent_change_pct=round(random.uniform(-20, 20), 1),
            ))

        # Calculer la prédiction de vote
        accumulating_power = sum(w.voting_power_pct for w in whale_positions if w.action == "accumulating")
        distributing_power = sum(w.voting_power_pct for w in whale_positions if w.action == "distributing")
        total_tracked_power = sum(w.voting_power_pct for w in whale_positions)

        # Résultat prédit
        if accumulating_power > distributing_power * 1.5:
            predicted_outcome = "PASS"
            confidence = round(min(0.95, 0.65 + (accumulating_power / 100)), 2)
        elif distributing_power > accumulating_power * 1.5:
            predicted_outcome = "REJECT"
            confidence = round(min(0.95, 0.65 + (distributing_power / 100)), 2)
        else:
            predicted_outcome = "UNCERTAIN"
            confidence = round(random.uniform(0.40, 0.60), 2)

        return GovernanceResponse(
            governance_token=governance_token,
            whale_positions=whale_positions,
            total_whales_tracked=len(whale_positions),
            total_voting_power_tracked_pct=round(total_tracked_power, 2),
            accumulating_power_pct=round(accumulating_power, 2),
            distributing_power_pct=round(distributing_power, 2),
            predicted_outcome=predicted_outcome,
            confidence=confidence,
            sentiment=self._get_sentiment(predicted_outcome),
            recommendation=self._get_recommendation(predicted_outcome, confidence),
            next_proposal_eta=f"{random.randint(1, 48)} heures",
            timestamp="",
        )

    def _get_sentiment(self, outcome: str) -> str:
        """Obtenir la description du sentiment"""
        sentiments = {
            "PASS": "Haussier - Support fort des détenteurs de tokens majeurs",
            "REJECT": "Baissier - Whales distribuent avant le vote",
            "UNCERTAIN": "Neutre - Signaux mixtes des parties prenantes",
        }
        return sentiments.get(outcome, "Inconnu")

    def _get_recommendation(self, outcome: str, confidence: float) -> str:
        """Obtenir une recommandation actionnable"""
        if outcome == "PASS" and confidence > 0.75:
            return "Forte probabilité de passage. Envisager de se positionner en conséquence."
        elif outcome == "REJECT" and confidence > 0.75:
            return "Probable rejet. Les whales pourraient sortir - surveiller de près."
        else:
            return "Résultat incertain. Attendre plus de données avant d'agir."
