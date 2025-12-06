"""
Emotional Network Agent
Detects global network emotional state: panic, euphoria, stress, accumulation
"""
import random
from typing import Dict, Any


class EmotionalNetworkAgent:
    """
    Agent 1: Emotional Network Agent

    Objective: Measure the global emotional state of the Qubic network
    by analyzing aggregated wallet behaviors.

    Identifies phases: panic, euphoria, stress, accumulation

    NOTE: Results are MOCKED - agents are external endpoints
    """

    def __init__(self):
        self.name = "Emotional Network Agent"

    async def analyze(self, network_features: Dict[str, Any]) -> Dict[str, Any]:
        """
        Analyze network emotional state

        Args:
            network_features: Features from Feature Builder

        Returns:
            Mocked analysis result (real agent is external)
        """

        # MOCK: Simulate external agent response
        emotions = ["panic", "euphoria", "stress", "accumulation", "neutral"]
        emotion_scores = {
            "panic": random.randint(0, 100),
            "euphoria": random.randint(0, 100),
            "stress": random.randint(0, 100),
            "accumulation": random.randint(0, 100),
            "neutral": random.randint(0, 100),
        }

        # Dominant emotion
        dominant_emotion = max(emotion_scores.items(), key=lambda x: x[1])

        # Mock detailed analysis
        analysis = {
            "agent": self.name,
            "status": "mocked",  # Indicates this is a mock response
            "dominant_emotion": dominant_emotion[0],
            "emotion_score": dominant_emotion[1],
            "emotion_breakdown": emotion_scores,
            "network_pressure": round(random.uniform(-15.0, 15.0), 2),
            "volatility_index": round(random.uniform(0, 100), 2),
            "whale_activity_detected": random.choice([True, False]),
            "interpretation": self._get_interpretation(dominant_emotion[0]),
            "risk_level": self._get_risk_level(dominant_emotion[0], dominant_emotion[1]),
        }

        return analysis

    def _get_interpretation(self, emotion: str) -> str:
        """Get human-readable interpretation"""
        interpretations = {
            "panic": "Widespread selling detected. Major wallets are withdrawing 10-20% of funds rapidly.",
            "euphoria": "Strong buying pressure. Network shows signs of accumulation and bullish sentiment.",
            "stress": "Moderate selling pressure. Some wallets reducing positions cautiously.",
            "accumulation": "Whales and institutions are accumulating. Quiet before potential upward movement.",
            "neutral": "Balanced market conditions. No strong directional bias detected.",
        }
        return interpretations.get(emotion, "Unknown emotional state")

    def _get_risk_level(self, emotion: str, score: int) -> str:
        """Determine risk level based on emotion and score"""
        if emotion == "panic" and score > 70:
            return "CRITICAL"
        elif emotion in ["panic", "stress"] and score > 50:
            return "HIGH"
        elif emotion == "euphoria" and score > 80:
            return "MEDIUM"  # Over-euphoria can be risky
        else:
            return "LOW"
