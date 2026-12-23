"""Point de contrôle de santé : permet à Docker, à la CI ou à un superviseur
de vérifier que l'API répond."""

from fastapi import APIRouter
from pydantic import BaseModel

from soacha import __version__
from soacha.core.config import get_settings

router = APIRouter(tags=["santé"])


class HealthResponse(BaseModel):
    status: str
    version: str
    environment: str


@router.get("/health")
def health() -> HealthResponse:
    return HealthResponse(
        status="ok",
        version=__version__,
        environment=get_settings().environment,
    )
