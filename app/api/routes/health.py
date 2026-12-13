"""Health check endpoints."""

from fastapi import APIRouter
from pydantic import BaseModel, Field

from app import __version__
from app.core.config import settings

router = APIRouter(tags=["health"])


class HealthResponse(BaseModel):
    """Application liveness payload."""

    status: str = Field(description="Overall service status")
    service: str
    version: str
    environment: str


@router.get("/health", response_model=HealthResponse)
async def health_check() -> HealthResponse:
    """Return JSON indicating application status."""
    return HealthResponse(
        status="ok",
        service=settings.app_name,
        version=__version__,
        environment=settings.app_env,
    )
