import os
from fastapi import FastAPI
from app.routes import router

app = FastAPI(
    title="One-Click Deploy Pipeline Demo",
    description="A production-ready CI/CD pipeline demo with FastAPI",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def root():
    return {
        "message": "Welcome to the Deploy Pipeline API",
        "docs": "/docs",
        "health": "/health"
    }


@app.get("/health")
def health():
    return {
        "status": "ok",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development")
    }
