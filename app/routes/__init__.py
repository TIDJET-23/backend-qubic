"""
Routes Package
Export des routers pour main.py
"""
from app.routes.analysis_routes import router as analysis_router
from app.routes.websocket_routes import router as websocket_router, broadcast_analysis

__all__ = ["analysis_router", "websocket_router", "broadcast_analysis"]
