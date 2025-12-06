"""
Agent 3: Shadow Wallet Detector
Détecte les wallets suspects (bots, farms, manipulations, attaques)
"""
import random
from typing import List, Dict, Any
from app.models.agent import ShadowWalletResponse, SuspiciousWallet


class ShadowWalletDetector:
    """
    Agent qui détecte les wallets fantômes/suspects

    Types de menaces:
    - bot_network: Réseau de bots coordonnés
    - sybil_attack: Attaque Sybil (multiples identités)
    - wash_trading: Trading wash (faux volume)
    - coordinated_dump: Dump coordonné

    NOTE: Résultats MOCKÉS - l'agent réel est un endpoint externe
    """

    def __init__(self):
        self.name = "Shadow Wallet Detector"

    async def detect(
        self,
        wallet_features: List[Dict[str, Any]],
        clustering_data: Dict[str, Any]
    ) -> ShadowWalletResponse:
        """
        Détecte les wallets suspects

        Args:
            wallet_features: Features de tous les wallets
            clustering_data: Données de clustering/graphe

        Returns:
            ShadowWalletResponse avec les détections (MOCKÉES)
        """
        # MOCK: Simulation de détection
        threat_types = ["bot_network", "sybil_attack", "wash_trading", "coordinated_dump"]

        suspicious_wallets = []
        num_suspicious = random.randint(1, 5)

        for _ in range(num_suspicious):
            wallet = random.choice(wallet_features)
            threat = random.choice(threat_types)
            risk_score = round(random.uniform(60, 99), 1)

            suspicious_wallets.append(SuspiciousWallet(
                wallet_id=wallet["wallet_id"][:10] + "...",
                threat_type=threat,
                risk_score=risk_score,
                confidence=round(random.uniform(0.70, 0.95), 2),
                indicators=self._get_indicators(threat),
                connected_wallets=random.randint(2, 15),
                age_hours=random.randint(1, 72),
                recommended_action=self._get_recommendation(threat, risk_score),
            ))

        # Trier par score de risque
        suspicious_wallets.sort(key=lambda x: x.risk_score, reverse=True)

        # Niveau de menace du réseau
        avg_risk = sum(w.risk_score for w in suspicious_wallets) / len(suspicious_wallets) if suspicious_wallets else 0

        warning = None
        if avg_risk > 75:
            warning = "Réseau de bots actif détecté - surveillance recommandée"

        return ShadowWalletResponse(
            suspicious_wallets=suspicious_wallets,
            total_suspicious=len(suspicious_wallets),
            network_threat_level=self._get_threat_level(avg_risk),
            avg_risk_score=round(avg_risk, 1),
            clusters_detected=random.randint(1, 3),
            warning=warning,
            timestamp="",
        )

    def _get_indicators(self, threat_type: str) -> List[str]:
        """Obtenir les indicateurs de menace"""
        indicators_map = {
            "bot_network": [
                "Plusieurs wallets créés en moins de 60s",
                "Patterns de transaction identiques sur 10+ wallets",
                "Flux de transactions circulaires détecté",
            ],
            "sybil_attack": [
                "Même IP pour 15+ créations de wallets",
                "Distribution coordonnée d'assets",
                "Montants de transactions uniformes",
            ],
            "wash_trading": [
                "Auto-transferts entre 5 wallets dans les 10 derniers blocs",
                "Inflation artificielle du volume détectée",
                "Pattern de manipulation de prix",
            ],
            "coordinated_dump": [
                "5+ whales vendant simultanément",
                "Accumulation pré-dump par wallets connectés",
                "Retrait de market maker détecté",
            ],
        }
        return indicators_map.get(threat_type, ["Indicateurs inconnus"])

    def _get_recommendation(self, threat_type: str, risk_score: float) -> str:
        """Obtenir la recommandation basée sur la menace"""
        if risk_score > 85:
            return f"URGENT: Bloquer les wallets immédiatement. {threat_type.replace('_', ' ').title()} confirmé."
        elif risk_score > 70:
            return f"Surveiller de près. {threat_type.replace('_', ' ').title()} probable en cours."
        else:
            return f"Investiguer davantage. {threat_type.replace('_', ' ').title()} potentiel détecté."

    def _get_threat_level(self, avg_risk: float) -> str:
        """Déterminer le niveau de menace global"""
        if avg_risk > 80:
            return "CRITICAL"
        elif avg_risk > 65:
            return "HIGH"
        elif avg_risk > 45:
            return "MEDIUM"
        else:
            return "LOW"
