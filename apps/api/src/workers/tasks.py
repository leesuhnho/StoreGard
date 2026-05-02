from src.workers.celery_app import celery_app


@celery_app.task(name="storegard.health.ping")
def ping() -> str:
    return "pong"
