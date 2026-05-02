from src.core.database import build_sqlalchemy_database_url


def test_build_sqlalchemy_database_url_uses_psycopg_driver() -> None:
    database_url = "postgresql://storegard:storegard@postgres:5432/storegard"

    assert (
        build_sqlalchemy_database_url(database_url)
        == "postgresql+psycopg://storegard:storegard@postgres:5432/storegard"
    )


def test_build_sqlalchemy_database_url_keeps_explicit_driver() -> None:
    database_url = "postgresql+psycopg://storegard:storegard@postgres:5432/storegard"

    assert build_sqlalchemy_database_url(database_url) == database_url
