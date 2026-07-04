from fastapi import APIRouter

from ..dependencies import SettingsDep
from ..schemas.api.health import HealthResponse, ServiceStatus

router = APIRouter()


@router.get("/health", response_model=HealthResponse, tags=["Health"])
async def health_check(settings: SettingsDep) -> HealthResponse:
    services = {
        "settings": ServiceStatus(status="healthy", message="HF settings loaded"),
        "storage": ServiceStatus(
            status="healthy",
            message=f"PostgreSQL target configured at {settings.postgres.database_url}",
        ),
        "indexing": ServiceStatus(
            status="healthy",
            message=f"OpenSearch target configured at {settings.opensearch.host}",
        ),
        "models": ServiceStatus(
            status="healthy",
            message=f"Default provider: {settings.default_model_provider}",
        ),
        "source": ServiceStatus(
            status="healthy",
            message=f"HF source base URL: {settings.source.base_url}",
        ),
    }

    return HealthResponse(
        status="ok",
        version=settings.app_version,
        environment=settings.environment,
        service_name=settings.service_name,
        services=services,
    )
