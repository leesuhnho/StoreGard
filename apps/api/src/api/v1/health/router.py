from datetime import UTC, datetime

from fastapi import APIRouter, Response, status
from pydantic import BaseModel

from src.core.cache import check_redis_connection
from src.core.config import settings
from src.core.database import check_database_connection
from src.workers.health import check_celery_worker

router = APIRouter()


class HealthChecks(BaseModel):
    api: str
    database: str
    redis: str


class HealthResponse(BaseModel):
    status: str
    service: str
    environment: str
    version: str
    timestamp: datetime
    checks: HealthChecks


class WorkerHealthResponse(BaseModel):
    status: str
    service: str
    environment: str
    version: str
    timestamp: datetime
    worker: str


def build_health_response(response: Response | None = None) -> HealthResponse:
    database_is_connected = check_database_connection()
    redis_is_connected = check_redis_connection()
    is_healthy = database_is_connected and redis_is_connected
    response_status = "ok" if is_healthy else "degraded"

    if response is not None and not is_healthy:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return HealthResponse(
        status=response_status,
        service=settings.app_name,
        environment=settings.environment,
        version=settings.app_version,
        timestamp=datetime.now(UTC),
        checks=HealthChecks(
            api="ok",
            database="ok" if database_is_connected else "error",
            redis="ok" if redis_is_connected else "error",
        ),
    )


def build_worker_health_response(response: Response | None = None) -> WorkerHealthResponse:
    worker_is_connected = check_celery_worker()

    if response is not None and not worker_is_connected:
        response.status_code = status.HTTP_503_SERVICE_UNAVAILABLE

    return WorkerHealthResponse(
        status="ok" if worker_is_connected else "degraded",
        service=settings.app_name,
        environment=settings.environment,
        version=settings.app_version,
        timestamp=datetime.now(UTC),
        worker="ok" if worker_is_connected else "error",
    )


@router.get("", response_model=HealthResponse)
def health_check(response: Response) -> HealthResponse:
    return build_health_response(response)


@router.get("/", response_model=HealthResponse, include_in_schema=False)
def health_check_with_trailing_slash(response: Response) -> HealthResponse:
    return build_health_response(response)


@router.get("/worker", response_model=WorkerHealthResponse)
def worker_health_check(response: Response) -> WorkerHealthResponse:
    return build_worker_health_response(response)
