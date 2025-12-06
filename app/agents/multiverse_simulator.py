"""
Agent 4: Smart Contract Multiverse Simulator
Explore plusieurs futurs possibles d'un smart contract
"""
import random
from typing import List, Dict, Any
from app.models.agent import (
    MultiverseResponse,
    HorizonSimulation,
    Scenario
)


class MultiverseSimulator:
    """
    Agent qui simule plusieurs futurs d'un smart contract

    Horizons temporels:
    - Court terme: +1 tick
    - Moyen terme: +10 ticks
    - Long terme: +100 ticks

    Types de risques détectés:
    - safe: État sûr
    - asset_loss: Perte d'assets possible
    - deadlock: État bloqué
    - re-entrancy: Vulnérabilité re-entrance
    - overflow: Dépassement d'entier
    - unauthorized_access: Accès non autorisé

    NOTE: Résultats MOCKÉS - l'agent réel est un endpoint externe
    """

    def __init__(self):
        self.name = "Multiverse Simulator"

    async def simulate(
        self,
        contract_state: Dict[str, Any],
        horizons: List[int] = [1, 10, 100]
    ) -> MultiverseResponse:
        """
        Simule plusieurs futurs du contrat

        Args:
            contract_state: État actuel du smart contract
            horizons: Horizons temporels à simuler (en ticks)

        Returns:
            MultiverseResponse avec les simulations (MOCKÉES)
        """
        # MOCK: Simulation de scénarios futurs
        simulations = []

        for horizon in horizons:
            # Générer plusieurs scénarios pour cet horizon
            num_scenarios = random.randint(3, 7)
            scenarios = []

            for i in range(num_scenarios):
                risk_types = ["safe", "asset_loss", "deadlock", "re-entrancy", "overflow", "unauthorized_access"]
                risk_type = random.choice(risk_types)
                risk_score = random.randint(0, 100) if risk_type != "safe" else random.randint(0, 30)

                scenario = Scenario(
                    scenario_id=f"H{horizon}_S{i+1}",
                    horizon_ticks=horizon,
                    risk_type=risk_type,
                    risk_score=risk_score,
                    probability=round(random.uniform(0.05, 0.40), 3),
                    description=self._get_scenario_description(risk_type, horizon),
                    mitigation=self._get_mitigation(risk_type) if risk_type != "safe" else None,
                )
                scenarios.append(scenario)

            # Scénario le plus risqué pour cet horizon
            highest_risk = max(scenarios, key=lambda x: x.risk_score)

            simulations.append(HorizonSimulation(
                horizon_ticks=horizon,
                scenarios_explored=num_scenarios,
                scenarios=scenarios,
                highest_risk_scenario=highest_risk,
                safe_probability=round(sum(1 for s in scenarios if s.risk_type == "safe") / num_scenarios, 2),
            ))

        # Évaluation globale
        all_risks = [s.risk_score for sim in simulations for s in sim.scenarios]
        max_risk = max(all_risks)
        avg_risk = sum(all_risks) / len(all_risks)

        return MultiverseResponse(
            contract_index=contract_state.get("contract_index", 0),
            simulations=simulations,
            total_scenarios_explored=sum(sim.scenarios_explored for sim in simulations),
            max_risk_score=max_risk,
            avg_risk_score=round(avg_risk, 1),
            overall_safety=self._get_safety_rating(max_risk),
            critical_warning=self._get_warning(max_risk, simulations),
            timestamp="",
        )

    def _get_scenario_description(self, risk_type: str, horizon: int) -> str:
        """Générer la description du scénario"""
        descriptions = {
            "safe": f"Contrat fonctionne normalement au tick +{horizon}. Aucune vulnérabilité détectée.",
            "asset_loss": f"Au tick +{horizon}: L'utilisateur pourrait perdre des assets à cause d'un calcul de balance incorrect.",
            "deadlock": f"Au tick +{horizon}: Le contrat entre dans un état bloqué. Aucune opération ultérieure possible.",
            "re-entrancy": f"Au tick +{horizon}: Vulnérabilité de re-entrance permet des appels récursifs, drainant le contrat.",
            "overflow": f"Au tick +{horizon}: Dépassement d'entier détecté dans le calcul de balance. Perte catastrophique possible.",
            "unauthorized_access": f"Au tick +{horizon}: Utilisateur non autorisé obtient des privilèges admin via manipulation de paramètres.",
        }
        return descriptions.get(risk_type, "Scénario inconnu")

    def _get_mitigation(self, risk_type: str) -> str:
        """Obtenir la recommandation de mitigation"""
        mitigations = {
            "asset_loss": "Ajouter la librairie SafeMath pour toutes les opérations arithmétiques. Implémenter des vérifications de sanité des balances.",
            "deadlock": "Ajouter un mécanisme de timeout. Implémenter une fonction de retrait d'urgence.",
            "re-entrancy": "Implémenter le pattern checks-effects-interactions. Ajouter un guard de re-entrance.",
            "overflow": "Utiliser SafeMath pour tous les calculs. Ajouter des contraintes de valeur maximale.",
            "unauthorized_access": "Implémenter le contrôle d'accès basé sur les rôles (RBAC). Ajouter multi-sig pour les fonctions admin.",
        }
        return mitigations.get(risk_type, "Effectuer un audit de sécurité approfondi")

    def _get_safety_rating(self, max_risk: float) -> str:
        """Déterminer la notation de sécurité globale"""
        if max_risk < 30:
            return "SAFE"
        elif max_risk < 60:
            return "MODERATE_RISK"
        elif max_risk < 85:
            return "HIGH_RISK"
        else:
            return "CRITICAL_RISK"

    def _get_warning(self, max_risk: float, simulations: List[HorizonSimulation]) -> str:
        """Générer un avertissement critique si nécessaire"""
        if max_risk > 85:
            critical_scenarios = []
            for sim in simulations:
                for scenario in sim.scenarios:
                    if scenario.risk_score > 85:
                        critical_scenarios.append(scenario)

            if critical_scenarios:
                top_scenario = max(critical_scenarios, key=lambda x: x.risk_score)
                return f"CRITIQUE: Vulnérabilité {top_scenario.risk_type.upper()} détectée avec {top_scenario.risk_score}% de sévérité. Action immédiate requise."

        return None
