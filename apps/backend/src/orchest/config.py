from os import getenv
from uuid import UUID

from sqlalchemy.engine import URL

DEFAULT_POLICY_ID = UUID("0d9d2f5e-cafc-42d3-bf65-24fb55a9a655")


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
