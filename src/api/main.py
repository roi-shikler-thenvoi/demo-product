"""Acme Analytics API server."""

from fastapi import FastAPI
from src.api.routes import dashboard, export, auth

app = FastAPI(title="Acme Analytics", version="2.4.1")

app.include_router(dashboard.router, prefix="/api/v1/dashboard", tags=["dashboard"])
app.include_router(export.router, prefix="/api/v1/export", tags=["export"])
app.include_router(auth.router, prefix="/api/v1/auth", tags=["auth"])


@app.get("/health")
async def health():
    return {"status": "ok", "version": "2.4.1"}
