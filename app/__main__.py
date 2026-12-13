"""Development server entrypoint: ``python -m app`` or ``repo-mind``."""

from __future__ import annotations

import uvicorn

from app.core.config import settings


def main() -> None:
    """Run Uvicorn with auto-reload in development."""
    reload = settings.app_env == "development"
    uvicorn.run(
        "app.main:app",
        host=settings.app_host,
        port=settings.app_port,
        reload=reload,
        reload_dirs=["app"] if reload else None,
    )


if __name__ == "__main__":
    main()
