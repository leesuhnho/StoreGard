from celery.exceptions import CeleryError
from celery.exceptions import TimeoutError as CeleryTimeoutError
from kombu.exceptions import OperationalError

from src.workers.tasks import ping


def ping_celery_worker(timeout_seconds: float = 5.0) -> str:
    result = ping.delay()
    return result.get(timeout=timeout_seconds)


def check_celery_worker(timeout_seconds: float = 5.0) -> bool:
    try:
        return ping_celery_worker(timeout_seconds) == "pong"
    except (CeleryError, CeleryTimeoutError, OperationalError, OSError, RuntimeError):
        return False
