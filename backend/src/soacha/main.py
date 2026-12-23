"""Point d'entrée de l'API FastAPI.

Lancement en local : uv run uvicorn soacha.main:app --reload
Documentation interactive : http://localhost:8000/docs
"""

from fastapi import FastAPI

from soacha import __version__
from soacha.api import health
from soacha.core.config import get_settings
from soacha.core.logging import configure_logging


def create_app() -> FastAPI:
    """Fabrique de l'application (pattern « application factory ») :
    les tests peuvent créer une application neuve et isolée."""
    settings = get_settings()
    configure_logging(settings)

    app = FastAPI(title="Soacha", version=__version__)
    app.include_router(health.router, prefix="/api/v1")
    return app


app = create_app()
