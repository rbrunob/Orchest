from os import getenv

from sqlalchemy.engine import URL


def get_database_url() -> URL:
    password = getenv("POSTGRES_PASSWORD")
    if not password:
        raise RuntimeError("POSTGRES_PASSWORD must be set")

    return URL.create(
        "postgresql+psycopg",
        username=getenv("POSTGRES_USER", "orchest"),
        password=password,
        host=getenv("POSTGRES_HOST", "127.0.0.1"),
        port=int(getenv("POSTGRES_PORT", "5432")),
        database=getenv("POSTGRES_DB", "orchest"),
    )
