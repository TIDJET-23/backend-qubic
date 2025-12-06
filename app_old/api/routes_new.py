"""
NEW API Routes for QUBIC AEGIS
Refactored to use real Qubic API + Feature Builder + Mocked Agents
"""
import asyncio
from datetime import datetime
from typing import Optional, Dict, Any
from fastapi import APIRouter, WebSocket, WebSocketDisconnect, HTTPException
from pydantic import BaseModel

from app.services.aegis_orchestrator import AegisOrchestrator
from app.config import settings

router = APIRouter()

# Global orchestrator instance
orchestrator = AegisOrchestrator()

# WebSocket connection manager
class ConnectionManager:
    """Manages WebSocket connections"""

    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        """Broadcast message to all connected clients"""
        disconnected = []
        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                print(f"❌ Error broadcasting: {e}")
                disconnected.append(connection)

        for conn in disconnected:
            self.disconnect(conn)

manager = ConnectionManager()

# Background streaming task
stream_task = None
is_streaming = False


async def stream_network_analysis():
    """
    Background task that continuously analyzes the network and broadcasts results
    """
    global is_streaming
    is_streaming = True

    print("🚀 Starting network analysis stream...")

    try:
        while is_streaming:
            try:
                # Run complete network analysis
                analysis = await orchestrator.analyze_network()

                # Prepare message for frontend
                message = {
                    "type": "network_analysis",
                    "timestamp": datetime.utcnow().isoformat(),
                    "data": {
                        "analysis_id": analysis["analysis_id"],
                        "tick": analysis["network_snapshot"]["tick"],
                        "overall_risk": analysis["overall_risk"],
                        "agent_results": analysis["agent_results"],
                        "network_features": analysis["features"]["network"],
                        "top_wallets": analysis["features"]["top_wallets"],
                        "processing_time_ms": analysis["processing_time_ms"],
                    }
                }

                # Broadcast to all connected clients
                if manager.active_connections:
                    await manager.broadcast(message)
                    print(f"📤 Broadcasted analysis to {len(manager.active_connections)} clients")

                # Wait before next analysis (configurable interval)
                await asyncio.sleep(settings.MOCK_DATA_INTERVAL)

            except Exception as e:
                print(f"❌ Error in analysis loop: {e}")
                import traceback
                traceback.print_exc()
                await asyncio.sleep(5)  # Wait before retry

    except Exception as e:
        print(f"❌ Fatal error in stream: {e}")
    finally:
        is_streaming = False
        print("🛑 Network analysis stream stopped")


# ==================== WEBSOCKET ENDPOINT ====================

@router.websocket("/ws/monitor")
async def websocket_monitor(websocket: WebSocket):
    """
    WebSocket endpoint for real-time network monitoring
    Broadcasts continuous network analysis results
    """
    global stream_task, is_streaming

    await manager.connect(websocket)
    print(f"✅ WebSocket connected. Total connections: {len(manager.active_connections)}")

    try:
        # Start streaming task if not already running
        if not is_streaming:
            print("🚀 Starting network analysis stream task...")
            stream_task = asyncio.create_task(stream_network_analysis())

        # Send welcome message
        await websocket.send_json({
            "type": "connection",
            "status": "connected",
            "message": "Connected to QUBIC AEGIS Network Monitoring",
            "timestamp": datetime.utcnow().isoformat(),
        })

        # Keep connection alive
        while True:
            try:
                # Wait for client messages (ping/pong)
                data = await websocket.receive_text()

                # Handle commands if needed
                if data == "ping":
                    await websocket.send_json({
                        "type": "pong",
                        "timestamp": datetime.utcnow().isoformat()
                    })

            except WebSocketDisconnect:
                break

    except Exception as e:
        print(f"❌ WebSocket error: {e}")
    finally:
        manager.disconnect(websocket)
        print(f"👋 WebSocket disconnected. Remaining: {len(manager.active_connections)}")

        # Stop streaming if no connections left
        if len(manager.active_connections) == 0:
            is_streaming = False
            print("⏸️ No active connections - pausing stream")


# ==================== REST API ENDPOINTS ====================

@router.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "QUBIC AEGIS v2.0",
        "version": "2.0.0",
        "architecture": "Real Qubic API + Mocked Agents",
        "features": {
            "qubic_api_integration": True,
            "feature_builder": True,
            "mocked_agents": True,
            "mocked_webhooks": True,
            "real_time_websocket": True,
        },
        "agents": [
            "Emotional Network Agent",
            "Whale Behavior Predictor",
            "Shadow Wallet Detector",
            "Multiverse Simulator",
            "Governance Sentiment Predictor",
            "Futures Impact Analyzer",
        ]
    }


@router.get("/api/analysis/latest")
async def get_latest_analysis():
    """
    Get the most recent network analysis
    """
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available yet")

    return {
        "status": "success",
        "analysis": analyses[0],
    }


@router.get("/api/analysis/history")
async def get_analysis_history(limit: int = 10):
    """
    Get recent analysis history

    Args:
        limit: Number of recent analyses to return (default: 10, max: 100)
    """
    limit = min(limit, 100)  # Cap at 100
    analyses = await orchestrator.get_recent_analyses(limit=limit)

    return {
        "status": "success",
        "count": len(analyses),
        "analyses": analyses,
    }


# ==================== AGENT-SPECIFIC ENDPOINTS ====================

@router.get("/api/agents/emotional-network")
async def get_emotional_analysis():
    """Get latest emotional network analysis"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["agent_results"]["emotional_network"]


@router.get("/api/agents/whale-behavior")
async def get_whale_analysis():
    """Get latest whale behavior analysis"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["agent_results"]["whale_behavior"]


@router.get("/api/agents/shadow-wallets")
async def get_shadow_analysis():
    """Get latest shadow wallet detection"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["agent_results"]["shadow_wallets"]


@router.get("/api/agents/multiverse")
async def get_multiverse_analysis():
    """Get latest multiverse simulation"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["agent_results"]["multiverse_simulation"]


@router.get("/api/agents/governance")
async def get_governance_analysis():
    """Get latest governance sentiment analysis"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["agent_results"]["governance_sentiment"]


@router.get("/api/agents/futures-impact")
async def get_futures_analysis():
    """Get latest futures impact analysis"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["agent_results"]["futures_impact"]


# ==================== WEBHOOK TESTING ====================

class WebhookTestRequest(BaseModel):
    """Request model for testing webhook"""
    alert_type: str = "test_alert"
    severity: str = "MEDIUM"
    message: str = "Test alert from QUBIC AEGIS"


@router.post("/api/webhook/test")
async def test_webhook(request: WebhookTestRequest):
    """
    Test webhook integration (MOCKED)

    Sends a test alert to n8n webhook
    """
    result = await orchestrator.webhook_service.send_alert(
        alert_type=request.alert_type,
        severity=request.severity,
        message=request.message,
        data={"test": True}
    )

    return {
        "status": "success",
        "message": "Webhook test completed (MOCKED)",
        "result": result,
    }


@router.get("/api/webhook/history")
async def get_webhook_history(limit: int = 10):
    """
    Get recent webhook sends (for debugging)
    """
    webhooks = orchestrator.webhook_service.get_sent_webhooks(limit=limit)

    return {
        "status": "success",
        "count": len(webhooks),
        "webhooks": webhooks,
    }


# ==================== NETWORK FEATURES ====================

@router.get("/api/features/network")
async def get_network_features():
    """Get latest network-level features"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    return analyses[0]["features"]["network"]


@router.get("/api/features/wallets")
async def get_wallet_features(limit: int = 10):
    """Get latest wallet-level features"""
    analyses = await orchestrator.get_recent_analyses(limit=1)
    if not analyses:
        raise HTTPException(status_code=404, detail="No analyses available")

    wallets = analyses[0]["features"]["top_wallets"]
    return wallets[:limit]


# ==================== MANUAL TRIGGER ====================

@router.post("/api/analyze/trigger")
async def trigger_manual_analysis():
    """
    Manually trigger a network analysis (useful for testing)
    """
    try:
        analysis = await orchestrator.analyze_network()

        return {
            "status": "success",
            "message": "Manual analysis completed",
            "analysis": analysis,
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


# ==================== SHUTDOWN ====================

@router.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    global is_streaming
    is_streaming = False
    await orchestrator.close()
    print("🛑 QUBIC AEGIS orchestrator shut down")
