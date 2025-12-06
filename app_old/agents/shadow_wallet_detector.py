"""
Shadow Wallet Detector
Detects suspicious wallets: bots, farms, manipulations, attacks
"""
import random
from typing import Dict, Any, List


class ShadowWalletDetector:
    """
    Agent 3: Shadow Wallet Detector

    Objective: Detect phantom/suspicious wallets that may be linked to:
    - Botting
    - Farms
    - Manipulations
    - Attacks

    NOTE: Results are MOCKED - agents are external endpoints
    """

    def __init__(self):
        self.name = "Shadow Wallet Detector"

    async def detect(self, wallet_features: List[Dict[str, Any]], clustering_data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Detect shadow/suspicious wallets

        Args:
            wallet_features: All wallet features
            clustering_data: Graph clustering information

        Returns:
            Mocked detection result (real agent is external)
        """

        # MOCK: Simulate external agent response
        threat_types = ["bot_network", "sybil_attack", "wash_trading", "coordinated_dump", "clean"]

        suspicious_wallets = []
        num_suspicious = random.randint(1, 5)

        for _ in range(num_suspicious):
            wallet = random.choice(wallet_features)
            threat = random.choice(threat_types[:-1])  # Exclude "clean"
            risk_score = round(random.uniform(60, 99), 1)

            suspicious_wallets.append({
                "wallet_id": wallet["wallet_id"][:10] + "...",
                "threat_type": threat,
                "risk_score": risk_score,
                "confidence": round(random.uniform(0.70, 0.95), 2),
                "indicators": self._get_indicators(threat),
                "connected_wallets": random.randint(2, 15),
                "age_hours": random.randint(1, 72),
                "recommended_action": self._get_recommendation(threat, risk_score),
            })

        # Sort by risk score
        suspicious_wallets.sort(key=lambda x: x["risk_score"], reverse=True)

        # Network threat level
        avg_risk = sum(w["risk_score"] for w in suspicious_wallets) / len(suspicious_wallets) if suspicious_wallets else 0

        analysis = {
            "agent": self.name,
            "status": "mocked",
            "suspicious_wallets": suspicious_wallets,
            "total_suspicious": len(suspicious_wallets),
            "network_threat_level": self._get_threat_level(avg_risk),
            "avg_risk_score": round(avg_risk, 1),
            "clusters_detected": random.randint(1, 3),
            "warning": "Active bot network detected - recommend monitoring" if avg_risk > 75 else None,
        }

        return analysis

    def _get_indicators(self, threat_type: str) -> List[str]:
        """Get threat indicators"""
        indicators_map = {
            "bot_network": [
                "Multiple wallets created within 60s",
                "Identical transaction patterns across 10+ wallets",
                "Circular transaction flow detected",
            ],
            "sybil_attack": [
                "Same IP address for 15+ wallet creations",
                "Coordinated asset distribution",
                "Uniform transaction amounts",
            ],
            "wash_trading": [
                "Self-transfers between 5 wallets in last 10 blocks",
                "Artificial volume inflation detected",
                "Price manipulation pattern",
            ],
            "coordinated_dump": [
                "5+ whales selling simultaneously",
                "Pre-dump accumulation by connected wallets",
                "Market maker withdrawal detected",
            ],
        }
        return indicators_map.get(threat_type, ["Unknown indicators"])

    def _get_recommendation(self, threat_type: str, risk_score: float) -> str:
        """Get recommendation based on threat"""
        if risk_score > 85:
            return f"URGENT: Block wallets immediately. {threat_type.replace('_', ' ').title()} confirmed."
        elif risk_score > 70:
            return f"Monitor closely. Likely {threat_type.replace('_', ' ')} in progress."
        else:
            return f"Investigate further. Potential {threat_type.replace('_', ' ')} detected."

    def _get_threat_level(self, avg_risk: float) -> str:
        """Determine overall threat level"""
        if avg_risk > 80:
            return "CRITICAL"
        elif avg_risk > 65:
            return "HIGH"
        elif avg_risk > 45:
            return "MEDIUM"
        else:
            return "LOW"
