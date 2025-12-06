"""
Agent 6: Futures Impact Analyzer
Prédit l'impact d'une transaction potentielle AVANT qu'elle ne se produise
"""
import random
from typing import Dict, Any, List
from app.models.agent import (
    FuturesImpactResponse,
    PredictedImpact,
    CascadingEffect,
    HistoricalComparison
)


class FuturesImpactAnalyzer:
    """
    Agent qui estime l'impact d'une transaction importante avant son exécution

    Analyse:
    - Impact sur le prix
    - Impact sur la liquidité
    - Stress du réseau
    - Effets en cascade

    Types de transactions:
    - sell: Vente
    - buy: Achat
    - transfer: Transfert

    NOTE: Résultats MOCKÉS - l'agent réel est un endpoint externe
    """

    def __init__(self):
        self.name = "Futures Impact Analyzer"

    async def analyze_impact(
        self,
        transaction_type: str,
        amount: float,
        wallet_id: str,
        network_features: Dict[str, Any]
    ) -> FuturesImpactResponse:
        """
        Analyse l'impact potentiel d'une transaction future

        Args:
            transaction_type: Type de transaction (sell, buy, transfer)
            amount: Montant de la transaction
            wallet_id: ID du wallet source
            network_features: État actuel du réseau

        Returns:
            FuturesImpactResponse avec l'analyse d'impact (MOCKÉE)
        """
        # MOCK: Calcul des scores d'impact simulés
        if transaction_type == "sell":
            price_impact_pct = round(random.uniform(-25, 10), 2)
        else:
            price_impact_pct = round(random.uniform(-5, 15), 2)

        liquidity_impact_pct = round(random.uniform(-30, 5), 2)
        network_stress_score = round(random.uniform(0, 100), 1)

        # Impact prédit
        predicted_impact = PredictedImpact(
            price_impact_pct=price_impact_pct,
            liquidity_impact_pct=liquidity_impact_pct,
            network_stress_score=network_stress_score,
            impact_level=self._get_impact_level(abs(price_impact_pct), network_stress_score),
        )

        # Effets en cascade
        cascading_effects = self._get_cascading_effects(transaction_type, amount, price_impact_pct)

        # Comparaison historique
        similar_events = random.randint(2, 10)
        avg_recovery_time = random.randint(10, 180)  # minutes

        historical_comparison = HistoricalComparison(
            similar_events_found=similar_events,
            avg_recovery_time_min=avg_recovery_time,
            worst_case_impact_pct=round(price_impact_pct * 1.5, 2),
            best_case_impact_pct=round(price_impact_pct * 0.5, 2),
        )

        return FuturesImpactResponse(
            transaction_details={
                "type": transaction_type,
                "amount": amount,
                "wallet_id": wallet_id[:10] + "...",
            },
            predicted_impact=predicted_impact,
            cascading_effects=cascading_effects,
            historical_comparison=historical_comparison,
            risk_assessment=self._get_risk_assessment(predicted_impact.impact_level, cascading_effects),
            recommendation=self._get_recommendation(transaction_type, predicted_impact.impact_level, price_impact_pct),
            timestamp="",
        )

    def _get_impact_level(self, abs_price_impact: float, stress_score: float) -> str:
        """Déterminer le niveau d'impact global"""
        if abs_price_impact > 15 or stress_score > 80:
            return "CRITICAL"
        elif abs_price_impact > 8 or stress_score > 60:
            return "HIGH"
        elif abs_price_impact > 3 or stress_score > 40:
            return "MEDIUM"
        else:
            return "LOW"

    def _get_cascading_effects(self, tx_type: str, amount: float, price_impact: float) -> List[CascadingEffect]:
        """Prédire les effets en cascade"""
        effects = []

        if tx_type == "sell" and price_impact < -10:
            effects.append(CascadingEffect(
                effect="Vague de ventes paniques",
                probability=round(random.uniform(0.60, 0.90), 2),
                estimated_additional_impact_pct=round(random.uniform(-15, -5), 2),
            ))
            effects.append(CascadingEffect(
                effect="Drainage de pool de liquidité",
                probability=round(random.uniform(0.40, 0.70), 2),
                estimated_additional_impact_pct=round(random.uniform(-10, -3), 2),
            ))

        if amount > 1_000_000:
            effects.append(CascadingEffect(
                effect="Alerte whale déclenchant des ventes automatisées",
                probability=round(random.uniform(0.50, 0.80), 2),
                estimated_additional_impact_pct=round(random.uniform(-8, -2), 2),
            ))

        if tx_type == "buy" and price_impact > 5:
            effects.append(CascadingEffect(
                effect="Pression d'achat FOMO",
                probability=round(random.uniform(0.55, 0.85), 2),
                estimated_additional_impact_pct=round(random.uniform(3, 12), 2),
            ))

        # Si pas d'effets significatifs
        if not effects:
            effects.append(CascadingEffect(
                effect="Perturbation minimale du réseau",
                probability=0.95,
                estimated_additional_impact_pct=0,
            ))

        return effects

    def _get_risk_assessment(self, impact_level: str, cascading_effects: List[CascadingEffect]) -> str:
        """Générer l'évaluation du risque"""
        high_prob_effects = [e for e in cascading_effects if e.probability > 0.70]

        if impact_level == "CRITICAL":
            return "RISQUE CRITIQUE: Transaction susceptible de déclencher une perturbation de marché sévère. Effets en cascade hautement probables."
        elif impact_level == "HIGH" and high_prob_effects:
            return "RISQUE ÉLEVÉ: Impact significatif attendu avec effets en cascade probables. Recommandé de retarder ou diviser la transaction."
        elif impact_level == "MEDIUM":
            return "RISQUE MODÉRÉ: Impact notable mais gérable. Surveiller la profondeur du marché avant exécution."
        else:
            return "RISQUE FAIBLE: Transaction devrait s'exécuter sans problème avec perturbation minimale du marché."

    def _get_recommendation(self, tx_type: str, impact_level: str, price_impact: float) -> str:
        """Obtenir une recommandation actionnable"""
        if impact_level == "CRITICAL":
            return "ARRÊT: Ne pas exécuter. Diviser en transactions plus petites sur 24-48 heures."
        elif impact_level == "HIGH":
            return "PRUDENCE: Envisager de diviser la transaction en 3-5 ordres plus petits. Utiliser la stratégie TWAP."
        elif impact_level == "MEDIUM":
            return "PROCÉDER AVEC SOIN: Exécuter pendant les périodes de haute liquidité. Surveiller la profondeur du carnet d'ordres."
        else:
            return "SÛR POUR EXÉCUTION: Impact de la transaction dans une plage acceptable."
