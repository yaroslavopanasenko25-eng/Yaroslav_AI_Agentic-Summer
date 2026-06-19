"""FastAPI application entry point for GuardianEye backend services.

This module wires the HTTP application, configures CORS for frontend
communication, and exposes health check endpoints for operational readiness.
"""

from __future__ import annotations

import os
from typing import List

from fastapi import APIRouter, FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware


api_router = APIRouter(prefix="/api/v1", tags=["system"])


@api_router.get("/health", summary="Versioned backend health check")
def api_health() -> dict[str, str]:
    """Return service health status for versioned API clients.

    Returns:
        A dictionary containing service and status metadata.
    """

    return {"service": "guardianeye-backend", "status": "ok", "version": "v1"}


def _load_allowed_origins() -> List[str]:
    """Read frontend origins from the environment.

    Returns:
        A list of allowed CORS origins.
    """

    raw_origins: str = os.getenv("FRONTEND_ORIGIN", "http://localhost:3000")
    return [origin.strip() for origin in raw_origins.split(",") if origin.strip()]


app = FastAPI(
    title="GuardianEye Backend",
    description="Ukraine air raid defense analytics API",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=_load_allowed_origins(),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", summary="Root backend health check")
def root_health() -> dict[str, str]:
    """Return a basic backend health response.

    Raises:
        HTTPException: If a non-recoverable health issue is detected.

    Returns:
        A status payload indicating the backend is healthy.
    """

    try:
        return {"service": "guardianeye-backend", "status": "ok"}
    except Exception as exc:  # pragma: no cover - defensive safeguard
        raise HTTPException(status_code=500, detail=f"Health check failure: {exc}") from exc


app.include_router(api_router)
