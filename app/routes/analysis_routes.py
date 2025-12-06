"""
Analysis Routes
Endpoints principaux pour l'analyse du réseau Qubic
"""
from fastapi import APIRouter, HTTPException
from typing import Dict, Any
from app.controllers.analysis_controller import AnalysisController

# Create the router
router = APIRouter(prefix="/api", tags=["Analysis"])
analysis_controller = AnalysisController()

@router.get("/health")
async def health_check() -> Dict[str, Any]:
    """
    Health check de l'application
    Returns:
        dict: Status et informations système
    """
    return {
        "status": "healthy",
        "service": "QUBIC AEGIS",
        "version": "2.0.0",
        "description": "AI Multi-Agent Predictive Security & Risk Intelligence",
        "endpoints": {
            "health": "/api/health",
            "analysis": "/api/analysis",
            "websocket": "/ws/monitor"
        },
        "agents": [
            "Emotional Network Agent",
            "Whale Behavior Predictor",
            "Shadow Wallet Detector",
            "Multiverse Simulator",
            "Governance Sentiment Predictor",
            "Futures Impact Analyzer"
        ]
    }

@router.get("/analysis")
async def get_complete_analysis() -> Dict[str, Any]:
    """
    Get the complete network analysis

    This route returns the results of ALL agents in a single response:
    - Emotional Network Agent
    - Whale Behavior Predictor
    - Shadow Wallet Detector
    - Multiverse Simulator
    - Governance Sentiment Predictor
    - Futures Impact Analyzer

    Returns:
        dict: Complete analysis with all agent results
    """
    # Call the controller
    return await analysis_controller.get_complete_analysis()
