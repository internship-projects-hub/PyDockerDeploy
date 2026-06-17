from fastapi import FastAPI
from datetime import datetime

app = FastAPI(
    title="PyDockerDeploy",
    description="Dockerized FastAPI Backend",
    version="1.0.0"
)


@app.get("/", tags=["Root"])
async def root():
    return {
        "project": "PyDockerDeploy",
        "message": "API is running successfully"
    }


@app.get("/health", tags=["Health"])
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.get("/info", tags=["Info"])
async def info():
    return {
        "name": "PyDockerDeploy",
        "version": "1.0.0",
        "framework": "FastAPI"
    }
