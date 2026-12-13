"""FastAPI application entrypoint."""

from fastapi import FastAPI

from app import __version__
from app.api import api_router, health_router
from app.core.config import settings

APP_DESCRIPTION = (
    "REPO-MIND analyzes GitHub repositories using embeddings and retrieval "
    "to answer questions about codebases."
)


def create_app() -> FastAPI:
    """Build and configure the FastAPI application."""
    application = FastAPI(
        title=settings.app_name,
        version=__version__,
        description=APP_DESCRIPTION,
        debug=settings.debug,
    )

    _register_routes(application)
    return application


def _register_routes(application: FastAPI) -> None:
    """Attach routers — keep startup wiring in one place."""
    # Liveness: GET /health
    application.include_router(health_router)

    # Versioned API namespace for future endpoints (e.g. /api/v1/repos)
    application.include_router(api_router, prefix=settings.api_prefix)


app = create_app()
