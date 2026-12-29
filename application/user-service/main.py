from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="Self-Healing Platform - User Service",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "service": "user-service",
        "status": "running",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }

@app.get("/health")
def health():
    return {
        "status": "healthy"
    }

@app.get("/ready")
def readiness():
    return {
        "status": "ready"
    }
