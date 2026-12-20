
from fastapi import FastAPI

from backend.app.api.routes.tasks import router as tasks_router
from backend.app.database.connection import Base, engine
from backend.app.database import models

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="LifePilot API",
    description="AI-powered Personal Life Assistant",
    version="1.0.0",
)

app.include_router(tasks_router, prefix="/api/v1")


@app.get("/")
def root():
    return {
        "application": "LifePilot",
        "message": "Welcome to LifePilot API",
    }


@app.get("/health")
def health_check():
    return {
        "status": "ok",
        "application": "LifePilot",
    }
