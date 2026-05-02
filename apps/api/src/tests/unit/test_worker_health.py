from src.workers import health as worker_health


class FakeAsyncResult:
    def __init__(self, value: str) -> None:
        self.value = value

    def get(self, timeout: float) -> str:
        return self.value


class FakePingTask:
    def __init__(self, value: str) -> None:
        self.value = value

    def delay(self) -> FakeAsyncResult:
        return FakeAsyncResult(self.value)


def test_check_celery_worker_returns_true_when_ping_returns_pong(monkeypatch) -> None:
    monkeypatch.setattr(worker_health, "ping", FakePingTask("pong"))

    assert worker_health.check_celery_worker() is True


def test_check_celery_worker_returns_false_for_unexpected_ping(monkeypatch) -> None:
    monkeypatch.setattr(worker_health, "ping", FakePingTask("unexpected"))

    assert worker_health.check_celery_worker() is False
