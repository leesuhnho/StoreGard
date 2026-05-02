from celery import Celery

from src.core.config import settings

celery_app = Celery(
    "storegard",
    broker=settings.celery_broker_url,
    backend=settings.celery_result_backend,
    include=["src.workers.tasks"],
)

celery_app.conf.update(
    task_track_started=True,
    timezone="Asia/Seoul",
    enable_utc=True,
)
