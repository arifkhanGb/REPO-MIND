"""API route modules.

- `health_router` — mounted at application root (`GET /health`)
- `api_router` — versioned API surface (`/api/v1/...`) for future endpoints
"""

from fastapi import APIRouter

from app.api.routes import health

health_router = health.router

api_router = APIRouter()
# Future versioned endpoints:
# api_router.include_router(repos.router, prefix="/repos", tags=["repos"])
