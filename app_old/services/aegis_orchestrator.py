"""
QUBIC AEGIS Main Orchestrator
Coordinates all agents, services, and data flow
"""
import asyncio
from typing import Dict, Any, List, Optional
from datetime import datetime

from app.services.qubic_api_client import QubicAPIClient
from app.services.feature_builder import FeatureBuilder
from app.services.n8n_webhook_service import N8NWebhookService

from app.agents.emotional_network_agent import EmotionalNetworkAgent
from app.agents.whale_behavior_predictor import WhaleBehaviorPredictor
from app.agents.shadow_wallet_detector import ShadowWalletDetector
from app.agents.multiverse_simulator import MultiverseSimulator
from app.agents.governance_sentiment_predictor import GovernanceSentimentPredictor
from app.agents.futures_impact_analyzer import FuturesImpactAnalyzer

from app.models.qubic_models import NetworkSnapshot, WalletData
from app.config import settings


class AegisOrchestrator:
    """
    Main orchestrator for QUBIC AEGIS system

    Architecture:
    1. Qubic API Client → Fetches real blockchain data
    2. Feature Builder → Transforms data into features
    3. AI Agents → Analyze features (MOCKED results)
    4. n8n Webhook → Sends alerts (MOCKED)
    5. WebSocket → Broadcasts results to frontend

    NOTE: Agents and webhooks are MOCKED
    """

    def __init__(self):
        # Initialize services
        self.qubic_client = QubicAPIClient()
        self.feature_builder = FeatureBuilder()
        self.webhook_service = N8NWebhookService(webhook_url=settings.N8N_WEBHOOK_URL)

        # Initialize agents (all return mocked results)
        self.emotional_agent = EmotionalNetworkAgent()
        self.whale_predictor = WhaleBehaviorPredictor()
        self.shadow_detector = ShadowWalletDetector()
        self.multiverse_simulator = MultiverseSimulator()
        self.governance_predictor = GovernanceSentimentPredictor()
        self.futures_analyzer = FuturesImpactAnalyzer()

        # Top wallets to track (these should be the 50 most influential wallets)
        # For hackathon, we'll use mock wallet IDs
        self.top_wallets = self._get_top_wallets()

        # Analysis history
        self.analysis_history: List[Dict[str, Any]] = []

    def _get_top_wallets(self) -> List[str]:
        """
        Get top 50 most influential wallets
        In production, this would query the blockchain for top wallets by balance
        """
        # Mock: Generate 50 wallet IDs
        return [f"WALLET_{i:03d}_{''.join(['ABCDEFGHIJKLMNOPQRSTUVWXYZ'[j % 26] for j in range(i, i+10)])}" for i in range(50)]

    async def fetch_network_snapshot(self) -> NetworkSnapshot:
        """
        Fetch complete network snapshot from Qubic API
        """
        print("🌐 Fetching network snapshot from Qubic API...")
        snapshot = await self.qubic_client.get_network_snapshot(self.top_wallets)
        print(f"✅ Snapshot fetched: {snapshot.total_wallets_tracked} wallets at tick {snapshot.tick_info.tick}")
        return snapshot

    async def analyze_network(self) -> Dict[str, Any]:
        """
        Complete network analysis pipeline

        Flow:
        1. Fetch data from Qubic API
        2. Build features
        3. Run all 6 agents (MOCKED)
        4. Send alerts to n8n (MOCKED)
        5. Return results for WebSocket broadcast
        """

        analysis_start = datetime.utcnow()

        # Step 1: Fetch network snapshot
        snapshot = await self.fetch_network_snapshot()

        # Step 2: Update feature builder history
        self.feature_builder.update_network_history(snapshot)
        for wallet in snapshot.top_wallets:
            self.feature_builder.update_wallet_history(wallet)

        # Step 3: Build features
        print("🔧 Building features...")
        network_features = self.feature_builder.build_network_features(snapshot)
        wallet_features = [self.feature_builder.build_wallet_features(w) for w in snapshot.top_wallets]

        # Step 4: Run all agents concurrently (MOCKED results)
        print("🤖 Running AI agents (MOCKED)...")

        clustering_data = self.feature_builder.get_clustering_data(snapshot.top_wallets)

        agent_results = await asyncio.gather(
            self.emotional_agent.analyze(network_features),
            self.whale_predictor.predict(wallet_features),
            self.shadow_detector.detect(wallet_features, clustering_data),
            # Multiverse simulator needs contract state (mock it)
            self.multiverse_simulator.simulate({"contract_index": 1}, horizons=[1, 10, 100]),
            self.governance_predictor.predict(wallet_features),
            # Futures analyzer for a mock transaction
            self.futures_analyzer.analyze_impact("sell", 5_000_000, self.top_wallets[0], network_features)
        )

        emotional_analysis, whale_analysis, shadow_analysis, multiverse_analysis, governance_analysis, futures_analysis = agent_results

        # Step 5: Determine overall risk level
        overall_risk = self._calculate_overall_risk(
            emotional_analysis,
            whale_analysis,
            shadow_analysis,
            multiverse_analysis,
            governance_analysis,
            futures_analysis
        )

        # Step 6: Send alerts to n8n if high risk (MOCKED)
        webhook_results = []
        if overall_risk["risk_level"] in ["HIGH", "CRITICAL"]:
            print("⚠️ High risk detected - sending webhook alerts (MOCKED)...")
            webhook_results.append(
                await self.webhook_service.send_alert(
                    alert_type="high_risk_detected",
                    severity=overall_risk["risk_level"],
                    message=f"QUBIC AEGIS Alert: {overall_risk['risk_level']} risk detected on network",
                    data=overall_risk
                )
            )

        # Step 7: Compile complete analysis
        complete_analysis = {
            "analysis_id": f"analysis_{int(datetime.utcnow().timestamp())}",
            "timestamp": analysis_start.isoformat(),
            "network_snapshot": {
                "tick": snapshot.tick_info.tick,
                "wallets_tracked": snapshot.total_wallets_tracked,
                "total_balance": network_features["total_balance"],
            },
            "features": {
                "network": network_features,
                "top_wallets": wallet_features[:5],  # Include top 5 for brevity
            },
            "agent_results": {
                "emotional_network": emotional_analysis,
                "whale_behavior": whale_analysis,
                "shadow_wallets": shadow_analysis,
                "multiverse_simulation": multiverse_analysis,
                "governance_sentiment": governance_analysis,
                "futures_impact": futures_analysis,
            },
            "overall_risk": overall_risk,
            "webhooks_sent": webhook_results,
            "processing_time_ms": int((datetime.utcnow() - analysis_start).total_seconds() * 1000),
        }

        # Store in history
        self.analysis_history.append(complete_analysis)
        if len(self.analysis_history) > 100:
            self.analysis_history = self.analysis_history[-100:]

        print(f"✅ Analysis complete - Overall Risk: {overall_risk['risk_level']}")

        return complete_analysis

    def _calculate_overall_risk(
        self,
        emotional: Dict,
        whale: Dict,
        shadow: Dict,
        multiverse: Dict,
        governance: Dict,
        futures: Dict
    ) -> Dict[str, Any]:
        """
        Calculate overall network risk from all agent results
        """

        # Extract risk scores
        risk_scores = {
            "emotional": emotional.get("emotion_score", 0),
            "whale": whale.get("risk_score", 0),
            "shadow": shadow.get("avg_risk_score", 0),
            "multiverse": multiverse.get("max_risk_score", 0),
            "governance": 50 if governance.get("predicted_outcome") == "REJECT" else 30,  # Convert to score
            "futures": abs(futures.get("predicted_impact", {}).get("network_stress_score", 0)),
        }

        # Weighted average
        weights = {
            "emotional": 0.15,
            "whale": 0.25,
            "shadow": 0.25,
            "multiverse": 0.15,
            "governance": 0.10,
            "futures": 0.10,
        }

        overall_score = sum(risk_scores[k] * weights[k] for k in risk_scores)

        # Determine risk level
        if overall_score > 80:
            risk_level = "CRITICAL"
        elif overall_score > 65:
            risk_level = "HIGH"
        elif overall_score > 45:
            risk_level = "MEDIUM"
        else:
            risk_level = "LOW"

        return {
            "overall_score": round(overall_score, 1),
            "risk_level": risk_level,
            "risk_breakdown": risk_scores,
            "primary_threats": self._identify_primary_threats(risk_scores),
            "recommendation": self._get_recommendation(risk_level),
        }

    def _identify_primary_threats(self, risk_scores: Dict[str, float]) -> List[str]:
        """Identify top threat sources"""
        threats = []
        for source, score in sorted(risk_scores.items(), key=lambda x: x[1], reverse=True):
            if score > 70:
                threats.append(f"{source.upper()}: {score:.0f}/100")
        return threats[:3]  # Top 3 threats

    def _get_recommendation(self, risk_level: str) -> str:
        """Get actionable recommendation"""
        recommendations = {
            "CRITICAL": "IMMEDIATE ACTION REQUIRED: Network under severe stress. Activate emergency protocols.",
            "HIGH": "HIGH ALERT: Significant threats detected. Increase monitoring and prepare defensive measures.",
            "MEDIUM": "CAUTION: Moderate risk detected. Monitor situation closely for escalation.",
            "LOW": "NORMAL: Network operating within acceptable parameters. Continue routine monitoring.",
        }
        return recommendations.get(risk_level, "Unknown risk level")

    async def get_recent_analyses(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent analysis results"""
        return self.analysis_history[-limit:]

    async def close(self):
        """Cleanup resources"""
        await self.qubic_client.close()
