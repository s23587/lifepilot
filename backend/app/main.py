from fastapi import FastAPI

from backend.app.config import settings


app = FastAPI(
    title=settings.app_name,
    description="AI-powered personal life assistant",
    version="0.1.0",
)


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "application": settings.app_name,
    }


@app.get("/")
def root():
    return {
        "message": "Welcome to LifePilot API",
    }