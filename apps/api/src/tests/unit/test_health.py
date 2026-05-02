from fastapi.testclient import TestClient

from src.api.v1.health import router as health_router
from src.main import app


def test_health_check(monkeypatch) -> None:
    monkeypatch.setattr(health_router, "check_database_connection", lambda: True)
    monkeypatch.setattr(health_router, "check_redis_connection", lambda: True)
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["service"] == "StoreGard API"
    assert response.json()["checks"]["api"] == "ok"
    assert response.json()["checks"]["database"] == "ok"
    assert response.json()["checks"]["redis"] == "ok"


def test_health_check_returns_unavailable_when_database_is_down(monkeypatch) -> None:
    monkeypatch.setattr(health_router, "check_database_connection", lambda: False)
    monkeypatch.setattr(health_router, "check_redis_connection", lambda: True)
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["status"] == "degraded"
    assert response.json()["checks"]["database"] == "error"
    assert response.json()["checks"]["redis"] == "ok"


def test_health_check_returns_unavailable_when_redis_is_down(monkeypatch) -> None:
    monkeypatch.setattr(health_router, "check_database_connection", lambda: True)
    monkeypatch.setattr(health_router, "check_redis_connection", lambda: False)
    client = TestClient(app)

    response = client.get("/health")

    assert response.status_code == 503
    assert response.json()["status"] == "degraded"
    assert response.json()["checks"]["database"] == "ok"
    assert response.json()["checks"]["redis"] == "error"


def test_worker_health_check(monkeypatch) -> None:
    monkeypatch.setattr(health_router, "check_celery_worker", lambda: True)
    client = TestClient(app)

    response = client.get("/api/v1/health/worker")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"
    assert response.json()["worker"] == "ok"


def test_worker_health_check_returns_unavailable_when_worker_is_down(monkeypatch) -> None:
    monkeypatch.setattr(health_router, "check_celery_worker", lambda: False)
    client = TestClient(app)

    response = client.get("/api/v1/health/worker")

    assert response.status_code == 503
    assert response.json()["status"] == "degraded"
    assert response.json()["worker"] == "error"
