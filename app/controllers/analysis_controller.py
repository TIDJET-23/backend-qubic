"""
Analysis Controller
Handles business logic for network analysis
"""
from typing import Dict, Any
from datetime import datetime, timezone


class AnalysisController:
    """
    Controller for network analysis

    Responsibilities:
    - Orchestrate service calls
    - Format standard JSON responses
    - Handle business logic
    """

    def __init__(self):
        # TODO: Inject services here when needed
        # self.qubic_service = QubicService()
        # self.orchestrator_service = OrchestratorService()
        pass

    async def get_complete_analysis(self) -> Dict[str, Any]:
        """
        Get complete network analysis

        Flow:
        1. Call Qubic service to fetch data
        2. Call feature builder
        3. Call all agents
        4. Format response

        Returns:
            dict: Standardized JSON response with status and all 6 agents
        """
        # TODO: Implement real logic
        # For now, return mocked JSON structure compatible with frontend

        return {
            "status": "success",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "analysis_id": f"analysis_{int(datetime.now(timezone.utc).timestamp())}",

            # Agent 1: Emotional Network Agent
            "agent_1_emotional_network": {
                "agent_name": "Emotional Network Agent",
                "status": "mocked",
                "data": {
                    "dominant_emotion": "stress",
                    "emotion_score": 68,
                    "emotion_breakdown": {
                        "panic": 45,
                        "euphoria": 12,
                        "stress": 68,
                        "accumulation": 25,
                        "neutral": 30
                    },
                    "wallets_analyzed": 50,
                    "wallets_in_stress": 28,
                    "wallets_neutral": 18,
                    "wallets_accumulating": 4,
                    "avg_balance_delta_pct": -7.2,
                    "total_volume_moved": 125_000_000,
                    "transaction_velocity": 3.4,
                    "anomaly_score": 62,
                    "network_pressure": -8.5,
                    "volatility_index": 72.3,
                    "whale_activity_detected": True,
                    "risk_level": "HIGH",
                    "interpretation": "Moderate selling pressure detected. 56% of major wallets reducing positions by 5-10%. Possible dump signal if trend continues.",
                    "alerts": [
                        "High selling pressure: 28/50 wallets reducing positions",
                        "Anomaly detected: Whale wallet reduced 18% in last hour"
                    ],
                    "history_24h": [
                        {"hour": 0, "emotion_score": 55, "dominant_emotion": "neutral", "network_pressure": 2.1, "wallets_in_stress": 12},
                        {"hour": 1, "emotion_score": 58, "dominant_emotion": "neutral", "network_pressure": 3.2, "wallets_in_stress": 15},
                        {"hour": 2, "emotion_score": 52, "dominant_emotion": "neutral", "network_pressure": 1.8, "wallets_in_stress": 10},
                        {"hour": 3, "emotion_score": 48, "dominant_emotion": "neutral", "network_pressure": -0.5, "wallets_in_stress": 8},
                        {"hour": 4, "emotion_score": 45, "dominant_emotion": "neutral", "network_pressure": -1.2, "wallets_in_stress": 9},
                        {"hour": 5, "emotion_score": 50, "dominant_emotion": "neutral", "network_pressure": 0.3, "wallets_in_stress": 11},
                        {"hour": 6, "emotion_score": 62, "dominant_emotion": "accumulation", "network_pressure": 4.5, "wallets_in_stress": 6},
                        {"hour": 7, "emotion_score": 65, "dominant_emotion": "accumulation", "network_pressure": 5.8, "wallets_in_stress": 5},
                        {"hour": 8, "emotion_score": 70, "dominant_emotion": "euphoria", "network_pressure": 7.2, "wallets_in_stress": 4},
                        {"hour": 9, "emotion_score": 68, "dominant_emotion": "euphoria", "network_pressure": 6.5, "wallets_in_stress": 5},
                        {"hour": 10, "emotion_score": 72, "dominant_emotion": "euphoria", "network_pressure": 8.1, "wallets_in_stress": 3},
                        {"hour": 11, "emotion_score": 75, "dominant_emotion": "euphoria", "network_pressure": 9.3, "wallets_in_stress": 2},
                        {"hour": 12, "emotion_score": 70, "dominant_emotion": "euphoria", "network_pressure": 7.8, "wallets_in_stress": 4},
                        {"hour": 13, "emotion_score": 65, "dominant_emotion": "accumulation", "network_pressure": 5.5, "wallets_in_stress": 8},
                        {"hour": 14, "emotion_score": 58, "dominant_emotion": "neutral", "network_pressure": 2.8, "wallets_in_stress": 12},
                        {"hour": 15, "emotion_score": 52, "dominant_emotion": "neutral", "network_pressure": 0.5, "wallets_in_stress": 16},
                        {"hour": 16, "emotion_score": 48, "dominant_emotion": "stress", "network_pressure": -2.3, "wallets_in_stress": 22},
                        {"hour": 17, "emotion_score": 55, "dominant_emotion": "stress", "network_pressure": -4.8, "wallets_in_stress": 25},
                        {"hour": 18, "emotion_score": 62, "dominant_emotion": "stress", "network_pressure": -6.2, "wallets_in_stress": 27},
                        {"hour": 19, "emotion_score": 68, "dominant_emotion": "stress", "network_pressure": -8.5, "wallets_in_stress": 28},
                        {"hour": 20, "emotion_score": 65, "dominant_emotion": "stress", "network_pressure": -7.8, "wallets_in_stress": 26},
                        {"hour": 21, "emotion_score": 70, "dominant_emotion": "stress", "network_pressure": -9.2, "wallets_in_stress": 29},
                        {"hour": 22, "emotion_score": 72, "dominant_emotion": "panic", "network_pressure": -11.5, "wallets_in_stress": 35},
                        {"hour": 23, "emotion_score": 68, "dominant_emotion": "stress", "network_pressure": -8.5, "wallets_in_stress": 28}
                    ]
                }
            },

            # Agent 2: Whale Behavior Predictor
            "agent_2_whale_behavior": {
                "agent_name": "Whale Behavior Predictor",
                "status": "mocked",
                "data": {
                    # Whales tracked
                    "whales_tracked": 12,
                    "overall_sentiment": "bearish",  # bullish | bearish | neutral
                    "risk_score": 72.5,  # 0-100

                    # Whale classification by behavior
                    "whales_accumulating": 2,
                    "whales_distributing": 7,  # High risk: preparing massive sell
                    "whales_idle": 3,

                    # Behavior patterns detected (Markov chains)
                    "patterns_detected": [
                        {
                            "whale_id": "WHALE_A...45F",
                            "current_pattern": "accumulation_pause_sell",
                            "pattern_stage": "pause",  # Currently in pause stage
                            "probability_next_action": {
                                "sell": 0.85,  # 85% chance of massive sell
                                "accumulate": 0.10,
                                "hold": 0.05
                            },
                            "estimated_time_to_action": "2-6 hours",
                            "historical_accuracy": 0.78,  # This pattern was correct 78% of time
                            "potential_sell_volume": 8_500_000  # QUBIC
                        },
                        {
                            "whale_id": "WHALE_B...89D",
                            "current_pattern": "steady_accumulation",
                            "pattern_stage": "accumulating",
                            "probability_next_action": {
                                "accumulate": 0.70,
                                "hold": 0.25,
                                "sell": 0.05
                            },
                            "estimated_time_to_action": "12-24 hours"
                        }
                    ],

                    # Aggregated metrics
                    "total_whale_balance": 450_000_000,  # Total QUBIC held by whales
                    "balance_change_24h_pct": -5.2,  # -5.2% reduction in 24h
                    "avg_transaction_size": 3_200_000,  # Average whale transaction
                    "whale_activity_index": 8.3,  # 0-10 scale (high activity)

                    # Connection analysis (from /assets/ownerships)
                    "connected_wallets_detected": 15,  # Wallets connected to whales
                    "suspicious_transfers": 4,  # Circular or unusual transfers

                    # Prediction
                    "prediction": "High probability of massive sell-off in next 2-6 hours from Whale A",
                    "confidence": 0.85,
                    "risk_level": "HIGH",

                    # Alerts
                    "alerts": [
                        "⚠️ WHALE_A following 'accumulation→pause→sell' pattern (85% confidence)",
                        "⚠️ 7/12 whales are distributing (reducing positions)",
                        "⚠️ Total whale balance decreased by 5.2% in 24h"
                    ],

                    # Historical data for graph (24h whale activity)
                    "history_24h": [
                        {"hour": 0, "whales_accumulating": 4, "whales_distributing": 3, "total_balance_millions": 475},
                        {"hour": 1, "whales_accumulating": 4, "whales_distributing": 3, "total_balance_millions": 473},
                        {"hour": 2, "whales_accumulating": 3, "whales_distributing": 4, "total_balance_millions": 470},
                        {"hour": 3, "whales_accumulating": 3, "whales_distributing": 4, "total_balance_millions": 468},
                        {"hour": 4, "whales_accumulating": 3, "whales_distributing": 5, "total_balance_millions": 465},
                        {"hour": 5, "whales_accumulating": 2, "whales_distributing": 5, "total_balance_millions": 462},
                        {"hour": 6, "whales_accumulating": 2, "whales_distributing": 6, "total_balance_millions": 460},
                        {"hour": 7, "whales_accumulating": 2, "whales_distributing": 6, "total_balance_millions": 458},
                        {"hour": 8, "whales_accumulating": 2, "whales_distributing": 6, "total_balance_millions": 456},
                        {"hour": 9, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 454},
                        {"hour": 10, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 452},
                        {"hour": 11, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 451},
                        {"hour": 12, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 13, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 14, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 15, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 16, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 17, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 18, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 19, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 20, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 21, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 22, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450},
                        {"hour": 23, "whales_accumulating": 2, "whales_distributing": 7, "total_balance_millions": 450}
                    ]
                }
            },

            # Agent 3: Shadow Wallet Detector
            "agent_3_shadow_wallets": {
                "agent_name": "Shadow Wallet Detector",
                "status": "mocked",
                "data": {
                    # Detection summary
                    "total_suspicious_wallets": 8,
                    "new_wallets_detected_24h": 23,
                    "high_risk_wallets": 3,
                    "medium_risk_wallets": 5,
                    "network_threat_level": "MEDIUM",  # LOW | MEDIUM | HIGH | CRITICAL
                    "avg_risk_score": 58.3,  # 0-100

                    # Suspicious wallet details
                    "suspicious_wallets": [
                        {
                            "wallet_id": "SHADOW_1...A3B",
                            "risk_score": 92,
                            "risk_level": "CRITICAL",
                            "creation_date": "2025-12-05T18:23:15Z",
                            "age_hours": 8,
                            "threat_type": "botnet_farm",
                            "indicators": [
                                "Created recently (8h ago)",
                                "Received 15 assets in 12 seconds (burst pattern)",
                                "Connected to 8 similar new wallets (cluster)",
                                "Circular transfers detected with SHADOW_2"
                            ],
                            "assets_received_count": 15,
                            "assets_received_speed": "15 assets in 12 seconds",
                            "connected_wallets": 8,
                            "behavior_match": "botnet_pattern_2023_v2",  # Matches known botnet
                            "recommended_action": "BLOCK"
                        },
                        {
                            "wallet_id": "SHADOW_2...F8C",
                            "risk_score": 88,
                            "risk_level": "CRITICAL",
                            "creation_date": "2025-12-05T18:24:03Z",
                            "age_hours": 8,
                            "threat_type": "manipulation_network",
                            "indicators": [
                                "Part of cluster with SHADOW_1",
                                "Circular transfers (received → sent back pattern)",
                                "Abnormal asset issuance: 200 assets created instantly"
                            ],
                            "assets_issued_count": 200,
                            "connected_wallets": 7,
                            "recommended_action": "MONITOR_CLOSELY"
                        },
                        {
                            "wallet_id": "SHADOW_3...D12",
                            "risk_score": 75,
                            "risk_level": "HIGH",
                            "creation_date": "2025-12-05T22:10:45Z",
                            "age_hours": 4,
                            "threat_type": "sybil_attack_candidate",
                            "indicators": [
                                "Narrow network concentration: 95% assets from 2 wallets only",
                                "Received large amount (2.5M QUBIC) immediately after creation",
                                "No organic activity pattern"
                            ],
                            "balance": 2_500_000,
                            "recommended_action": "INVESTIGATE"
                        }
                    ],

                    # Graph analysis results (from /assets/ownerships)
                    "clusters_detected": 3,
                    "largest_cluster_size": 8,  # 8 connected wallets
                    "circular_transfers_count": 12,
                    "isolated_suspicious_wallets": 2,

                    # Behavior patterns matched
                    "patterns_matched": [
                        {
                            "pattern_name": "botnet_pattern_2023_v2",
                            "confidence": 0.89,
                            "wallets_matching": 2,
                            "description": "Rapid wallet creation + asset burst reception"
                        },
                        {
                            "pattern_name": "sybil_attack_early_stage",
                            "confidence": 0.72,
                            "wallets_matching": 1,
                            "description": "Narrow network with concentrated assets"
                        }
                    ],

                    # Overall assessment
                    "prediction": "Botnet/farm activity detected. Cluster of 8 wallets created within minutes, exhibiting coordinated behavior.",
                    "confidence": 0.89,
                    "risk_level": "MEDIUM",

                    # Alerts
                    "alerts": [
                        "🚨 CRITICAL: Botnet cluster detected (8 wallets, 89% confidence)",
                        "⚠️ 3 wallets showing circular transfer patterns",
                        "⚠️ 23 new wallets created in last 24h (above normal threshold)"
                    ],

                    # Historical data (24h new suspicious wallets)
                    "history_24h": [
                        {"hour": 0, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 1, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 2, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 3, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 4, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 5, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 6, "new_suspicious": 0, "total_suspicious": 0},
                        {"hour": 7, "new_suspicious": 1, "total_suspicious": 1},
                        {"hour": 8, "new_suspicious": 0, "total_suspicious": 1},
                        {"hour": 9, "new_suspicious": 0, "total_suspicious": 1},
                        {"hour": 10, "new_suspicious": 0, "total_suspicious": 1},
                        {"hour": 11, "new_suspicious": 0, "total_suspicious": 1},
                        {"hour": 12, "new_suspicious": 1, "total_suspicious": 2},
                        {"hour": 13, "new_suspicious": 0, "total_suspicious": 2},
                        {"hour": 14, "new_suspicious": 0, "total_suspicious": 2},
                        {"hour": 15, "new_suspicious": 0, "total_suspicious": 2},
                        {"hour": 16, "new_suspicious": 0, "total_suspicious": 2},
                        {"hour": 17, "new_suspicious": 1, "total_suspicious": 3},
                        {"hour": 18, "new_suspicious": 3, "total_suspicious": 6},
                        {"hour": 19, "new_suspicious": 0, "total_suspicious": 6},
                        {"hour": 20, "new_suspicious": 1, "total_suspicious": 7},
                        {"hour": 21, "new_suspicious": 0, "total_suspicious": 7},
                        {"hour": 22, "new_suspicious": 1, "total_suspicious": 8},
                        {"hour": 23, "new_suspicious": 0, "total_suspicious": 8}
                    ]
                }
            },

            # Agent 4: Multiverse Simulator
            "agent_4_multiverse": {
                "agent_name": "Smart Contract Multiverse Simulator",
                "status": "mocked",
                "data": {
                    # Simulation summary
                    "contract_address": "SC_CONTRACT_001",
                    "total_scenarios_explored": 48,
                    "simulation_horizons": [1, 10, 100, 1000],  # ticks simulated
                    "dangerous_states_found": 5,
                    "safe_states": 38,
                    "uncertain_states": 5,
                    "overall_safety": "MODERATE_RISK",  # SAFE | MODERATE_RISK | HIGH_RISK | CRITICAL
                    "max_risk_score": 78,  # 0-100

                    # Current contract state (from /querySmartContract)
                    "current_state": {
                        "total_balance": 125_000_000,  # QUBIC locked in contract
                        "active_users": 342,
                        "permissions_set": 15,
                        "internal_counter": 8924,
                        "owner": "OWNER_WALLET...X3F",
                        "is_paused": False
                    },

                    # Dangerous scenarios detected
                    "dangerous_scenarios": [
                        {
                            "scenario_id": "SCENARIO_A",
                            "risk_score": 92,
                            "risk_level": "CRITICAL",
                            "horizon_ticks": 100,
                            "trigger_condition": "User sends parameter value > MAX_INT",
                            "outcome": "Contract enters infinite loop, all funds locked",
                            "probability": 0.15,  # 15% chance if condition met
                            "impact": "All 125M QUBIC permanently locked",
                            "recommended_fix": "Add input validation: require(value <= MAX_INT)"
                        },
                        {
                            "scenario_id": "SCENARIO_B",
                            "risk_score": 78,
                            "risk_level": "HIGH",
                            "horizon_ticks": 10,
                            "trigger_condition": "Owner calls withdraw() twice in same tick",
                            "outcome": "Double withdrawal exploit (reentrancy)",
                            "probability": 0.08,
                            "impact": "Up to 10M QUBIC drained",
                            "recommended_fix": "Implement reentrancy guard (mutex lock)"
                        },
                        {
                            "scenario_id": "SCENARIO_C",
                            "risk_score": 65,
                            "risk_level": "MEDIUM",
                            "horizon_ticks": 1000,
                            "trigger_condition": "Counter overflow after 10,000 ticks",
                            "outcome": "Counter resets to 0, breaking logic dependent on counter",
                            "probability": 0.95,  # Will happen eventually
                            "impact": "Rewards calculation breaks",
                            "recommended_fix": "Use uint256 or add overflow check"
                        }
                    ],

                    # Safe scenarios
                    "safe_scenarios_count": 38,
                    "safe_scenario_examples": [
                        "Normal user deposits → Success",
                        "Owner updates permissions → Success",
                        "User withdraws valid amount → Success"
                    ],

                    # Simulation results by horizon
                    "simulation_by_horizon": [
                        {
                            "horizon_ticks": 1,
                            "scenarios_explored": 12,
                            "dangerous": 1,
                            "safe": 10,
                            "uncertain": 1,
                            "max_risk": 78
                        },
                        {
                            "horizon_ticks": 10,
                            "scenarios_explored": 12,
                            "dangerous": 2,
                            "safe": 9,
                            "uncertain": 1,
                            "max_risk": 78
                        },
                        {
                            "horizon_ticks": 100,
                            "scenarios_explored": 12,
                            "dangerous": 3,
                            "safe": 7,
                            "uncertain": 2,
                            "max_risk": 92
                        },
                        {
                            "horizon_ticks": 1000,
                            "scenarios_explored": 12,
                            "dangerous": 4,
                            "safe": 6,
                            "uncertain": 2,
                            "max_risk": 92
                        }
                    ],

                    # Overall assessment
                    "prediction": "Smart contract has critical vulnerabilities. Infinite loop possible with invalid input. Reentrancy risk detected.",
                    "confidence": 0.88,
                    "risk_level": "HIGH",

                    # Alerts
                    "alerts": [
                        "🚨 CRITICAL: Infinite loop vulnerability (Scenario A, 92 risk score)",
                        "⚠️ HIGH: Reentrancy exploit possible (Scenario B, 78 risk score)",
                        "⚠️ Counter overflow will occur at tick ~10,000"
                    ],

                    # Recommendations
                    "recommendations": [
                        "Urgent: Add input validation to prevent infinite loops",
                        "Implement reentrancy guard for withdraw function",
                        "Upgrade counter to uint256 or add overflow protection",
                        "Consider full security audit before mainnet deployment"
                    ],

                    # Historical simulations (24h)
                    "history_24h": [
                        {"hour": 0, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 1, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 2, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 3, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 4, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 5, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 6, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 7, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 8, "scenarios_explored": 12, "dangerous_found": 1},
                        {"hour": 9, "scenarios_explored": 12, "dangerous_found": 0},
                        {"hour": 10, "scenarios_explored": 12, "dangerous_found": 1},
                        {"hour": 11, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 12, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 13, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 14, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 15, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 16, "scenarios_explored": 12, "dangerous_found": 2},
                        {"hour": 17, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 18, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 19, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 20, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 21, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 22, "scenarios_explored": 0, "dangerous_found": 0},
                        {"hour": 23, "scenarios_explored": 0, "dangerous_found": 0}
                    ]
                }
            },

            # Agent 5: Governance Sentiment Predictor
            "agent_5_governance": {
                "agent_name": "Governance Sentiment Predictor",
                "status": "mocked",
                "data": {
                    # Governance event being analyzed
                    "event_name": "Proposal #45: Increase Block Rewards",
                    "event_type": "governance_vote",
                    "vote_start_date": "2025-12-07T00:00:00Z",
                    "vote_end_date": "2025-12-14T00:00:00Z",
                    "time_until_vote": "18 hours",

                    # Prediction
                    "predicted_outcome": "APPROVE",  # APPROVE | REJECT | UNCERTAIN
                    "confidence": 0.78,  # 78% confidence
                    "approval_probability": 0.78,
                    "rejection_probability": 0.22,

                    # Token movement analysis (from /assets/{identity}/owned)
                    "governance_token": "GOV_TOKEN_QUBIC",
                    "total_supply": 1_000_000_000,
                    "tokens_in_circulation": 750_000_000,
                    "tokens_held_by_whales": 450_000_000,  # 60% controlled by whales

                    # Whale behavior before vote
                    "influential_wallets_tracked": 15,
                    "wallets_accumulating_tokens": 11,  # 73% accumulating (bullish signal)
                    "wallets_distributing_tokens": 2,
                    "wallets_idle": 2,

                    # Token movements (signals)
                    "token_accumulation_7d": 45_000_000,  # +45M tokens accumulated in 7 days
                    "accumulation_trend": "strong_buy",  # strong_buy | buy | neutral | sell | strong_sell
                    "avg_whale_position_change_pct": 8.5,  # +8.5% increase

                    # Key whale positions
                    "key_whales": [
                        {
                            "wallet_id": "GOV_WHALE_1...X8A",
                            "tokens_held": 85_000_000,
                            "voting_power_pct": 11.3,
                            "position_change_7d_pct": 12.5,  # Increased 12.5%
                            "action": "accumulating",
                            "likely_vote": "APPROVE"
                        },
                        {
                            "wallet_id": "GOV_WHALE_2...B3F",
                            "tokens_held": 72_000_000,
                            "voting_power_pct": 9.6,
                            "position_change_7d_pct": 8.2,
                            "action": "accumulating",
                            "likely_vote": "APPROVE"
                        },
                        {
                            "wallet_id": "GOV_WHALE_3...C9D",
                            "tokens_held": 68_000_000,
                            "voting_power_pct": 9.1,
                            "position_change_7d_pct": -5.5,  # Decreasing position
                            "action": "distributing",
                            "likely_vote": "REJECT"
                        }
                    ],

                    # Voting power distribution
                    "voting_power_likely_approve": 68.5,  # % voting power leaning approve
                    "voting_power_likely_reject": 15.2,
                    "voting_power_uncertain": 16.3,

                    # Overall assessment
                    "prediction": "Proposal #45 will likely be APPROVED. 73% of influential wallets are accumulating governance tokens, signaling strong support.",
                    "risk_level": "LOW",  # Low risk for governance disruption

                    # Alerts
                    "alerts": [
                        "✅ 11/15 whales accumulating governance tokens (bullish)",
                        "✅ +45M tokens accumulated in last 7 days",
                        "⚠️ 68.5% voting power leans APPROVE, above 60% threshold"
                    ],

                    # Historical token accumulation (7 days)
                    "history_7d": [
                        {"day": 0, "tokens_accumulated": 0, "whales_accumulating": 5},
                        {"day": 1, "tokens_accumulated": 5_000_000, "whales_accumulating": 6},
                        {"day": 2, "tokens_accumulated": 8_000_000, "whales_accumulating": 7},
                        {"day": 3, "tokens_accumulated": 12_000_000, "whales_accumulating": 8},
                        {"day": 4, "tokens_accumulated": 18_000_000, "whales_accumulating": 9},
                        {"day": 5, "tokens_accumulated": 28_000_000, "whales_accumulating": 10},
                        {"day": 6, "tokens_accumulated": 38_000_000, "whales_accumulating": 11},
                        {"day": 7, "tokens_accumulated": 45_000_000, "whales_accumulating": 11}
                    ]
                }
            },

            # Agent 6: Futures Impact Analyzer
            "agent_6_futures_impact": {
                "agent_name": "Futures Impact Analyzer",
                "status": "mocked",
                "data": {
                    # Hypothetical transaction being analyzed
                    "transaction_type": "large_sell",
                    "wallet_id": "WHALE_SELLER...F9X",
                    "hypothetical_volume": 5_000_000,  # 5M QUBIC
                    "current_wallet_balance": 25_000_000,
                    "transaction_pct_of_balance": 20.0,  # Selling 20% of holdings

                    # Impact prediction
                    "impact_level": "HIGH",  # LOW | MEDIUM | HIGH | CRITICAL
                    "confidence": 0.82,
                    "price_impact_pct": -8.5,  # Predicted -8.5% price drop
                    "network_reaction": "panic_sell",  # calm | concern | stress | panic_sell

                    # Market context (from /balances/{id})
                    "current_market_conditions": {
                        "total_circulating_supply": 1_500_000_000,
                        "24h_volume": 45_000_000,
                        "transaction_vs_daily_volume_pct": 11.1,  # 5M = 11.1% of daily volume
                        "market_depth": "shallow",  # deep | moderate | shallow
                        "current_sentiment": "bearish"  # From Agent 1
                    },

                    # Historical analysis (similar transactions)
                    "similar_transactions_analyzed": 8,
                    "historical_patterns": [
                        {
                            "date": "2025-11-15",
                            "volume_sold": 4_800_000,
                            "price_impact_pct": -7.2,
                            "panic_triggered": True,
                            "recovery_time_hours": 18
                        },
                        {
                            "date": "2025-10-22",
                            "volume_sold": 5_200_000,
                            "price_impact_pct": -9.1,
                            "panic_triggered": True,
                            "recovery_time_hours": 24
                        },
                        {
                            "date": "2025-09-08",
                            "volume_sold": 6_000_000,
                            "price_impact_pct": -12.5,
                            "panic_triggered": True,
                            "recovery_time_hours": 36
                        }
                    ],
                    "avg_historical_impact_pct": -9.6,

                    # Chain reaction simulation
                    "predicted_chain_reaction": {
                        "phase_1_immediate": {
                            "time": "0-30 minutes",
                            "price_drop_pct": -5.2,
                            "wallets_likely_to_panic_sell": 8,
                            "estimated_panic_volume": 3_200_000
                        },
                        "phase_2_cascade": {
                            "time": "30min-2hours",
                            "additional_price_drop_pct": -2.8,
                            "total_price_drop_pct": -8.0,
                            "stop_loss_triggers_estimated": 15,
                            "estimated_cascade_volume": 5_800_000
                        },
                        "phase_3_stabilization": {
                            "time": "2-6 hours",
                            "additional_price_drop_pct": -0.5,
                            "total_price_drop_pct": -8.5,
                            "market_state": "oversold",
                            "bounce_probability": 0.65
                        }
                    },

                    # Smart contract impact (from /querySmartContract)
                    "smart_contract_effects": [
                        {
                            "contract": "LIQUIDITY_POOL_A",
                            "current_liquidity": 85_000_000,
                            "estimated_liquidity_after": 72_000_000,
                            "liquidity_drop_pct": -15.3,
                            "slippage_increase_pct": 8.2
                        },
                        {
                            "contract": "STAKING_CONTRACT_B",
                            "current_staked": 120_000_000,
                            "estimated_unstake_triggered": 12_000_000,
                            "unstake_pct": 10.0
                        }
                    ],

                    # Recommendations
                    "prediction": "If wallet WHALE_SELLER sells 5M QUBIC, expect -8.5% price drop and panic cascade. High risk scenario.",
                    "recommended_actions": [
                        "Alert monitoring system",
                        "Prepare liquidity buffers in DEX pools",
                        "Consider circuit breaker activation if price drops >10%",
                        "Monitor for stop-loss cascades"
                    ],
                    "risk_level": "HIGH",

                    # Alerts
                    "alerts": [
                        "🚨 HIGH: 5M QUBIC sell would trigger -8.5% price drop",
                        "⚠️ Chain reaction likely: 8 wallets may panic sell (+3.2M volume)",
                        "⚠️ Transaction = 11.1% of daily volume (very high)",
                        "⚠️ Similar transactions caused -7% to -12% drops historically"
                    ],

                    # Alternative scenarios (what-if analysis)
                    "alternative_scenarios": [
                        {
                            "scenario": "If sold in 5 smaller batches over 24h",
                            "price_impact_pct": -3.2,
                            "panic_probability": 0.15,
                            "recommended": True
                        },
                        {
                            "scenario": "If sold during high volume period",
                            "price_impact_pct": -5.5,
                            "panic_probability": 0.35,
                            "recommended": False
                        },
                        {
                            "scenario": "If current transaction executed immediately",
                            "price_impact_pct": -8.5,
                            "panic_probability": 0.75,
                            "recommended": False
                        }
                    ],

                    # Historical impact comparison (24h)
                    "history_24h": [
                        {"hour": 0, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 1, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 2, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 3, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 4, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 5, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 6, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 7, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 8, "hypothetical_impact": -2.5, "simulations_run": 1},
                        {"hour": 9, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 10, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 11, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 12, "hypothetical_impact": -5.2, "simulations_run": 1},
                        {"hour": 13, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 14, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 15, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 16, "hypothetical_impact": -3.8, "simulations_run": 1},
                        {"hour": 17, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 18, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 19, "hypothetical_impact": -8.5, "simulations_run": 1},
                        {"hour": 20, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 21, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 22, "hypothetical_impact": 0, "simulations_run": 0},
                        {"hour": 23, "hypothetical_impact": 0, "simulations_run": 0}
                    ]
                }
            }
        }
