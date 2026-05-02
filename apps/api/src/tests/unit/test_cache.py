from src.core.cache import check_redis_connection


class FakeRedisClient:
    def __init__(self, ping_result: bool) -> None:
        self.ping_result = ping_result

    def ping(self) -> bool:
        return self.ping_result


def test_check_redis_connection_returns_true_when_ping_succeeds(monkeypatch) -> None:
    monkeypatch.setattr("src.core.cache.get_redis_client", lambda: FakeRedisClient(True))

    assert check_redis_connection() is True


def test_check_redis_connection_returns_false_when_ping_fails(monkeypatch) -> None:
    monkeypatch.setattr("src.core.cache.get_redis_client", lambda: FakeRedisClient(False))

    assert check_redis_connection() is False
