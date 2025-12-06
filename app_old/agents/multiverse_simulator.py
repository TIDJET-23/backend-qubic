"""
Smart Contract Multiverse Simulator
Explores multiple possible futures of a smart contract to identify bugs and dangerous states
"""
import random
from typing import Dict, Any, List


class MultiverseSimulator:
    """
    Agent 4: Smart Contract Multiverse Simulator

    Objective: Explore multiple possible futures of a smart contract
    Simulates states at different time horizons (+1 tick, +10 ticks, +100 ticks)
    Identifies: bugs, deadlocks, dangerous states

    NOTE: Results are MOCKED - agents are external endpoints
    """

    def __init__(self):
        self.name = "Multiverse Simulator"

    async def simulate(self, contract_state: Dict[str, Any], horizons: List[int] = [1, 10, 100]) -> Dict[str, Any]:
        """
        Simulate multiple contract futures

        Args:
            contract_state: Current smart contract state
            horizons: Time horizons to simulate (in ticks)

        Returns:
            Mocked simulation result (real agent is external)
        """

        # MOCK: Simulate external agent response
        simulations = []

        for horizon in horizons:
            # Simulate random scenarios
            num_scenarios = random.randint(3, 7)
            scenarios = []

            for i in range(num_scenarios):
                risk_types = ["safe", "asset_loss", "deadlock", "re-entrancy", "overflow", "unauthorized_access"]
                risk_type = random.choice(risk_types)
                risk_score = random.randint(0, 100) if risk_type != "safe" else random.randint(0, 30)

                scenario = {
                    "scenario_id": f"H{horizon}_S{i+1}",
                    "horizon_ticks": horizon,
                    "risk_type": risk_type,
                    "risk_score": risk_score,
                    "probability": round(random.uniform(0.05, 0.40), 3),
                    "description": self._get_scenario_description(risk_type, horizon),
                    "mitigation": self._get_mitigation(risk_type) if risk_type != "safe" else None,
                }
                scenarios.append(scenario)

            # Find highest risk scenario for this horizon
            highest_risk = max(scenarios, key=lambda x: x["risk_score"])

            simulations.append({
                "horizon_ticks": horizon,
                "scenarios_explored": num_scenarios,
                "scenarios": scenarios,
                "highest_risk_scenario": highest_risk,
                "safe_probability": round(sum(1 for s in scenarios if s["risk_type"] == "safe") / num_scenarios, 2),
            })

        # Overall assessment
        all_risks = [s["risk_score"] for sim in simulations for s in sim["scenarios"]]
        max_risk = max(all_risks)
        avg_risk = sum(all_risks) / len(all_risks)

        analysis = {
            "agent": self.name,
            "status": "mocked",
            "contract_index": contract_state.get("contract_index", 0),
            "simulations": simulations,
            "total_scenarios_explored": sum(sim["scenarios_explored"] for sim in simulations),
            "max_risk_score": max_risk,
            "avg_risk_score": round(avg_risk, 1),
            "overall_safety": self._get_safety_rating(max_risk),
            "critical_warning": self._get_warning(max_risk, simulations),
        }

        return analysis

    def _get_scenario_description(self, risk_type: str, horizon: int) -> str:
        """Generate scenario description"""
        descriptions = {
            "safe": f"Contract operates normally at tick +{horizon}. No vulnerabilities detected.",
            "asset_loss": f"At tick +{horizon}: User could lose assets due to incorrect balance calculation.",
            "deadlock": f"At tick +{horizon}: Contract enters deadlocked state. No further operations possible.",
            "re-entrancy": f"At tick +{horizon}: Re-entrancy vulnerability allows recursive calls, draining contract.",
            "overflow": f"At tick +{horizon}: Integer overflow detected in balance calculation. Could cause catastrophic loss.",
            "unauthorized_access": f"At tick +{horizon}: Unauthorized user gains admin privileges through parameter manipulation.",
        }
        return descriptions.get(risk_type, "Unknown scenario")

    def _get_mitigation(self, risk_type: str) -> str:
        """Get mitigation recommendation"""
        mitigations = {
            "asset_loss": "Add SafeMath library for all arithmetic operations. Implement balance sanity checks.",
            "deadlock": "Add timeout mechanism. Implement emergency withdrawal function.",
            "re-entrancy": "Implement checks-effects-interactions pattern. Add re-entrancy guard.",
            "overflow": "Use SafeMath for all calculations. Add max value constraints.",
            "unauthorized_access": "Implement role-based access control (RBAC). Add multi-sig for admin functions.",
        }
        return mitigations.get(risk_type, "Conduct thorough security audit")

    def _get_safety_rating(self, max_risk: float) -> str:
        """Determine overall safety rating"""
        if max_risk < 30:
            return "SAFE"
        elif max_risk < 60:
            return "MODERATE_RISK"
        elif max_risk < 85:
            return "HIGH_RISK"
        else:
            return "CRITICAL_RISK"

    def _get_warning(self, max_risk: float, simulations: List[Dict]) -> str:
        """Generate critical warning if needed"""
        if max_risk > 85:
            critical_scenarios = []
            for sim in simulations:
                for scenario in sim["scenarios"]:
                    if scenario["risk_score"] > 85:
                        critical_scenarios.append(scenario)

            if critical_scenarios:
                top_scenario = max(critical_scenarios, key=lambda x: x["risk_score"])
                return f"CRITICAL: {top_scenario['risk_type'].upper()} vulnerability detected with {top_scenario['risk_score']}% severity. Immediate action required."

        return None
