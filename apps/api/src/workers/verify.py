from src.workers.health import ping_celery_worker


def main() -> int:
    result = ping_celery_worker()

    if result == "pong":
        print("Celery worker responded: pong")
        return 0

    print(f"Celery worker returned an unexpected result: {result}")
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
