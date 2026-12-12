import logging
from fastapi import FastAPI

logging.basicConfig(
    level=logging.INFO,
    format='{"level":"%(levelname)s","message":"%(message)s"}'
)

logger = logging.getLogger("cloudforge")

app = FastAPI(
    title="CloudForge Demo API",
    version="0.1.0"
)

@app.get("/")
def root():
    logger.info("Root endpoint accessed")
    return {
        "service": "cloudforge-demo-api",
        "version": "0.1.0",
        "status": "running"
    }

@app.get("/health/live")
def liveness():
    return {"status": "alive"}

@app.get("/health/ready")
def readiness():
    return {"status": "ready"}