"""
Feature Builder
Transforms raw Qubic data into exploitable indicators for AI agents
"""
import numpy as np
from typing import List, Dict, Any, Optional
from datetime import datetime, timedelta
from collections import defaultdict
from app.models.qubic_models import WalletData, NetworkSnapshot


class FeatureBuilder:
    """
    Transforms raw blockchain data into features for AI analysis

    Generates:
    - Transaction volumes per wallet and globally
    - Balance variations over specific periods
    - Clustering / social graph → wallet relationships
    - Temporal anomalies → sudden changes in holdings
    - Buyer / seller pressure → network trends
    """

    def __init__(self):
        self.wallet_history: Dict[str, List[Dict[str, Any]]] = defaultdict(list)
        self.network_history: List[Dict[str, Any]] = []

    def update_wallet_history(self, wallet: WalletData):
        """Store wallet snapshot for historical analysis"""
        snapshot = {
            "timestamp": wallet.last_updated,
            "balance": wallet.balance.balance if wallet.balance else 0,
            "assets_count": len(wallet.assets_owned) + len(wallet.assets_possessed),
            "issued_assets_count": len(wallet.assets_issued),
        }
        self.wallet_history[wallet.identity].append(snapshot)

        # Keep only last 100 snapshots per wallet
        if len(self.wallet_history[wallet.identity]) > 100:
            self.wallet_history[wallet.identity] = self.wallet_history[wallet.identity][-100:]

    def update_network_history(self, snapshot: NetworkSnapshot):
        """Store network snapshot for global analysis"""
        total_balance = sum(
            w.balance.balance if w.balance else 0 for w in snapshot.top_wallets
        )
        total_assets = sum(
            len(w.assets_owned) + len(w.assets_possessed) for w in snapshot.top_wallets
        )

        network_snapshot = {
            "timestamp": snapshot.timestamp,
            "tick": snapshot.tick_info.tick,
            "total_balance": total_balance,
            "total_assets": total_assets,
            "wallets_tracked": snapshot.total_wallets_tracked,
        }
        self.network_history.append(network_snapshot)

        # Keep only last 100 network snapshots
        if len(self.network_history) > 100:
            self.network_history = self.network_history[-100:]

    # ==================== WALLET-LEVEL FEATURES ====================

    def get_balance_variation(self, wallet_id: str, period_minutes: int = 10) -> Dict[str, Any]:
        """
        Calculate balance variation over a specific time period
        Returns: {delta, percent_change, trend}
        """
        history = self.wallet_history.get(wallet_id, [])
        if len(history) < 2:
            return {"delta": 0, "percent_change": 0.0, "trend": "stable"}

        cutoff_time = datetime.utcnow() - timedelta(minutes=period_minutes)
        recent_snapshots = [s for s in history if s["timestamp"] >= cutoff_time]

        if len(recent_snapshots) < 2:
            return {"delta": 0, "percent_change": 0.0, "trend": "stable"}

        old_balance = recent_snapshots[0]["balance"]
        new_balance = recent_snapshots[-1]["balance"]

        delta = new_balance - old_balance
        percent_change = (delta / old_balance * 100) if old_balance > 0 else 0.0

        trend = "up" if delta > 0 else "down" if delta < 0 else "stable"

        return {
            "delta": delta,
            "percent_change": round(percent_change, 2),
            "trend": trend,
            "old_balance": old_balance,
            "new_balance": new_balance,
        }

    def get_asset_volatility(self, wallet_id: str) -> float:
        """
        Calculate asset count volatility (sudden changes indicator)
        """
        history = self.wallet_history.get(wallet_id, [])
        if len(history) < 3:
            return 0.0

        asset_counts = [s["assets_count"] for s in history[-10:]]
        return float(np.std(asset_counts))

    def get_activity_score(self, wallet_id: str, period_minutes: int = 10) -> float:
        """
        Calculate wallet activity intensity score (0-100)
        """
        history = self.wallet_history.get(wallet_id, [])
        if len(history) < 2:
            return 0.0

        cutoff_time = datetime.utcnow() - timedelta(minutes=period_minutes)
        recent_snapshots = [s for s in history if s["timestamp"] >= cutoff_time]

        # More snapshots = more activity
        activity_score = min(len(recent_snapshots) * 10, 100)
        return float(activity_score)

    def build_wallet_features(self, wallet: WalletData) -> Dict[str, Any]:
        """
        Build comprehensive feature set for a single wallet
        """
        balance_var = self.get_balance_variation(wallet.identity, period_minutes=10)
        asset_volatility = self.get_asset_volatility(wallet.identity)
        activity_score = self.get_activity_score(wallet.identity)

        current_balance = wallet.balance.balance if wallet.balance else 0

        features = {
            "wallet_id": wallet.identity,
            "current_balance": current_balance,
            "balance_delta": balance_var["delta"],
            "balance_percent_change": balance_var["percent_change"],
            "balance_trend": balance_var["trend"],
            "assets_owned_count": len(wallet.assets_owned),
            "assets_possessed_count": len(wallet.assets_possessed),
            "assets_issued_count": len(wallet.assets_issued),
            "asset_volatility": round(asset_volatility, 2),
            "activity_score": round(activity_score, 2),
            "is_whale": current_balance > settings.RISK_WHALE_THRESHOLD,
            "timestamp": wallet.last_updated,
        }

        return features

    # ==================== NETWORK-LEVEL FEATURES ====================

    def get_network_sentiment(self) -> Dict[str, Any]:
        """
        Calculate global network sentiment based on balance movements
        Returns: {sentiment, pressure, trend}
        """
        if len(self.network_history) < 2:
            return {"sentiment": "neutral", "pressure": 0.0, "trend": "stable"}

        recent = self.network_history[-10:]
        balance_deltas = [
            recent[i]["total_balance"] - recent[i - 1]["total_balance"]
            for i in range(1, len(recent))
        ]

        avg_delta = np.mean(balance_deltas) if balance_deltas else 0
        pressure = (avg_delta / recent[-1]["total_balance"] * 100) if recent[-1]["total_balance"] > 0 else 0

        if pressure > 5:
            sentiment = "euphoria"
            trend = "up"
        elif pressure > 1:
            sentiment = "accumulation"
            trend = "up"
        elif pressure < -5:
            sentiment = "panic"
            trend = "down"
        elif pressure < -1:
            sentiment = "stress"
            trend = "down"
        else:
            sentiment = "neutral"
            trend = "stable"

        return {
            "sentiment": sentiment,
            "pressure": round(float(pressure), 2),
            "trend": trend,
            "avg_delta": round(float(avg_delta), 2),
        }

    def get_clustering_data(self, wallets: List[WalletData]) -> Dict[str, Any]:
        """
        Build wallet clustering data for social graph analysis
        Returns: nodes and edges for graph visualization
        """
        nodes = []
        edges = []
        wallet_map = {w.identity: w for w in wallets}

        # Create nodes
        for wallet in wallets:
            balance = wallet.balance.balance if wallet.balance else 0
            nodes.append({
                "id": wallet.identity,
                "balance": balance,
                "assets_count": len(wallet.assets_owned) + len(wallet.assets_possessed),
                "is_whale": balance > settings.RISK_WHALE_THRESHOLD,
            })

        # Create edges based on asset ownerships
        for wallet in wallets:
            for asset in wallet.assets_owned:
                if asset.issuer_identity in wallet_map and asset.issuer_identity != wallet.identity:
                    edges.append({
                        "source": asset.issuer_identity,
                        "target": wallet.identity,
                        "weight": asset.number_of_units,
                        "type": "ownership",
                    })

        return {
            "nodes": nodes,
            "edges": edges,
            "total_nodes": len(nodes),
            "total_edges": len(edges),
        }

    def detect_anomalies(self, wallet_id: str) -> List[str]:
        """
        Detect temporal anomalies for a wallet
        Returns list of anomaly descriptions
        """
        anomalies = []

        balance_var = self.get_balance_variation(wallet_id, period_minutes=5)
        if abs(balance_var["percent_change"]) > 20:
            anomalies.append(f"Sudden balance change: {balance_var['percent_change']:.1f}%")

        asset_volatility = self.get_asset_volatility(wallet_id)
        if asset_volatility > 5:
            anomalies.append(f"High asset volatility: {asset_volatility:.1f}")

        activity_score = self.get_activity_score(wallet_id, period_minutes=5)
        if activity_score > 80:
            anomalies.append(f"Unusual activity spike: {activity_score:.0f}/100")

        return anomalies

    def build_network_features(self, snapshot: NetworkSnapshot) -> Dict[str, Any]:
        """
        Build comprehensive feature set for the entire network
        """
        sentiment = self.get_network_sentiment()
        clustering = self.get_clustering_data(snapshot.top_wallets)

        total_balance = sum(w.balance.balance if w.balance else 0 for w in snapshot.top_wallets)
        total_assets = sum(len(w.assets_owned) + len(w.assets_possessed) for w in snapshot.top_wallets)
        whale_count = sum(1 for w in snapshot.top_wallets if (w.balance.balance if w.balance else 0) > settings.RISK_WHALE_THRESHOLD)

        features = {
            "tick": snapshot.tick_info.tick,
            "timestamp": snapshot.timestamp,
            "total_balance": total_balance,
            "total_assets": total_assets,
            "wallets_tracked": snapshot.total_wallets_tracked,
            "whale_count": whale_count,
            "sentiment": sentiment["sentiment"],
            "network_pressure": sentiment["pressure"],
            "network_trend": sentiment["trend"],
            "graph_nodes": clustering["total_nodes"],
            "graph_edges": clustering["total_edges"],
        }

        return features


# Import settings
from app.config import settings
