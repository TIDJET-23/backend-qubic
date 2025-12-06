"""
QUBIC AEGIS v2.0 - Main Entry Point
AI Multi-Agent Security System for Qubic Blockchain
"""
from dotenv import load_dotenv
from fastapi import FastAPI
from app.middleware import setup_cors
from app.routes import analysis_router, websocket_router

# Load environment variables
load_dotenv()

# Create FastAPI application
app = FastAPI(
    title="QUBIC AEGIS v2.0",
    description="AI Multi-Agent Predictive Security & Risk Intelligence for Qubic Blockchain",
    version="2.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# Setup middleware
setup_cors(app)

# Include routes
app.include_router(analysis_router)
app.include_router(websocket_router)
@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "service": "QUBIC AEGIS",
        "version": "2.0.0",
        "status": "operational",
        "docs": "/docs"
    }

if __name__ == "__main__":
    import uvicorn
    print("Starting QUBIC AEGIS v2.0...")
    print("Real Qubic API Integration: ENABLED")
    print("WebSocket Streaming: ENABLED")
    print("Feature Builder: ENABLED")
    print("\n" + "="*50)
    print("QUBIC AEGIS v2.0 - Hackathon 2025")
    print("Predictive AI Multi-Agent Security")
    print("="*50 + "\n")

    uvicorn.run(app, host="0.0.0.0", port=8000)
