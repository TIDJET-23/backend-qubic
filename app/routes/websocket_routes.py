"""
WebSocket Routes
Real-time streaming of network analyses
"""
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from datetime import datetime
import json
import asyncio
from app.controllers.websocket_controller import WebSocketController

# Create the router
router = APIRouter(tags=["WebSocket"])
ws_controller = WebSocketController()
streaming_task = None

class ConnectionManager:
    """
    WebSocket Connection Manager

    Responsibilities:
    - Handle connections/disconnections
    - Broadcast analyses to all clients
    """

    def __init__(self):
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        """Accept a new connection"""
        await websocket.accept()
        self.active_connections.append(websocket)
        print(f"✅ Client connected. Total: {len(self.active_connections)}")

    def disconnect(self, websocket: WebSocket):
        """Remove a connection"""
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)
            print(f"👋 Client disconnected. Remaining: {len(self.active_connections)}")

    async def send_message(self, message: dict, websocket: WebSocket):
        """Send a message to a specific client"""
        try:
            await websocket.send_json(message)
        except Exception as e:
            print(f"❌ Send error: {e}")

    async def broadcast(self, message: dict):
        """
        Broadcast a message to all connected clients

        Args:
            message: Full analysis to send
        """
        disconnected = []

        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception as e:
                print(f"❌ Broadcast error: {e}")
                disconnected.append(connection)

        # Clean dead connections
        for conn in disconnected:
            self.disconnect(conn)

        if self.active_connections:
            print(f"📤 Analysis broadcast to {len(self.active_connections)} client(s)")


manager = ConnectionManager()

@router.websocket("/ws/monitor")
async def websocket_monitor(websocket: WebSocket):
    """WebSocket for real-time monitoring"""
    global streaming_task

    # Accept the connection
    await manager.connect(websocket)

    try:
        # Welcome message
        await manager.send_message({
            "type": "connection",
            "status": "connected",
            "message": "Connected to QUBIC AEGIS monitoring",
            "timestamp": datetime.utcnow().isoformat(),
        }, websocket)

        # Start streaming if not already running
        if streaming_task is None or streaming_task.done():
            print("🚀 Starting streaming...")
            streaming_task = asyncio.create_task(
                ws_controller.start_streaming(manager.broadcast)
            )

        # Reception loop
        while True:
            try:
                data = await websocket.receive_text()

                # Ping/Pong
                if data == "ping" or (data.startswith("{") and "ping" in data):
                    await manager.send_message({
                        "type": "pong",
                        "timestamp": datetime.utcnow().isoformat()
                    }, websocket)

            except WebSocketDisconnect:
                manager.disconnect(websocket)
                break

        # Stop streaming if no clients remain
        if len(manager.active_connections) == 0:
            print("⏸️ No clients — stopping streaming")
            ws_controller.stop_streaming()

    except Exception as e:
        print(f"❌ WebSocket error: {e}")
        manager.disconnect(websocket)


async def broadcast_analysis(analysis_data: dict):
    """
    Broadcast a full analysis to all clients

    Called by the orchestrator after each analysis cycle

    Args:
        analysis_data: Full analysis (all agents)
    """
    message = {
        "type": "analysis",
        "timestamp": datetime.utcnow().isoformat(),
        "data": analysis_data
    }

    await manager.broadcast(message)
