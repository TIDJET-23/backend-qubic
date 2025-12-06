"""
Agent 1: Emotional Network Agent
Détecte l'état émotionnel global du réseau Qubic
"""
import random
from typing import Dict, Any
from app.models.agent import EmotionalNetworkResponse


class EmotionalNetworkAgent:
    """
    Agent qui mesure l'état émotionnel du réseau

    États détectés:
    - panic: Ventes massives, retraits rapides
    - euphoria: Achats massifs, accumulation forte
    - stress: Ventes modérées, inquiétude
    - accumulation: Achats progressifs par les whales
    - neutral: Conditions équilibrées

    NOTE: Résultats MOCKÉS - l'agent réel est un endpoint externe
    """

    def __init__(self):
        self.name = "Emotional Network Agent"

    async def analyze(self, network_features: Dict[str, Any]) -> EmotionalNetworkResponse:
        """
        Analyse l'état émotionnel du réseau

        Args:
            network_features: Features extraites par le Feature Builder

        Returns:
            EmotionalNetworkResponse avec l'analyse complète (MOCKÉE)
        """
        # MOCK: Simulation de la réponse de l'agent externe
        emotions = ["panic", "euphoria", "stress", "accumulation", "neutral"]
        emotion_scores = {
            "panic": random.randint(0, 100),
            "euphoria": random.randint(0, 100),
            "stress": random.randint(0, 100),
            "accumulation": random.randint(0, 100),
            "neutral": random.randint(0, 100),
        }

        # Émotion dominante
        dominant_emotion = max(emotion_scores.items(), key=lambda x: x[1])

        return EmotionalNetworkResponse(
            dominant_emotion=dominant_emotion[0],
            emotion_score=dominant_emotion[1],
            emotion_breakdown=emotion_scores,
            network_pressure=round(random.uniform(-15.0, 15.0), 2),
            volatility_index=round(random.uniform(0, 100), 2),
            whale_activity_detected=random.choice([True, False]),
            interpretation=self._get_interpretation(dominant_emotion[0]),
            risk_level=self._get_risk_level(dominant_emotion[0], dominant_emotion[1]),
            timestamp="",
        )

    def _get_interpretation(self, emotion: str) -> str:
        """Obtenir l'interprétation humaine de l'émotion"""
        interpretations = {
            "panic": "Ventes massives détectées. Les wallets majeurs retirent 10-20% de leurs fonds rapidement.",
            "euphoria": "Forte pression acheteuse. Le réseau montre des signes d'accumulation et de sentiment haussier.",
            "stress": "Pression vendeuse modérée. Certains wallets réduisent leurs positions prudemment.",
            "accumulation": "Les whales et institutions accumulent. Calme avant un potentiel mouvement haussier.",
            "neutral": "Conditions de marché équilibrées. Aucun biais directionnel fort détecté.",
        }
        return interpretations.get(emotion, "État émotionnel inconnu")

    def _get_risk_level(self, emotion: str, score: int) -> str:
        """Déterminer le niveau de risque basé sur l'émotion et le score"""
        if emotion == "panic" and score > 70:
            return "CRITICAL"
        elif emotion in ["panic", "stress"] and score > 50:
            return "HIGH"
        elif emotion == "euphoria" and score > 80:
            return "MEDIUM"  # Sur-euphorie peut être risqué
        else:
            return "LOW"
